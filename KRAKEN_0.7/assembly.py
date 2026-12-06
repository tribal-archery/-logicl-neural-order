"""Compile selected per-meduzah output slices into a compact shared tensor."""
from __future__ import annotations
from dataclasses import dataclass
import torch

@dataclass
class MeduzahSlice:
    node_id: str
    values: torch.Tensor
    fields: dict[str, torch.Tensor]

class EpistemicSliceCompiler:
    """Select and normalize a small, inspectable slice from each meduzah output."""
    def __init__(self, relation_width: int = 8, route_width: int = 6):
        self.relation_width = relation_width
        self.route_width = route_width

    def compile_one(self, node_id: str, output: dict[str, torch.Tensor]) -> MeduzahSlice:
        rel = output["relation_scores"].flatten()
        route = output["route_scores"].flatten()
        boundary = torch.sigmoid(output["boundary_violation_logit"]).flatten()
        evidence = torch.softmax(output["evidence_status_logits"], dim=-1).flatten()
        # Adaptive pooling retains a fixed-width signature without pretending
        # that arbitrary output indices are semantic categories.
        rel_sig = torch.nn.functional.adaptive_avg_pool1d(rel[None, None, :], self.relation_width).flatten()
        route_sig = torch.nn.functional.adaptive_avg_pool1d(route[None, None, :], self.route_width).flatten()
        fields = {"relation": rel_sig, "route": route_sig, "boundary": boundary, "evidence": evidence}
        values = torch.cat([rel_sig, route_sig, boundary, evidence])
        return MeduzahSlice(node_id=node_id, values=values, fields=fields)

    def compile_many(self, outputs: dict[str, dict[str, torch.Tensor]]) -> tuple[torch.Tensor, list[MeduzahSlice]]:
        slices = [self.compile_one(node_id, outputs[node_id]) for node_id in sorted(outputs)]
        if not slices:
            raise ValueError("At least one meduzah output is required")
        return torch.cat([s.values for s in slices]), slices
