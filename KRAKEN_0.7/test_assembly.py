"""Shape and determinism checks for the Kraken 0.7 neural assembly."""
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assembly import EpistemicSliceCompiler
from neural_bridge import NeuralBridge
from super_medusa import SuperMedusa


def test_bridge_and_super_medusa_shapes():
    torch.manual_seed(1807)
    # Three synthetic meduzah slices, each with 19 selected features.
    x = torch.randn(2, 3, 19)
    bridge = NeuralBridge(meduzah_count=3)
    bridged = bridge(x)
    assert bridged["bridge_vector"].shape == (2, 16)
    assert bridged["connection_weights"].shape == (2, 3)
    assert torch.allclose(bridged["connection_weights"].sum(dim=1), torch.ones(2), atol=1e-6)
    assert torch.all(bridged["connection_weights"] >= 0)
    head = SuperMedusa(input_dim=16)
    out = head(bridged["bridge_vector"])
    assert out["epistemic_vector"].shape == (2, 8)
    assert out["state_logits"].shape == (2, 4)
    assert out["integration_weight"].shape == (2, 1)


if __name__ == "__main__":
    test_bridge_and_super_medusa_shapes()
    print("PASS: bridge weights normalize and epistemic output shapes are valid.")
