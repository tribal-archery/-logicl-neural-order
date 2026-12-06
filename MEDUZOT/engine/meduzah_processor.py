"""Semantic 180 per-meduzah neural processor prototype.

Each node gets an independent MLP instance. Random initialization is not
semantic knowledge; train with source-grounded labeled examples before use.
Internal trace states are exposed as generated patterns for the VQ compressor.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict
import json
from pathlib import Path

import torch
from torch import nn

FEATURE_DIM = 256
HIDDEN = (128, 64)
PATTERN_DIM = 64


class MeduzahNetwork(nn.Module):
    def __init__(self, feature_dim: int = FEATURE_DIM, relation_count: int = 64,
                 route_count: int = 48):
        super().__init__()
        self.layer1 = nn.Linear(feature_dim, HIDDEN[0])
        self.norm1 = nn.LayerNorm(HIDDEN[0])
        self.layer2 = nn.Linear(HIDDEN[0], HIDDEN[1])
        self.norm2 = nn.LayerNorm(HIDDEN[1])
        self.activation = nn.GELU()
        self.relation_head = nn.Linear(HIDDEN[1], relation_count)
        self.route_head = nn.Linear(HIDDEN[1], route_count)
        self.boundary_head = nn.Linear(HIDDEN[1], 1)
        self.evidence_head = nn.Linear(HIDDEN[1], 4)

        # Map each processing stage to a common width so its ordered states
        # can be encoded as one internally generated neural-language pattern.
        self.trace_input = nn.Linear(feature_dim, PATTERN_DIM)
        self.trace_hidden = nn.Linear(HIDDEN[0], PATTERN_DIM)

    def forward_with_trace(self, x: torch.Tensor):
        h0 = self.activation(self.norm1(self.layer1(x)))
        h1 = self.activation(self.norm2(self.layer2(h0)))
        outputs = {
            "relation_scores": self.relation_head(h1),
            "route_scores": self.route_head(h1),
            "boundary_violation_logit": self.boundary_head(h1),
            "evidence_status_logits": self.evidence_head(h1),
        }
        # Three ordered internal states, not query-text features or log patterns.
        trace = (
            self.trace_input(x),
            self.trace_hidden(h0),
            h1,
        )
        return outputs, trace

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        outputs, _ = self.forward_with_trace(x)
        return outputs


@dataclass
class Processor:
    node_id: str
    term_he: str
    model: MeduzahNetwork
    training_status: str = "not_trained"


class MeduzahProcessorRegistry:
    def __init__(self, index_path: str, device: str | None = None):
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        index = json.loads(Path(index_path).read_text(encoding="utf-8"))
        self.processors: Dict[str, Processor] = {}
        for node in index["nodes"]:
            model = MeduzahNetwork().to(self.device)
            self.processors[node["slug"]] = Processor(
                node_id=node["slug"], term_he=node["term_he"], model=model
            )

    def run_node(self, node_id: str, features: torch.Tensor) -> dict[str, torch.Tensor]:
        p = self.processors[node_id]
        p.model.eval()
        with torch.no_grad():
            return p.model(features.to(self.device))

    def run_node_with_pattern(self, node_id: str, features: torch.Tensor,
                              task_context: str):
        """Run one meduzah and package its generated internal trace.

        A single input stimulus is required for an unambiguous pattern record.
        The task context labels why processing was invoked; it is not encoded
        as the pattern payload.
        """
        if features.ndim != 2 or features.shape[0] != 1:
            raise ValueError("pattern capture currently requires one input row [1, feature_dim]")
        p = self.processors[node_id]
        p.model.eval()
        with torch.no_grad():
            outputs, trace = p.model.forward_with_trace(features.to(self.device))
        from neural_pattern_compressor import pattern_from_processor_trace
        hidden_states = [state[0].detach().cpu() for state in trace]
        pattern = pattern_from_processor_trace(
            meduzah_id=node_id,
            processor_version="meduzah-mlp-v2",
            task_context=task_context,
            hidden_states=hidden_states,
            stage_names=("input_projection", "hidden_stage_1", "hidden_stage_2"),
            provenance={"term_he": p.term_he, "training_status": p.training_status},
        )
        return outputs, pattern

    def save_initial_checkpoints(self, output_dir: str):
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        for node_id, processor in self.processors.items():
            torch.save({
                "node_id": node_id,
                "term_he": processor.term_he,
                "state_dict": processor.model.state_dict(),
                "training_status": "not_trained",
                "warning": "Random initialization only; not semantically competent."
            }, out / f"{node_id}.pt")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    registry = MeduzahProcessorRegistry(str(root / "index.json"))
    print(f"Initialized {len(registry.processors)} separate untrained processors on {registry.device}.")
    print("Pattern capture is available; outputs remain untrained and must not be treated as semantic judgments.")
