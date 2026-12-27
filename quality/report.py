"""Versioned, deterministic evidence. A recorded test is not a fresh run."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from quality.joins import connectors
from quality.baseline import OUT, rows, write
from tools.rights import check_record
from tools.validate import model, png

VERSION = 1
ORDER = ("error", "failed", "not_run", "warning", "passed", "not_applicable")
COMMON = ("license", "digest", "preview")
STATIC = ("geometry", "dimensions", "origin", "budget", "collision")
PIXEL = ("pixels", "anchor", "atlas")
PROFILES = {
    "static": STATIC,
    "modular": STATIC + ("connectors",),
    "traversable": STATIC + ("connectors", "movement"),
    "interactive": STATIC + ("pivot", "states"),
    "animated": STATIC + ("animation", "clearance"),
    "vehicle": STATIC + ("alignment",),
    "character": STATIC + ("rig", "animation"),
    "vegetation": STATIC + ("appearance",),
    "icon": PIXEL,
    "sprite": PIXEL + ("frames",),
    "tile": PIXEL + ("seams",),
}


def digest(data):
    return sha256(data).hexdigest()


def signature(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             allow_nan=False).encode())


def file_hash(path):
    file = Path(path)
    if file.is_absolute() or ".." in file.parts or not file.resolve().is_relative_to(Path.cwd()):
        raise ValueError("Input outside checkout")
    return digest(file.read_bytes())


def finding(rule, status, measured=None, limit=None, message="", **extra):
    if status not in ORDER:
        raise ValueError(status)
    return dict(id=rule, status=status, measured=measured, limit=limit,
                message=message, **extra)


def compare(rule, actual, expected, message, severity="failed"):
    return finding(rule, "passed" if actual == expected else severity,
                   actual, expected, "" if actual == expected else message)


def run(rule, function):
    try:
        result = function()
        if not isinstance(result, dict) or result["id"] != rule or result["status"] not in ORDER:
            raise TypeError("invalid finding")
        return result
    except Exception as error:
        return finding(rule, "error", message=f"Inspect {rule}: {type(error).__name__}: {error}")


def status(checks):
    return min((c["status"] for c in checks), key=ORDER.index, default="not_run")


def verify(rule, func, guidance):
    try:
        func()
    except (ValueError, OSError, ZeroDivisionError) as exc:
        return finding(rule, "failed", message=f"{guidance} ({exc})")
    return finding(rule, "passed")

MODEL_TYPES = set("furniture animal structure workshop vegetation vehicle food equipment signage "
                  "storage pottery lighting character street rural garden agriculture tool".split())
PIXEL_TYPES = {"icon": "icon", "sprite": "sprite", "character": "sprite",
               "tile": "tile", "terrain": "tile"}


def profile(record):
    category = record["category"]
    pixel = record["file"].endswith(".png")
    if pixel:
        default = PIXEL_TYPES[category]
    elif category in MODEL_TYPES and record["file"].endswith(".glb"):
        default = (category if category in ("character", "vehicle", "vegetation")
                   else "modular" if record.get("sockets_m") else "static")
    else:
        raise ValueError(f"Register category {category}")
    selected = record.get("quality_profile", default)
    if selected not in PROFILES or ("pixels" in PROFILES[selected]) != pixel:
        raise ValueError(f"Incompatible quality profile {selected}")
    return selected


def evidence(key, r, selected, engine, configuration):
    asset = file_hash(r["file"])
    source = file_hash(r["source"].partition("#")[0])
    pixel = "pixels" in PROFILES[selected]
    paths = ["quality/report.py", "quality/visual.py", "quality/joins.py", "quality/tiles.py", "tools/validate.py", "tools/rights.py"]
    if key.startswith("couriers."):
        paths += ["tools/courier_check.py", "tools/courier_pilot.py", "engines/couriers/pose.gd"]
    if key in ("cinderfair.handcart","bellrun.engine") or key.startswith("claykin."):
        paths += ["quality/alignment.py"]
    if key.partition(".")[0] in ("craftfolk","burrowfolk") or (pixel and r.get("animation")):
        paths += ["quality/poses.py"]
    if not pixel:
        paths += ["quality/shadow-reviews.json", "source/mesh.py", "source/collision.py"]
    else:
        paths += [str(Path(r["file"]).with_name("atlas.png"))]
    dependencies = {p: file_hash(p) for p in paths}
    metadata = {k: v for k, v in r.items() if k not in ("description", "tested", "validation")}
    binding = dict(asset_id=key, asset_version=r["version"], file_sha256=asset,
                   recipe_sha256=source, metadata_sha256=signature(metadata),
                   collision_sha256=signature([r.get("collision"), r.get("collision_boxes_m")]),
                   preview_sha256=file_hash(r["preview"]), dependencies=dependencies,
                   validator_version=VERSION, profile=selected, profile_version=VERSION,
                   engine=engine, configuration=configuration)
    return dict(binding=binding, fingerprint=signature(binding))


def collision(r):
    boxes = r.get("collision_boxes_m")
    required = r.get("quality_profile") == "traversable"
    if r.get("collision") == "none" and boxes == [] and not required:
        return finding("collision", "not_applicable", message="Explicitly decorative")
    valid = (r.get("collision") == "static-boxes" and bool(boxes)
             and all(len(b["center"]) == len(b["size"]) == 3
                     and all(v > 0 for v in b["size"]) for b in boxes))
    return compare("collision", valid, True, "Provide positive local proxy boxes")


def rules(key, r):
    size = r.get("dimensions_px", [448, 448])
    courier=key in ("couriers.runner","couriers.clerk")
    cap = {"structure": 1500, "animal": 1100, "vehicle": 1000,
           "food": 650, "vegetation": 300}.get(r["category"], 500)
    if courier:
        cap=1100

    def geometry():
        if not courier:
            return model(r)
        from tools.courier_check import verify as check_character
        return check_character(Path(r["file"]).read_bytes(),r)

    return {
        "license": lambda: verify("license", lambda: check_record(key, r),
                                  "Review source and CC0 provenance"),
        "digest": lambda: compare("digest", file_hash(r["file"]), r["sha256"],
                                  "Rebuild from the approved recipe"),
        "preview": lambda: verify("preview", lambda: png(r["preview"], tuple(size)),
                                  "Check PNG dimensions and integrity"),
        "geometry": lambda: verify("geometry", geometry, "Check GLB streams and limits"),
        "dimensions": lambda: compare("dimensions", [round(b-a, 5) for a, b in zip(*r["bounds_m"])],
                                      r["dimensions_m"], "Recompute dimensions from bounds"),
        "origin": lambda: compare("origin", [r["pivot"], r["bounds_m"][0][1]],
                                  ["ground", 0], "Align the pivot to the base"),
        "budget": lambda: finding("budget", "passed" if 0 < r["triangles"] <= cap else "failed",
                                  r["triangles"], cap, "Triangle ceiling"),
        "collision": lambda: collision(r),
        "connectors": lambda: compare("connectors", connectors(r), True, "Check local socket bounds"),
        "pixels": lambda: verify("pixels", lambda: png(r["file"], tuple(size)),
                                 "Restore the exact dimensions"),
        "anchor": lambda: compare("anchor", len(r["anchor"]) == 2 and all(
            0 <= a <= b for a, b in zip(r["anchor"], r.get("frame_px", (r.get("animation") or {}).get("frame_size", size)))),
            True, "Place the anchor inside one frame"),
    }


def assess(key, r, extra=None):
    result = dict(schema_version=1, asset_id=key, file=r.get("file"), asset_version=r.get("version"))
    checks = []
    try:
        selected = profile(r)
        result["profile"] = selected
        required = COMMON + PROFILES[selected]
        functions = rules(key, r)
        if extra:
            functions.update(extra)
            required += tuple(sorted(set(extra)-set(required)))
        for name in required:
            checks.append(run(name, functions[name]) if name in functions else
                          finding(name, "not_run", message="Requires profile-specific evidence"))
        result.update(evidence(key, r, selected, None, {"scope": "committed files"}))
    except Exception as exc:
        checks.append(finding("configuration", "error", message=f"Inspect profile and inputs: {exc}"))
    for engine in ("godot", "roblox"):
        checks.append(finding(engine, "not_run" if any(
            t.startswith(engine) for t in r.get("targets", [])) else "not_applicable",
            message="No engine session in this audit"))
    result["recorded_only"] = r.get("tested", [])
    result["checks"] = sorted(checks, key=lambda c: c["id"])
    result["status"] = status(checks)
    return result


def main():
    from quality.visual import visual_rules
    from quality.tiles import groups
    from quality.poses import static_poses, sequences
    playback = sequences(rows())
    from quality.alignment import positions, handcart, engine, static_actor
    poses = static_poses()
    print("QUALITY authored static poses",len(poses))
    tile_checks = groups(rows())
    edges = {}
    findings, totals, profiles = [], Counter(), Counter()
    counts = Counter()
    for _, key, record in rows():
        extra = visual_rules(key, record, record.get("category"), edges)
        if key in playback:
            extra["playback"] = lambda: compare("playback",playback[key],record["animation"]["frames"],
                                               "Review frame order, anchors, rate and loop")
        if key in poses:
            extra["authored_pose"] = lambda: compare("authored_pose",record["anchor"],poses[key],
                                                     "Restore the documented ground anchor")
        if key=="cinderfair.handcart":
            extra["alignment"] = lambda: compare("alignment",handcart(positions(record)),True,
                                                "Check rim contact, lateral centers and axle height")
        if key=="bellrun.engine":
            extra["alignment"] = lambda: compare("alignment",engine(positions(record)),True,
                                                "Check six tire rings, ground contact and hubs")
        if key in ("couriers.runner","couriers.clerk"):
            from tools.courier_check import verify as check_character
            def character_rule(rule):
                return verify(rule,lambda: check_character(Path(record["file"]).read_bytes(),record),
                              "Check joint streams, bind transforms, key times and loop closure")
            extra["rig"] = lambda: character_rule("rig")
            extra["animation"] = lambda: character_rule("animation")
        if key in {f"claykin.{name}" for name in ("bellows","carrier","glaze","knead","sweep","watch")}:
            def static_rule(name):
                return finding(name,"not_applicable" if static_actor(record) else "failed",
                               message="Claykin requires static geometry without skinning or animation")
            extra["animation"] = lambda: static_rule("animation")
            extra["rig"] = lambda: static_rule("rig")
        if key in tile_checks:
            extra["seams"] = lambda: compare("seams", tile_checks[key]["mismatches"], [],
                                            "Inspect neighboring tile RGBA borders")
        report = assess(key, record, extra)
        profiles[report.get("profile", "unassigned")] += 1
        totals[report["status"]] += 1
        for check in report["checks"]:
            if check["status"] in ("failed", "error", "warning"):
                counts[(check["status"], check["id"])] += 1
                findings.append(f"{check['status']} {key} {check['id']} {check['message']} {check['measured']}")
        if "/" in key or "\\" in key:
            raise ValueError("Invalid ID")
        write("assets/" + key + ".json", report)
    print("PROFILE", dict(profiles))
    print("QUALITY", dict(totals))
    print("QUALITY", dict(counts))
    print("ISSUE", sorted(findings)[:3])
    summary = ["# Asset quality", "", str(dict(totals)), str(dict(profiles)), "",
               "See assets/<id>.json for checks and inputs. Recorded engines are historical.", ""]
    (OUT / "quality.md").write_text("\n".join(summary + sorted(findings))+"\n")
    if totals["failed"] or totals["error"]:
        raise SystemExit("Review quality.md")


if __name__ == "__main__":
    main()
