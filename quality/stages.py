"""Local-to-job checkpoints for independent, declared production stages."""
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
from time import monotonic
import tempfile


def hash_file(file):
    return sha256(file.read_bytes()).hexdigest()


def manifest(root):
    files = sorted(root.rglob("*"))
    if any(p.is_symlink() for p in files):
        raise ValueError("No links in stage output")
    return {p.relative_to(root).as_posix():hash_file(p) for p in files if p.is_file()}


@dataclass(frozen=True)
class Stage:
    name: str
    inputs: tuple
    parents: tuple = ()
    version: str = "1"


class WatchdogStop(RuntimeError):
    """Explicit operator/watchdog stop. Never retry this stage."""


def classify(error, stage=None):
    if isinstance(error, (WatchdogStop, subprocess.TimeoutExpired)):
        return "watchdog"
    if isinstance(error, (TimeoutError, ConnectionError)):
        return "transient"
    if isinstance(error, subprocess.CalledProcessError):
        if error.returncode in (-15,143):
            return "interrupted" if stage=="render" else "external stop"
        return "subprocess failure"
    if isinstance(error, FileNotFoundError):
        return "missing input"
    if isinstance(error, OSError) and error.errno == 28:
        return "disk full"
    if isinstance(error, (ValueError, AssertionError)):
        return {"discover":"provenance", "geometry":"geometry", "collision":"collision",
                "visual":"visual", "distribution":"distribution", "engine":"engine"}.get(stage,"validation")
    return "permanent"


def impact(stages, changed):
    known = {p for s in stages for p in s.inputs}
    if any(p not in known and not p.endswith(".md") for p in changed):
        return {s.name for s in stages}
    affected = set()
    for stage in stages:
        if set(stage.inputs).intersection(changed) or affected.intersection(stage.parents):
            affected.add(stage.name)
    return affected


class Session:
    def __init__(self, root, configuration):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.configuration = configuration
        self.completed = {}
        self.events = []

    def run(self, stage, produce):
        if not stage.name.isidentifier() or stage.name in self.completed:
            raise ValueError("Invalid or repeated stage")
        destination = self.root/stage.name
        data = destination/"files"
        ticket = destination/"record.json"
        record = {"stage":stage.name, "version":stage.version, "config":self.configuration}
        for attempt in (1, 2):
            start = monotonic()
            try:
                record["inputs"] = {p:hash_file(Path(p)) for p in stage.inputs}
                record["upstream"] = {n:self.completed[n] for n in stage.parents}
                key = sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
                try:
                    previous = json.loads(ticket.read_text())
                except (FileNotFoundError, ValueError):
                    previous = None
                if (isinstance(previous, dict) and previous.get("key")==key
                        and previous.get("outputs") and previous["outputs"]==manifest(data)):
                    state, outputs = "reused", previous["outputs"]
                else:
                    destination.mkdir(exist_ok=True)
                    with tempfile.TemporaryDirectory(dir=destination) as tmp:
                        produce(Path(tmp))
                        outputs = manifest(Path(tmp))
                        if not outputs:
                            raise ValueError("No stage outputs")
                        ticket.unlink(missing_ok=True)
                        if data.exists():
                            shutil.rmtree(data)
                        Path(tmp).replace(data)
                    temp = destination/"record.part"
                    temp.write_text(json.dumps(dict(key=key, outputs=outputs), sort_keys=True))
                    temp.replace(ticket)
                    state = "generated"
                output_bytes = sum((data/name).stat().st_size for name in outputs)
                self.completed[stage.name] = dict(key=key, outputs=outputs)
                self.events.append(dict(record, status=state, outputs=outputs, attempt=attempt,
                                        output_bytes=output_bytes,
                                        seconds=monotonic()-start))
                return data
            except Exception as error:
                reason = classify(error, stage.name)
                self.events.append(dict(record, status="failed", category=reason,
                                        detail=str(error), attempt=attempt, seconds=monotonic()-start))
                if attempt==2 or reason not in ("transient","interrupted"):
                    raise


def pilot():
    """Exercise clean, interrupted and warm paths with real exporter bytes."""
    import sys
    from quality.baseline import write
    from tools.inventory import read
    from tools.validate import model
    from tools.rights import check_record
    from zipfile import ZipFile, ZipInfo

    name = "dunemouth"
    records = read("catalog/dunemouth.json")
    root = Path("build/checkpoints")
    recipe = Stage("generate", ("source/dunemouth.py", "source/mesh.py",
                                "source/collision.py", "tools/collection.py",
                                "tools/validate.py", "foundry.py", "quality/stages.py"))
    check = Stage("validate", ("catalog/dunemouth.json", "tools/rights.py",
                               *(r["file"] for r in records.values())), ("generate",))
    package = Stage("preview_pack", ("LICENSING.md",), ("validate",))
    events = []

    def generate(out):
        subprocess.run([sys.executable,"-m","tools.collection",name,"build"],check=True)
        for file in (Path("build")/name).glob("*.glb"):
            shutil.copyfile(file,out/file.name)

    def execute():
        session = Session(root, {"python":sys.version, "collection":name})
        try:
            generated = session.run(recipe,generate)

            def validate(out):
                for key, record in records.items():
                    check_record(key,record)
                    artifact = generated/Path(record["file"]).name
                    model(dict(record,file=str(artifact)))
                    if hash_file(artifact)!=record["sha256"] or artifact.read_bytes()!=Path(record["file"]).read_bytes():
                        raise ValueError(key)
                (out/"verified.json").write_text(json.dumps(records,sort_keys=True))

            validated = session.run(check,validate)

            def pack(out):
                with ZipFile(out/"sample.zip","w") as archive:
                    archive.writestr(ZipInfo("catalog.json"),(validated/"verified.json").read_bytes())
                    archive.writestr(ZipInfo("LICENSING.md"),Path("LICENSING.md").read_bytes())
                    for file in sorted(generated.glob("*.glb")):
                        archive.writestr(ZipInfo(file.name),file.read_bytes())

            artifact = session.run(package,pack)/"sample.zip"
            with ZipFile(artifact) as archive:
                if archive.testzip() is not None:
                    raise ValueError("Corrupt sample archive")
            return hash_file(artifact)
        finally:
            events.extend(session.events)
            write("checkpoints.json",events)

    first = execute()
    if first != execute() or any(e["status"]!="reused" for e in events[-3:]):
        raise ValueError("Warm replay mismatch")
    print("QUALITY checkpoint replay",[(e["stage"],e["status"]) for e in events])


if __name__=="__main__":
    pilot()
