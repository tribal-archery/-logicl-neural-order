"""Acceptance tests for the source-bounded Kraken epistemic guard."""
import unittest

from .epistemic_guard import (
    EpistemicAudit,
    TypedRelation,
    adjudicate_relation,
    assess_claim,
)


class EpistemicGuardTests(unittest.TestCase):
    def test_source_backed_claim_is_semantics(self):
        result = assess_claim(
            claim_id="c1", source_ref="Guide I:8 §2",
            boundary_ref="b1", source_match=True,
            boundary_violation=False,
        )
        self.assertEqual(result.epistemic_class, "semantics")
        self.assertEqual(result.gate_outcome, "PASS")

    def test_inference_remains_interpretation(self):
        result = assess_claim(
            claim_id="c2", source_ref="Guide I:8 §2",
            boundary_ref="b1", source_match=True,
            boundary_violation=False, is_inference=True,
        )
        self.assertEqual(result.epistemic_class, "interpretation")

    def test_missing_evidence_locks_without_fourth_class(self):
        result = assess_claim(
            claim_id="c3", source_ref=None, boundary_ref=None,
            source_match=None, boundary_violation=None,
        )
        self.assertIsNone(result.epistemic_class)
        self.assertEqual(result.gate_outcome, "LOCK")

    def test_missing_source_anchor_is_locked_even_if_match_flag_is_false(self):
        result = assess_claim(
            claim_id="c5", source_ref=None, boundary_ref=None,
            source_match=False, boundary_violation=False,
        )
        self.assertIsNone(result.epistemic_class)
        self.assertEqual(result.gate_outcome, "LOCK")

    def test_contradiction_is_falsehood(self):
        result = assess_claim(
            claim_id="c4", source_ref="Guide I:8 §2",
            boundary_ref="b1", source_match=False,
            boundary_violation=False,
        )
        self.assertEqual(result.epistemic_class, "falsehood")
        self.assertEqual(result.gate_outcome, "FAIL")

    def test_neural_transport_is_not_semantic_evidence(self):
        relation = TypedRelation(
            "r1", "node-a", "node-b", "neural_transport",
            source_ref="runtime://message/1", source_validated=True,
        )
        self.assertEqual(adjudicate_relation(relation), "LOCK")

    def test_semantic_relation_requires_source_validation(self):
        relation = TypedRelation(
            "r2", "node-a", "node-b", "semantic_relation",
            source_ref="Guide I:8 §2", source_validated=False,
        )
        self.assertEqual(adjudicate_relation(relation), "LOCK")

    def test_nested_convolution_lineage_is_preserved(self):
        audit = EpistemicAudit("task-1")
        outer = audit.record_convolution(
            "outer", ["inner-1", "inner-2"],
            operation_id="conv-outer",
            source_refs=["src-a", "src-b"],
            boundary_refs=["bound-a", "bound-b"],
        )
        inner = audit.record_convolution(
            "inner-1", ["leaf-a", "leaf-b", "leaf-c"],
            operation_id="conv-inner",
            source_refs=["src-a"],
            boundary_refs=["bound-a"],
            parent_event_id=outer.event_id,
        )
        self.assertEqual(inner.parent_event_id, outer.event_id)
        self.assertEqual(inner.payload["input_structure_ids"],
                         ["leaf-a", "leaf-b", "leaf-c"])
        self.assertTrue(inner.payload["lineage_preserved"])

    def test_arbitrary_node_counts_and_depth_annotation(self):
        audit = EpistemicAudit("task-2")
        event = audit.record_convolution(
            "wide-output", [f"n{i}" for i in range(73)],
            operation_id="conv-wide",
            source_refs=["src"],
            boundary_refs=["bound"],
            depth=19,
        )
        self.assertEqual(len(event.payload["input_structure_ids"]), 73)
        self.assertEqual(event.payload["depth_annotation"], 19)


if __name__ == "__main__":
    unittest.main()
