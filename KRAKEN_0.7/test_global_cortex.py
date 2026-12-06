import sys
import unittest
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
KRAKEN_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(KRAKEN_DIR))

from MEDUZOT.engine.meduzah_processor import MeduzahProcessorRegistry
from assembly import EpistemicSliceCompiler
from global_cortex import KrakenGlobalCortex, SYSTEM_CHANNELS


class GlobalCortexTests(unittest.TestCase):
    def test_all_48_nodes_and_output_contract(self):
        torch.manual_seed(1807)
        model = KrakenGlobalCortex(dropout=0.0).eval()
        x = torch.randn(2, 48, 19)
        out = model(x)
        self.assertEqual(tuple(out["global_state"].shape), (2, 32))
        self.assertEqual(tuple(out["node_states"].shape), (2, 48, 32))
        self.assertEqual(tuple(out["claim_state_logits"].shape), (2, 3))
        self.assertEqual(tuple(out["knowledge_status_logits"].shape), (2, 2))
        self.assertEqual(tuple(out["routing_scores"].shape), (2, 48))
        self.assertFalse(bool(out["non_semantic_streams_present"].item()))

    def test_optional_non_semantic_streams(self):
        model = KrakenGlobalCortex(dropout=0.0).eval()
        x = torch.randn(1, 48, 19)
        system = torch.randn(1, 6, 32)
        ids = torch.tensor([[
            SYSTEM_CHANNELS["logic"], SYSTEM_CHANNELS["analytics"],
            SYSTEM_CHANNELS["memory"], SYSTEM_CHANNELS["planning"],
            SYSTEM_CHANNELS["perception"], SYSTEM_CHANNELS["language"]
        ]])
        out = model(x, system_tokens=system, system_type_ids=ids)
        self.assertEqual(tuple(out["system_states"].shape), (1, 6, 32))
        self.assertEqual(tuple(out["routing_scores"].shape), (1, 54))
        self.assertTrue(bool(out["non_semantic_streams_present"].item()))

    def test_masks_and_invalid_node_count(self):
        model = KrakenGlobalCortex(dropout=0.0).eval()
        x = torch.randn(1, 48, 19)
        mask = torch.ones(1, 48, dtype=torch.bool)
        mask[:, 0] = False
        out = model(x, meduzah_mask=mask)
        self.assertEqual(tuple(out["node_states"].shape), (1, 48, 32))
        with self.assertRaises(ValueError):
            model(torch.randn(1, 3, 19))

    def test_end_to_end_registry_compiler_and_global_cortex(self):
        torch.manual_seed(1807)
        registry = MeduzahProcessorRegistry(
            str(ROOT / "MEDUZOT" / "index.json"), device="cpu"
        )
        self.assertEqual(len(registry.processors), 48)
        outputs = {
            node_id: registry.run_node(node_id, torch.randn(1, 256))
            for node_id in sorted(registry.processors)
        }
        _, slices = EpistemicSliceCompiler().compile_many(outputs)
        x = torch.stack([item.values for item in slices], dim=0).unsqueeze(0)
        self.assertEqual(tuple(x.shape), (1, 48, 19))
        model = KrakenGlobalCortex(dropout=0.0).eval()
        with torch.inference_mode():
            out = model(x)
        self.assertEqual(tuple(out["node_states"].shape), (1, 48, 32))
        self.assertTrue(torch.isfinite(out["global_state"]).all())


if __name__ == "__main__":
    unittest.main()
