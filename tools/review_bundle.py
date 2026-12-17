"""Prepare compact review images, separate from distribution candidates."""
import hashlib
import json
import os
from pathlib import Path
import sys

from tools.review_png import check, compact


def prepare(root, collection, source):
    sheets = list(source.glob(f"{collection}-v*-contact-sheet.png"))
    if len(sheets) != 1:
        raise ValueError(f"Expected one {collection} contact sheet, found {len(sheets)}")
    original, = sheets
    image = original.read_bytes()
    target = root / "showcase" / original.name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(compact(image))
    check(target)
    return dict(path="showcase/" + target.name, bytes=target.stat().st_size,
                sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                original_sha256=hashlib.sha256(image).hexdigest())


def main(mode):
    if mode == "market":
        root = Path("build/review")
        jobs = [("cinderfair", root / "candidates")]
        if (root / "wayside").is_dir():
            jobs.append(("wayside", root / "wayside"))
    elif mode == "icons":
        root = Path("build/wayfinding")
        jobs = [("wayfinding", root)]
    else:
        raise ValueError(mode)
    records = [prepare(root, name, source) for name, source in jobs]
    inventory = dict(commit=os.environ["GITHUB_SHA"], sheets=records)
    (root / "review-images.json").write_text(json.dumps(inventory, indent=2)+"\n")
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
        print("## Contact sheets for visual review", file=summary)
        for item in records:
            print(f"- `{item['path']}` · {item['bytes']} bytes · SHA-256 `{item['sha256']}`", file=summary)
        print("Compare with the full-size originals before committing. No automatic publication.", file=summary)


if __name__ == "__main__":
    main(sys.argv[1])
