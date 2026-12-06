"""Deterministic synthetic assembly demo; outputs are not semantic evidence."""
from pathlib import Path
import sys
import json
import torch
from MEDUZOT.engine.meduzah_processor import MeduzahProcessorRegistry
sys.path.insert(0, str(Path(__file__).resolve().parent))
from assembly import EpistemicSliceCompiler
from super_medusa import SuperMedusa


def main():
    torch.manual_seed(1807)
    root = Path(__file__).resolve().parents[1]
    registry = MeduzahProcessorRegistry(str(root / "MEDUZOT" / "index.json"), device="cpu")
    selected = list(registry.processors)[:3]
    outputs = {}
    for node_id in selected:
        # Synthetic feature vectors solely to exercise the assembly path.
        features = torch.randn(1, 256)
        outputs[node_id] = registry.run_node(node_id, features)
    compiler = EpistemicSliceCompiler()
    compiled, slices = compiler.compile_many(outputs)
    model = SuperMedusa(input_dim=compiled.numel())
    result = model(compiled.unsqueeze(0))
    report = {
        "prototype": "Kraken 0.7",
        "mode": "synthetic_demo_untrained",
        "selected_meduzot": selected,
        "slice_width_each": 19,
        "compiled_input_width": int(compiled.numel()),
        "super_medusa_parameters": sum(p.numel() for p in model.parameters()),
        "meduzah_processors_trained": False,
        "super_medusa_trained": False,
        "epistemic_vector": result["epistemic_vector"].detach().flatten().tolist(),
        "state_logits": result["state_logits"].detach().flatten().tolist(),
        "integration_weight": float(result["integration_weight"].item()),
        "interpretation": "Tensor assembly demonstrated only; no semantic or epistemic competence established."
    }
    out = root / "KRAKEN_0.7" / "demo_output.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"Saved: {out}")

if __name__ == "__main__":
    main()
