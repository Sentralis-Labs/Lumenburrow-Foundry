"""Build a review-only collection outside the production index."""
import json
from pathlib import Path

from foundry import digest
from source import mesh, wayside
from tools.validate import model

root = Path("build/review/wayside")
root.mkdir(parents=True, exist_ok=True)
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
    record = dict(name=title, subcategory=slug, category="structure",
                  style="stylized-low-poly", theme=["medieval", "fantasy"],
                  bounds_m=[lo, hi], dimensions_m=[round(y-x, 5) for x, y in zip(lo, hi)],
                  triangles=tris, sha256=digest(data), file=str(path),
                  source="source/wayside.py#" + recipe.__name__,
                  provenance="Original AI-assisted procedural prototype",
                  version="0.1.0-rc1", distribution="held for rights and visual review",
                  preview=str(root / (slug + ".png")), dependencies=[],
                  sockets_m={"left": [-1,0,0], "right": [1,0,0]} if slug == "hitching-rail" else {})
    model(record)
    records["wayside." + slug] = record
    print(slug, tris, record["dimensions_m"])
(root / "review.json").write_text(json.dumps(records, indent=2))
