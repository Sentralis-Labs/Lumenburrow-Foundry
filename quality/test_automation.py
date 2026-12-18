from unittest import TestCase
from unittest.mock import Mock

from quality.automation import card_text, recover, sha, restore_atlas
from quality.report import assess
from tools.inventory import read


class Repair(TestCase):
    def test_untrusted_output(self):
        producer = Mock(return_value=b"different")
        self.assertRaises(ValueError,recover,"checksum",b"bad",sha(b"good"),producer,len)
        producer.assert_called_once()
        for kind in ("license","reference","source","art"):
            self.assertRaises(ValueError,recover,kind,None,"",producer,len)
        producer.assert_called_once()
        result, log = recover("checksum",None,sha(b"ok"),lambda:b"ok",len)
        self.assertEqual((result,log["attempts"]),(b"ok",1))

    def test_snap(self):
        from quality.automation import snap
        a = {"connectors_m":{"east":[1,0,0]}}
        b = {"connectors_m":{"west":[-1,0,0]}}
        self.assertEqual(snap(a,b,"east","west"),[2,0,0])
        self.assertRaises(KeyError,snap,a,b,"east","unknown")
        b["connectors_m"]["west"] = [-1,0]
        self.assertRaises(ValueError,snap,a,b,"east","west")

    def test_stale(self):
        key = "saltspur.maw"
        record = read("catalog/saltspur.json")[key]
        card = assess(key,record)
        self.assertIn("not_run",card_text(key,record,card)[1])
        self.assertEqual(card_text(key,dict(record,anchor=[10,12]),card)[0],"stale")

    def test_atlas(self):
        from pathlib import Path
        records = read("catalog/saltspur.json")
        data = Path("portable/saltspur/atlas.png").read_bytes()
        self.assertEqual(restore_atlas(records,None,sha(data))[0],data)
        records["saltspur.maw"]["license"] = "unknown"
        self.assertRaises(ValueError, restore_atlas,records,None,sha(data))
