from unittest import TestCase
from quality.baseline import census, rows


class Baseline(TestCase):
    def test_real_and_defective_records(self):
        pack, key, record = next(rows())
        sample = (pack, key, record)
        self.assertEqual(census([sample])[2], [])
        bad = dict(record, license="unknown", sha256="0"*64,
                   source="missing.py", preview="missing.png")
        findings = census([sample, (pack, key, bad)])[2]
        self.assertEqual({i["rule"] for i in findings},
                         {"duplicate", "rights", "digest", "missing_source", "missing_preview"})
