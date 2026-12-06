# Kraken 0.7 — Epistemic Layer Prototype

Status: experimental neural-cut assembly with a deterministic source-bounded epistemic guard. The neural assembly remains a synthetic-data demonstration until connected to trained, source-grounded meduzot.

## Purpose

Kraken 0.7 compiles selected outputs from existing Meduzot processors into a compact super-meduzah signal. The signal is auxiliary: it can expose activation patterns and disagreement, but it cannot determine whether a claim is source-defined.

## Selected cuts

For each meduzah processor output, `extract_epistemic_cut` selects:
1. top-2 relation scores;
2. top-2 route scores;
3. boundary-violation probability;
4. four evidence-status probabilities.

These nine values form one cut. The compiler stacks selected cuts and computes mean, maximum, and population standard deviation. The implementation currently concatenates these three summaries into a 27D representation. It supports a variable number of selected meduzot; 3 is the current experiment setting, not a topology limit.

## Neural signal versus epistemic adjudication

The existing MLP (27 → 16 → 4) emits four **prototype signal labels**: semantic, interpretation, unresolved, and conflict. These are synthetic/model-output labels only. They are not the project's epistemic claim classes and must never be reported as adjudicated truth.

The source-bounded guard in `epistemic_guard.py` adjudicates claims using source and boundary checks only. It preserves exactly three claim classes:
- `semantics`
- `interpretation`
- `falsehood`

Missing source or boundary evidence yields an unresolved evidence condition and operational `LOCK`; it is not a fourth claim class. Gate outcomes (`PASS`, `FAIL`, `LOCK`) are separate from epistemic classes.

`runtime_adapter.py` connects the neural assembly to the deterministic guard. It records neural output as a non-authoritative signal, then separately adjudicates each claim and writes an audit trace. Neural confidence cannot promote a claim to semantics or override a boundary failure.

## Recursive structure and relations

The audit guard records convolution lineage at any nesting depth and variable fan-in. It does not impose a fixed number of nodes or layers. Relation types remain distinct: source-validated semantic relations, interpretive relations, neural transport, containment, and convolution lineage. Neural transport is never semantic evidence by itself.

## Synthetic demo

Run from the repository root:

```bash
pip install -r KRAKEN_0.7/requirements.txt
python -m KRAKEN_0.7.demo_synthetic
```

The demo generates synthetic cut-vectors and labels from an explicit toy rule, trains only the super-meduzah, and reports held-out accuracy. This verifies tensor assembly, training, and inference flow only. It does **not** demonstrate semantic understanding, epistemic competence, AGI, or trained meduzah processors.

## Current processor boundary

`MEDUZOT/engine/meduzah_processor.py` initializes separate per-node MLPs with random, untrained weights. A running forward pass is not evidence of semantic understanding. The current 48-record MEDUZOT corpus is a corpus count, not a limit on the architecture.

## Validation sequence

1. Validate source passages and boundary rules for selected meduzot.
2. Freeze and version their checkpoints after source-grounded training.
3. Connect their outputs to the Kraken runtime adapter.
4. Compare the neural signal with mean/max pooling and non-neural baselines.
5. Run ablations and missing-evidence/conflict stress tests.
6. Measure macro-F1, calibration, sensitivity to conflict/missing evidence, repeatability, latency, memory and provenance completeness.

Synthetic results must never be reported as semantic performance.


## Two-part epistemic architecture

The architecture separates the **Fixed Epistemic Layer (FEK)** from the **Renewing Epistemic Layer (REL)**. The FEK is pinned and immutable during a run; the REL observes runtime events and evaluates them under that fixed version. Runtime discoveries can propose a future FEK revision but cannot rewrite the active rules. See [`TWO_PART_EPISTEMIC_ARCHITECTURE.md`](TWO_PART_EPISTEMIC_ARCHITECTURE.md) for the execution order, interfaces, bootstrap boundary and acceptance tests. This is an architecture specification; live subscription to the orchestrator is not yet implemented.
