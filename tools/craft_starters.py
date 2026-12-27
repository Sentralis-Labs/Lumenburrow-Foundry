"""Package editable Godot 4.8 projects from the existing Foundry library."""
import hashlib
import json
from pathlib import Path
from shutil import copyfile
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

GAMES = {
    "abbeycanon": ("Abbey Bell Canon", "roseglass.bell roseglass.rose roseglass.key roseglass.crown roseglass.wing roseglass.lancet"),
    "crocusharvest": ("Crocus Harvest", "goldpollen.basket goldpollen.buds goldpollen.crocus goldpollen.bulb saffronwind.bud"),
    "recyclingline": ("Recycling Line", "sortables.phone sortables.returner liftlight.intercom liftlight.camera liftlight.kiosk prizepin.robot sortables.board sortables.cord sortables.voucher"),
}


def package(name):
    title, selection = GAMES[name]
    project = Path("build") / name
    art = project / "art"
    art.mkdir(parents=True, exist_ok=True)
    for file in ("project.godot", "main.gd", "main.tscn", "README.md"):
        copyfile(Path("starters") / name / file, project / file)
    copyfile("starters/craft2d/stage.gd", project / "stage.gd")
    for file in ("LICENSE", "LICENSING.md"):
        copyfile(file, project / file)
    manifest = dict(title=title, version="0.1.0", code_license="MIT",
                    art_license="CC0-1.0", assets={})
    for key in selection.split():
        pack, slug = key.split(".")
        record = json.loads(Path(f"catalog/{pack}.json").read_text())[key]
        src = Path("portable") / pack / (slug + ".png")
        if (record["file"] != src.as_posix() or record["license"] != "CC0-1.0"
                or not record["provenance"] or record["dependencies"]
                or hashlib.sha256(src.read_bytes()).hexdigest() != record["sha256"]):
            raise ValueError(key)
        copyfile(src, art / src.name)
        fields = ("source", "version", "license", "provenance", "sha256")
        entry = {field: record[field] for field in fields}
        manifest["assets"][key] = dict(**entry, file="art/" + src.name)
    (project / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    out = project.parent / (name + "-v0.1.0.zip")
    sources = ["project.godot", "main.gd", "main.tscn", "stage.gd", "README.md",
               "LICENSE", "LICENSING.md", "manifest.json"]
    sources.extend(a["file"] for a in manifest["assets"].values())
    with ZipFile(out, "w") as archive:
        for path in sorted(sources):
            archive.writestr(ZipInfo(path), (project / path).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(out) as archive:
        assert archive.testzip() is None and len(set(archive.namelist())) == len(sources)
        for entry in manifest["assets"].values():
            assert hashlib.sha256(archive.read(entry["file"])).hexdigest() == entry["sha256"]
    out.with_suffix(".zip.sha256").write_text(hashlib.sha256(out.read_bytes()).hexdigest() + "  " + out.name + "\n")


if __name__ == "__main__":
    package(sys.argv[1])
