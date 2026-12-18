"""Independent pixel contracts for the two static villager collections."""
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
