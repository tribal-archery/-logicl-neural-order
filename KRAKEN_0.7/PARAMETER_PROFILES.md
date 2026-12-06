# Kraken 0.7 — Task-specific parameter profiles

**Status:** implemented experimental mechanism; profiles are not trained or validated.

## Why this module exists

A single weighting rule must not be applied to every meduzah or every task. The profile registry therefore requires explicit coefficients for each meduzah in the selected task profile. There is no wildcard, inferred default, or silent fallback.

## Signal contract

The existing 19-value meduzah slice remains unchanged in shape:

| Slice segment | Width | Profile behavior |
|---|---:|---|
| relation signature | 8 | multiplied by this meduzah's relation coefficient |
| route signature | 6 | multiplied by this meduzah's route coefficient |
| boundary signal | 1 | immutable; never attenuated by learned/profile weights |
| evidence signature | 4 | multiplied by this meduzah's evidence coefficient |

The boundary signal is kept outside the weighting operation because a source boundary is a hard constraint, not a preference whose influence can be reduced to improve a score.

## Runtime contract

A caller selects a named profile for a named task. The profile must contain exactly the meduzah IDs present in the slice collection. Missing or extra IDs stop execution. Coefficients must be finite and non-negative, and at least one coefficient per meduzah must be positive.

The returned trace records the profile ID, task ID, every meduzah's coefficients, and the immutable-boundary policy.

## Smoke-test profile

The smoke-test profile factory creates equal coefficients only for synthetic tensor-flow tests. It is explicitly marked synthetic_test_only; it is not a default for semantic work and must never be described as a learned or universal weighting scheme.

## Not yet established

- Which parameters a given semantic domain requires.
- How those parameters are selected from the source and task.
- How coefficients are learned, reviewed, calibrated, or versioned.
- Whether weighted slices improve source fidelity or epistemic discrimination.

Those require source-grounded datasets, declared task definitions, held-out evaluation, ablations, and human audit. The neural output cannot override deterministic source-boundary checks.
