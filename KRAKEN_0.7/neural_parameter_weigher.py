"""Profile-conditioned neural weighing for Kraken 0.7.

The task/domain profile is an explicit input. The network does not invent a
universal weight vector and does not classify source claims. Its learned
representation is an untrained neural feature unless trained and evaluated
on reviewed, source-grounded examples.
"""
from __future__ import annotations

import torch
from torch import nn


class ProfileConditionedMeduzahWeigher(nn.Module):
    """Encode evidence under an externally supplied, task-specific profile."""

    def __init__(
        self,
        criteria_count: int,
        hidden_dim: int = 32,
        latent_dim: int = 16,
    ) -> None:
        super().__init__()
        if criteria_count < 1:
            raise ValueError("criteria_count must be positive")
        self.criteria_count = criteria_count
        self.criterion_encoder = nn.Sequential(
            nn.Linear(2, hidden_dim),
            nn.GELU(),
            nn.LayerNorm(hidden_dim),
        )
        self.criterion_identity = nn.Embedding(criteria_count, hidden_dim)
        self.profile_encoder = nn.Sequential(
            nn.Linear(criteria_count, hidden_dim),
            nn.GELU(),
            nn.LayerNorm(hidden_dim),
        )
        self.fusion = nn.Sequential(
            nn.Linear(hidden_dim * 2, hidden_dim),
            nn.GELU(),
            nn.LayerNorm(hidden_dim),
            nn.Linear(hidden_dim, latent_dim),
        )

    def forward(
        self,
        evidence_values: torch.Tensor,
        profile_weights: torch.Tensor,
        criterion_mask: torch.Tensor | None = None,
    ) -> dict[str, torch.Tensor]:
        if evidence_values.ndim != 2:
            raise ValueError("evidence_values must have shape [batch, criteria]")
        if evidence_values.shape[1] != self.criteria_count:
            raise ValueError(
                f"Expected {self.criteria_count} criteria, got {evidence_values.shape[1]}"
            )
        if profile_weights.ndim == 1:
            profile_weights = profile_weights.unsqueeze(0).expand(
                evidence_values.shape[0], -1
            )
        if profile_weights.shape != evidence_values.shape:
            raise ValueError("profile_weights must match evidence_values shape")
        if not torch.isfinite(evidence_values).all():
            raise ValueError("evidence_values must be finite")
        if not torch.isfinite(profile_weights).all():
            raise ValueError("profile_weights must be finite")
        if torch.any(evidence_values < 0) or torch.any(evidence_values > 1):
            raise ValueError("evidence_values must be in [0, 1]")
        if torch.any(profile_weights < 0):
            raise ValueError("profile_weights must be non-negative")

        if criterion_mask is None:
            criterion_mask = torch.ones_like(evidence_values, dtype=torch.bool)
        if criterion_mask.shape != evidence_values.shape:
            raise ValueError("criterion_mask must match evidence_values shape")
        masked_weights = profile_weights * criterion_mask.to(profile_weights.dtype)
        weight_sums = masked_weights.sum(dim=1, keepdim=True)
        if torch.any(weight_sums <= 0):
            raise ValueError("each sample needs at least one active positive profile weight")
        normalized_weights = masked_weights / weight_sums

        paired = torch.stack([evidence_values, normalized_weights], dim=-1)
        ids = torch.arange(self.criteria_count, device=evidence_values.device)
        criterion_states = (
            self.criterion_encoder(paired)
            + self.criterion_identity(ids).unsqueeze(0)
        )
        weighted_states = (
            criterion_states * normalized_weights.unsqueeze(-1)
        ).sum(dim=1)
        profile_context = self.profile_encoder(normalized_weights)
        weighing_vector = self.fusion(
            torch.cat([weighted_states, profile_context], dim=-1)
        )
        weighted_diagnostic = (
            evidence_values * normalized_weights
        ).sum(dim=1, keepdim=True)

        return {
            "weighing_vector": weighing_vector,
            "criterion_states": criterion_states,
            "normalized_profile_weights": normalized_weights,
            "weighted_diagnostic": weighted_diagnostic,
        }
