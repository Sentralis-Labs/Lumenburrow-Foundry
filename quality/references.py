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
    comparison = {str(i): regression(open_image(lod/"barrel-0.png"),
                     open_image(lod/f"barrel-{i}.png"),lod/f"difference-{i}.png") for i in (1,2)}
    write("lod-visual.json", comparison)
    print("QUALITY experimental silhouette",comparison)
    print("SUMMARY_VISUAL", results)
    if any(r["reference_changed"] or r["issue"] for r in results.values()):
        raise SystemExit("Review the render or deliberate reference change")


if __name__ == "__main__":
    main()
