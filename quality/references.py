from pathlib import Path
import subprocess

from quality.baseline import OUT, write
from quality.visual import open_image, regression

REFERENCES = {
    "previews/handcart.png": "d7917f30871480e538d63d29445b659a4f2c426e",
    "previews/dunemouth/beetle.png": "ef6563e22d8217b63d83699691ad807c82161e1b",
}


def main():
    results = {}
    for path, approved in REFERENCES.items():
        name = Path(path).name
        changed = subprocess.check_output(["git", "hash-object", path], text=True).strip() != approved
        result = regression(open_image(path), open_image(Path("build/reference")/name),
                            OUT / ("difference-"+name))
        results[path] = dict(result, reference_changed=changed)
    write("regression.json", results)
    lod = OUT/"lod"
    comparison = {}
    for angle in (0,90,180,270):
        suffix = "" if not angle else f"-yaw-{angle}"
        base = open_image(lod/f"barrel-0{suffix}.png")
        for i in (1,2):
            key = f"{i}{suffix}"
            comparison[key] = regression(base,open_image(lod/f"barrel-{key}.png"),
                                          lod/f"difference-{key}.png")
        print("QUALITY barrel view",angle,comparison["1"+suffix],comparison["2"+suffix])
    write("lod-visual.json", comparison)
    distances = {}
    for distance,active in ((8,1),(24,2)):
        for yaw in (0,90,180,270):
            stem = f"perspective-{distance}-{yaw}"
            reference = open_image(lod/f"{stem}-0.png")
            target = open_image(lod/f"{stem}-{active}.png")
            if not all(img.getchannel("A").getextrema()==(0,255) for img in (reference,target)):
                raise ValueError("Missing or opaque distance fixture")
            for previous in sorted({0,active-1}):
                prior = open_image(lod/f"{stem}-{previous}.png")
                key = f"{stem}-{previous}-to-{active}"
                distances[key] = regression(prior,target,lod/f"difference-{key}.png")
    write("lod-distance.json", distances)
    print("QUALITY perspective",len(distances),"min overlap",min(v["overlap"] for v in distances.values()),
          "max change",max(v["changed"] for v in distances.values()),
          "review",[k for k,v in distances.items() if v["issue"]])
    print("SUMMARY_VISUAL", results)
    if any(r["reference_changed"] or r["issue"] for r in results.values()):
        raise SystemExit("Review the render or deliberate reference change")


if __name__ == "__main__":
    main()
