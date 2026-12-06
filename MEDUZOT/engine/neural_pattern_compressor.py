"""Vector-quantized storage for internally generated meduzah activity.

This module compresses processor activity traces, not query strings or logs.
It is an experimental scaffold: the codebook is randomly initialized until
trained on genuine activation traces produced by meduzah processors.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any
import json

import torch
from torch import nn


@dataclass
class GeneratedNeuralPattern:
    meduzah_id: str
    processor_version: str
    task_context: str
    activations: torch.Tensor  # [sequence_length, feature_dim]
    stage_names: tuple[str, ...] = ()
    provenance: dict[str, Any] | None = None

    def validate(self) -> None:
        if self.activations.ndim != 2:
            raise ValueError("activations must have shape [sequence_length, feature_dim]")
        if self.activations.shape[0] < 1 or self.activations.shape[1] < 1:
            raise ValueError("activation sequence and feature dimensions must be non-empty")
        if not torch.isfinite(self.activations).all():
            raise ValueError("activations must be finite")


@dataclass
class CompressedNeuralPattern:
    meduzah_id: str
    processor_version: str
    task_context: str
    sequence_length: int
    feature_dim: int
    code_indices: torch.Tensor
    stage_names: tuple[str, ...]
    provenance: dict[str, Any] | None
    compressor_version: str = "vq-v1"

    def to_metadata(self) -> dict[str, Any]:
        data = asdict(self)
        data["code_indices"] = self.code_indices.tolist()
        return data


class VectorQuantizedPatternCompressor(nn.Module):
    """Compress each internal activation vector to a learned codebook index."""

    def __init__(self, feature_dim: int, codebook_size: int = 256):
        super().__init__()
        if feature_dim < 1 or codebook_size < 2:
            raise ValueError("feature_dim must be positive and codebook_size >= 2")
        self.feature_dim = feature_dim
        self.codebook_size = codebook_size
        self.codebook = nn.Embedding(codebook_size, feature_dim)
        nn.init.uniform_(self.codebook.weight, -0.05, 0.05)

    def encode(self, pattern: GeneratedNeuralPattern) -> CompressedNeuralPattern:
        pattern.validate()
        if pattern.activations.shape[1] != self.feature_dim:
            raise ValueError("activation feature dimension does not match compressor")
        x = pattern.activations
        # Nearest codebook vector for every internally generated time-step.
        distances = (
            x.pow(2).sum(dim=1, keepdim=True)
            - 2 * x @ self.codebook.weight.t()
            + self.codebook.weight.pow(2).sum(dim=1).unsqueeze(0)
        )
        indices = distances.argmin(dim=1)
        return CompressedNeuralPattern(
            meduzah_id=pattern.meduzah_id,
            processor_version=pattern.processor_version,
            task_context=pattern.task_context,
            sequence_length=int(x.shape[0]),
            feature_dim=int(x.shape[1]),
            code_indices=indices.detach().cpu(),
            stage_names=pattern.stage_names,
            provenance=pattern.provenance,
        )

    def decode(self, packed: CompressedNeuralPattern) -> GeneratedNeuralPattern:
        if packed.feature_dim != self.feature_dim:
            raise ValueError("compressed pattern feature dimension mismatch")
        indices = packed.code_indices.to(self.codebook.weight.device, dtype=torch.long)
        if indices.numel() != packed.sequence_length:
            raise ValueError("stored sequence length does not match code count")
        reconstructed = self.codebook(indices)
        return GeneratedNeuralPattern(
            meduzah_id=packed.meduzah_id,
            processor_version=packed.processor_version,
            task_context=packed.task_context,
            activations=reconstructed,
            stage_names=packed.stage_names,
            provenance=packed.provenance,
        )

    @staticmethod
    def reconstruction_error(
        original: GeneratedNeuralPattern, reconstructed: GeneratedNeuralPattern
    ) -> float:
        if original.activations.shape != reconstructed.activations.shape:
            raise ValueError("cannot compare patterns with different shapes")
        return float(torch.mean((original.activations - reconstructed.activations) ** 2).item())


def pattern_from_processor_trace(
    meduzah_id: str,
    processor_version: str,
    task_context: str,
    hidden_states: list[torch.Tensor],
    stage_names: tuple[str, ...] = (),
    provenance: dict[str, Any] | None = None,
) -> GeneratedNeuralPattern:
    """Build a pattern from ordered internal states emitted by a processor.

    Each state must be a 1-D activation vector of the same width. This function
    intentionally accepts hidden states, not query text or query embeddings.
    """
    if not hidden_states:
        raise ValueError("at least one internal processor state is required")
    states = [state.detach().reshape(-1) for state in hidden_states]
    widths = {int(state.numel()) for state in states}
    if len(widths) != 1:
        raise ValueError("all processor states must have the same feature width")
    return GeneratedNeuralPattern(
        meduzah_id=meduzah_id,
        processor_version=processor_version,
        task_context=task_context,
        activations=torch.stack(states),
        stage_names=stage_names,
        provenance=provenance,
    )


def save_pattern(
    packed: CompressedNeuralPattern,
    tensor_path: str,
    metadata_path: str,
) -> None:
    """Persist code indices and metadata separately for auditability."""
    torch.save(packed.code_indices.cpu(), tensor_path)
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(packed.to_metadata(), f, ensure_ascii=False, indent=2)


def load_pattern(tensor_path: str, metadata_path: str) -> CompressedNeuralPattern:
    with open(metadata_path, encoding="utf-8") as f:
        meta = json.load(f)
    indices = torch.load(tensor_path, map_location="cpu", weights_only=True)
    return CompressedNeuralPattern(
        meduzah_id=meta["meduzah_id"],
        processor_version=meta["processor_version"],
        task_context=meta["task_context"],
        sequence_length=meta["sequence_length"],
        feature_dim=meta["feature_dim"],
        code_indices=indices,
        stage_names=tuple(meta.get("stage_names", ())),
        provenance=meta.get("provenance"),
        compressor_version=meta.get("compressor_version", "vq-v1"),
    )
