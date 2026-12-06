"""Task- and meduzah-specific signal weighting for Kraken 0.7.

Weights are engineering parameters, not semantic meanings or truth scores.
The source-boundary signal is deliberately immutable and is never attenuated.
A profile must name every meduzah explicitly; there is no universal fallback.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Iterable

import torch

RELATION_WIDTH = 8
ROUTE_WIDTH = 6
BOUNDARY_WIDTH = 1
EVIDENCE_WIDTH = 4
SLICE_WIDTH = RELATION_WIDTH + ROUTE_WIDTH + BOUNDARY_WIDTH + EVIDENCE_WIDTH


@dataclass(frozen=True)
class SignalWeights:
    relation: float
    route: float
    evidence: float

    def validate(self) -> None:
        for name, value in (
            ("relation", self.relation),
            ("route", self.route),
            ("evidence", self.evidence),
        ):
            if not math.isfinite(value) or value < 0:
                raise ValueError(f"{name} weight must be finite and non-negative")
        if self.relation == self.route == self.evidence == 0:
            raise ValueError("At least one signal weight must be positive")


@dataclass(frozen=True)
class MeduzahWeightProfile:
    profile_id: str
    task_id: str
    node_weights: dict[str, SignalWeights]
    status: str = "experimental_untrained"

    def validate_for(self, node_ids: Iterable[str]) -> None:
        expected = set(node_ids)
        actual = set(self.node_weights)
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        if missing or extra:
            raise ValueError(
                f"Profile {self.profile_id!r} node coverage mismatch; "
                f"missing={missing}, extra={extra}"
            )
        for weights in self.node_weights.values():
            weights.validate()


class ParameterProfileRegistry:
    """Applies explicit per-node weights without changing source boundaries."""

    def __init__(self, profiles: dict[str, MeduzahWeightProfile]):
        self.profiles = profiles

    def apply(self, profile_id: str, slices: list) -> tuple[torch.Tensor, dict]:
        if profile_id not in self.profiles:
            raise KeyError(f"Unknown parameter profile: {profile_id}")
        profile = self.profiles[profile_id]
        node_ids = [item.node_id for item in slices]
        if len(node_ids) != len(set(node_ids)):
            raise ValueError("Duplicate meduzah IDs in slice collection")
        profile.validate_for(node_ids)

        weighted_slices = []
        trace_nodes = []
        for item in slices:
            weights = profile.node_weights[item.node_id]
            fields = item.fields
            relation = fields["relation"] * weights.relation
            route = fields["route"] * weights.route
            boundary = fields["boundary"]  # Hard source-boundary signal: never scaled.
            evidence = fields["evidence"] * weights.evidence
            values = torch.cat([relation, route, boundary, evidence])
            if values.numel() != SLICE_WIDTH:
                raise ValueError(
                    f"{item.node_id}: expected {SLICE_WIDTH} values, got {values.numel()}"
                )
            weighted_slices.append(values)
            trace_nodes.append({
                "node_id": item.node_id,
                "weights": {
                    "relation": weights.relation,
                    "route": weights.route,
                    "evidence": weights.evidence,
                    "boundary": "immutable",
                },
            })

        tensor = torch.stack(weighted_slices, dim=0)
        return tensor, {
            "profile_id": profile.profile_id,
            "task_id": profile.task_id,
            "status": profile.status,
            "node_count": len(node_ids),
            "boundary_policy": "immutable_not_weighted",
            "nodes": trace_nodes,
            "warning": (
                "Weights are untrained engineering parameters. They do not "
                "represent semantic importance, confidence, knowledge, or truth."
            ),
        }


def make_smoke_test_profile(node_ids: Iterable[str]) -> MeduzahWeightProfile:
    """Explicit equal-coefficient profile used only to test tensor plumbing."""
    ids = list(node_ids)
    return MeduzahWeightProfile(
        profile_id="synthetic_smoke_test",
        task_id="tensor_flow_only",
        node_weights={
            node_id: SignalWeights(relation=1.0, route=1.0, evidence=1.0)
            for node_id in ids
        },
        status="synthetic_test_only",
    )
