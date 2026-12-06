# Kraken 0.7 — Global Architecture Audit

**Status:** integrated synthetic prototype; untrained and not epistemically validated.

## 1. Current execution path

The current demo runs all 48 registered meduzah processors, compiles one inspectable 19-value slice per meduzah, applies an explicit task profile, and sends the resulting tensor to the shared Global Cortex.

```text
48 registered Meduzah processors
        |
        v
EpistemicSliceCompiler
  relation signature: 8
  route signature:    6
  boundary signal:    1
  evidence signature: 4
        |
        v
Per-meduzah / per-task ParameterProfileRegistry
  relation, route, evidence: explicit coefficients
  source boundary: immutable, not weighted
        |
        v
Tensor [batch, 48, 19] = 912 values per sample
        |
        v
KrakenGlobalCortex
  node encoder: 19 -> 32
  node identity embeddings
  shared 2-layer Transformer encoder
  4 attention heads; feed-forward width 64
  learned global aggregation token
        |
        +--> claim-state logits: 3
        +--> knowledge-status logits: 2 (separate axis)
        +--> routing score per node
        +--> integration-health diagnostic
```

## 2. Implemented components

- `MEDUZOT/engine/meduzah_processor.py`: registry and per-meduzah processors.
- `assembly.py`: compiles the relation, route, boundary and evidence heads into a fixed-width, inspectable slice.
- `parameter_profiles.py`: explicit task and node-specific signal coefficients, exact node coverage validation, finite/non-negative coefficient validation, and trace output.
- `global_cortex.py`: shared integration backbone across the 48 meduzah slices, with optional typed interfaces for other system streams.
- `run_demo.py`: synthetic end-to-end path using all 48 registered meduzot.
- Tests cover slice assembly, Global Cortex contracts and parameter-profile behavior.

## 3. Exact signal contract

| Signal | Width | Current representation |
|---|---:|---|
| Relation | 8 | pooled activation signature; not decoded semantics |
| Route | 6 | pooled activation signature; not decoded route |
| Boundary | 1 | sigmoid boundary-violation activation |
| Evidence | 4 | softmax activation; not calibrated evidence |
| Total | 19 | per meduzah |

The 19 values are engineering features. They are not yet human-readable semantic structures or validated epistemic measurements.

## 4. Parameter-dependent weighing

There is no universal weighting profile. A selected task profile must explicitly identify exactly the meduzah IDs being processed. Missing or extra IDs stop execution. Coefficients must be finite and non-negative, and at least one coefficient per node must be positive.

Relation, route and evidence signatures receive their own coefficients for each meduzah. The boundary signal is passed through unchanged. The trace records profile ID, task ID, node coefficients and boundary policy.

The demo profile is explicitly `synthetic_test_only`, with equal coefficients used to exercise the tensor path. It is not a learned profile, semantic importance score, confidence value or truth measure.

## 5. Global Cortex contract

- Meduzah input: `[batch, 48, 19]`.
- Encoded node representation: 32 dimensions.
- Integration: two Transformer encoder layers, four attention heads, feed-forward width 64.
- Global aggregation: one learned global token.
- Claim-state head: three outputs, corresponding to סמנטיקה / פרשנות / שקר.
- Knowledge-status head: two outputs, ידיעה / אי־ידיעה, kept separate from the three claim states.
- Additional outputs: node/system routing scores and an uncalibrated integration diagnostic.

The three and two output heads are architectural interfaces only. Their logits are not validated classifications until trained and evaluated.

## 6. Optional system interfaces — not connected producers

The Global Cortex defines typed 32-dimensional channels for:
- logic
- analytics
- memory
- planning
- perception
- language
- epistemic processing

These are interface points only. Their producing systems are not implemented or connected in this repository execution path. The current demo integrates the 48 meduzah processors, not the complete AI stack.

## 7. Source and epistemic boundary protections

- Source IDs, quotations, locations and provenance must remain available in an external trace; they must not be compressed into an opaque neural vector.
- Neural outputs may surface candidate relationships but may not override deterministic source-boundary validation.
- Missing inputs must be represented explicitly through masks, not fabricated claims.
- The three claim states remain distinct from the separate knowledge/unknown axis.
- Integration health, routing scores and logits are uncalibrated and must not be described as truth or confidence.

## 8. Verification achieved

The repository includes tests for:
- per-meduzah slice assembly;
- Global Cortex input/output shapes and finite outputs;
- exact profile coverage;
- rejection of invalid coefficients;
- preservation of the unweighted boundary signal;
- explicit synthetic-only smoke profile behavior;
- end-to-end execution across all 48 registered meduzot.

A passing synthetic smoke test establishes tensor shapes, code-path execution and finite numerical outputs only. It does not establish semantic competence, source fidelity, contradiction resolution, epistemic judgment or truth detection.

## 9. Open validation gates

1. Define source-grounded semantic feature extraction for each meduzah.
2. Define task/domain-specific profile parameters from explicit source and task criteria.
3. Preserve a trace from every feature to its source, quotation and location.
4. Implement contradiction handling that does not erase unresolved disagreement through averaging.
5. Define how evidence sufficiency, missing evidence and source conflict are represented.
6. Connect and validate the non-semantic system producers.
7. Train on reviewed, source-grounded examples; evaluate on held-out sources and tasks.
8. Test round-trip preservation: human deep-language source -> neural semantic representation -> epistemic processing -> human-language reconstruction.
9. Measure semantic boundary preservation, relation preservation, unsupported additions, omissions and uncertainty calibration.
10. Compare against deterministic baselines and perform ablations for each signal group and meduzah.

## 10. Current conclusion

Kraken 0.7 contains an integrated neural prototype scaffold for 48 meduzah processors, parameter-dependent signal weighting and a shared Global Cortex. It is a concrete starting point for the proposed epistemic architecture. The epistemic weighing mechanism itself remains incomplete: profiles are not trained, feature meanings are not yet source-grounded, non-semantic channels are unconnected, and no truth-detection capability has been demonstrated.
