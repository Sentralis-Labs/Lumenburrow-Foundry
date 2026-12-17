"""Hosted GLB preflight only. No Studio runtime, network upload or compatibility claim."""
import json
import subprocess
import sys
from pathlib import Path

from foundry import digest
from source import market, mesh
from tools.showcase import archive
from tools.validate import model, require

SAMPLE = {
    "canopy": ([3.06, 3.04, 1.95526], 5, "Stripe colors, posts and overhead clearance"),
    "fence": ([2, 1.18, .17], 1, "Place two adjacent rails and measure the seam and span"),
    "jug": ([.518, .532, .428], 0, "Handle silhouette, colors and countertop contact"),
}


def verify(slug, record, path):
    dimensions, proxies, focus = SAMPLE[slug]
    require(record["file"] == f"portable/{slug}.glb", slug)
    require(record["scale_m"] == 1 and record["pivot"] == "ground", slug)
    require(record["dimensions_m"] == dimensions, slug)
    require(len(record["collision_boxes_m"]) == proxies, slug)
    if slug == "fence":
        require(record["sockets_m"] == {"left": [-1,0,0], "right": [1,0,0]}, slug)
    require(record["source"] == f"source/market.py#{slug}", slug)
    getattr(market, slug)()
    data, (low, high), count = mesh.export(slug)
    require(data == path.read_bytes() and digest(data) == record["sha256"], slug)
    require([round(b-a, 5) for a,b in zip(low,high)] == dimensions, slug)
    require(count == record["triangles"], slug)
    model(record)
    return dict(sha256=digest(data), dimensions_m=dimensions, catalog_proxy_count=proxies,
                inspect_in_studio=focus, studio_status="untested", observed_size_studs=None,
                observed_pivot=None, orientation=None, colors=None, collision=None, notes=None)


def main():
    root = Path("build/studio-sample")
    package = root / "package"
    ids = ["cinderfair."+name for name in SAMPLE]
    subprocess.run([sys.executable, "foundry.py", "pack", *ids, "--out", str(package)], check=True)
    records = json.loads((package / "manifest.json").read_text())
    require(set(records) == set(ids), "Unexpected sample membership")
    report = dict(studio_tested=False, studio_build=None, session_utc=None, settings=None, assets={})
    for slug in SAMPLE:
        key = "cinderfair."+slug
        report["assets"][key] = verify(slug, records[key], package / "portable" / (slug+".glb"))
    (root / "observations.json").write_text(json.dumps(report, indent=2)+"\n")
    target = root / "cinderfair-studio-sample-v1.zip"
    archive(package, target)
    (root / "SHA256SUMS").write_text("".join(
        f"{digest(p.read_bytes())}  {p.name}\n" for p in (target, root / "observations.json")))
    print("File preflight passed for canopy, fence and jug. Studio was not run.")


if __name__ == "__main__":
    main()
