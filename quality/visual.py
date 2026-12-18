"""Analyze delivered images, without regenerating approved art."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageStat


def open_image(path):
    with Image.open(path, formats=["PNG"]) as img:
        if img.width * img.height > 12_000_000 or img.is_animated:
            raise ValueError("Expected one bounded PNG")
        return img.convert("RGBA")


def mask(image):
    alpha = image.getchannel("A")
    if alpha.getextrema()[0] < 255:
        return alpha.point(lambda a: 255 if a > 8 else 0)
    rgb = image.convert("RGB")
    bg = Image.new("RGB", rgb.size, rgb.getpixel((0, 0)))
    channels = ImageChops.difference(rgb, bg).split()
    return ImageChops.lighter(ImageChops.lighter(*channels[:2]), channels[2]).point(
        lambda v: 255 if v > 24 else 0)


def visible_edge(view, subject, sand_floor):
    # The production key light throws soft shadows onto the edge of the sand plane.
    # Preserve the raw mask. Only discount neutral, darker floor pixels for cropping.
    bg = view.getpixel((0, 0))[:3]
    floor = (sand_floor and view.getchannel("A").getextrema() == (255,255)
             and 150 < bg[0] < 215 and bg[0] > bg[1] > bg[2])
    for x in range(view.width):
        for y in (0, view.height-1):
            if subject.getpixel((x,y)) and not shadow(view.getpixel((x,y)), floor, bg):
                return True
    for y in range(view.height):
        for x in (0, view.width-1):
            if subject.getpixel((x,y)) and not shadow(view.getpixel((x,y)), floor, bg):
                return True
    return False


def shadow(pixel, floor, bg):
    r,g,b = pixel[:3]
    return (floor and 22 <= min(r,g,b) and max(r,g,b) <= max(bg)
            and -12 <= r-g <= 18 and -14 <= g-b <= 20)


def inspect(image, monochrome=False, sand_floor=False):
    view = image.copy()
    view.thumbnail((112, 112), Image.Resampling.NEAREST)
    w, h = view.size
    subject = mask(view)
    bounds = subject.getbbox()
    if not bounds:
        return {"issue": "no foreground"}
    x, y, right, bottom = bounds
    coverage = subject.histogram()[255] / (w*h)
    gray = ImageStat.Stat(view.convert("L"), subject)
    colors = len(view.convert("RGB").getcolors(w*h))
    center = ((x+right)/(2*w), (y+bottom)/(2*h))
    problems = []
    if coverage < .005:
        problems.append("distant")
    touches = min(x, y, w-right, h-bottom) == 0
    if touches and visible_edge(view, subject, sand_floor):
        problems.append("boundary")
    if max(abs(v-.5) for v in center) > .3:
        problems.append("off center")
    if not monochrome and (colors < 3 or gray.stddev[0] < 1):
        problems.append("low variation")
    if not 5 < gray.mean[0] < 250:
        problems.append("lighting")
    return dict(issue=", ".join(problems), coverage=coverage, colors=colors,
                raw_edge=touches, bounds=bounds, center=center, brightness=gray.mean[0],
                deviation=gray.stddev[0], alpha=view.getchannel("A").getextrema())


def regression(reference, actual, output):
    if reference.size != actual.size:
        actual.save(output)
        return {"issue": "dimensions"}
    a, b = mask(reference), mask(actual)
    union = ImageChops.lighter(a, b).histogram()[255]
    common = ImageChops.darker(a, b).histogram()[255]
    delta = ImageChops.difference(reference.convert("RGB"), actual.convert("RGB"))
    peak = ImageChops.lighter(delta.convert("L"), ImageChops.difference(a, b))
    changed = sum(peak.histogram()[16:]) / max(1, union)
    overlap = common / max(1, union)
    error = max(ImageStat.Stat(delta).mean)
    issue = overlap < .98 or changed > .02 or error > 3
    if issue:
        ImageChops.lighter(delta, peak.convert("RGB")).save(output)
    return dict(issue=issue, overlap=overlap, changed=changed, mean_error=error)


@lru_cache(maxsize=2)
def atlas(path):
    return open_image(path)


def region_matches(image, sheet, region):
    x, y, w, h = region
    if (w, h) != image.size or min(x, y) < 0 or x+w > sheet.width or y+h > sheet.height:
        return False
    return sheet.crop((x, y, x+w, y+h)).tobytes() == image.tobytes()


def frame_issues(image, record):
    w, h = record.get("frame_px", (record.get("animation") or {}).get("frame_size", image.size))
    frames = (record.get("animation") or {}).get("frames", 1)
    if w <= 0 or h <= 0 or frames <= 0 or (w*frames, h) != image.size:
        return ["frame layout"]
    issues = []
    allowed = record.get("palette_rgba")
    if allowed and any(list(c) not in allowed for c in set(image.getdata()) if c[3]):
        issues.append("palette")
    for i in range(frames):
        frame = image.crop((i*w, 0, (i+1)*w, h))
        if not frame.getbbox() and i not in record.get("empty_frames", []):
            issues.append(f"empty frame {i}")
        if any(a not in (0, 255) for a in frame.getchannel("A").getdata()):
            issues.append(f"partial alpha {i}")
    return issues


def borders(image):
    w, h = image.size
    return {side: image.crop(box).tobytes() for side, box in zip(
        "NESW", [(0,0,w,1), (w-1,0,w,h), (0,h-1,w,h), (0,0,1,h)])}


def seams(image, ports, reference):
    for side, edge in borders(image).items():
        if edge != reference.setdefault(side in ports, edge):
            return False
    return True



@lru_cache(maxsize=1)
def shadow_reviews():
    import json
    return json.loads(Path("quality/shadow-reviews.json").read_text())


def reviewed_shadow(key, path, result):
    """Only the exact PNG and isolated boundary finding seen during review."""
    from hashlib import sha256
    if result["issue"] != "boundary":
        return False
    approved = shadow_reviews()["previews"].get(key)
    return bool(approved and sha256(Path(path).read_bytes()).hexdigest() == approved)


def visual_rules(key, record, selected, edge_sets):
    from quality.report import finding, compare
    if record["file"].endswith(".glb"):
        def appearance():
            result = inspect(open_image(record["preview"]), record.get("monochrome", False), sand_floor=True)
            if reviewed_shadow(key,record["preview"],result):
                return finding("appearance","passed",result,
                               message="Reviewed cast shadow. Full subject visible, see #1301.")
            return finding("appearance", "warning" if result["issue"] else "passed",
                           result, message=result["issue"])
        return {"appearance": appearance}

    @lru_cache(maxsize=1)
    def image():
        return open_image(record["file"])

    def sheet():
        target = atlas(str(Path(record["file"]).with_name("atlas.png")))
        return compare("atlas", region_matches(image(), target, record["region"]), True,
                       "Rebuild the atlas or correct the region")

    def frames():
        return compare("frames", frame_issues(image(), record), [], "Check frame dimensions, alpha and palette")

    checks = {"atlas": sheet, "frames": frames}
    if selected in ("tile", "terrain") and "ports" in record:
        def edges():
            shared = edge_sets.setdefault(key.partition(".")[0], {})
            return compare("seams", seams(image(), record["ports"], shared), True,
                           "Review matching open and closed ports", "warning")
        checks["seams"] = edges
    return checks
