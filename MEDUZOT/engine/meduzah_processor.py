"""Semantic 180 per-meduzah neural processor prototype.

This is executable scaffolding, not a trained semantic model.
Each node gets an independent MLP instance. Random initialization is not
semantic knowledge; train with source-grounded labeled examples before use.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Iterable
import json
from pathlib import Path

import torch
from torch import nn

FEATURE_DIM = 256
HIDDEN = (128, 64)

class MeduzahNetwork(nn.Module):
    def __init__(self, feature_dim: int = FEATURE_DIM, relation_count: int = 64,
                 route_count: int = 48):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(feature_dim, HIDDEN[0]), nn.GELU(),
            nn.LayerNorm(HIDDEN[0]),
            nn.Linear(HIDDEN[0], HIDDEN[1]), nn.GELU(),
            nn.LayerNorm(HIDDEN[1]),
        )
        self.relation_head = nn.Linear(HIDDEN[1], relation_count)
        self.route_head = nn.Linear(HIDDEN[1], route_count)
        self.boundary_head = nn.Linear(HIDDEN[1], 1)
        self.evidence_head = nn.Linear(HIDDEN[1], 4)

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        h = self.encoder(x)
        return {
            "relation_scores": self.relation_head(h),
            "route_scores": self.route_head(h),
            "boundary_violation_logit": self.boundary_head(h),
            "evidence_status_logits": self.evidence_head(h),
        }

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
            # Separate parameters for each node; same architecture, distinct model instance.
            model = MeduzahNetwork().to(self.device)
            self.processors[node["slug"]] = Processor(
                node_id=node["slug"], term_he=node["term_he"], model=model
            )

    def run_node(self, node_id: str, features: torch.Tensor) -> dict[str, torch.Tensor]:
        p = self.processors[node_id]
        p.model.eval()
        with torch.no_grad():
            return p.model(features.to(self.device))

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
    print("Do not interpret outputs until source-grounded training and evaluation are complete.")
