# Kraken 0.7 — Assembly specification

## Why compile slices?
The epistemic layer should not consume every activation from every upstream layer. It should receive only selected signals that can contribute to a compact epistemic holding state. This keeps the prototype small and makes each contribution inspectable.

## Initial slice contract (per meduzah)
| Signal | Source head | Width | Meaning at this stage |
|---|---|---:|---|
| relation signature | relation_scores | 8 | pooled activation signature; not a decoded relation |
| route signature | route_scores | 6 | pooled activation signature; not a decoded route |
| boundary signal | boundary_violation_logit | 1 | sigmoid activation |
| evidence signature | evidence_status_logits | 4 | softmax activation; not calibrated evidence |

Total: 19 values per meduzah. Three meduzot produce 57 values.

## Super-Meduzah
A dedicated MLP maps the compiled vector through a 32-unit hidden layer and a 16-unit latent representation. It emits:
- an 8-dimensional epistemic vector;
- 4 state logits;
- one bounded integration-weight scalar.

The term "integration weight" names a prototype output, not a validated epistemic confidence score.

## Next validation gates
1. Replace synthetic inputs with source-grounded feature extraction.
2. Train individual meduzot on reviewed labels.
3. Define targets for epistemic states and integration weight.
4. Compare against ablations: no relation slice, no route slice, no boundary slice, no evidence slice.
5. Test stability under shuffled meduzot, missing slices, contradictory labels, and source changes.
6. Only then evaluate whether the layer preserves epistemic distinctions.
