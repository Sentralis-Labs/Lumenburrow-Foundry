"""Build review-only release candidates on the hosted runner."""
import hashlib
import json
import shutil
import zipfile
from pathlib import Path


from tools.validate import png

ROOT = Path("build/review")
VERSION = "0.1.1"
COLLECTION = "cinderfair"
PREFIX = f"{COLLECTION}-v{VERSION}"


def sheet(records, target, title="Cinderfair   /   Medieval market", version=VERSION, status="CC0 1.0"):
    from PIL import Image, ImageDraw, ImageFont
    cols = min(4, len(records))
    rows = (len(records) + cols - 1) // cols
    size = (cols * 360 + 56, 152 + rows * 400)
    canvas = Image.new("RGB", size, "#172927")
    ink = ImageDraw.Draw(canvas)
    gold, cream = "#ffbc62", "#fff1d6"
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

    def label(x, y, value, scale, color=cream):
        face = ImageFont.truetype(font, scale)
        ink.text((x, y), value, font=face, fill=color)

    label(40, 24, title, 42)
    label(42, 86, f"FOUNDRY     •     v{version}     •     {len(records)} MODELS     •     {status}", 18, gold)
    for i, (key, record) in enumerate(sorted(records.items())):
        x, y = 40 + 360 * (i % cols), 140 + 400 * (i // cols)
        with Image.open(record["preview"]) as image:
            canvas.paste(image.convert("RGB").resize((320, 320), Image.Resampling.LANCZOS), (x, y))
        label(x, y + 330, record["name"], 21)
        label(x, y + 360, f"{key}    /    {record['triangles']} tris", 16, gold)
    canvas.save(target)
    png(target, size)


def archive(folder, target):
    files = {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob("*")) if p.is_file()}
    with zipfile.ZipFile(target, "w") as out:
        for name, path in files.items():
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            out.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(target) as check:
        if check.testzip() or set(check.namelist()) != set(files):
            raise ValueError("Archive verification failed")
        for name, path in files.items():
            if check.read(name) != path.read_bytes():
                raise ValueError(name)


def main():
    db = json.loads(Path("catalog/assets.json").read_text())
    models = {k: v for k, v in db.items() if k.startswith(COLLECTION + ".")}
    folder = ROOT / "package"
    selected = json.loads((folder / "manifest.json").read_text())
    complete = set(selected) == set(models)
    suffix = "" if complete else "-selection-" + hashlib.sha256(
        "\n".join(sorted(selected)).encode()).hexdigest()[:12]
    out = ROOT / "candidates"
    out.mkdir()
    package_name = PREFIX if complete else "foundry"
    archive(folder, out / f"{package_name}{suffix}.zip")
    sheet(models, out / f"{PREFIX}-contact-sheet.png")
    for name, source, size in [
        ("preview", Path("previews/market.png"), (1440, 960)),
        ("showcase", ROOT / "godot-front.png", (960, 540)),
    ]:
        target = out / f"{PREFIX}-{name}.png"
        shutil.copyfile(source, target)
        png(target, size)
    wayside_dir = ROOT / "wayside"
    if (wayside_dir / "wayside.json").exists():
        records = json.loads((wayside_dir / "wayside.json").read_text())
        for record in records.values():
            record["preview"] = str(wayside_dir / Path(record["preview"]).name)
            png(record["preview"], (448, 448))
        png(wayside_dir / "wayside-v0.1.0-preview.png", (1440, 960))
        sheet(records, wayside_dir / "wayside-v0.1.0-contact-sheet.png",
              "Wayside Rest   /   Roadside stop", "0.1.0", "CC0 1.0")
    sums = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in sorted(out.iterdir())]
    (out / f"{package_name}{suffix}-SHA256SUMS.txt").write_text("".join(sums))
    print("Review only. No publishing or Discord delivery.", *sums, sep="\n")


if __name__ == "__main__":
    main()
