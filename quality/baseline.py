"""Read-only census. The independent inventory remains the distribution gate."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import resource
import struct
from time import monotonic

from tools.inventory import COLLECTIONS, read
from tools.rights import check_record

OUT = Path("build/reports")


def write(name, data):
    (OUT / name).parent.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")


def rows():
    for pack, (index, _) in sorted(COLLECTIONS.items()):
        for key, record in sorted(read(Path("catalog") / index).items()):
            yield pack, key, record


def triangles(data):
    n, = struct.unpack_from("<I", data, 12)
    doc = json.loads(data[20:20+n])
    primitive, = doc["meshes"][0]["primitives"]
    count = doc["accessors"][primitive["attributes"]["POSITION"]]["count"]
    if ("indices" in primitive or primitive.get("mode", 4) != 4
            or count % 3 or not count):
        raise ValueError("Expected Foundry triangle list")
    return count // 3


def census(records):
    packs, ids, paths, issues = {}, set(), set(), []
    totals, categories, tests = Counter(), Counter(), Counter()
    maximum = 0
    for pack, key, r in records:
        counts = packs.setdefault(pack, Counter())

        def note(rule, detail=""):
            issues.append(dict(asset_id=key, rule=rule, detail=str(detail)))
            counts[rule] += 1

        file = Path(r["file"])
        if key in ids or file in paths:
            note("duplicate", file)
        ids.add(key)
        paths.add(file)
        counts["records"] += 1
        if not Path(r["source"].partition("#")[0]).is_file():
            note("missing_source", r["source"])
        if not Path(r["preview"]).is_file():
            note("missing_preview", r["preview"])
        try:
            check_record(key, r)
        except ValueError as error:
            note("rights", error)
        model = file.suffix == ".glb"
        kind = "model" if model else "pixel"
        counts[kind] += 1
        categories[kind + "." + r["category"]] += 1
        if model:
            if r.get("collision") == "none" and not r.get("collision_boxes_m"):
                counts["explicit_no_collision"] += 1
            elif r.get("collision") == "static-boxes" and r.get("collision_boxes_m"):
                counts["with_collision"] += 1
            else:
                note("missing_or_inconsistent_collision")
        try:
            data = file.read_bytes()
            counts["asset_bytes"] += len(data)
            if sha256(data).hexdigest() != r["sha256"]:
                note("digest", file)
            else:
                counts["hash_matches"] += 1
                tests.update(set(r.get("tested", [])))
                for engine in ("godot", "roblox"):
                    if any(t.split("/")[0] in {engine, engine+"-2d", engine+"-3d"}
                           for t in r.get("tested", [])):
                        counts[engine + "_recorded"] += 1
            if model:
                value = triangles(data)
                counts["triangles"] += value
                counts["measured_models"] += 1
                maximum = max(value, maximum)
                if value != r["triangles"]:
                    note("triangle_mismatch", value)
        except (OSError, KeyError, IndexError, ValueError, struct.error, TypeError) as error:
            note("unreadable", error)
    for count in packs.values():
        totals.update(count)
    summary = dict(totals, unique_ids=len(ids), collections=len(packs),
                   max_triangles=maximum, findings=len(issues),
                   mean_triangles=round(totals["triangles"]/totals["measured_models"], 2)
                   if totals["measured_models"] else None)
    return summary, packs, sorted(issues, key=lambda i: (i["asset_id"], i["rule"])), categories, tests


def main():
    start = monotonic()
    summary, packs, issues, categories, tests = census(rows())
    for folder in ("catalog", "portable", "previews", "showcase"):
        summary[folder + "_bytes"] = sum(p.stat().st_size for p in Path(folder).rglob("*")
                                        if p.is_file())
    write("baseline.json", dict(metrics=summary, categories=categories, recorded=tests))
    write("collection-coverage.json", packs)
    write("existing-failures.json", issues)
    lines = ["# Committed catalog baseline", "",
             "Recorded tests require a matching asset hash. No fresh engine or Studio claim.",
             "Bytes are uncompressed. Intentional collision exclusions are counted separately.",
             "", "| Measurement | Value |", "| --- | ---: |"]
    lines.extend(f"| {k} | {v} |" for k, v in sorted(summary.items()))
    (OUT / "baseline.md").write_text("\n".join(lines) + "\n")
    print("SUMMARY", json.dumps(summary))
    print("COUNTS", dict(categories), dict(tests))
    print("ISSUE", issues[:4])
    print("METRIC census seconds", round(monotonic()-start, 3),
          "peak KiB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if issues:
        raise SystemExit("Review existing-failures.json")


if __name__ == "__main__":
    main()
