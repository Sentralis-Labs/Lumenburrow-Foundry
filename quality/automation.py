"""Only repair derived copies that reproduce a trusted digest exactly."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from PIL import Image
from quality.baseline import OUT, rows, write
from quality.report import file_hash, status, evidence, profile
from quality.visual import open_image, region_matches
from tools.inventory import read
from tools.rights import check_record


def sha(data):
    return sha256(data).hexdigest()


def recover(kind, damaged, trusted_hash, generate, validate):
    if kind not in {"atlas", "checksum"}:
        raise ValueError("Manual source or rights review required")
    if damaged is not None and sha(damaged) == trusted_hash:
        validate(damaged)
        return damaged, {"attempts":0, "action":"unchanged"}
    original = sha(damaged) if damaged is not None else None
    candidate = generate()
    if sha(candidate) != trusted_hash:
        raise ValueError(f"{kind} rejected after one attempt, original {original}")
    validate(candidate)
    return candidate, {"action":"restore derived copy", "kind":kind,
                       "attempts":1, "before":original, "after":trusted_hash}


def restore_checksum(key, record, damaged):
    """Recover a disposable single-file SHA256SUMS from a verified catalog row."""
    check_record(key,record)
    path = record["file"]
    if "\n" in path or "\r" in path or "\\" in path:
        raise ValueError("Unsupported digest filename")
    digest = file_hash(path)
    if digest != record["sha256"]:
        raise ValueError("Refuse to bless changed asset bytes")
    trusted = (record["sha256"]+"  "+path+"\n").encode()

    def generate():
        return (sha(Path(path).read_bytes())+"  "+path+"\n").encode()

    def validate(data):
        if data!=trusted or file_hash(path)!=record["sha256"]:
            raise ValueError("Checksum failed independent verification")

    return recover("checksum",damaged,sha(trusted),generate,validate)


def restore_atlas(records, damaged, trusted_hash):
    def generate():
        w = max(r["region"][0]+r["region"][2] for r in records.values())
        h = max(r["region"][1]+r["region"][3] for r in records.values())
        sheet = Image.new("RGBA",(w,h))
        for record in records.values():
            sheet.paste(open_image(record["file"]),tuple(record["region"][:2]))
        buffer = BytesIO()
        sheet.save(buffer,format="PNG")
        return buffer.getvalue()

    def validate(data):
        with Image.open(BytesIO(data)) as sheet:
            for key, record in records.items():
                check_record(key,record)
                if file_hash(record["file"])!=record["sha256"]:
                    raise ValueError(key)
                if not region_matches(open_image(record["file"]),sheet,record["region"]):
                    raise ValueError(key)

    return recover("atlas",damaged,trusted_hash,generate,validate)


def placement(key, r, card, costs):
    if key != card["asset_id"] or file_hash(r["file"]) != r["sha256"]:
        raise ValueError(key)
    result = dict(asset_id=key, category=r["category"], profile=card["profile"],
                  role=r["subcategory"], file_sha256=r["sha256"],
                  cost=costs[key], license=r["license"], source=r["source"],
                  verified_gameplay=None, walkable=None)
    if "bounds_m" in r:
        result.update(bounds_m=r["bounds_m"], dimensions_m=r["dimensions_m"],
                      pivot=r["pivot"], connectors_m=r["sockets_m"],
                      collision_boxes_m=r["collision_boxes_m"])
    else:
        result.update(anchor_px=r["anchor"], dimensions_px=r["dimensions_px"],
                      region_px=r["region"])
    test = card.get("godot_audit", {})
    result["tested_scope"] = test.get("scope") if test.get("result")=="passed" else None
    result["studio"] = "not_run" if "roblox" in r.get("targets",[]) else "not_applicable"
    return result


def card_text(key, r, card):
    # Do not promote a prior result to a different asset, profile or engine.
    from quality.engine import PIN
    engine = card.get("godot_audit", {})
    binding = engine.get("binding", {})
    config = binding.get("configuration", {})
    fresh = evidence(key,r,profile(r),None,{"scope":"committed files"})
    if card.get("fingerprint")!=fresh["fingerprint"]:
        return "stale", "Changed inputs require a new audit."
    checks = [dict(c) for c in card["checks"]]
    from quality.report import COMMON, PROFILES
    rules = {check["id"]:check for check in checks}
    required = set(COMMON + PROFILES[profile(r)]) | {"godot","roblox"}
    if r["file"].endswith(".glb"):
        required.add("appearance")
    if key.partition(".")[0] in ("burrowfolk","craftfolk"):
        required.add("authored_pose")
    if r["file"].endswith(".png") and r.get("animation"):
        required.add("playback")
    if (card.get("asset_id")!=key or card.get("profile")!=profile(r)
            or card.get("binding")!=fresh["binding"] or len(checks)!=len(rules)
            or not required.issubset(rules) or card.get("status")!=status(checks)):
        return "stale", "Incomplete or contradictory evidence."
    expected_studio = "not_run" if "roblox" in r.get("targets",[]) else "not_applicable"
    if rules["roblox"]["status"]!=expected_studio:
        return "stale", "Studio results require separate session evidence."
    if "component_contact" in rules and rules["component_contact"].get("validator")!=file_hash("quality/geometry.py"):
        return "stale", "Component evidence expired."
    if key == "timbercross.doorway":
        from quality.report import signature
        config = dict(config, wall=signature(read("catalog/timbercross.json")["timbercross.wall"]))
    if key == "wayside.hitching-rail":
        from quality.report import signature
        config = dict(config, fence=signature(read("catalog/assets.json")["cinderfair.fence"]))
    if key == "galeperch.stairs":
        from quality.report import signature
        config = dict(config, landing=signature(read("catalog/galeperch.json")["galeperch.landing"]))
    expected = evidence(key,r,profile(r),PIN,config)
    check = rules["godot"]
    if check["status"]=="passed" or engine.get("result")=="passed":
        if (check["status"]!="passed" or engine.get("result")!="passed" or engine.get("error")
                or engine.get("binding")!=expected["binding"]
                or engine.get("fingerprint")!=expected["fingerprint"]
                or check.get("evidence")!=expected["fingerprint"]
                or check.get("measured")!=PIN or check.get("limit")!=PIN
                or not engine.get("scope") or check.get("message")!=engine["scope"]
                or config.get("script")!=file_hash("quality/engine.gd")
                or config.get("driver")!=file_hash("quality/engine.py")):
            return "stale", "Godot evidence expired."
    overall = status(checks)
    lines = [f"# {key}", "", f"Overall {overall} · {r['license']} · {card['profile']}",
             "", f"Source {r['source']}", "", "| Rule | Status | Detail |", "| --- | --- | --- |"]
    for item in checks:
        detail = item["message"] or str(item.get("measured") or "")
        if item["id"]=="budget":
            detail = f"{item['measured']} / {item['limit']} triangles"
        detail = detail.replace("|", "&#124;").replace("\n"," ")
        lines.append(f"| {item['id']} | {item['status']} | {detail[:180]} |")
    return overall, "\n".join(lines)


def snap(first, second, outgoing, incoming):
    """Unrotated, declared point pair in local Godot meters."""
    a, b = first["connectors_m"][outgoing], second["connectors_m"][incoming]
    if len(a)!=3 or len(b)!=3:
        raise ValueError("Expected 3D connector")
    return [x-y for x,y in zip(a,b)]


def main():
    # Exercise repairs only on a deliberately damaged in-memory copy.
    sample = read("catalog/saltspur.json")
    original = Path("portable/saltspur/atlas.png").read_bytes()
    before = b"truncated"
    restored, audit = restore_atlas(sample,before,sha(original))
    if restored!=original or before!=b"truncated":
        raise ValueError("Incorrect repair")
    write("repair-pilot.json",audit)
    key = "oakrest.chair"
    record = read("catalog/oakrest.json")[key]
    checksum, receipt = restore_checksum(key,record,b"truncated")
    same, retry = restore_checksum(key,record,checksum)
    if checksum!=same or retry["attempts"] or receipt["attempts"]!=1:
        raise ValueError("Unexpected checksum retry")
    write("checksum-recovery.json",dict(asset_id=key,repair=receipt,recheck=retry))
    costs = read(OUT/"estimated-cost.json")["assets"]
    component_results = read(OUT/"components.json")
    index = {}
    output = OUT/"cards"
    output.mkdir(exist_ok=True)
    for _, key, record in rows():
        card = read(OUT/"assets"/(key+".json"))
        if key in component_results:
            notes = component_results[key]["advisory"]
            card["checks"].append(dict(id="component_contact",
                status="warning" if notes else "passed", measured=notes,
                message="See components.json for traced parts", validator=file_hash("quality/geometry.py")))
            card["status"] = status(card["checks"])
            write("assets/"+key+".json",card)
        summary, text = card_text(key,record,card)
        if summary=="stale":
            raise ValueError(key)
        index[key] = dict(placement(key,record,card,costs), status=summary,
                          evidence="assets/"+key+".json")
        (output/(key+".md")).write_text(text+"\n")
    door = index["timbercross.doorway"]
    wall = index["timbercross.wall"]
    offset = snap(door,wall,"right","left")
    if offset != [2,0,0] or door["bounds_m"][1][0]!=offset[0]+wall["bounds_m"][0][0]:
        raise ValueError("Timbercross assembly")
    if read(OUT/"assets/timbercross.doorway.json")["godot_audit"]["result"]=="passed":
        door["verified_gameplay"] = dict(assembly="timbercross.wall", offset_m=offset,
                                          scope="paired capsule sweeps only")
    if read(OUT/"assets/galeperch.stairs.json")["godot_audit"]["result"]=="passed":
        index["galeperch.stairs"]["verified_gameplay"] = dict(assembly="galeperch.landing",
            offset_m=[0,0,-3.062], rise_m=.136, run_m=.354, steps=6,
            scope="support rays and stepped sweeps only", capsule_radius_m=.16, height_m=1.8)
    write("placement.json",index)
    from collections import Counter
    if len(index)!=len(costs):
        raise ValueError("Incomplete placement coverage")
    print("QUALITY final states",dict(Counter(row["status"] for row in index.values())))
    print("QUALITY placement cards",len(index),"derived copy",audit["action"])


if __name__=="__main__":
    main()
