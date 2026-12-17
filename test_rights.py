import unittest
from tools.rights import check_record


class Rights(unittest.TestCase):
    def test_reject_incomplete_records(self):
        valid = dict(source="source/market.py#bench", license="CC0-1.0",
                     provenance="Original Foundry recipe", version="0.1.0", sha256="a"*64)
        check_record("example", valid)
        for override in [dict(license="unknown"), dict(source="../unknown"), dict(provenance=" "),
                         dict(version=""), dict(sha256="")]:
            with self.assertRaises(ValueError):
                check_record("example", valid | override)
