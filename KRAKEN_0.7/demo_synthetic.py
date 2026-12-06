"""Synthetic smoke experiment. It validates assembly/training mechanics only."""
from __future__ import annotations

import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from .epistemic_assembly import (
    COMPILED_DIM, EPISTEMIC_STATES, EpistemicSuperMeduzah,
    compile_neural_cuts,
)


def toy_labels(x: torch.Tensor) -> torch.Tensor:
    """Transparent synthetic rule; not a model of real epistemic states."""
    boundary = x[:, 4]
    evidence_uncertainty = x[:, 5:9].max(dim=1).values
    disagreement = x[:, 18:27].mean(dim=1)
    labels = torch.full((x.shape[0],), 2, dtype=torch.long)  # unresolved default
    labels[(boundary < 0.35) & (evidence_uncertainty > 0.55)] = 0
    labels[(boundary >= 0.65) & (disagreement > 0.25)] = 3
    labels[(boundary < 0.35) & (evidence_uncertainty <= 0.55)] = 1
    return labels


def main() -> None:
    torch.manual_seed(180)
    n = 2400
    # Three synthetic meduzah cuts, each with nine selected signals.
    cuts = [torch.randn(n, 9) for _ in range(3)]
    # Put a probability-like boundary/evidence signal into the toy feature slots.
    for cut in cuts:
        cut[:, 4] = torch.rand(n)
        cut[:, 5:9] = torch.softmax(torch.randn(n, 4), dim=-1)
    x = compile_neural_cuts(cuts)
    y = toy_labels(x)

    permutation = torch.randperm(n)
    train_idx, test_idx = permutation[:2000], permutation[2000:]
    train = TensorDataset(x[train_idx], y[train_idx])
    loader = DataLoader(train, batch_size=64, shuffle=True)

    model = EpistemicSuperMeduzah()
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-3)
    loss_fn = nn.CrossEntropyLoss()

    for epoch in range(18):
        model.train()
        for features, labels in loader:
            optimizer.zero_grad()
            logits = model(features)["state_logits"]
            loss = loss_fn(logits, labels)
            loss.backward()
            optimizer.step()

    model.eval()
    with torch.no_grad():
        logits = model(x[test_idx])["state_logits"]
        accuracy = (logits.argmax(dim=-1) == y[test_idx]).float().mean().item()
        sample = model(x[:1])["state_probabilities"][0].tolist()

    print("Kraken 0.7 synthetic assembly smoke test")
    print(f"selected cuts: 3 x 9D -> compiled representation: {COMPILED_DIM}D")
    print(f"super-meduzah parameters: {sum(p.numel() for p in model.parameters())}")
    print(f"held-out accuracy on toy rule: {accuracy:.3f}")
    print("sample state probabilities:")
    for name, probability in zip(EPISTEMIC_STATES, sample):
        print(f"  {name}: {probability:.4f}")
    print("WARNING: synthetic labels and inputs; no semantic or epistemic claim.")


if __name__ == "__main__":
    main()
