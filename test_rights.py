import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from tools.rights import check_record, write_pack


class Rights(unittest.TestCase):
    def test_reject_incomplete_records(self):
        valid = dict(source="source/market.py#bench", license="CC0-1.0",
                     provenance="Original Foundry recipe", version="0.1.0", sha256="a"*64)
        check_record("example", valid)
        for override in [dict(license="unknown"), dict(source="../unknown"), dict(provenance=" "),
                         dict(version=""), dict(sha256=""), dict(sha256="Z"*64)]:
            with self.assertRaises(ValueError):
                check_record("example", valid | override)


    def test_pack_integrity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"fixture"
            record = dict(file="fixture.glb", source="source/market.py#bench",
                          license="CC0-1.0", provenance="Original fixture",
                          sha256=hashlib.sha256(data).hexdigest(), version="1.0.0")
            records = {"fixture.bench": record}
            (root / "LICENSING.md").write_text("CC0-1.0")
            (root / "fixture.glb").write_bytes(data)
            (root / "preview.png").write_bytes(b"derived")
            derived = {"preview.png": list(records)}

            def pack(items, extras):
                (root / "manifest.json").write_text(json.dumps(items))
                write_pack(root, "fixture", "1.0.0", items, extras)

            for items, extras in [
                (records, {}),
                (records, {"preview.png": ["fixture.unknown"]}),
                (records, {"fixture.glb": list(records)}),
                (records, derived | {"../escape": list(records)}),
                (records, derived | {"manifest.json": list(records)}),
                (records | {"fixture.copy": record}, derived),
                ({"fixture.bench": record | {"sha256": "0"*64}}, derived),
            ]:
                with self.subTest(extras=extras, ids=list(items)), self.assertRaises(ValueError):
                    pack(items, extras)
                self.assertFalse((root / "pack.json").exists())
            pack(records, derived)
            manifest = json.loads((root / "pack.json").read_text())
            self.assertEqual(manifest["license"], "CC0-1.0")
            self.assertEqual(manifest["files"]["preview.png"]["source_ids"], list(records))
