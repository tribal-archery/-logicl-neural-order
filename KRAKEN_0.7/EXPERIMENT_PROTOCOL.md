# Kraken 0.7 — Experiment Protocol

## Question

Can selected neural cuts from several Meduzot be compiled into a compact auxiliary signal, while a separate deterministic guard adjudicates claims against source boundaries?

## Prototype boundary

- Use selected processor outputs, not all hidden layers or parameters.
- Keep each per-meduzah processor independent.
- Do not train or mutate source processors in the initial assembly experiment.
- Train only the small super-meduzah on synthetic data first.
- Treat synthetic outputs as pipeline validation, not semantic evidence.
- Do not treat the current 48-record corpus as a maximum node count or architecture limit.

## Compilation

Each selected meduzah contributes 9 features:
- top two relation activations;
- top two route activations;
- boundary-violation probability;
- four evidence-status probabilities.

Across selected meduzot, compile mean, maximum and population standard deviation. The current 3-meduzah experiment produces 27 values. The aggregation must remain valid for variable meduzah counts.

## Epistemic separation

The neural super-meduzah emits auxiliary prototype scores only. The deterministic guard is responsible for claim adjudication.

Claim classes are exactly:
- `semantics`
- `interpretation`
- `falsehood`

Missing source/boundary evidence is an unresolved evidence condition and results in operational `LOCK`, not a fourth claim class. `PASS`, `FAIL`, and `LOCK` are gate outcomes, not claim classes.

Neural transport, containment, and convolution lineage must not be treated as semantic relations. A semantic relation requires source validation.

## Experimental stages

A. Synthetic smoke test: validate tensor shapes, gradients, training and inference.
B. Guard tests: verify source-backed claims, inference classification, contradiction handling, missing-evidence lock, relation typing and recursive lineage.
C. Real processor connection: pass outputs from selected frozen MeduzahNetwork instances through the runtime adapter.
D. Grounded dataset: define evidence-backed targets from exact source passages; preserve source IDs, boundaries and human review.
E. Ablation: compare mean-only, mean+max, and mean+max+spread; remove each feature family.
F. Frame-retention stress: paraphrase, omit evidence, inject conflicting meduzah outputs, and test nested convolutions at varying depths and fan-in.

## Required metrics

- held-out macro-F1 and confusion matrix on a source-grounded set;
- calibration (Brier score / expected calibration error) for neural signals only;
- sensitivity to conflict and missing evidence;
- false semantic-promotion rate;
- boundary-violation detection rate;
- repeatability across seeds;
- parameter count, latency, memory footprint;
- ablation deltas;
- provenance and lineage completeness.

## Non-claims

A successful synthetic smoke test proves only that the neural assembly path can be trained and run. Passing deterministic guard unit tests proves only that the tested rules behave as specified. Neither proves semantic understanding, epistemic validity on real sources, cognitive depth, or AGI.
