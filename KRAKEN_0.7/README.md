# KRAKEN 0.7 — Global Integration Prototype

Status: wired synthetic smoke-test path; untrained architecture scaffold.

## Current execution path

The demo now runs every registered meduzah (48) through the existing processor registry, compiles one 19-value slice per node, and passes the complete tensor to the shared Global Cortex.

```text
48 independent Meduzah MLPs
        │
        ▼
19-value slice compiler per node
        │
        ▼
Tensor [batch, 48, 19] — 912 values per sample
        │
        ▼
KrakenGlobalCortex
  • node identity embeddings
  • shared 2-layer Transformer encoder
  • one global aggregation token
        │
        ├── claim-state logits: 3 outputs
        ├── knowledge-status logits: 2 outputs (separate axis)
        ├── routing scores: one per node / stream
        └── integration-health diagnostic
```

## Run

From repository root:

```bash
pip install -r KRAKEN_0.7/requirements.txt
python KRAKEN_0.7/run_demo.py
python -m unittest discover -s KRAKEN_0.7 -p "test_*.py"
```

The demo writes `KRAKEN_0.7/demo_output.json`.

## Cross-system boundary

The Global Cortex accepts typed 32-dimensional streams for:
- logic
- analytics
- memory
- planning
- perception
- language
- epistemic processing

These are currently interface points only. Their producing systems are not implemented or connected in this repository path. The current demo therefore integrates all 48 registered meduzot, not the complete AI stack.

## Interpretation and source boundary

- All per-meduzah and Global Cortex weights are randomly initialized.
- Inputs are synthetic feature vectors.
- The demo verifies shape, execution flow, and finite numerical outputs only.
- The three claim-state outputs correspond to סמנטיקה / פרשנות / שקר.
- ידיעה / אי־ידיעה is a separate two-value axis, not a fourth judgment state.
- `integration_health` is an uncalibrated diagnostic, not confidence or truth.
- Neural outputs never override deterministic source-boundary validation.
- No semantic competence, understanding, truth detection, or epistemic competence is established until source-grounded training, held-out evaluation, and calibration are completed.


## Parameter-dependent weighing — first implementation step

[Parameterized weighing contract](PARAMETERIZED_WEIGHING.md) and `parameterized_weigher.py` add a deterministic, inspectable reference mechanism for domain/task-specific parameter profiles. There is deliberately no universal weight vector. The source-boundary auditor supplies the three-state claim classification unchanged; the weigher reports a separate knowledge/unknown axis and returns LOCK when required evidence or source anchoring is missing.

This is not a trained neural weighing model. Its profile-relative diagnostic is not truth or calibrated confidence. It establishes a testable contract for the next learned component while keeping source validation outside neural override.

Run the Kraken 0.7 tests:

```bash
python -m pytest KRAKEN_0.7 -q
```

The profile-conditioned neural module is implemented in `neural_parameter_weigher.py`. It consumes an explicit task/domain weight vector; its learned representation remains untrained until source-grounded training and evaluation are completed.

## Task-specific parameter profiles

`parameter_profiles.py` adds explicit per-meduzah signal coefficients selected by task profile. There is no universal fallback: every selected profile must name exactly the meduzot being processed. The source-boundary signal remains immutable and is never attenuated. The demo uses only an explicitly labelled synthetic smoke-test profile; these coefficients are not trained or semantic judgments.

Run the focused profile tests with:

```bash
python -m unittest discover -s KRAKEN_0.7 -p "test_*.py"
```

See `KRAKEN_0.7/PARAMETER_PROFILES.md` for the contract and open validation requirements.
