"""Compare published designs across packs, ignoring metadata and palettes."""
import json
import struct
from pathlib import Path
from PIL import Image


def mesh_key(file):
    raw = file.read_bytes()
    n = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20:20+n])
    primitive, = doc["meshes"][0]["primitives"]
    pos = doc["accessors"][primitive["attributes"]["POSITION"]]
    view = doc["bufferViews"][pos["bufferView"]]
    assert "indices" not in primitive and pos["componentType"] == 5126
    start = 28+n+view.get("byteOffset",0)+pos.get("byteOffset",0)
    points = list(struct.iter_unpack("<fff",raw[start:start+pos["count"]*12]))
    # The Foundry exporter emits triangle lists on a 10 micrometre grid.
    points = [tuple(round(x*100000) for x in p) for p in points]
    def signature(rows):
        origin = tuple(map(min,zip(*rows)))
        verts = [(x-origin[0],y-origin[1],z-origin[2]) for x,y,z in rows]
        return tuple(sorted(tuple(sorted(verts[j:j+3])) for j in range(0,len(verts),3)))
    variants = []
    for _ in range(4):
        variants.append(signature(points))
        points = [(-z,y,x) for x,y,z in points]
    return min(variants)


def sprite_key(file):
    with Image.open(file) as src:
        img = src.convert("RGBA")
    bounds = img.getbbox()
    if not bounds:
        raise ValueError(f"Empty sprite {file}")
    img = img.crop(bounds)
    variants = []
    for _ in range(4):
        colors = {}
        pattern = tuple((a,colors.setdefault((r,g,b),len(colors))) if a else (0,0)
                        for r,g,b,a in img.getdata())
        variants.append((img.size,pattern))
        img = img.transpose(Image.Transpose.ROTATE_90)
    return min(variants)


def main():
    data = json.loads(Path("build/inventory.json").read_text())
    seen = {"glb":{}, "png":{}}
    collisions = []
    for key, item in data["assets"].items():
        root, sep, relative = item["file"].partition("/portable/")
        if not sep:
            raise ValueError(key)
        file = Path("portable") / relative
        kind = file.suffix[1:]
        signature = {"glb":mesh_key,"png":sprite_key}[kind](file)
        first = seen[kind].setdefault(signature,key)
        if first != key:
            collisions.append((first,key))
    if collisions:
        raise ValueError(f"Review matching designs before counting them: {collisions}")
    print(f"Distinct signatures across {len(data['collections'])} collections: "
          f"{len(seen['glb'])} models and {len(seen['png'])} pixel designs")


if __name__ == "__main__":
    main()
