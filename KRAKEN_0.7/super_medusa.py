"""Small independent neural network that holds the compiled epistemic slice."""
from __future__ import annotations
import torch
from torch import nn

class SuperMedusa(nn.Module):
    def __init__(self, input_dim: int, hidden_dim: int = 32, latent_dim: int = 16):
        super().__init__()
        self.input_dim = input_dim
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, hidden_dim), nn.GELU(), nn.LayerNorm(hidden_dim),
            nn.Linear(hidden_dim, latent_dim), nn.GELU(), nn.LayerNorm(latent_dim),
        )
        self.epistemic_projection = nn.Linear(latent_dim, 8)
        self.state_head = nn.Linear(latent_dim, 4)
        self.weight_head = nn.Linear(latent_dim, 1)

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        if x.shape[-1] != self.input_dim:
            raise ValueError(f"Expected {self.input_dim} inputs, got {x.shape[-1]}")
        z = self.encoder(x)
        return {
            "epistemic_vector": self.epistemic_projection(z),
            "state_logits": self.state_head(z),
            "integration_weight": torch.sigmoid(self.weight_head(z)),
            "latent": z,
        }
