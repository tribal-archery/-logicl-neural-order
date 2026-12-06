# Kraken 0.7 — Experiment Protocol

## Question
Can selected neural cuts from several Meduzot be compiled into a compact representation that a small super-meduzah can use to produce a stable, distinguishable epistemic-state signal?

## Prototype boundary
- Use selected outputs, not all hidden layers or all parameters.
- Keep the 48 per-meduzah processors independent.
- Do not train or mutate those processors in this experiment.
- Train only the small super-meduzah on synthetic data first.
- Treat synthetic outputs as pipeline validation, not semantic evidence.

## Compilation
Each selected meduzah contributes 9 features:
- top two relation activations;
- top two route activations;
- boundary-violation probability;
- four evidence-status probabilities.

Across selected meduzot, compile mean, maximum and population standard deviation: 27 values. Mean captures shared signal; max preserves a strong local activation; standard deviation preserves disagreement/dispersion.

## Experimental stages
A. Synthetic smoke test: validate tensor shapes, gradients, training and inference.
B. Real processor connection: pass outputs from three frozen MeduzahNetwork instances through the adapter.
C. Grounded dataset: define labels from project source examples; preserve source IDs and human review.
D. Ablation: compare mean-only, mean+max, and mean+max+spread; remove each feature family.
E. Frame-retention stress: paraphrase, omit evidence, and inject conflicting meduzah outputs; measure state stability and traceability.

## Required metrics
- held-out macro-F1 and confusion matrix on a source-grounded set;
- calibration (Brier score / expected calibration error);
- sensitivity to conflict and missing evidence;
- repeatability across seeds;
- parameter count, latency, memory footprint;
- ablation deltas.

## Non-claims
A successful synthetic smoke test proves only that the neural assembly path can be trained and run. It does not prove semantic understanding, epistemic validity, cognitive depth, or AGI.
