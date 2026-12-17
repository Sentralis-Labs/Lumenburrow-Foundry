"""Build portable Wayside assets and an engine-independent demo fixture."""
import json
from pathlib import Path

from foundry import digest
from source import mesh, wayside
from source.collision import box
from tools.validate import model

root = Path("build/review/wayside")
root.mkdir(parents=True, exist_ok=True)
shapes = {
    "hitching-rail": [box(0,.5,0,2,1,.2)],
    "direction-post": [box(0,1.1,0,.22,2.2,.22)],
    "water-trough": [
        box(0,.33,0,2.01,.66,.94),
        box(0,2.15,0,2.4,.42,1.2),
        *[box(i*1.075,1,0,.15,2,.18) for i in (-1,1)],
    ],
}
tags = {
    "hitching-rail": ["stable", "horse", "tie", "rail"],
    "direction-post": ["sign", "road", "arrow", "navigation"],
    "water-trough": ["water", "basin", "stable", "shelter"],
}
records = {}
for slug, (recipe, limit, title) in wayside.recipes.items():
    recipe()
    data, (lo, hi), tris = mesh.export(slug)
    path = root / (slug + ".glb")
    path.write_bytes(data)
    if tris > limit:
        raise ValueError(slug)
    if slug == "hitching-rail" and (lo[0], hi[0]) != (-1, 1):
        raise ValueError("Rail exceeds snap interval")
    if slug == "water-trough":
        # Inspect the exported teal water vertices against the stone rim.
        import struct
        n, = struct.unpack_from("<I",data,12)
        doc = json.loads(data[20:20+n])
        binary = data[28+n:]
        start = doc["bufferViews"][2]["byteOffset"]
        rgb = bytes.fromhex(mesh.palette[12])
        water = struct.pack("<fff", *(round((v/255/1.055+.055/1.055)**2.4,6) for v in rgb))
        heights = [struct.unpack_from("<f", binary, i+4)[0] for i in range(0,tris*36,12)
                   if binary[start+i:start+i+12] == water
                   # The roof shares this swatch. Only sample the basin footprint.
                   and abs(struct.unpack_from("<f", binary, i+8)[0]) < .36
                   and abs(struct.unpack_from("<f", binary, i+8)[0]) > .34]
        if not heights or not .47 < max(heights) < .59:
            raise ValueError("Water must sit below the stone rim")
    record = dict(name=title, description=title+" for a medieval roadside stop", tags=tags[slug],
                  subcategory=slug, category="structure", style="stylized-low-poly",
                  theme=["medieval", "fantasy"], bounds_m=[lo, hi], scale_m=1, pivot="ground",
                  dimensions_m=[round(y-x, 5) for x, y in zip(lo, hi)], triangles=tris,
                  sha256=digest(data), file=f"portable/wayside/{slug}.glb",
                  source="source/wayside.py#" + recipe.__name__,
                  provenance="Original AI-assisted Sentralis Labs procedural geometry",
                  license="CC0-1.0", version="0.1.0", material="matte vertex RGB",
                  texture=None, animation=None, rig=None, targets=["godot-3d","roblox"],
                  collision="static-boxes", collision_boxes_m=shapes[slug],
                  tested=[], validation="geometry", preview=f"previews/wayside/{slug}.png",
                  dependencies=[], sockets_m={"left": [-1,0,0], "right": [1,0,0]} if slug == "hitching-rail" else {})
    model(dict(record, file=str(path)))
    records["wayside." + slug] = record
    print(slug, tris, record["dimensions_m"])
(root / "wayside.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
(root / "layout.json").write_text(json.dumps(wayside.layout))
