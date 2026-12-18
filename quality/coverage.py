"""Provide supplemental diagnostics without changing the historical catalog."""
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw

from quality.baseline import OUT, rows, write
from quality.visual import open_image
from tools.inventory import read


def review_sheet(assets, path):
    if not assets:
        return
    image = Image.new("RGB",(8*180,((len(assets)+7)//8)*194),"#f4f2ed")
    pen = ImageDraw.Draw(image)
    for i,(key,preview) in enumerate(assets):
        x,y = (i%8)*180, (i//8)*194
        view = open_image(preview)
        view.thumbnail((174,174))
        image.paste(view,(x+3,y+2))
        pen.text((x+3,y+177),key,fill="#1e2532")
    image.save(path,optimize=True)


def main():
    animations = {}
    gaps = {}
    warnings, counts, missing = [], Counter(), Counter()
    for _,key,r in rows():
        card = read(OUT/"assets"/(key+".json"))
        if r.get("animation"):
            animations[key.split(".")[0]] = r["animation"]
        for check in card["checks"]:
            counts[(check["id"],check["status"])] += 1
            if check["status"]=="not_run":
                missing[check["id"]] += 1
                gaps.setdefault(check["id"],[]).append(key)
            if check["id"]=="appearance" and check["status"]=="warning":
                warnings.append((key,r["preview"]))
    report = {}
    for (name,state),count in sorted(counts.items()):
        report.setdefault(name,{})[state]=count
    write("check-coverage.json",report)
    write("unrun.json",gaps)
    print("QUALITY animation contracts",len(animations),list(animations.items())[:5])
    print("QUALITY small evidence gaps",{rule:ids for rule,ids in gaps.items() if len(ids)<=12})
    review_sheet(warnings,OUT/"advisory-previews.png")
    print("QUALITY unrun by rule",dict(missing))
    print("QUALITY appearance",len(warnings))
    print("QUALITY warning IDs",",".join(k for k,p in warnings))


if __name__=="__main__":
    main()
