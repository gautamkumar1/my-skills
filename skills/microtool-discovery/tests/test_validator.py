import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_report import validate


def fixture(statuses, verdict):
    return {"candidate": "Synthetic fixture (not SEO data)", "market": "US", "checks": [{"id": i+1, "status": s, "evidence": ["Synthetic evidence or missing-data reason"]} for i, s in enumerate(statuses)], "verdict": verdict}


class GateTests(unittest.TestCase):
    def test_all_pass(self):
        self.assertEqual(validate(fixture(["PASS"]*9, "BUILD")), "BUILD")

    def test_partial(self):
        self.assertEqual(validate(fixture(["PASS"]*8+["PARTIAL"], "INVESTIGATE")), "INVESTIGATE")

    def test_unverified(self):
        self.assertEqual(validate(fixture(["PASS"]*8+["UNVERIFIED"], "INVESTIGATE")), "INVESTIGATE")

    def test_fail_overrides_unknown(self):
        self.assertEqual(validate(fixture(["PASS"]*7+["FAIL", "UNVERIFIED"], "REJECT")), "REJECT")

    def test_false_build(self):
        with self.assertRaises(ValueError): validate(fixture(["PASS"]*8+["UNVERIFIED"], "BUILD"))

    def test_missing_check(self):
        with self.assertRaises(ValueError): validate(fixture(["PASS"]*8, "BUILD"))

    def test_duplicate(self):
        r = fixture(["PASS"]*9, "BUILD"); r["checks"][8]["id"] = 1
        with self.assertRaises(ValueError): validate(r)

    def test_missing_evidence(self):
        r = fixture(["PASS"]*9, "BUILD"); r["checks"][0]["evidence"] = []
        with self.assertRaises(ValueError): validate(r)

    def test_invalid_status(self):
        with self.assertRaises(ValueError): validate(fixture(["PASS"]*8+["MAYBE"], "BUILD"))

if __name__ == "__main__": unittest.main()
