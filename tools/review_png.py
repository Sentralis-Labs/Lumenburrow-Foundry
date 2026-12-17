"""Compress public review PNGs for the development branch."""
import io
import re
from pathlib import Path

from PIL import Image

LIMIT = 220 * 1024
NAME = re.compile(r"[a-z0-9][a-z0-9.-]*-(contact-sheet|showcase)\.png")


def compact(data):
    with Image.open(io.BytesIO(data), formats=["PNG"]) as image:
        if image.width * image.height > 12_000_000 or image.is_animated:
            raise ValueError("Expected a single review image")
        image.load()
        if image.convert("RGBA").getchannel("A").getextrema() != (255, 255):
            raise ValueError("Review sheets must have an opaque background")
        rgb = image.convert("RGB")
    for width in [1600, 1280, 1120, 960]:
        view = rgb.copy()
        view.thumbnail((width, width), Image.Resampling.LANCZOS)
        for colors in (256, 128, 64):
            buf = io.BytesIO()
            view.quantize(colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(buf, format="PNG", optimize=True)
            if buf.tell() <= LIMIT:
                return buf.getvalue()
    raise ValueError("Simplify this sheet before committing it")


def check(path):
    path = Path(path)
    if not NAME.fullmatch(path.name) or path.stat().st_size > LIMIT:
        raise ValueError(path)
    with Image.open(path, formats=["PNG"]) as image:
        if image.is_animated or max(image.size) > 1600 or min(image.size) < 256:
            raise ValueError(path)
        image.verify()
    print(path, path.stat().st_size, "bytes")


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    # Exercise compression even before the first sheet reaches the base branch.
    with TemporaryDirectory() as directory:
        sample = Path(directory) / "market-showcase.png"
        sample.write_bytes(compact(Path("previews/market.png").read_bytes()))
        check(sample)

    for directory in ["showcase", "previews"]:
        for path in Path(directory).rglob("*"):
            if path.is_file() and (directory == "showcase" or path.stem.endswith(("-showcase", "-contact-sheet"))):
                check(path)
