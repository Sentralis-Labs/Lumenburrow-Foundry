"""Final rule outcomes by collection, including incomplete hosted audits."""
from collections import Counter
import re

from quality.baseline import OUT, rows, write
from quality.report import ORDER, status
from tools.inventory import read


def inspect_card(key, path):
    try:
        card = read(path)
        checks = card["checks"]
        rules = {c["id"]:c["status"] for c in checks}
        if (card["asset_id"]!=key or not rules or len(checks)!=len(rules)
                or not all(re.fullmatch("[a-z_]+",name) for name in rules)
                or card["status"]!=status(checks)):
            raise ValueError("inconsistent card")
        return rules
    except FileNotFoundError:
        return {"missing_card":"error"}
    except (ValueError,KeyError,TypeError,AttributeError,IndexError):
        return {"invalid_card":"error"}


def summarize(entries):
    collections, counts, attention = {}, {}, []
    for pack,key,path in entries:
        rules = inspect_card(key,path)
        bucket = collections.setdefault(pack,dict(assets=0,checks={},status={}))
        bucket["assets"] += 1
        outcome = min(rules.values(),key=ORDER.index)
        bucket["status"][outcome] = bucket["status"].get(outcome,0)+1
        for name,result in rules.items():
            counts.setdefault(name,Counter())[result] += 1
            bucket["checks"].setdefault(name,Counter())[result] += 1
            if result in ("warning","failed","error"):
                attention.append(dict(asset_id=key,collection=pack,rule=name,status=result,
                                      evidence="assets/"+key+".json" if path.is_file() else None))
    return dict(collections=collections,counts=counts,attention=attention)


def markdown(report):
    lines = ["## Latest asset checks","",
             "Each row counts recorded checks. A missing or invalid card is an error.",
             "Studio coverage is independent of automated Godot checks.","",
             "| Rule | "+" | ".join(ORDER)+" |","| --- |"+" ---: |"*len(ORDER)]
    for rule,counts in sorted(report["counts"].items()):
        lines.append("| "+rule+" | "+" | ".join(str(counts.get(k,0)) for k in ORDER)+" |")
    lines += ["","See collection-results.json for collection totals and evidence paths.",
              "See unrun.json for tests without results when coverage completed."]
    return "\n".join(lines)+"\n"


def main():
    report = summarize((pack,key,OUT/"assets"/(key+".json")) for pack,key,_ in rows())
    write("collection-results.json",report)
    (OUT/"latest-checks.md").write_text(markdown(report))
    count = sum(c["assets"] for c in report["collections"].values())
    print("QUALITY latest checks",count,len(report["collections"]),len(report["attention"]))
    if not count or any(v["status"] in ("failed","error") for v in report["attention"]):
        raise SystemExit("Review collection-results.json")


if __name__=="__main__":
    main()
