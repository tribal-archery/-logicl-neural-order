import unittest

from FEK_REL_RUNTIME.runtime import (
    FEKSnapshot, InMemoryEventJournal, RELRelation, RelationStatus, RuntimeSession,
)


class FEKTests(unittest.TestCase):
    def test_snapshot_is_stable_for_runtime_session(self):
        source = {"version": "v1", "rules": ["no-runtime-mutation"]}
        snapshot = FEKSnapshot.create(source)
        session = RuntimeSession.start("run-1", snapshot)
        source["rules"].append("mutated-after-capture")
        self.assertEqual(session.fek.read()["rules"], ["no-runtime-mutation"])
        self.assertTrue(session.fek.verify_integrity())

    def test_invalid_digest_is_rejected(self):
        snapshot = FEKSnapshot.create({"version": "v1"})
        damaged = FEKSnapshot(snapshot.canonical_payload, "bad")
        with self.assertRaises(ValueError):
            RuntimeSession.start("run-2", damaged)


class RELTests(unittest.TestCase):
    def candidate(self):
        return RELRelation("r1", "n1", "n2", "Dependency", "directed")

    def test_candidate_is_not_verified_without_source_and_review(self):
        with self.assertRaises(ValueError):
            self.candidate().verify(reviewer="reviewer", review_record_ref="review://1")

    def test_verified_transition_requires_review_record(self):
        candidate = RELRelation(
            "r1", "n1", "n2", "Dependency", "directed", ("source://artifact#L1-L3",)
        )
        verified = candidate.verify(reviewer="human-reviewer", review_record_ref="review://42")
        self.assertEqual(verified.status, RelationStatus.VERIFIED)
        with self.assertRaises(ValueError):
            verified.reject(reviewer="x", reason="late change")

    def test_rejected_candidate_is_not_verified(self):
        rejected = self.candidate().reject(reviewer="human", reason="unsupported")
        self.assertEqual(rejected.status, RelationStatus.REJECTED)


class JournalTests(unittest.TestCase):
    def test_hash_chain_and_append_only_view(self):
        journal = InMemoryEventJournal()
        journal.append("REL_CANDIDATE_CREATED", {"relation_id": "r1"})
        journal.append("REL_REJECTED", {"relation_id": "r1"})
        self.assertTrue(journal.verify_chain())
        self.assertEqual(len(journal.events), 2)
        self.assertIsInstance(journal.events, tuple)


if __name__ == "__main__":
    unittest.main()
