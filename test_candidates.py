import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


class Candidates(unittest.TestCase):
    def test_repeatable_zip(self):
        from tools.showcase import archive
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "package"
            folder.mkdir()
            (folder / "z").write_bytes(b"z")
            (folder / "a").write_bytes(b"a")
            archive(folder, root / "one.zip")
            archive(folder, root / "two.zip")
            self.assertEqual((root / "one.zip").read_bytes(), (root / "two.zip").read_bytes())
            with ZipFile(root / "one.zip") as check:
                self.assertEqual(check.namelist(), ["a", "z"])
