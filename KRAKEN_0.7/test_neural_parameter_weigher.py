import sys
import unittest
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from neural_parameter_weigher import ProfileConditionedMeduzahWeigher


class ProfileConditionedWeigherTests(unittest.TestCase):
    def test_output_contract_and_profile_conditioning(self):
        torch.manual_seed(1807)
        model = ProfileConditionedMeduzahWeigher(criteria_count=3)
        evidence = torch.tensor([[0.9, 0.4, 0.1], [0.2, 0.5, 0.8]])
        profile_a = torch.tensor([0.8, 0.15, 0.05])
        profile_b = torch.tensor([0.05, 0.15, 0.8])

        out_a = model(evidence, profile_a)
        out_b = model(evidence, profile_b)

        self.assertEqual(tuple(out_a["weighing_vector"].shape), (2, 16))
        self.assertEqual(tuple(out_a["criterion_states"].shape), (2, 3, 32))
        self.assertEqual(tuple(out_a["normalized_profile_weights"].shape), (2, 3))
        self.assertEqual(tuple(out_a["weighted_diagnostic"].shape), (2, 1))
        self.assertTrue(torch.allclose(
            out_a["normalized_profile_weights"].sum(dim=1),
            torch.ones(2),
            atol=1e-6,
        ))
        self.assertFalse(torch.allclose(
            out_a["normalized_profile_weights"],
            out_b["normalized_profile_weights"],
        ))
        self.assertFalse(torch.allclose(
            out_a["weighted_diagnostic"],
            out_b["weighted_diagnostic"],
        ))

    def test_mask_removes_unavailable_criterion(self):
        model = ProfileConditionedMeduzahWeigher(criteria_count=3)
        evidence = torch.tensor([[0.8, 0.6, 0.9]])
        weights = torch.tensor([[0.2, 0.3, 0.5]])
        mask = torch.tensor([[True, False, True]])
        result = model(evidence, weights, mask)
        self.assertEqual(result["normalized_profile_weights"][0, 1].item(), 0.0)
        self.assertAlmostEqual(
            result["normalized_profile_weights"].sum().item(),
            1.0,
            places=6,
        )

    def test_rejects_empty_profile_after_mask(self):
        model = ProfileConditionedMeduzahWeigher(criteria_count=2)
        with self.assertRaises(ValueError):
            model(
                torch.tensor([[0.2, 0.7]]),
                torch.tensor([[0.5, 0.5]]),
                torch.tensor([[False, False]]),
            )


if __name__ == "__main__":
    unittest.main()
