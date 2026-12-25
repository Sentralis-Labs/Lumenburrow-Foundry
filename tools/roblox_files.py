"""File preflight for Foundry static GLBs. Does not invoke Studio or upload files."""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path

from quality.baseline import rows, write
from tools.validate import model, require


def inspect(record):
    path = Path(record["file"])
    require(path.is_relative_to("portable") and ".." not in path.parts, "portable path")
    raw = path.read_bytes()
    digest = sha256(raw).hexdigest()
    require(record["sha256"] == digest, "stale hash")
    require(record["pivot"] == "ground" and record["scale_m"] == 1, "ground pivot or scale")
    require(0 < record["triangles"] <= 20000, "mesh triangle budget")
    require(record["animation"] is None and record["rig"] is None, "needs animated profile")
    size = int.from_bytes(raw[12:16], "little")
    doc = json.loads(raw[20:20+size])
    require(len(doc["meshes"]) == 1 and len(doc["buffers"]) == 1 and
            "uri" not in doc["buffers"][0] and not doc.get("images"), "expected embedded static mesh")
    primitive = doc["meshes"][0]["primitives"][0]
    require(primitive.get("mode",4) == 4 and "indices" not in primitive, "expected triangle list")
    model(record)
    low, high = record["bounds_m"]
    dims = [round(b-a,5) for a,b in zip(low,high)]
    require(dims == record["dimensions_m"], "dimensions")
    boxes = record["collision_boxes_m"]
    require(record["collision"] == ("static-boxes" if boxes else "none"), "proxy policy")
    for box in boxes:
        for key in ("center","size"):
            vector = box[key]
            require(len(vector) == 3 and all(math.isfinite(x) for x in vector), "invalid box")
        require(min(box["size"]) > 0, "proxy dimensions")
    return dict(file=record["file"], sha256=digest, dimensions_m=dims,
                triangles=record["triangles"], proxy_count=len(boxes))


def main():
    results = {}
    packs = set()
    files = set()
    for pack, key, record in rows():
        if not record["file"].endswith(".glb"):
            continue
        require(key not in results and record["file"] not in files, "duplicate "+key)
        files.add(record["file"])
        packs.add(pack)
        try:
            item = dict(preflight="pass", **inspect(record))
        except (ValueError, KeyError, OSError, IndexError, ArithmeticError, TypeError) as exc:
            item = dict(preflight="fail", file=record["file"], reason=str(exc))
        results[key] = dict(item, studio="not_run", roblox_engine="not_run")
    require(files and files == {p.as_posix() for p in Path("portable").rglob("*.glb")}, "GLB coverage")
    counts = Counter(r["preflight"] for r in results.values())
    write("roblox-files.json",dict(profile="static-glb-v1",counts=counts,assets=results))
    print("Static GLB preflight",len(results),"files",len(packs),"packs",dict(counts))
    for key in [k for k,v in results.items() if v["preflight"]=="fail"][:20]:
        print(key,results[key]["reason"])
    require(not counts["fail"], "See roblox-files.json")


if __name__ == "__main__":
    main()
