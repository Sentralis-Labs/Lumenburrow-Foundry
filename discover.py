"""Read-only JSON search over Foundry's published metadata (Python 3.10+)."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def collections():
    titles = read("collection_names.json")
    keys = {title: key for key, title in titles.items()}
    result = {}
    for path in sorted((ROOT / "styles").glob("*/README.md")):
        subject = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                subject = line[3:].strip()
            match = re.match(r"^\| \[([^]]+)\]\(", line)
            if match:
                title = match[1]
                key = keys[title]
                if not subject or key in result:
                    raise ValueError(f"Ambiguous style or subject for {key}")
                filename = "assets" if key == "cinderfair" else key
                result[key] = dict(collection=key, title=title, subject=subject,
                                   art_style=path.parent.name, catalog=f"catalog/{filename}.json")
    if result.keys() != titles.keys():
        raise ValueError(f"Missing style entries for {titles.keys() - result.keys()}")
    return result


def normalize(text):
    return " ".join(re.findall(r"[^\W_]+", text.casefold()))


def search(query="", *, style=None, collection=None, fmt=None, target=None, limit=10, offset=0):
    phrase = normalize(query)
    words = phrase.split()
    matches = []
    for key, info in collections().items():
        if (style and style != info["art_style"]) or (collection and key != collection):
            continue
        for uid, record in read(info["catalog"]).items():
            if fmt and not record["file"].endswith("." + fmt):
                continue
            if target and target not in record["targets"]:
                continue
            name = normalize(record["name"])
            fields = [uid, name, info["title"], info["subject"], info["art_style"],
                      record["category"], record.get("description", ""),
                      *record.get("tags", []), *record.get("theme", [])]
            terms = normalize(" ".join(fields))
            if not all(word in terms for word in words):
                continue
            rank = (query.casefold() != uid.casefold(), phrase != name,
                    phrase not in name, -sum(word in name.split() for word in words))
            matches.append((rank, uid, info, record))
    matches.sort(key=lambda row: row[:2])
    results = []
    for _, uid, info, record in matches[offset:offset + limit]:
        results.append({"id": uid, **info, "asset": record})
    return dict(schema_version=1, total=len(matches), offset=offset, results=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="", help="quoted search terms or permanent ID")
    parser.add_argument("--style", type=str.lower, help="style folder name")
    parser.add_argument("--collection", help="collection key")
    parser.add_argument("--format", dest="fmt", choices=("glb", "png"))
    parser.add_argument("--target", help="intended engine target, independent of test evidence")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    if not 1 <= args.limit <= 100 or args.offset < 0:
        parser.error("limit must be 1–100 and offset must be nonnegative")
    if args.query and not normalize(args.query):
        parser.error("include at least one letter or digit")
    print(json.dumps(search(**vars(args)), ensure_ascii=False))


if __name__ == "__main__":
    main()
