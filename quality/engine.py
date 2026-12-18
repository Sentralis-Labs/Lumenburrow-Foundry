"""Headless engine checks on committed bytes. No runtime claims beyond the listed tests."""
from pathlib import Path
from platform import python_version
from quality.report import status, signature
import subprocess
import sys

from quality.baseline import OUT, rows, write
from quality.report import evidence, file_hash, profile
from tools.inventory import read

PIN = "4.8.stable.official.6b1d9928d"


def main(engine):
    version = subprocess.check_output([engine,"--headless","--version"], text=True).strip()
    if version != PIN:
        raise ValueError(version)
    root = Path("build/engine-check")
    root.mkdir(parents=True, exist_ok=True)
    (root/"project.godot").write_text("config_version=5\n")
    records = {key:r for _,key,r in rows()}
    write("engine-input.json", records)
    path = Path("quality/engine.gd").resolve()
    Path("build/engine-results.json").unlink(missing_ok=True)
    completed = subprocess.run([engine,"--headless","--path",str(root),"--script",str(path),
                                "--",str(Path.cwd())], text=True, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, timeout=300)
    print(completed.stdout[-1800:])
    if not Path("build/engine-results.json").is_file():
        raise RuntimeError(f"Incomplete Godot session ({completed.returncode})")
    results = read("build/engine-results.json")
    if results.keys()!=records.keys():
        raise ValueError("Incomplete Godot coverage")
    if "ERROR:" in completed.stdout or (completed.returncode and not any(results.values())):
        raise ValueError("Unattributed runtime error. No passing cards issued.")
    config = dict(script=file_hash('quality/engine.gd'), driver=file_hash("quality/engine.py"),
                  python=python_version(), headless=True,
                  renderer="headless")
    for key, r in records.items():
        card = read(OUT/"assets"/(key+".json"))
        if r["sha256"] != file_hash(r["file"]):
            raise ValueError(f"Changed input {key}")
        settings = dict(config)
        if key == "timbercross.doorway":
            settings["wall"] = signature(records["timbercross.wall"])
        if key == "wayside.hitching-rail":
            settings["fence"] = signature(records["cinderfair.fence"])
        if key == "galeperch.stairs":
            settings["landing"] = signature(records["galeperch.landing"])
        test = evidence(key,r,profile(r),version,settings)
        test["result"] = "failed" if results[key] else "passed"
        test["scope"] = ("GLB import, instantiation, material, transform, bounds and shape sizes"
                         if r["file"].endswith(".glb") else "PNG decode and atlas region bytes")
        test["error"] = results[key]
        if key == "timbercross.doorway":
            test["scope"] += ", joined wall and doorway sweeps"
        if key == "wayside.hitching-rail":
            test["scope"] += ", joined fence barrier sweeps"
        if key == "galeperch.stairs":
            test["scope"] += ", six tread supports, edge drops and stepped capsule sweeps against landing"
        card["godot_audit"] = test
        check = next(c for c in card["checks"] if c["id"]=="godot")
        check.update(status=test["result"], message=test["error"] or test["scope"],
                     measured=version, limit=PIN, evidence=test["fingerprint"])
        card["status"] = status(card["checks"])
        write("assets/"+key+".json",card)
    from collections import Counter
    totals = Counter(read(p)["status"] for p in (OUT/"assets").glob("*.json"))
    with (OUT/"quality.md").open("a") as summary:
        summary.write("\n## After scoped Godot audit\n\n"+str(dict(totals))+"\n")
    if completed.returncode or any(results.values()) or "ERROR:" in completed.stdout:
        raise ValueError("Review Godot diagnostics")


if __name__=="__main__":
    main(sys.argv[1])
