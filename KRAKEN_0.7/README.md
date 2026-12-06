# KRAKEN 0.7 — Epistemic Layer Prototype

Status: experimental assembly / synthetic demo. This is not a trained epistemic model.

## Design intent
Kraken 0.7 is a small epistemic layer assembled from selected *slices* of existing meduzah processors, not a full-stack aggregation.

For each selected meduzah, the compiler extracts:
- a compact relation signature (8 pooled values);
- a compact route signature (6 pooled values);
- boundary signal (1 value);
- evidence-state signature (4 values).

That produces a 19-value slice per meduzah. The demo uses three meduzot (57 input values) and a dedicated Super-Meduzah neural network. The super-network has its own parameters and outputs a compact epistemic state vector.

## Important limits
- Existing meduzah MLPs are randomly initialized unless trained elsewhere. Their outputs are synthetic activations, not semantic judgments.
- Demo input features are deterministic synthetic tensors.
- The Super-Meduzah is also randomly initialized. Its outputs demonstrate tensor flow and integration only; they do not establish knowledge, truth, understanding, or epistemic competence.
- No training is performed by the demo. Training requires source-grounded examples and labels.

## Run
From repository root:
```bash
pip install -r KRAKEN_0.7/requirements.txt
python -m KRAKEN_0.7.run_demo
```

## Architecture
```mermaid
flowchart TD
  A[Selected Meduzah A] --> C[Slice compiler: 19 values]
  B[Selected Meduzah B] --> D[Slice compiler: 19 values]
  E[Selected Meduzah C] --> F[Slice compiler: 19 values]
  C --> G[57-value compiled tensor]
  D --> G
  F --> G
  G --> H[Super-Meduzah neural network]
  H --> I[Epistemic state vector]
  I --> J[Trace + diagnostics]
```

The compiler preserves the selected outputs separately before concatenation, so each contribution remains inspectable. Later versions should add source IDs, layer IDs, masks, and learned calibration without erasing provenance.

## Neural Bridge (added)
The demo now compiles selected 19-value slices from three meduzot into a tensor shaped `[1, 3, 19]`. A small shared NeuralBridge encodes each slice, computes cross-meduzah messages, learns softmax connection weights, and emits a 16-value bridge vector. The Super-Meduzah receives this vector and produces the prototype epistemic outputs.

Run from repository root:
```bash
pip install -r KRAKEN_0.7/requirements.txt
python KRAKEN_0.7/run_demo.py
```

All weights remain randomly initialized. Connection weights are therefore numerical outputs of an untrained network, not meaningful importance scores. The demo proves only that the proposed tensor path executes when run in a compatible PyTorch environment; it does not demonstrate semantic understanding or epistemic competence.
