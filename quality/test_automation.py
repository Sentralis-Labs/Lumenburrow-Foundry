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

    def test_checksum(self):
        from quality.automation import restore_checksum
        key = "oakrest.chair"
        row = read("catalog/oakrest.json")[key]
        for damaged in (None,b"bad"):
            result, log = restore_checksum(key,row,damaged)
            self.assertEqual(result,(row["sha256"]+"  "+row["file"]+"\n").encode())
            self.assertEqual(log["attempts"],1)
            self.assertEqual(restore_checksum(key,row,result)[1]["attempts"],0)
        for change in (dict(sha256="0"*64),dict(license="unknown")):
            self.assertRaises(ValueError,restore_checksum,key,dict(row,**change),None)

    def test_card_consistency(self):
        from copy import deepcopy
        key = "saltspur.maw"
        row = read("catalog/saltspur.json")[key]
        original = assess(key,row)
        for mode in ("missing","duplicate","engine","studio","other"):
            card = deepcopy(original)
            checks = card["checks"]
            if mode=="missing":
                checks[:] = [c for c in checks if c["id"]!="license"]
            elif mode=="duplicate":
                checks.append(checks[0])
            elif mode=="other":
                card["asset_id"] = "other"
            else:
                from quality.report import status
                name = "godot" if mode=="engine" else "roblox"
                next(c for c in checks if c["id"]==name)["status"]="passed"
                card["status"] = status(checks)
            self.assertEqual(card_text(key,row,card)[0],"stale",mode)
