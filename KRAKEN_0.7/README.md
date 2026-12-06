# Kraken 0.7 — Epistemic Layer Prototype

Status: experimental assembly / synthetic-data demonstration.

## Purpose
Kraken 0.7 tests whether a *small, selected set of neural cuts* from the existing Meduzot processors can be compiled into a compact epistemic representation. It does not ingest every layer or every parameter. It is deliberately a small super-meduzah whose job is to hold the combined signal.

## Selected cuts
For each meduzah processor output, `extract_epistemic_cut` selects:
1. top-2 relation scores;
2. top-2 route scores;
3. boundary-violation probability;
4. four evidence-status probabilities.

These nine values are the cut. The compiler stacks cuts from the selected meduzot and computes mean, maximum, and standard deviation across meduzot (27 values total). This retains a compact summary of agreement, strongest activation, and dispersion without flattening all internal weights.

## Super-meduzah
A small MLP (27 → 16 → 4) maps the compiled representation to four prototype states:
- semantic
- interpretation
- unresolved
- conflict

The labels are experimental output classes, not claims about truth. They must later be replaced or calibrated with source-grounded labels defined by the project.

## Synthetic demo
Run from the repository root:

```bash
pip install -r KRAKEN_0.7/requirements.txt
python -m KRAKEN_0.7.demo_synthetic
```

The demo generates synthetic cut-vectors and labels from an explicit toy rule, trains only the super-meduzah, then reports held-out accuracy and a sample output. This verifies tensor assembly, training, and inference flow only. It does **not** demonstrate semantic understanding, epistemic competence, AGI, or trained meduzah processors.

## Integration
The `from_meduzah_outputs` adapter accepts output dictionaries produced by `MEDUZOT/engine/meduzah_processor.py`. Existing per-meduzah networks remain independent; Kraken does not rewrite their weights.

## Next validation
1. Connect three selected, source-grounded meduzot.
2. Freeze and version their checkpoints.
3. Define evidence-backed targets with project owners.
4. Compare the super-meduzah with mean/max pooling and a non-neural baseline.
5. Run ablations: remove each cut family separately.
6. Test frame-retention by injecting paraphrases, missing evidence, and conflicting inputs.

Synthetic results must never be reported as semantic performance.
