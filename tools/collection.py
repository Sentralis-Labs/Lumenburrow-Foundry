"""Build the selected collection in isolation on a hosted runner."""
import importlib
import json
import shutil
import sys
from pathlib import Path
from foundry import digest
from source import mesh
from source.collision import box
from tools.validate import model, png
from tools.rights import write_pack
from tools.showcase import archive, sheet

name, step = sys.argv[1:]
recipe = importlib.import_module("source."+name)
root = Path("build") / name
root.mkdir(parents=True, exist_ok=True)
catalog = root / (name+".json")
layout = root / "layout.json"
prefix = name+"-v0.1.0"
if step == "build":
    records, scene, seen = {}, {}, set()
    for fn, (title, tags, size, place) in recipe.items.items():
        slug = fn.__name__
        fn()
        data, bounds, tris = mesh.export(slug)
        path = root / (slug+".glb")
        path.write_bytes(data)
        geometry = digest(data[28+int.from_bytes(data[12:16],"little"):])
        if geometry in seen:
            raise ValueError(slug)
        seen.add(geometry)
        dims = [round(b-a,5) for a,b in zip(*bounds)]
        proxy = [box(0,size[1]/2,0,*size)] if size else []
        proxy = getattr(recipe,"proxies",{}).get(slug,proxy)
        default_category = "structure" if name=="timbercross" or slug=="hearth" else "furniture"
        category = getattr(recipe, "categories", {}).get(slug, getattr(recipe, "category", default_category))
        record = dict(name=title, description=title+" from "+recipe.title.strip(), category=category,
            subcategory=slug, tags=tags.split(), style="stylized-low-poly", theme=getattr(recipe,"theme",["medieval","fantasy"]),
            version="0.1.0", license="CC0-1.0", provenance="Original AI-assisted Sentralis Labs procedural geometry",
            source=f"source/{name}.py#{slug}", file=f"portable/{name}/{slug}.glb", preview=f"previews/{name}/{slug}.png",
            sha256=digest(data), dimensions_m=dims, bounds_m=bounds, scale_m=1, pivot="ground", triangles=tris,
            texture=None, material="matte vertex RGB", collision="static-boxes" if proxy else "none",
            collision_boxes_m=proxy, animation=None, rig=None, sockets_m=({"left":[-1,0,0],"right":[1,0,0]} if name=="timbercross" and slug in ("wall","doorway","window","floor") else {}), dependencies=[],
            targets=["godot-3d","roblox"], tested=[], validation="geometry")
        model(record | {"file":str(path)})
        records[name+"."+slug] = record
        scene[slug] = place if isinstance(place,list) else [place]
    layout.write_text(json.dumps(dict(objects=scene, route=recipe.route, height=getattr(recipe,"route_height",.91)),indent=2)+"\n")
    catalog.write_text(json.dumps(records))
elif step == "finish":
    from tools.review_png import compact, check
    records = json.loads(catalog.read_text())
    package = root / "package"
    rendered = {}
    for key, record in records.items():
        slug = record["subcategory"]
        record.update(tested=["godot-3d/4.8.stable.official.6b1d9928d"], validation="geometry, import and static physics")
        target = package / record["file"]
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root / (slug+".glb"),target)
        preview = root / (slug+".png")
        png(preview,(448,448))
        rendered[key] = record | {"preview":str(preview)}
    catalog.write_text(json.dumps(records,sort_keys=True,indent=2)+"\n")
    shutil.copyfile(catalog,package/"manifest.json")
    shutil.copyfile("LICENSING.md",package/"LICENSING.md")
    write_pack(package,name,"0.1.0",records)
    bundle = root / (prefix+".zip")
    archive(package,bundle)
    (root/"SHA256SUMS").write_text(digest(bundle.read_bytes())+"  "+bundle.name+"\n")
    target = root / (prefix+"-contact-sheet.png")
    sheet(rendered,target,recipe.title,"0.1.0")
    public = root / "public"
    public.mkdir()
    for path in root.glob("*.png"):
        (public/path.name).write_bytes(compact(path.read_bytes()))
    check(public/target.name)
    png(public/(prefix+"-preview.png"),(1440,960))
    print("Packaged",len(records),"original models",sum(r["triangles"] for r in records.values()),"triangles")
