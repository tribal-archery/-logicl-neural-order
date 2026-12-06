"""Synthetic end-to-end demo for Kraken 0.7; not a semantic evaluation."""
from pathlib import Path
import json, sys
import torch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "KRAKEN_0.7"))
from MEDUZOT.engine.meduzah_processor import MeduzahProcessorRegistry
from assembly import EpistemicSliceCompiler
from neural_bridge import NeuralBridge
from super_medusa import SuperMedusa

def main():
    torch.manual_seed(1807)
    registry = MeduzahProcessorRegistry(str(ROOT / "MEDUZOT" / "index.json"), device="cpu")
    selected = list(registry.processors)[:3]
    outputs = {node_id: registry.run_node(node_id, torch.randn(1, 256)) for node_id in selected}
    compiler = EpistemicSliceCompiler()
    _, slices = compiler.compile_many(outputs)
    stacked = torch.stack([s.values for s in slices], dim=0).unsqueeze(0)
    bridge = NeuralBridge(meduzah_count=len(slices))
    bridge_out = bridge(stacked)
    super_medusa = SuperMedusa(input_dim=16)
    final = super_medusa(bridge_out["bridge_vector"])
    report = {
      "prototype":"Kraken 0.7", "mode":"synthetic_demo_untrained",
      "selected_meduzot":selected, "slice_width_each":19,
      "bridge_input_shape":list(stacked.shape),
      "bridge_parameters":sum(p.numel() for p in bridge.parameters()),
      "super_medusa_parameters":sum(p.numel() for p in super_medusa.parameters()),
      "connection_weights":bridge_out["connection_weights"].detach().flatten().tolist(),
      "epistemic_vector":final["epistemic_vector"].detach().flatten().tolist(),
      "state_logits":final["state_logits"].detach().flatten().tolist(),
      "integration_weight":float(final["integration_weight"].item()),
      "trained":False,
      "interpretation":"Demonstrates neural slice compilation, neural bridge, and super-medusa tensor flow only. Random weights do not represent semantic or epistemic competence."
    }
    out=Path(__file__).resolve().parent/"demo_output.json"
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
