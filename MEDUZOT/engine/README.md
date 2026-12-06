# Neural processor layer — prototype scaffold

## What this adds
- One separately parameterized neural network instance for every meduzah node in the corpus index.
- A common runtime implementation, with per-node model instances and independent weights.
- A neural routing component is specified in the registry for later integration.
- CPU is the baseline execution processor; CUDA is selected automatically when available.

## What it does not claim
The models are **untrained**. Their initial weights are random. They do not yet understand Hebrew, interpret sources, or produce valid semantic judgments. A running forward pass is not evidence of semantic understanding.

## Per-node allocation
Each node receives an independent MLP with:
- Input: 256-dimensional feature vector.
- Hidden layers: 128 and 64 units, GELU and LayerNorm.
- Output heads: relation scores, routing scores, boundary-violation logit, evidence-status logits.

The feature encoder must later be connected to a Hebrew text encoder and source-grounded feature extraction. The relation and boundary labels must be created from validated source passages.

## Runtime
Requires Python 3.10+ and PyTorch. From the repository root:

```bash
pip install torch
python MEDUZOT/engine/meduzah_processor.py
```

The script initializes 48 independent, untrained model instances. It does not train them.

## Training gates
1. Verify every node against primary-source passages.
2. Create labeled examples for definitions, context, relations, exclusions and uncertainty.
3. Train each node processor and the router; retain source provenance for every label.
4. Evaluate on held-out contexts and adversarial ambiguity tests.
5. Only then publish trained checkpoints and benchmark results.
