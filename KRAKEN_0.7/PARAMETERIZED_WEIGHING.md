# Kraken 0.7 — Parameter-dependent Meduzah Weighing

## Purpose

This specification describes the task-specific weighting path already represented by `parameter_profiles.py`. It applies explicit coefficients to selected signal groups within each meduzah slice before the 48-node tensor enters the Global Cortex.

It does not introduce one universal weighting rule. A profile is selected for a task and must name exactly the meduzah nodes being processed.

## Per-meduzah signal contract

Each meduzah contributes a 19-value slice:

| Signal group | Width | Profile treatment |
|---|---:|---|
| Relation signature | 8 | multiplied by that meduzah's relation coefficient |
| Route signature | 6 | multiplied by that meduzah's route coefficient |
| Boundary signal | 1 | immutable; never scaled |
| Evidence signature | 4 | multiplied by that meduzah's evidence coefficient |

The boundary signal is a hard source constraint, not a preference. It cannot be reduced by a profile or learned weight.

## Runtime sequence

1. Each registered meduzah produces its own neural output.
2. `EpistemicSliceCompiler` compiles the selected signals into 19 values.
3. The caller selects a named task profile.
4. `ParameterProfileRegistry` validates exact node coverage and finite, non-negative coefficients.
5. Relation, route and evidence signals are weighted per node; the boundary signal passes through unchanged.
6. The weighted tensor enters `KrakenGlobalCortex`.
7. The profile ID, task ID, per-node coefficients and immutable-boundary policy remain in the trace.

The smoke-test profile uses equal coefficients only to exercise tensor flow. It is explicitly `synthetic_test_only`; it is not a default, a learned profile, or a semantic judgment.

## Neural and epistemic boundary

The meduzah processors and Global Cortex are neural networks, but their weights remain randomly initialized until source-grounded training and evaluation. The profile registry is a deterministic parameter application layer; it does not itself learn semantic meaning.

The Global Cortex exposes exactly three claim-state outputs — סמנטיקה / פרשנות / שקר — and a separate ידיעה / אי־ידיעה axis. Neural outputs do not override source-boundary validation. A successful smoke test proves tensor flow and shape contracts only, not semantic understanding or epistemic competence.

## Open work

- Establish source-derived task definitions and the relevant parameters for each domain.
- Define and review profiles for actual tasks; do not reuse the synthetic smoke profile.
- Train the per-meduzah processors and Global Cortex on source-grounded examples.
- Evaluate held-out sources, conflicting passages, missing meduzot, profile changes and adversarial boundary drift.
- Measure whether profile weighting improves source fidelity and distinction preservation.
