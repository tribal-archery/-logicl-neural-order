import unittest

from golem_engine import evaluate_pair


def claim(cid, author="t1", stage="early", source=True, retraction=False):
    refs = ([{
        "source_id": "fixture",
        "edition_id": "ed1",
        "locator": f"Berakhot 1:{cid}",
        "revision_id": "rev1",
    }] if source else [])
    return {
        "claim_id": cid,
        "claim_text": f"claim {cid}",
        "source_refs": refs,
        "author": {"status": "named", "author_id": author},
        "stage": {
            "status": "explicit",
            "stage_id": stage,
            "chronology_refs": ["chronology-fixture"],
            "retraction": retraction,
        },
        "state": {"T": "U", "P": 0, "A": 0, "V": 0},
    }


class GolemGateTests(unittest.TestCase):
    def test_provenance_required(self):
        result = evaluate_pair(claim("a", source=False), claim("b"))
        self.assertEqual(result["result"], "E_PROVENANCE")
        self.assertFalse(result["mutated"])

    def test_different_authors_stop_at_c1(self):
        result = evaluate_pair(claim("a", author="t1"), claim("b", author="t2"))
        self.assertEqual(result["result"], "NO_DIRECT_CONTRADICTION")
        self.assertEqual([s["A"] for s in result["states"]], [2, 2])
        self.assertEqual([s["V"] for s in result["states"]], [0, 0])

    def test_same_author_different_stages_is_revision(self):
        result = evaluate_pair(claim("a"), claim("b", stage="late"))
        self.assertEqual(result["result"], "REVISION")
        self.assertEqual([s["A"] for s in result["states"]], [2, 2])
        self.assertEqual([s["V"] for s in result["states"]], [2, 2])

    def test_same_author_same_stage_is_conflict(self):
        result = evaluate_pair(claim("a"), claim("b"))
        self.assertEqual(result["result"], "ACTUAL_CONFLICT")
        self.assertFalse(result["commit_allowed"])

    def test_blocked_operator_has_no_mutation(self):
        result = evaluate_pair(claim("a"), claim("b"), "מתיבי")
        self.assertEqual(result["result"], "E_SCOPE")
        self.assertFalse(result["mutated"])


if __name__ == "__main__":
    unittest.main()
