# Kraken 0.7 — Meduzah Slice Assembly Specification

**Status:** implemented feature-extraction interface; source-grounded semantic interpretation remains open.

## 1. Purpose

The Global Cortex does not consume every activation from every upstream meduzah processor. The assembly layer selects four inspectable signal groups from each meduzah and compiles them into a fixed-width slice. This is an engineering interface for integration and future epistemic processing, not yet a complete semantic representation.

## 2. Per-meduzah slice contract

| Signal | Source head | Width | Meaning at this stage |
|---|---|---:|---|
| Relation signature | `relation_scores` | 8 | pooled activation signature; not a decoded relation |
| Route signature | `route_scores` | 6 | pooled activation signature; not a decoded route |
| Boundary signal | `boundary_violation_logit` | 1 | sigmoid activation |
| Evidence signature | `evidence_status_logits` | 4 | softmax activation; not calibrated evidence |
| **Total** | | **19** | one slice per meduzah |

The compiler uses adaptive average pooling for fixed-width relation and route signatures. It does not claim that pooled indices are semantic categories.

## 3. Full integration shape

The current Kraken 0.7 demo processes all 48 registered meduzot:

- Per meduzah: 19 values.
- Per sample: 48 × 19 = 912 values.
- Global Cortex input: `[batch, 48, 19]`.

The compiler retains each meduzah ID and named signal fields so the parameter registry can apply the selected profile and record a trace.

## 4. Parameter-profile stage

Before the Global Cortex, the profile registry applies explicit coefficients to each meduzah's relation, route and evidence signatures. The boundary signal passes through unchanged. A profile must cover exactly the selected meduzah IDs; missing or extra IDs are rejected.

The smoke-test profile uses equal coefficients only for synthetic tensor-flow verification. It is not a default semantic profile and does not encode truth, confidence or semantic importance.

## 5. Global Cortex

The compiled tensor is passed to `KrakenGlobalCortex`, which:
- encodes each 19-value slice into a 32-dimensional representation;
- adds a learned identity embedding for each meduzah;
- integrates node tokens using a shared two-layer Transformer encoder;
- uses a learned global token to produce an aggregate state;
- exposes three claim-state logits and a separate two-output knowledge-status axis;
- produces routing scores and an integration-health diagnostic.

The output heads are untrained interfaces. Their values are not validated epistemic decisions.

## 6. Epistemic distinction

The project retains three claim states — סמנטיקה / פרשנות / שקר — and a separate knowledge axis — ידיעה / אי־ידיעה. The second axis must not be treated as a fourth claim state. The architecture must also preserve unresolved contradiction and missing evidence rather than silently collapsing them into one score.

## 7. Required next validations

1. Replace synthetic input vectors with source-grounded feature extraction.
2. Define reviewed meanings and task-specific targets for each signal group.
3. Establish provenance links from every slice field to its source evidence.
4. Train individual meduzot and the Global Cortex on reviewed examples.
5. Test conflicting sources, missing evidence, shuffled nodes, profile changes and adversarial boundary drift.
6. Evaluate round-trip preservation of deep human-language meaning after neural encoding and epistemic processing.
7. Compare results against deterministic source-boundary checks and ablations.

A successful smoke test demonstrates tensor flow and shape contracts only. It does not demonstrate semantic understanding or epistemic competence.
