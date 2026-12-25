"""Check public titles and stable references on the hosted PR merge commit."""
import json
import re
import subprocess
import sys
from pathlib import Path

from tools.inventory import COLLECTIONS, PIXEL_FOLDERS


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate directory key")
    return result


def links(markdown):
    return set(re.findall(r"\]\(([^)]+)\)", markdown))


def anchors(markdown):
    result = set(re.findall(r'<a name="([^"]+)">', markdown))
    for heading in re.findall(r"^#+ (.+)$", markdown, re.M):
        result.add(re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-"))
    return result


def check_styles(browse, by_title, paths):
    home = Path("styles/README.md").read_text()
    for image in re.findall(r'<img src="\.\./([^"]+)"', home):
        require(image in paths, f"Missing style preview: {image}")

    expected = {}
    for line in browse.splitlines():
        if line.startswith("## "):
            subject = line
        elif line.startswith("| [") and "](#" not in line:
            expected[line] = subject

    active = {}
    for label, folder, count in re.findall(r"\*\*\[([A-Za-z]+)\]\(([a-z]+)/\)\*\* \| (\d+) \|", home):
        require(folder == label.lower() and folder not in active, f"Check style entry: {label}")
        active[folder] = int(count)
    seen = set()
    for page in sorted(Path("styles").glob("*/README.md")):
        folder = page.parent.name
        require(f"]({folder}/)" in home, f"Unlisted style folder: {folder}")
        subject, count = None, 0
        for line in page.read_text().splitlines():
            if line.startswith("## "):
                subject = line
            if not line.startswith("| ["):
                continue
            row = line.replace("](../../", "](")
            require(subject and expected.get(row) == subject, f"Check row and subject in {page}: {line}")
            require(row not in seen, f"Duplicate style listing: {line}")
            seen.add(row)
            key = by_title[row.split("]")[0][3:]]
            guide = Path(f"docs/{key.upper()}.md")
            declared = re.search(r"^## Foundry (\w+) ·", guide.read_text(), re.M) if guide.exists() else None
            if declared:
                require(folder == declared[1].lower(), f"Style differs from guide for {key}")
            if folder in {"classic", "pixel", "cozy", "voxel"}:
                require((folder == "pixel") == (key in PIXEL_FOLDERS), f"Wrong format for {key}")
            count += 1
        require(count == active.pop(folder, 0), f"Update count for {folder}")
    require(not active, f"Missing style pages: {active}")
    require(seen == expected.keys(), f"Missing style listings: {sorted(expected.keys() - seen)[:5]}")
    print(f"Verified {len(seen)} style listings against the subject browser")


def check(base):
    titles = json.loads(Path("collection_names.json").read_text(), object_pairs_hook=unique)
    require(titles.keys() == COLLECTIONS.keys(), f"Missing or extra keys: {titles.keys() ^ COLLECTIONS.keys()}")
    expected = sorted(titles.values(), key=str.casefold)
    require(len(set(t.casefold() for t in expected)) == len(expected), "Duplicate collection title")
    index = Path("COLLECTIONS.md").read_text()
    register = Path("PROVENANCE.md").read_text() + "\n" + Path("LICENSING.md").read_text()
    paths = set(git("ls-tree", "-rt", "--name-only", "HEAD").splitlines())
    changed = set(git("diff", "--name-only", "--no-renames", base, "HEAD").splitlines())
    previous = set(git("ls-tree", "-r", "--name-only", base).splitlines())
    removed = {p for p in previous - paths if p.startswith(
        ("docs/", "catalog/", "portable/", "previews/", "source/", "showcase/"))}
    require(not removed, f"Removed public paths: {sorted(removed)[:10]}")
    for target in links(index):
        if not target.startswith("#"):
            require(target.rstrip("/") in paths, f"Broken collection link: {target}")

    listed = []
    section = ""
    for line in index.splitlines():
        if line.startswith("## "):
            section = line[3:]
        elif section and line.startswith("["):
            label = line[1:line.index("]")]
            require(label.startswith(section), f"Wrong section: {label}")
            listed.append(label)
    require(listed == expected, "Index titles must match the directory in alphabetical order")

    browse = Path("BROWSE.md").read_text()
    by_title = {title: key for key, title in titles.items()}
    sections = re.split(r'<a name="([a-z0-9-]+-[23]d)"></a>', browse)
    seen = []
    for anchor, body in zip(sections[1::2], sections[2::2]):
        rows = re.findall(r"^\| \[([^\]]+)\]\(([^)]+)\) \| (.*)$", body, re.M)
        require(f"[{len(rows)}](#{anchor})" in sections[0], f"Update count for {anchor}")
        for title, image, destinations in rows:
            key = by_title[title]
            require((key in PIXEL_FOLDERS) == anchor.endswith("-2d"), f"Wrong format: {title}")
            require(f"[{title}]({image})" in index, f"Check preview for {title}")
            require(key == "cinderfair" or f"(portable/{key})" in destinations,
                    f"Check downloads for {title}")
            seen.append(title)
    require(sorted(seen) == sorted(expected), "List each collection once by subject and format")

    check_styles(browse, by_title, paths)
    total = 0
    for key, title in titles.items():
        require(re.fullmatch(r"[A-Z][\w’'-]*(?: [\w’'-]+)+", title)
                and title.casefold() != key.casefold(),
                f"Use a descriptive multiword title for {key}: {title}")
        require(f"| {title} |" in register, f"Missing provenance for {title}")
        row = index.split(f"\n[{title}](", 1)[1].split("\n", 1)[0]
        guide = f"docs/{key.upper()}.md"
        if key != "wayfinding":
            require(f"({guide})" in row, f"Wrong guide for {title}")
            heading = Path(guide).read_text().splitlines()[0]
            require(heading == "# " + title or heading.startswith(
                ("# " + title + " · ", "# " + title + " - ")), f"Check heading in {guide}")
        else:
            require("(catalog/wayfinding.json)" in row, "Missing navigation metadata")
        catalog = "catalog/" + COLLECTIONS[key][0]
        records = json.loads(Path(catalog).read_text())
        total += len(records)
        require(all(asset.startswith(key + ".") for asset in records), f"Wrong ID prefix in {catalog}")
        if catalog in changed and catalog in previous:
            for asset, old in json.loads(git("show", base + ":" + catalog)).items():
                require(asset in records and records[asset]["file"] == old["file"],
                        f"Changed permanent ID or download path: {asset}")

    for path in sorted(previous & changed):
        if path == "COLLECTIONS.md" or path.startswith("docs/") and path.endswith(".md"):
            old = git("show", base + ":" + path)
            new = Path(path).read_text()
            missing = anchors(old) - anchors(new)
            require(not missing, f"Restore heading anchors in {path}: {missing}")
            if path == "COLLECTIONS.md":
                require(not links(old) - links(new) - {"#" + a for a in anchors(new)},
                        "Keep previous index destinations")
    print(f"Verified {len(titles)} descriptive titles, {total} IDs, public paths and guide anchors")


if __name__ == "__main__":
    check(sys.argv[1])
