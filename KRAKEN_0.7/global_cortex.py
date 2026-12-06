"""Kraken global integration network.

Consumes all 48 meduzah slices plus optional typed outputs from non-semantic
subsystems. This is an untrained architecture scaffold, not an AI brain.
"""
from __future__ import annotations

from typing import Optional
import torch
from torch import nn

MEDUZAH_COUNT = 48
SLICE_WIDTH = 19
MODEL_DIM = 32
SYSTEM_CHANNELS = {
    "logic": 0,
    "analytics": 1,
    "memory": 2,
    "planning": 3,
    "perception": 4,
    "language": 5,
    "epistemic": 6,
}


class KrakenGlobalCortex(nn.Module):
    """Small shared integration backbone across all meduzot and system streams.

    Required:
      meduzah_slices: [batch, 48, 19]
    Optional:
      system_tokens: [batch, streams, 32], outputs from separately implemented
        non-semantic subsystems, already projected to MODEL_DIM.
      system_type_ids: [batch, streams], values 0..6 according to SYSTEM_CHANNELS.
      meduzah_mask/system_mask: True means present; False means absent.
    """

    def __init__(
        self,
        meduzah_count: int = MEDUZAH_COUNT,
        slice_width: int = SLICE_WIDTH,
        model_dim: int = MODEL_DIM,
        system_channel_count: int = len(SYSTEM_CHANNELS),
        layers: int = 2,
        heads: int = 4,
        dropout: float = 0.1,
    ):
        super().__init__()
        if model_dim % heads:
            raise ValueError("model_dim must be divisible by heads")
        self.meduzah_count = meduzah_count
        self.slice_width = slice_width
        self.model_dim = model_dim
        self.node_encoder = nn.Sequential(
            nn.Linear(slice_width, model_dim),
            nn.GELU(),
            nn.LayerNorm(model_dim),
        )
        self.node_identity = nn.Embedding(meduzah_count, model_dim)
        self.system_type = nn.Embedding(system_channel_count, model_dim)
        self.global_token = nn.Parameter(torch.zeros(1, 1, model_dim))
        layer = nn.TransformerEncoderLayer(
            d_model=model_dim,
            nhead=heads,
            dim_feedforward=model_dim * 2,
            dropout=dropout,
            activation="gelu",
            batch_first=True,
            norm_first=True,
        )
        self.integrator = nn.TransformerEncoder(layer, num_layers=layers)
        self.final_norm = nn.LayerNorm(model_dim)

        # Project claims into the project's three permitted judgment states.
        self.claim_state_head = nn.Linear(model_dim, 3)
        # Knowledge/unknown is a separate axis, not a fourth judgment state.
        self.knowledge_status_head = nn.Linear(model_dim, 2)
        self.integration_health_head = nn.Linear(model_dim, 1)
        self.routing_head = nn.Linear(model_dim, 1)

    def forward(
        self,
        meduzah_slices: torch.Tensor,
        system_tokens: Optional[torch.Tensor] = None,
        system_type_ids: Optional[torch.Tensor] = None,
        meduzah_mask: Optional[torch.Tensor] = None,
        system_mask: Optional[torch.Tensor] = None,
    ) -> dict[str, torch.Tensor]:
        if meduzah_slices.ndim != 3 or meduzah_slices.shape[1:] != (
            self.meduzah_count, self.slice_width
        ):
            raise ValueError(
                f"Expected [batch,{self.meduzah_count},{self.slice_width}], "
                f"got {tuple(meduzah_slices.shape)}"
            )
        batch = meduzah_slices.shape[0]
        device = meduzah_slices.device

        ids = torch.arange(self.meduzah_count, device=device)
        nodes = self.node_encoder(meduzah_slices) + self.node_identity(ids)[None, :, :]
        present = []
        key_padding = []

        if meduzah_mask is None:
            meduzah_mask = torch.ones(batch, self.meduzah_count, dtype=torch.bool, device=device)
        if meduzah_mask.shape != (batch, self.meduzah_count):
            raise ValueError("meduzah_mask must have shape [batch,48]")
        present.append(nodes)
        key_padding.append(~meduzah_mask.bool())

        if system_tokens is not None:
            if system_tokens.ndim != 3 or system_tokens.shape[0] != batch or system_tokens.shape[2] != self.model_dim:
                raise ValueError(f"system_tokens must have shape [batch,streams,{self.model_dim}]")
            if system_type_ids is None or system_type_ids.shape != system_tokens.shape[:2]:
                raise ValueError("system_type_ids matching [batch,streams] are required with system_tokens")
            if torch.any(system_type_ids < 0) or torch.any(system_type_ids >= self.system_type.num_embeddings):
                raise ValueError("system_type_ids contains an unknown channel id")
            typed = system_tokens + self.system_type(system_type_ids.long())
            if system_mask is None:
                system_mask = torch.ones(system_tokens.shape[:2], dtype=torch.bool, device=device)
            if system_mask.shape != system_tokens.shape[:2]:
                raise ValueError("system_mask must match [batch,streams]")
            present.append(typed)
            key_padding.append(~system_mask.bool())
        elif system_type_ids is not None or system_mask is not None:
            raise ValueError("system_type_ids/system_mask cannot be supplied without system_tokens")

        tokens = torch.cat(present, dim=1)
        padding_mask = torch.cat(key_padding, dim=1)
        global_token = self.global_token.expand(batch, -1, -1)
        sequence = torch.cat([global_token, tokens], dim=1)
        global_padding = torch.zeros(batch, 1, dtype=torch.bool, device=device)
        padding_mask = torch.cat([global_padding, padding_mask], dim=1)

        encoded = self.integrator(sequence, src_key_padding_mask=padding_mask)
        global_state = self.final_norm(encoded[:, 0])
        node_states = encoded[:, 1:1 + self.meduzah_count]
        system_states = encoded[:, 1 + self.meduzah_count:]

        route_scores = self.routing_head(encoded[:, 1:]).squeeze(-1)
        return {
            "global_state": global_state,
            "node_states": node_states,
            "system_states": system_states,
            "claim_state_logits": self.claim_state_head(global_state),
            "knowledge_status_logits": self.knowledge_status_head(global_state),
            "integration_health": torch.sigmoid(self.integration_health_head(global_state)),
            "routing_scores": route_scores,
            "non_semantic_streams_present": torch.tensor(
                system_tokens is not None, device=device
            ),
        }
