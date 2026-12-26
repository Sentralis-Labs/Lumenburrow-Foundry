"""Hosted conversion from catalog selections and supplemental Foundry recipes."""
import json
import shutil
import struct
import xml.etree.ElementTree as ET
from hashlib import sha256
from pathlib import Path

from source import mesh
from tools.roblox_files import inspect
from tools.validate import model
from .pieces import recipes
from .layout import scene
from .checks import lanes, coverage

HERE = Path(__file__).parent
OUT = Path("build/village")
TITLE = "Cozy Village Starter Kit"


def supplement(recipe, name):
    key = "village."+recipe.__name__
    recipe()
    data, bounds, count = mesh.export(recipe.__name__)
    dims = [round(b-a,5) for a,b in zip(*bounds)]
    boxes = []
    if recipe.__name__ not in ("grass","parcel","loaf","plaque","basket","path","chimney","shade"):
        boxes.append(dict(center=[(a+b)/2 for a,b in zip(*bounds)],size=dims))
    file = OUT/"individual"/(key+".glb")
    file.write_bytes(data)
    category = {"grass":"vegetation", "loaf":"food", "basket":"prop", "barrel":"prop",
                "crate":"prop", "parcel":"prop", "plaque":"prop", "storage":"furniture",
                "oven":"furniture"}.get(recipe.__name__,"structure")
    row = dict(file=str(file), subcategory=recipe.__name__, name=name, category=category,
               sha256=sha256(data).hexdigest(), bounds_m=bounds, dimensions_m=dims,
               triangles=count, collision_boxes_m=boxes, pivot="ground", scale_m=1,
               license="CC0-1.0", provenance="Original AI-assisted Foundry geometry",
               source="engines/roblox/village/pieces.py#"+recipe.__name__,version="0.1.0")
    model(row)
    return key, row


def combine(records):
    # Single import with unique mesh names. Rebuild every accessor index.
    binary = bytearray()
    doc = dict(asset=dict(version="2.0"),scene=0,scenes=[dict(nodes=[])],
               nodes=[],meshes=[],bufferViews=[],accessors=[])
    for i,(key,row) in enumerate(records.items()):
        raw = (OUT/row["individual"]).read_bytes()
        n = struct.unpack_from("<I",raw,12)[0]
        src = json.loads(raw[20:20+n])
        doc["materials"] = src["materials"]
        for view in src["bufferViews"]:
            view["byteOffset"] += len(binary)
        for acc in src["accessors"]:
            acc["bufferView"] += len(doc["bufferViews"])
        obj = src["meshes"][0]
        attr = obj["primitives"][0]["attributes"]
        for field in attr:
            attr[field] += len(doc["accessors"])
        doc["accessors"].extend(src["accessors"])
        doc["bufferViews"].extend(src["bufferViews"])
        obj["name"] = key.replace(".","_")
        doc["meshes"].append(obj)
        doc["nodes"].append(dict(mesh=i,name=obj["name"],translation=[(i%9)*6,0,(i//9)*7]))
        doc["scenes"][0]["nodes"].append(i)
        binary.extend(raw[28+n:])
    doc["buffers"] = [dict(byteLength=len(binary))]
    payload = mesh.chunk(b"JSON",json.dumps(doc).encode())+mesh.chunk(b"BIN\0",binary)
    (OUT/"Library.glb").write_bytes(struct.pack("<4sII",b"glTF",2,len(payload)+12)+payload)


def verify_library(records):
    """Resolve emitted accessor slices independently, including offsets after merging."""
    raw = (OUT/"Library.glb").read_bytes()
    magic,version,total,n,kind = struct.unpack_from("<4sIII4s", raw)
    assert (magic,version,total,kind) == (b"glTF",2,len(raw),b"JSON")
    doc = json.loads(raw[20:20+n])
    assert len(doc["nodes"]) == len(records) == len(doc["meshes"])
    assert len(raw)-28-n == doc["buffers"][0]["byteLength"]
    for i,(key,record) in enumerate(records.items()):
        node = doc["nodes"][i]
        assert node["name"] == key.replace(".","_") and node["mesh"] == i
        original = (OUT/record["individual"]).read_bytes()
        m = struct.unpack_from("<I",original,12)[0]
        src = json.loads(original[20:20+m])
        for field,index in doc["meshes"][i]["primitives"][0]["attributes"].items():
            acc = doc["accessors"][index]
            view = doc["bufferViews"][acc["bufferView"]]
            offset = 28+n+view["byteOffset"]
            old_index = src["meshes"][0]["primitives"][0]["attributes"][field]
            old = src["bufferViews"][src["accessors"][old_index]["bufferView"]]
            start = 28+m+old["byteOffset"]
            assert raw[offset:offset+view["byteLength"]] == original[start:start+old["byteLength"]], key


def package(records, rows):
    root = ET.Element("roblox",version="4")
    def item(parent, kind, name, source=None):
        child = ET.SubElement(parent,"Item",{"class":kind,"referent":"RBX"+name})
        props = ET.SubElement(child,"Properties")
        ET.SubElement(props,"string",name="Name").text = name
        if source:
            ET.SubElement(props,"ProtectedString",name="Source").text = source
        return child
    installer = item(root,"ModuleScript","Village",(HERE/"Install.luau").read_text())
    item(installer,"ModuleScript","Errands",(HERE/"Errands.luau").read_text())
    item(installer,"ModuleScript","Controller",(HERE/"Controller.luau").read_text())
    item(installer,"Script","Start",'require(script.Parent.Controller)(script.Parent.Parent)')
    # A Script under the installer must remain inert until cloned.
    ET.SubElement(installer[-1].find("Properties"),"bool",name="Disabled").text = "true"
    data = {k:{p:r[p] for p in ("name","bounds_m","dimensions_m","collision_boxes_m","group")}
            for k,r in records.items()}
    payload = json.dumps([data,rows],separators=(",",":"))
    item(installer,"ModuleScript","Plan",'return game:GetService("HttpService"):JSONDecode([==['+payload+']==])')
    target = OUT/"Village.rbxmx"
    ET.ElementTree(root).write(target,encoding="utf-8")
    for obj in ET.parse(target).iter("Item"):
        (OUT/(obj.find("Properties/string").text+".luau")).write_text(obj.find("Properties/ProtectedString").text)


def group(key):
    pack, part = key.split(".")
    if part in ("door","gate","storage","drop","lamp","seat","counter") or key=="capnook.bench":
        return "Interactive Objects"
    if pack=="lockhouse" or part in ("path","fence","chimney","shade"):
        return "Modular Components"
    if part in ("kiosk","awning"):
        return "Buildings"
    if pack=="briarwalk" or part in ("tree","potting","grass","trench"):
        return "Nature"
    if part in ("marker","bell","plaque","board","trough"):
        return "Decorations"
    if part in ("parcel","letters","crate","barrel","basket","loaf","carrier","sling","ladder",
                "trolley","scale","sample","roller","buckets","barrow","spool"):
        return "Props"
    return "Furniture"


def main():
    (OUT/"individual").mkdir(parents=True,exist_ok=True)
    rows = scene()
    records = {}
    cozy = Path("styles/cozy/README.md").read_text()
    for key in sorted({r[0] for r in rows}):
        pack, part = key.split(".")
        if pack=="village":
            continue
        assert "portable/"+pack+")" in cozy
        r = json.loads(Path("catalog",pack+".json").read_text())[key]
        assert r["license"]=="CC0-1.0" and "roblox" in r["targets"]
        inspect(r)
        shutil.copy(r["file"],OUT/"individual"/(key+".glb"))
        r.pop("tested",None)
        records[key] = r
    assert len(records)==54, records.keys()
    for recipe,name in recipes.items():
        key,row = supplement(recipe,name)
        records[key] = row
    assert len(records)==len({r["sha256"] for r in records.values()})==69
    assert set(records)=={r[0] for r in rows}
    assert len({tuple(r) for r in rows})==len(rows)
    for key,r in records.items():
        r["group"] = group(key)
        if key.startswith("village."):
            r["file"] = "portable/village/"+r["subcategory"]+".glb"
        r["package_preview"] = "previews/"+key+".png"
        r["individual"] = "individual/"+key+".glb"
    coverage(rows)
    lanes(records,rows)
    combine(records)
    verify_library(records)
    package(records,rows)
    for file in ("LICENSE","LICENSING.md",HERE/"README.md"):
        shutil.copy(file,OUT)
    shutil.copytree(HERE,OUT/"source",ignore=shutil.ignore_patterns("__pycache__"))
    (OUT/"layout.json").write_text(json.dumps(rows,indent=2))
    stats = dict(unique=len(records),placements=len(rows),uniqueTriangles=sum(r["triangles"] for r in records.values()),
                 placedTriangles=sum(records[r[0]]["triangles"] for r in rows),
                 libraryBytes=(OUT/"Library.glb").stat().st_size,studio="untested")
    print(stats)
    (OUT/"manifest.json").write_text(json.dumps(dict(title=TITLE,style="Cozy",version="0.1.0",
        metrics=stats,assets=records),indent=2))


if __name__=="__main__":
    main()

