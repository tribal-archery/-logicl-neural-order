"""Tests for per-meduzah parameter profiles and immutable boundaries."""
import unittest

import torch

from assembly import MeduzahSlice
from parameter_profiles import (
    MeduzahWeightProfile,
    ParameterProfileRegistry,
    SignalWeights,
    make_smoke_test_profile,
)


class ParameterProfileTests(unittest.TestCase):
    def test_task_profile_applies_distinct_weights_per_node(self):
        a = MeduzahSlice(
            "a",
            torch.ones(19),
            {
                "relation": torch.ones(8),
                "route": torch.ones(6),
                "boundary": torch.tensor([0.75]),
                "evidence": torch.ones(4),
            },
        )
        b = MeduzahSlice(
            "b",
            torch.ones(19),
            {
                "relation": torch.ones(8),
                "route": torch.ones(6),
                "boundary": torch.tensor([0.25]),
                "evidence": torch.ones(4),
            },
        )
        profile = MeduzahWeightProfile(
            profile_id="test",
            task_id="unit_test",
            node_weights={
                "a": SignalWeights(relation=2.0, route=0.5, evidence=1.5),
                "b": SignalWeights(relation=0.5, route=2.0, evidence=0.25),
            },
        )
        values, trace = ParameterProfileRegistry({"test": profile}).apply(
            "test", [a, b]
        )
        self.assertEqual(tuple(values.shape), (2, 19))
        self.assertTrue(torch.equal(values[0, :8], torch.full((8,), 2.0)))
        self.assertTrue(torch.equal(values[0, 8:14], torch.full((6,), 0.5)))
        self.assertTrue(torch.equal(values[1, :8], torch.full((8,), 0.5)))
        self.assertTrue(torch.equal(values[1, 8:14], torch.full((6,), 2.0)))
        self.assertEqual(float(values[0, 14]), 0.75)
        self.assertEqual(float(values[1, 14]), 0.25)
        self.assertEqual(trace["boundary_policy"], "immutable_not_weighted")

    def test_profile_must_cover_exact_node_set(self):
        profile = MeduzahWeightProfile(
            profile_id="partial",
            task_id="unit_test",
            node_weights={"a": SignalWeights(1.0, 1.0, 1.0)},
        )
        item = MeduzahSlice(
            "b", torch.ones(19),
            {"relation": torch.ones(8), "route": torch.ones(6),
             "boundary": torch.ones(1), "evidence": torch.ones(4)},
        )
        with self.assertRaisesRegex(ValueError, "coverage mismatch"):
            ParameterProfileRegistry({"partial": profile}).apply("partial", [item])

    def test_negative_weights_are_rejected(self):
        profile = MeduzahWeightProfile(
            profile_id="bad",
            task_id="unit_test",
            node_weights={"a": SignalWeights(-1.0, 1.0, 1.0)},
        )
        with self.assertRaisesRegex(ValueError, "non-negative"):
            profile.validate_for(["a"])

    def test_smoke_profile_is_explicit_and_non_semantic(self):
        profile = make_smoke_test_profile(["a", "b"])
        self.assertEqual(profile.status, "synthetic_test_only")
        self.assertEqual(profile.task_id, "tensor_flow_only")
        profile.validate_for(["a", "b"])


if __name__ == "__main__":
    unittest.main()
