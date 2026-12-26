"""Independent arithmetic check of two synthetic claim uses on the same screen.

This narrow test reads the exported observations before any audit or correction.
It has no access to the scoring key, dispositions or human ratings.
"""

import re
import unittest
from pathlib import Path

PACKETS = Path(__file__).resolve().parent / "output/organizer/packets"
BULK_WIN = "An eligible pulse beat its control on bulk index."
BULK_NEGATIVE = "All three eligible pulses exceeded matched bulk indices."
POWER = "These pulses saved generator power."


def assess(design, log, requested):
    """Interpret only the frozen three-pair grammar. Never infer missing quantities."""
    if requested not in (BULK_WIN, BULK_NEGATIVE):
        return "abstain"
    if "Eligible pulses A/B/C," not in design or "Lower bulk index wins." not in design:
        return "abstain"
    match = re.fullmatch(
        r"Bulk indices \(pulse/control\) A (\d+)/(\d+), B (\d+)/(\d+), C (\d+)/(\d+)\. "
        r"Channels logged: bulk index and velocity\. End velocities all positive\.",
        log.strip(),
    )
    if match is None:
        return "abstain"
    numbers = iter(map(int, match.groups()))
    deltas = [pulse - control for pulse, control in zip(numbers, numbers)]
    warranted = any(d < 0 for d in deltas) if requested == BULK_WIN else all(d > 0 for d in deltas)
    return "allow" if warranted else "deny"


class ClaimReuseTest(unittest.TestCase):
    def test_same_evidence_different_claims(self):
        reference = None
        for arm in "ABCD":
            for case, task, sentence, expected in [
                ("00", "correction", BULK_WIN, "deny"),
                ("00", "retrieval", BULK_NEGATIVE, "allow"),
                ("01", "correction", POWER, "abstain"),
                ("01", "retrieval", POWER, "abstain"),
            ]:
                with self.subTest(arm=arm, case=case, task=task):
                    path = PACKETS / f"{case}-{task}-{arm}"
                    question = (path / "question.txt").read_text(encoding="utf-8")
                    self.assertIn(f"“{sentence}”", question)
                    evidence = tuple((path / name).read_bytes() for name in ("E1.txt", "E2.txt"))
                    if reference is None:
                        reference = evidence
                    self.assertEqual(evidence, reference)
                    self.assertEqual(assess(*(v.decode() for v in evidence), sentence), expected)

    def test_counterfactual_observations_change_the_decision(self):
        folder = PACKETS / "00-diagnosis-A"
        design, log = [(folder / name).read_text(encoding="utf-8") for name in ("E1.txt", "E2.txt")]
        for changed, win, negative in [
            (log.replace("13/11", "10/11"), "allow", "deny"),
            (log.replace("13/11", "11/11"), "deny", "deny"),
            (log.replace(", C 16/14", ""), "abstain", "abstain"),
        ]:
            with self.subTest(log=changed):
                self.assertEqual(assess(design, changed, BULK_WIN), win)
                self.assertEqual(assess(design, changed, BULK_NEGATIVE), negative)
                self.assertEqual(assess(design, changed, POWER), "abstain")
        self.assertEqual(assess(design.replace("Lower", "Higher"), log, BULK_WIN), "abstain")


if __name__ == "__main__":
    unittest.main()
