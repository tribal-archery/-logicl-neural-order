# Kraken 0.7 — Parameterized Weighing Contract

## Purpose

This module introduces a transparent reference implementation for parameter-dependent weighing. It does not replace the 48 Meduzah processors or the Global Cortex. It supplies an explicit, inspectable profile contract that can later be used to create reviewed training targets for a learned weighing component.

## Non-negotiable separation

1. The source-boundary auditor supplies the claim state: סמנטיקה / פרשנות / שקר.
2. The weighing module does not reclassify that claim state.
3. Each task/domain supplies its own parameter profile. There is no universal weight vector.
4. Missing required evidence or an unresolved source boundary produces LOCK / אי-ידיעה.
5. The weighted diagnostic is a profile-relative comparison aid, not truth, certainty, or calibrated confidence.
6. Source references remain explicit metadata and are not compressed into neural activations.

## Input contract

- claim_id
- claim_state: exactly one of סמנטיקה / פרשנות / שקר, assigned upstream
- source_boundary_status: valid / contradicted / unresolved, supplied by source audit
- evidence: named criteria with values in [0,1]
- source_refs: stable source locators

A ParameterProfile contains profile_id, domain_id, criterion weights, required criteria, and a minimum evidence-coverage requirement. The profile is chosen for the task; the module does not guess or synthesize it.

## Output contract

- unchanged claim_state
- separate knowledge_status: ידיעה / אי-ידיעה
- gate_status: PASS / LOCK
- profile-relative weighted diagnostic and per-criterion contributions
- missing criteria and source references
- an explicit explanation

PASS is an operational completeness result, not a declaration that a claim is true. LOCK is a stop outcome, not a fourth claim state.

## Current implementation boundary

This is deterministic Python scaffolding. It is not a trained neural weighing network. It gives Kraken 0.7 a reproducible, testable parameter-profile contract before learned weights are introduced. Neural training must use reviewed, source-grounded examples and must remain subordinate to the source-boundary gate.
