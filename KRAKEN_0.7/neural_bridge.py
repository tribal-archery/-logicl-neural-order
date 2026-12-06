"""Small learned connector between selected meduzah slices."""
from __future__ import annotations
import torch
from torch import nn

class NeuralBridge(nn.Module):
    """Learns cross-meduzah interactions while retaining per-node attribution."""
    def __init__(self, meduzah_count: int, slice_width: int = 19, hidden_dim: int = 24, bridge_dim: int = 16):
        super().__init__()
        self.meduzah_count = meduzah_count
        self.slice_width = slice_width
        self.node_encoder = nn.Sequential(
            nn.Linear(slice_width, hidden_dim), nn.GELU(), nn.LayerNorm(hidden_dim)
        )
        self.message = nn.Sequential(nn.Linear(hidden_dim * 2, hidden_dim), nn.GELU(), nn.Linear(hidden_dim, hidden_dim))
        self.gate = nn.Linear(hidden_dim, 1)
        self.project = nn.Sequential(nn.Linear(hidden_dim, bridge_dim), nn.GELU(), nn.LayerNorm(bridge_dim))

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        # x: [batch, meduzah_count, slice_width]
        if x.ndim != 3 or x.shape[1:] != (self.meduzah_count, self.slice_width):
            raise ValueError(f"Expected [batch,{self.meduzah_count},{self.slice_width}], got {tuple(x.shape)}")
        h = self.node_encoder(x)
        pooled = h.mean(dim=1, keepdim=True).expand_as(h)
        messages = self.message(torch.cat([h, pooled], dim=-1))
        gates = torch.softmax(self.gate(messages).squeeze(-1), dim=1)
        integrated = (messages * gates.unsqueeze(-1)).sum(dim=1)
        return {"bridge_vector": self.project(integrated), "connection_weights": gates, "node_states": h}
