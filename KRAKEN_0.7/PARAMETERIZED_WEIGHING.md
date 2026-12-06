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

## Neural module boundary

`neural_parameter_weigher.py` adds a PyTorch `ProfileConditionedMeduzahWeigher`. It receives evidence values and a task/domain profile-weight vector as separate inputs, preserves criterion-level states, and emits a profile-conditioned vector plus an explicit weighted diagnostic. The profile is not learned or replaced by a universal vector inside the module.

The neural module is currently untrained. Its vector is an experimental representation, not an epistemic judgment. The deterministic `parameterized_weigher.py` remains the transparent gate for source references, required criteria, the unchanged three-state claim classification, and LOCK / אי-ידיעה. Neural outputs cannot override that gate.

## Current implementation boundary

These modules establish a reproducible contract and a testable neural shape path. They do not yet provide source-grounded training, calibrated weights, or semantic/epistemic competence. Training requires reviewed examples, domain-specific profiles, held-out evaluation, ablations, and drift tests.
