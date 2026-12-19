"""Read-only, job-local rehearsal of selected 3D distribution paths."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import PIL

from quality.baseline import write
from quality.engine import PIN
from quality.stages import Session, Stage, hash_file, manifest
from quality.visual import open_image, regression
from tools.inventory import read
from tools.rights import check_record
from tools.validate import model

PACKS = ("oakrest","dunemouth","timbercross")


def plan(records, pack="oakrest"):
    if pack not in PACKS:
        raise ValueError("Unregistered rehearsal pack")
    return (
        Stage("discover", (f"catalog/{pack}.json",f"source/{pack}.py","tools/rights.py")),
        Stage("generate", ("tools/collection.py","source/mesh.py","source/collision.py",
                           "foundry.py"), ("discover",)),
        Stage("geometry", ("tools/validate.py",*(r["file"] for r in records.values())), ("generate",)),
        Stage("collision", ("source/collision.py",), ("geometry",)),
        Stage("render", ("tools/render_collection.py","tools/render.py","source/market.py"), ("geometry",)),
        Stage("visual", ("quality/visual.py",*(r["preview"] for r in records.values())), ("render",)),
        Stage("engine", ("engines/godot/project.godot","engines/godot/collection.gd"), ("collision",)),
        Stage("evidence", ("quality/engine.py",), ("engine","visual")),
        Stage("package", ("tools/showcase.py","tools/review_png.py","LICENSING.md"), ("evidence",)),
        Stage("distribution", ("tools/rights.py",), ("package",)),
    )


def dump(out, data):
    (out/"result.json").write_text(json.dumps(data,sort_keys=True))


def verify_zip(path, records):
    with ZipFile(path) as archive:
        expected = {r["file"] for r in records.values()} | {"pack.json","manifest.json","LICENSING.md"}
        if (archive.testzip() or sorted(archive.namelist())!=sorted(expected)
                or json.loads(archive.read("manifest.json"))!=records
                or archive.read("LICENSING.md")!=Path("LICENSING.md").read_bytes()):
            raise ValueError("Unexpected distribution contents")
        for record in records.values():
            if archive.read(record["file"])!=Path(record["file"]).read_bytes():
                raise ValueError(record["file"])


def rehearse(blender, godot, pack="oakrest"):
    if pack not in PACKS:
        raise ValueError("Unregistered rehearsal pack")
    records = read(f"catalog/{pack}.json")
    stages = plan(records,pack)
    bundle = pack+"-v0.1.0.zip"
    paths = {}
    cache = Path(f"build/replay-{pack}")
    versions = dict(collection=pack,python=sys.version,pillow=PIL.__version__,runner=hash_file(Path(__file__)),
                    session=hash_file(Path("quality/stages.py")))
    if subprocess.check_output([godot,"--headless","--version"],text=True).strip()!=PIN:
        raise ValueError("Godot pin")
    versions["godot"] = PIN
    versions["blender"] = subprocess.check_output([blender,"--version"],text=True).splitlines()[0]
    if versions["blender"]!="Blender 5.3.0":
        raise ValueError("Blender pin")

    def discover(out):
        for key,record in records.items():
            check_record(key,record)
        dump(out,sorted(records))

    def collection(out, step):
        # Give each invocation a clean workspace without exposing previous partial results.
        with TemporaryDirectory() as folder:
            root = Path(folder)/"build"/pack
            root.mkdir(parents=True)
            shutil.copy("LICENSING.md",folder)
            (Path(folder)/"source").mkdir()
            shutil.copy(f"source/{pack}.py",Path(folder)/"source")
            if step=="finish":
                for stage in ("generate","render"):
                    shutil.copytree(paths[stage],root,dirs_exist_ok=True)
            env = dict(os.environ, PYTHONPATH=str(Path.cwd())+os.pathsep+os.environ.get("PYTHONPATH",""))
            subprocess.run([sys.executable,"-m","tools.collection",pack,step],
                           env=env,cwd=folder,check=True)
            if step=="build":
                shutil.copytree(root,out,dirs_exist_ok=True)
            else:
                shutil.copy(root/bundle,out)
                shutil.copy(root/"SHA256SUMS",out)

    def geometry(out):
        for record in records.values():
            file = paths["generate"]/Path(record["file"]).name
            model(dict(record,file=str(file)))
            if hash_file(file)!=record["sha256"]:
                raise ValueError(file)
        dump(out,manifest(paths["generate"]))

    def collision(out):
        generated = read(paths["generate"]/f"{pack}.json")
        if generated.keys()!=records.keys():
            raise ValueError("Recipe membership changed")
        for key,r in generated.items():
            if r["collision_boxes_m"]!=records[key]["collision_boxes_m"]:
                raise ValueError(key)
        dump(out,{k:v["collision_boxes_m"] for k,v in generated.items()})

    def render(out):
        root = Path("build")/pack
        shutil.copytree(paths["generate"],root,dirs_exist_ok=True)
        subprocess.run([blender,"-b","--factory-startup","--python-exit-code","1",
                        "-P","tools/render_collection.py","--",pack],check=True,timeout=300)
        for name in [r["subcategory"] for r in records.values()]+[pack+"-v0.1.0-preview"]:
            img = open_image(root/(name+".png"))
            img.info.clear()
            img.save(out/(name+".png"))

    def visual(out):
        results = {}
        for key,r in records.items():
            actual = open_image(paths["render"]/(r["subcategory"]+".png"))
            results[key] = regression(open_image(r["preview"]),actual,Path("build/reports")/(key+".png"))
        write(f"{pack}-views.json",results)
        if any(item["issue"] for item in results.values()):
            raise ValueError(results)
        dump(out,results)

    def engine(out):
        with TemporaryDirectory() as folder:
            root = Path(folder)/pack
            shutil.copytree(paths["generate"],root)
            log = subprocess.check_output([godot,"--headless","--path","engines/godot",
                "--script","collection.gd","--",str(root)],stderr=subprocess.STDOUT,text=True,timeout=90)
            print(log)
            if "boxes and approach clearance" not in log or "ERROR:" in log:
                raise ValueError(f"Incomplete {pack} engine test")
            dump(out,dict(version=PIN,inputs=manifest(paths["generate"])))

    def distribution(out):
        package = paths["package"]
        verify_zip(package/bundle,records)
        digest = hash_file(package/bundle)
        if (package/"SHA256SUMS").read_text()!=digest+"  "+bundle+"\n":
            raise ValueError("Invalid distribution checksum")
        dump(out,dict(sha256=digest,bytes=(package/bundle).stat().st_size))

    producers = dict(discover=discover,generate=lambda out:collection(out,"build"),
        geometry=geometry,collision=collision,render=render,visual=visual,engine=engine,
        evidence=lambda out:dump(out,{k:manifest(paths[k]) for k in ("engine","visual")}),
        package=lambda out:collection(out,"finish"),distribution=distribution)
    runs = []

    def execute(root, count, expected):
        session = Session(root,versions)
        paths.clear()
        try:
            for stage in stages[:count]:
                paths[stage.name] = session.run(stage,producers[stage.name])
        finally:
            runs.append(session.events)
            write(f"{pack}-replay.json",runs)
        generated = [e["stage"] for e in session.events if e["status"]=="generated"]
        if generated!=expected:
            raise ValueError((generated,expected))
        return {k:manifest(v) for k,v in paths.items()}

    for n,stage in enumerate(stages,1):
        resumed = execute(cache,n,[stage.name])
    size = len(stages)
    if resumed!=execute(cache,size,[]):
        raise ValueError("Warm outputs differ")
    (paths["package"]/bundle).write_bytes(b"incomplete job-local copy")
    if resumed!=execute(cache,size,["package"]):
        raise ValueError("Package recovery differs")
    clean = execute(Path(f"build/clean-{pack}"),size,[s.name for s in stages])
    if clean!=resumed:
        raise ValueError([k for k in clean if clean[k]!=resumed[k]])
    print(f"QUALITY {pack} clean, resumed, warm and recovered",size,"stages",clean["package"][bundle])


if __name__=="__main__":
    rehearse(*sys.argv[1:])
