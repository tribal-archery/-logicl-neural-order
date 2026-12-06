import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from parameterized_weigher import (
    ParameterProfile,
    ParameterizedWeigher,
    WeighingInput,
)


class ParameterizedWeigherTests(unittest.TestCase):
    def setUp(self):
        self.weigher = ParameterizedWeigher()
        self.item = WeighingInput(
            claim_id="claim-001",
            claim_state="פרשנות",
            source_boundary_status="valid",
            evidence={
                "source_alignment": 0.9,
                "boundary_integrity": 0.8,
                "relation_consistency": 0.4,
            },
            source_refs=("guide-i-8:passage-1",),
        )

    def test_different_domains_use_different_parameter_weights(self):
        profile_a = ParameterProfile(
            profile_id="lexical",
            domain_id="lexical-analysis",
            weights={
                "source_alignment": 0.7,
                "boundary_integrity": 0.2,
                "relation_consistency": 0.1,
            },
            required_criteria=("source_alignment", "boundary_integrity"),
        )
        profile_b = ParameterProfile(
            profile_id="relational",
            domain_id="relation-analysis",
            weights={
                "source_alignment": 0.1,
                "boundary_integrity": 0.2,
                "relation_consistency": 0.7,
            },
            required_criteria=("source_alignment", "boundary_integrity", "relation_consistency"),
        )
        a = self.weigher.evaluate(self.item, profile_a)
        b = self.weigher.evaluate(self.item, profile_b)
        self.assertNotEqual(a.weighted_diagnostic, b.weighted_diagnostic)
        self.assertEqual(a.claim_state, "פרשנות")
        self.assertEqual(b.claim_state, "פרשנות")
        self.assertEqual(a.knowledge_status, "ידיעה")
        self.assertEqual(b.knowledge_status, "ידיעה")

    def test_missing_required_evidence_locks(self):
        profile = ParameterProfile(
            profile_id="complete-source",
            domain_id="source-review",
            weights={"source_alignment": 0.5, "boundary_integrity": 0.5},
            required_criteria=("source_alignment", "boundary_integrity"),
        )
        item = WeighingInput(
            claim_id="claim-002",
            claim_state="סמנטיקה",
            source_boundary_status="valid",
            evidence={"source_alignment": 1.0},
            source_refs=("source:1",),
        )
        result = self.weigher.evaluate(item, profile)
        self.assertEqual(result.gate_status, "LOCK")
        self.assertEqual(result.knowledge_status, "אי-ידיעה")
        self.assertEqual(result.missing_criteria, ("boundary_integrity",))

    def test_unresolved_source_boundary_locks(self):
        profile = ParameterProfile(
            profile_id="source-check",
            domain_id="source-review",
            weights={"source_alignment": 1.0},
            required_criteria=("source_alignment",),
        )
        item = WeighingInput(
            claim_id="claim-003",
            claim_state="פרשנות",
            source_boundary_status="unresolved",
            evidence={"source_alignment": 1.0},
            source_refs=("source:2",),
        )
        result = self.weigher.evaluate(item, profile)
        self.assertEqual(result.gate_status, "LOCK")
        self.assertEqual(result.knowledge_status, "אי-ידיעה")

    def test_claim_state_is_not_reclassified_by_weights(self):
        profile = ParameterProfile(
            profile_id="balanced",
            domain_id="test",
            weights={"source_alignment": 1.0},
            required_criteria=("source_alignment",),
        )
        item = WeighingInput(
            claim_id="claim-004",
            claim_state="שקר",
            source_boundary_status="contradicted",
            evidence={"source_alignment": 0.95},
            source_refs=("source:3",),
        )
        result = self.weigher.evaluate(item, profile)
        self.assertEqual(result.claim_state, "שקר")
        self.assertEqual(result.knowledge_status, "ידיעה")


if __name__ == "__main__":
    unittest.main()
