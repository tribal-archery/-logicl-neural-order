"""Synthetic 48-meduzah integration run for Kraken 0.7.

This verifies tensor flow only. All neural weights are randomly initialized;
outputs are not semantic judgments, knowledge, truth, or calibrated confidence.
"""
from pathlib import Path
import json
import sys

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "KRAKEN_0.7"))

from MEDUZOT.engine.meduzah_processor import MeduzahProcessorRegistry
from assembly import EpistemicSliceCompiler
from global_cortex import KrakenGlobalCortex, MEDUZAH_COUNT, SLICE_WIDTH
from parameter_profiles import ParameterProfileRegistry, make_smoke_test_profile


def main():
    torch.manual_seed(1807)
    device = torch.device("cpu")
    registry = MeduzahProcessorRegistry(
        str(ROOT / "MEDUZOT" / "index.json"), device=str(device)
    )

    registered_ids = sorted(registry.processors)
    if len(registered_ids) != MEDUZAH_COUNT:
        raise RuntimeError(
            f"Expected {MEDUZAH_COUNT} registered meduzot, found {len(registered_ids)}"
        )

    # Synthetic feature vectors are used only to exercise the complete pipeline.
    outputs = {
        node_id: registry.run_node(node_id, torch.randn(1, 256, device=device))
        for node_id in registered_ids
    }
    compiler = EpistemicSliceCompiler()
    _, slices = compiler.compile_many(outputs)
    profile = make_smoke_test_profile([item.node_id for item in slices])
    weighted_slices, profile_trace = ParameterProfileRegistry({
        profile.profile_id: profile
    }).apply(profile.profile_id, slices)
    meduzah_slices = weighted_slices.unsqueeze(0)

    if tuple(meduzah_slices.shape) != (1, MEDUZAH_COUNT, SLICE_WIDTH):
        raise RuntimeError(f"Unexpected compiled shape: {tuple(meduzah_slices.shape)}")

    cortex = KrakenGlobalCortex().to(device).eval()
    with torch.inference_mode():
        result = cortex(meduzah_slices)

    expected_shapes = {
        "global_state": [1, 32],
        "node_states": [1, MEDUZAH_COUNT, 32],
        "claim_state_logits": [1, 3],
        "knowledge_status_logits": [1, 2],
        "routing_scores": [1, MEDUZAH_COUNT],
        "integration_health": [1, 1],
    }
    for name, expected in expected_shapes.items():
        actual = list(result[name].shape)
        if actual != expected:
            raise RuntimeError(f"{name}: expected {expected}, received {actual}")
        if not torch.isfinite(result[name]).all():
            raise RuntimeError(f"{name} contains non-finite values")

    report = {
        "prototype": "Kraken 0.7",
        "mode": "synthetic_48_meduzah_global_cortex_smoke_test",
        "device": str(device),
        "registered_meduzot": len(registered_ids),
        "processed_meduzot": len(outputs),
        "meduzah_ids": registered_ids,
        "parameter_profile": profile_trace,
        "slice_shape": list(meduzah_slices.shape),
        "global_state_shape": list(result["global_state"].shape),
        "node_states_shape": list(result["node_states"].shape),
        "claim_state_logits_shape": list(result["claim_state_logits"].shape),
        "knowledge_status_logits_shape": list(result["knowledge_status_logits"].shape),
        "routing_scores_shape": list(result["routing_scores"].shape),
        "integration_health": float(result["integration_health"].item()),
        "global_cortex_parameters": sum(p.numel() for p in cortex.parameters()),
        "non_semantic_streams_present": bool(
            result["non_semantic_streams_present"].item()
        ),
        "non_semantic_channels_connected": [],
        "trained": False,
        "semantic_evaluation": False,
        "interpretation": (
            "All 48 registered meduzot passed through the slice compiler, an "
            "explicit synthetic-only parameter profile, and the shared global cortex. "
            "shared global cortex. Synthetic inputs and random weights verify "
            "tensor flow only. Logic, analytics, memory, planning, perception, "
            "and language producers are not connected yet. Neural outputs do "
            "not override source-boundary validation."
        ),
    }

    output_path = Path(__file__).resolve().parent / "demo_output.json"
    output_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
