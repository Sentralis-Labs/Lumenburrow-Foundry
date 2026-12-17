"""Manifest checks enforce recorded policy. Human review establishes rights."""
import hashlib
import json
import re
from pathlib import Path


def check_record(key, record):
    if record.get("license") != "CC0-1.0":
        raise ValueError(f"{key}: review licensing before inclusion")
    for field in ("source", "provenance", "version", "sha256"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            raise ValueError(f"{key}: missing {field}")
    if not re.fullmatch("[0-9a-f]{64}", record["sha256"]):
        raise ValueError(f"{key}: invalid SHA-256")
    source = Path(record["source"].split("#")[0])
    if source.is_absolute() or ".." in source.parts or not source.is_file():
        raise ValueError(f"{key}: missing original source")


def write_pack(folder, name, version, records, derived=None):
    if not records:
        raise ValueError("Empty pack")
    for key, record in records.items():
        check_record(key, record)
    sources = {record["file"]: [key] for key, record in records.items()}
    if len(sources) != len(records):
        raise ValueError("Duplicate asset path")
    for path, ids in (derived or {}).items():
        if path in sources or not ids or not set(ids) <= set(records):
            raise ValueError(f"Unresolved derived file {path}")
        sources[path] = sorted(ids)
    for path in sources:
        if Path(path).as_posix() != path or Path(path).is_absolute() or ".." in Path(path).parts or "\\" in path:
            raise ValueError(f"Unsafe pack path {path}")
        if path in {"manifest.json", "LICENSING.md", "pack.json"}:
            raise ValueError(f"Reserved pack path {path}")
    actual = {path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file()}
    expected = set(sources) | {"manifest.json", "LICENSING.md"}
    if actual != expected or json.loads((folder / "manifest.json").read_text()) != records:
        raise ValueError(f"Pack files or manifest mismatch: {actual ^ expected}")
    files = {}
    for path, ids in sorted(sources.items()):
        sha = hashlib.sha256((folder / path).read_bytes()).hexdigest()
        if len(ids) == 1 and records[ids[0]]["file"] == path and records[ids[0]]["sha256"] != sha:
            raise ValueError(path)
        files[path] = dict(license="CC0-1.0", sha256=sha, source_ids=ids)
    pack = dict(name=name, version=version, license="CC0-1.0", files=files,
                provenance="manifest.json", notice="LICENSING.md")
    (folder / "pack.json").write_text(json.dumps(pack, indent=2, sort_keys=True)+"\n")
