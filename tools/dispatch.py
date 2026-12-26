"""Build editable Orbital Dispatch projects using committed CC0 assets."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

mode = sys.argv[1]
name = "dispatch"+mode
selection = {
    "2d": {"orbitblink":"courier freight collar windows planet"},
    "3d": {"orbitgate":"portal pressure window console", "orbitfleet":"tug freight bus"},
}[mode]
project = Path("build") / name
assets = project/"art"
assets.mkdir(parents=True, exist_ok=True)
for file in ("project.godot","main.gd","main.tscn","README.md"):
    copyfile(Path("starters")/name/file, project/file)
for file in ("LICENSE","LICENSING.md"):
    copyfile(file,project/file)
manifest = dict(title="Orbital Dispatch "+mode.upper(),version="0.1.0",
                code_license="MIT",art_license="CC0-1.0",assets={})
for pack, names in selection.items():
    catalog = json.loads(Path(f"catalog/{pack}.json").read_text())
    for slug in names.split():
        key = f"{pack}.{slug}"
        record = catalog[key]
        src = Path(record["file"])
        assert src.parent == Path("portable")/pack
        assert record["license"]=="CC0-1.0" and record["provenance"]
        assert hashlib.sha256(src.read_bytes()).hexdigest()==record["sha256"]
        target = assets/src.name
        copyfile(src,target)
        entry = {k:record[k] for k in ("source","version","license","provenance","sha256")}
        manifest["assets"][key] = dict(**entry,file="art/"+target.name)
(project/"manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
out = project.parent/(name+"-v0.1.0.zip")
with ZipFile(out,"w") as archive:
    for file in sorted(project.rglob("*")):
        if not file.is_file() or file.name not in {"project.godot","main.gd","main.tscn","README.md","LICENSE","LICENSING.md","manifest.json",*[Path(a["file"]).name for a in manifest["assets"].values()]}:
            continue
        archive.writestr(ZipInfo(file.relative_to(project).as_posix()),file.read_bytes(),compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    assert archive.testzip() is None and len(archive.namelist())==7+len(manifest["assets"])
out.with_suffix(".zip.sha256").write_text(hashlib.sha256(out.read_bytes()).hexdigest()+"  "+out.name+"\n")
