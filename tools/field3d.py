"""Build editable standalone 3D field projects using committed CC0 assets."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

name = sys.argv[1]
title, selection = {
    "orienteering": [
        "Courier Orienteering",
        {
            "dashcrew": "runner",
            "presswalk": "window canopy parcel folding returns"
        }
    ],
    "taxischool": [
        "Seaplane Taxi School",
        {
            "winglake": "mail",
            "floatport": "pier gate screen"
        }
    ],
    "mesasurvey": [
        "Mesa Survey",
        {
            "windmesa": "arch cap needle hoodoo",
            "sandbloom": "giant prickly agave",
            "sunvane": "sight lens prism"
        }
    ],
    "mothsanctuary": [
        "Moth Sanctuary",
        {
            "nightspire": "entry altar shrine perch pool lamp",
            "glassmoth": "luna ember frost"
        }
    ]
}[name]
project = Path("build") / name
assets = project/"art"
assets.mkdir(parents=True, exist_ok=True)
for file in ("project.godot","main.gd","main.tscn","README.md"):
    copyfile(Path("starters")/name/file, project/file)
copyfile("starters/field3d/field.gd",project/"field.gd")
for file in ("LICENSE","LICENSING.md"):
    copyfile(file,project/file)
manifest = dict(title=title,version="0.1.0",
                code_license="MIT",art_license="CC0-1.0",assets={})
for pack, names in selection.items():
    catalog = json.loads(Path(f"catalog/{pack}.json").read_text())
    for slug in names.split():
        key = f"{pack}.{slug}"
        record = catalog[key]
        src = Path(record["file"])
        assert src == Path("portable")/pack/(slug+".glb") and not record["dependencies"]
        assert record["license"]=="CC0-1.0" and record["provenance"]
        assert hashlib.sha256(src.read_bytes()).hexdigest()==record["sha256"]
        target = assets/src.name
        copyfile(src,target)
        entry = {k:record[k] for k in ("source","version","license","provenance","sha256")}
        manifest["assets"][key] = dict(**entry,file="art/"+target.name)
(project/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
out = project.parent/(name+"-v0.1.0.zip")
with ZipFile(out,"w") as archive:
    sources = ["project.godot","main.gd","main.tscn","README.md","LICENSE","LICENSING.md","manifest.json","field.gd"]
    sources.extend(a["file"] for a in manifest["assets"].values())
    for path in sorted(sources):
        file = project/path
        archive.writestr(ZipInfo(file.relative_to(project).as_posix()),file.read_bytes(),compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    assert archive.testzip() is None and len(archive.namelist())==8+len(manifest["assets"])
out.with_suffix(".zip.sha256").write_text(hashlib.sha256(out.read_bytes()).hexdigest()+"  "+out.name+"\n")
