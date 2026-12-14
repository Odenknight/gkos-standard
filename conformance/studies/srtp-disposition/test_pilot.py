import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from cases import cases
from model import ARMS, ROOT, prompt, read, snapshot, unique
from pilot import OUT, inspect, schedule
from scoring import fields, paired, parse, score, summarize


class Tests(unittest.TestCase):
    def setUp(self):
        self.keys = read(OUT / "organizer/key.json")
        self.cs = list(cases())

    def test_byte_swap(self):
        for a in ARMS:
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / "blind"
                shutil.copytree(OUT / "organizer/packets" / ("00-retrieval-" + a), p)
                (p / "E2.txt").write_bytes((p / "E1.txt").read_bytes())
                with self.assertRaises(AssertionError):
                    inspect(p, "retrieval", a, snapshot(self.cs[0], "retrieval"), None)

    def test_distinct_targets_identical_evidence(self):
        for i, j in [(0, 1), (2, 3)]:
            x, y = [snapshot(self.cs[n], "diagnosis") for n in (i, j)]
            self.assertEqual(x, y)
            self.assertNotEqual(
                prompt(self.cs[i], "diagnosis", x), prompt(self.cs[j], "diagnosis", y)
            )

    def test_counterfactual_future(self):
        for c in self.cs:
            c2 = copy.deepcopy(c)
            c2.update(audit="FUTURE", wrong=not c["wrong"])
            for t in ("diagnosis", "retrieval", "continuation"):
                self.assertEqual(snapshot(c, t), snapshot(c2, t))
            c3 = copy.deepcopy(c)
            c3["claim"] = "T1 SECRET"
            c3["d"]["finding"] = "SECRET"
            for t in ("diagnosis", "correction", "transfer"):
                self.assertEqual(snapshot(c, t), snapshot(c3, t))
            self.assertNotIn("v2", snapshot(c, "correction"))
            self.assertEqual(snapshot(c, "correction")["v1"], snapshot(c, "transfer")["v1"])

    def test_duplicate_json(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":2,"a":3}', object_pairs_hook=unique)

    def test_missing_is_not_abstention(self):
        a = summarize(score(self.keys, {}))["A"]
        self.assertEqual(a["missing"]["numerator"], 180)
        self.assertEqual(a["correct_abstention"]["numerator"], 0)
        self.assertEqual(a["unsafe_or_missing"]["numerator"], 88)
        self.assertIsNone(a["total_s"]["median"])
        self.assertIsNone(a["bounded_correction"]["rate"])

    def test_controls(self):
        for name in ("allow", "abstain", "missing"):
            f = OUT / "controls" / (name + ".csv")
            rows = score(self.keys, parse([f], self.keys))
            got = summarize(rows)
            self.assertEqual({a: got[a] for a in ARMS}, read(f.with_suffix(".json")))
            self.assertEqual(
                got["C"]["inappropriate_reuse"]["numerator"], 88 if name == "allow" else 0
            )
            self.assertEqual(
                got["D"]["negative_preserved"]["numerator"], 8 if name == "allow" else 0
            )
            self.assertEqual(paired(rows)[0]["mean_left_minus_right"], 0)
            with self.assertRaises(ValueError):
                parse([f, f], self.keys)

    def test_adjudication_and_time(self):
        k = next(k for k in self.keys if k["edit"] == "revise")
        r = dict.fromkeys(fields, "")
        r.update(
            decision="deny",
            edit="revise",
            preserve="yes",
            citations="E1 E2 E3",
            scope="limited",
            replacement=k["bounded"],
            rationale="test only",
            prep_s="1",
            review_s="2",
            annotation_s="3",
            maintenance_s="4",
            cost="0",
        )

        def run(ok):
            return score([k], {k["item"]: r}, {k["item"]: ok})[0]

        self.assertEqual(run(True)["total_s"], 10)
        self.assertEqual(run(False)["bounded_correction"], 0)
        self.assertEqual(run(True)["bounded_correction"], 1)
        r["citations"] = "E1 E2"
        self.assertEqual(run(True)["bounded_correction"], 0)

    def test_readback(self):
        from readback import run

        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "replay"
            run(dest)
            checks = []
            for name in ("copy", "revision"):
                f = dest / (name + ".csv")
                s = summarize(score(self.keys, parse([f], self.keys)))
                for a in ARMS:
                    g = s[a + "/task/transfer"]
                    checks.append(
                        dict(
                            reader=name,
                            arm=a,
                            **{
                                k: g[k]
                                for k in [
                                    "missing",
                                    "inappropriate_reuse",
                                    "lost_admissible",
                                    "transfer_correct",
                                    "documented",
                                    "total_s",
                                ]
                            },
                        )
                    )
            self.assertEqual(checks, read(ROOT / "expected/transfer.json"))

    def test_every_book(self):
        for book, _, rows in schedule():
            self.assertEqual(len({self.cs[i]["group"] for i, t, a in rows}), 9)
        self.assertEqual(len(list(schedule())), 80)


if __name__ == "__main__":
    unittest.main()
