"""Independent pixel contracts for static villagers and ordered strips."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from quality.visual import open_image
from tools.inventory import read


def compare_pose(record, expected, actual, original, anchor):
    if (record["anchor"]!=anchor or expected["anchor"]!=anchor
            or record["region"]!=expected["region"] or record.get("animation")
            or actual.size!=(32,32) or original.size!=actual.size):
        raise ValueError("Static cell or ground anchor changed")
    if original.tobytes()!=actual.tobytes():
        raise ValueError("Pixel drift from authored pose")


def static_poses():
    verified = {}
    for pack,count,anchor in (("burrowfolk",8,[16,30]),("craftfolk",16,[16,28])):
        records = read(f"catalog/{pack}.json")
        with TemporaryDirectory() as folder:
            script = Path("source",pack+".py").resolve()
            subprocess.run([sys.executable,str(script)],cwd=folder,timeout=30,check=True)
            output = Path(folder)/"build"/pack
            expected = read(output/(pack+".json"))
            if records.keys()!=expected.keys() or len(records)!=count:
                raise ValueError("Changed collection membership")
            for key,r in records.items():
                image = open_image(r["file"])
                reference = open_image(output/Path(expected[key]["file"]).name)
                compare_pose(r,expected[key],image,reference,anchor)
                verified[key] = anchor
    return verified

def compare_sequence(record, expected, actual, original):
    spec = expected["animation"]
    if (not spec or spec["fps"]<=0 or type(spec["loop"]) is not bool or
            any(record.get(k)!=expected[k] for k in ("anchor","region","animation","dimensions_px"))):
        raise ValueError("Playback metadata differs from the recipe")
    frame_size = expected.get("frame_px",spec.get("frame_size"))
    if (not frame_size or record.get("frame_px")!=expected.get("frame_px")
            or spec.get("frame_size",frame_size)!=frame_size):
        raise ValueError("Ambiguous or changed cell dimensions")
    w,h = frame_size
    if original.size!=actual.size or actual.size!=(spec["frames"]*w,h):
        raise ValueError("Strip layout differs")
    for i in range(spec["frames"]):
        rect = (i*w,0,(i+1)*w,h)
        if actual.crop(rect).tobytes()!=original.crop(rect).tobytes():
            raise ValueError(f"Playback frame {i} differs from the recipe")
    return spec["frames"]


def sequences(rows):
    from tools.inventory import PIXEL_FOLDERS
    packs = {}
    for name,key,record in rows:
        if name in PIXEL_FOLDERS and record.get("animation"):
            packs.setdefault(name,{})[key] = record
    if len(packs)<16:
        raise ValueError("Missing animated collection. Review playback coverage.")
    verified = {}
    for pack,records in packs.items():
        if not pack.isascii() or not pack.isalpha():
            raise ValueError(pack)
        script = Path("source",pack+".py")
        if script.is_symlink() or any(r["source"]!=str(script) for r in records.values()):
            raise ValueError(f"Review sprite source for {pack}")
        with TemporaryDirectory() as folder:
            subprocess.run([sys.executable,str(script.resolve())],cwd=folder,timeout=30,check=True)
            output = Path(folder)/"build"/pack
            expected = read(output/(pack+".json"))
            if records.keys()!={k for k,r in expected.items() if r.get("animation")}:
                raise ValueError(f"Changed animated membership for {pack}")
            for key,r in records.items():
                delivered = open_image(r["file"])
                original = open_image(output/Path(expected[key]["file"]).name)
                verified[key] = compare_sequence(r,expected[key],delivered,original)
    print("QUALITY animated recipes",sorted(packs),len(verified),sum(verified.values()))
    return verified
