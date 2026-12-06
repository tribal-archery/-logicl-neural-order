"""Compact epistemic assembly from selected Meduzah neural cuts.

This module is intentionally small. It compiles selected processor outputs,
not all layers or all model parameters. Random/untrained source processors
produce signals, not semantic knowledge.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping

import torch
from torch import nn

CUT_DIM = 9
COMPILED_DIM = CUT_DIM * 3  # mean, max, standard deviation across selected meduzot
EPISTEMIC_STATES = ("semantic", "interpretation", "unresolved", "conflict")


def extract_epistemic_cut(outputs: Mapping[str, torch.Tensor]) -> torch.Tensor:
    """Extract a 9D cut from one MeduzahNetwork output dictionary."""
    relation = outputs["relation_scores"]
    route = outputs["route_scores"]
    boundary = outputs["boundary_violation_logit"]
    evidence = outputs["evidence_status_logits"]

    if relation.ndim == 1:
        relation = relation.unsqueeze(0)
    if route.ndim == 1:
        route = route.unsqueeze(0)
    if boundary.ndim == 0:
        boundary = boundary.reshape(1, 1)
    elif boundary.ndim == 1:
        boundary = boundary.unsqueeze(-1)
    if evidence.ndim == 1:
        evidence = evidence.unsqueeze(0)

    relation_cut = torch.topk(relation, k=2, dim=-1).values
    route_cut = torch.topk(route, k=2, dim=-1).values
    boundary_cut = torch.sigmoid(boundary)
    evidence_cut = torch.softmax(evidence, dim=-1)
    cut = torch.cat((relation_cut, route_cut, boundary_cut, evidence_cut), dim=-1)
    return cut


def compile_neural_cuts(cuts: Iterable[torch.Tensor]) -> torch.Tensor:
    """Compile N meduzah cuts into one compact 27D representation.

    Each cut is [batch, 9]. Across meduzot, retain mean, max and population
    standard deviation. Input order is preserved by the caller for provenance;
    aggregation itself is permutation invariant.
    """
    cut_list = list(cuts)
    if not cut_list:
        raise ValueError("At least one meduzah cut is required.")
    normalized = [c.unsqueeze(0) if c.ndim == 1 else c for c in cut_list]
    batch_sizes = {int(c.shape[0]) for c in normalized}
    if len(batch_sizes) != 1:
        raise ValueError("All cuts must have the same batch dimension.")
    if any(c.shape[-1] != CUT_DIM for c in normalized):
        raise ValueError(f"Each cut must have exactly {CUT_DIM} features.")
    stacked = torch.stack(normalized, dim=1)  # [batch, meduzot, 9]
    mean = stacked.mean(dim=1)
    maximum = stacked.max(dim=1).values
    spread = stacked.std(dim=1, unbiased=False)
    return torch.cat((mean, maximum, spread), dim=-1)


class EpistemicSuperMeduzah(nn.Module):
    """Small neural holder for the compiled selected-cut representation."""
    def __init__(self, input_dim: int = COMPILED_DIM, hidden_dim: int = 16,
                 state_count: int = len(EPISTEMIC_STATES)):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.GELU(),
            nn.LayerNorm(hidden_dim),
            nn.Linear(hidden_dim, state_count),
        )

    def forward(self, compiled: torch.Tensor) -> dict[str, torch.Tensor]:
        logits = self.network(compiled)
        return {
            "state_logits": logits,
            "state_probabilities": torch.softmax(logits, dim=-1),
        }


@dataclass
class EpistemicAssembly:
    selected_meduzot: tuple[str, ...]
    model: EpistemicSuperMeduzah

    def forward_from_outputs(
        self, outputs_by_meduzah: Mapping[str, Mapping[str, torch.Tensor]]
    ) -> dict[str, torch.Tensor]:
        missing = [name for name in self.selected_meduzot if name not in outputs_by_meduzah]
        if missing:
            raise KeyError(f"Missing selected meduzah outputs: {missing}")
        cuts = [extract_epistemic_cut(outputs_by_meduzah[name])
                for name in self.selected_meduzot]
        compiled = compile_neural_cuts(cuts)
        result = self.model(compiled)
        result["compiled_representation"] = compiled
        return result
