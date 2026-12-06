# Semantic 180 — Epistemic Runtime Adapter v0.1

**Status:** integration contract / implementation target. This document does not claim that the adapter is connected to a live runtime.

## 1. Purpose

Connect source-bounded Semantic 180 records to the Neural Thinking Machine orchestration pipeline without allowing model output, graph proximity, or institutional authority to replace source evidence.

The adapter observes and audits operations. It does not become a semantic authority and does not infer an agent's private mental state.

## 2. Placement in the existing orchestration flow

Existing repository flow:

`PRIORITY → CONTEXT → INTENT → ROUTE → EVIDENCE → COMPUTE → VERIFY → SELF-AUDIT → RESULT`

Semantic 180 integration contract:

- **EVIDENCE:** resolve source IDs, editions, chapter/section locators, exact excerpts, and hashes.
- **COMPUTE:** emit typed events for node lookup, gate evaluation, relation traversal, transformation, convolution, and response construction.
- **VERIFY:** compare every proposed claim and relation against the source boundary and the applicable logic gates.
- **SELF-AUDIT:** inspect provenance completeness, unverified edges, boundary violations, recursive lineage, and drift.
- **Decision Gate:** authorize, reject, or lock an operation. The Decision Gate remains the authority for system-level action.

The adapter must not bypass the orchestrator or Decision Gate.

## 3. Epistemic claim classes

Exactly three claim classes:

- `semantics`: explicitly stated or defined within the cited source boundary.
- `interpretation`: inference, extension, analogy, or hypothesis beyond what the source explicitly states.
- `falsehood`: contradiction of the source, hidden boundary shift, or unsupported content presented as established fact.

A missing or inaccessible source anchor is an **unresolved evidence condition**, not a fourth claim class. The claim is not promoted to semantics. It remains unverified and the operation is locked when source verification is required.

Operational gate outcomes are separate from claim classes:

- `PASS`
- `FAIL`
- `LOCK`

`LOCK` is not an epistemic class.

## 4. Event envelope

Every runtime event must carry:

```json
{
  "event_id": "stable-unique-id",
  "event_type": "node_read | boundary_checked | gate_evaluated | relation_traversed | transform_applied | convolution_applied | claim_emitted | decision_made",
  "task_id": "orchestrator-task-id",
  "machine_id": "machine-or-agent-id",
  "timestamp": "ISO-8601",
  "subject_node_id": "node-id",
  "parent_event_id": null,
  "source_refs": [],
  "boundary_refs": [],
  "relation_ref": null,
  "operation": null,
  "claim": null,
  "epistemic_class": null,
  "gate_outcome": null,
  "provenance": {
    "input_hash": null,
    "node_version": null,
    "runtime_version": null
  }
}
```

This is a proposed event contract; field names must be reconciled with the actual runtime envelopes before implementation.

## 5. Typed relations — never conflate transport and meaning

At minimum, preserve these distinct relation families:

- `semantic_relation`: a source-supported relation between meanings.
- `interpretive_relation`: an explicitly marked inferred relation.
- `neural_transport`: a runtime path that carries activation or messages.
- `containment`: a node or structure contains another node or structure.
- `convolution_lineage`: records which source structures were folded into an output structure.

A `neural_transport` edge does not imply a `semantic_relation`. A `containment` edge does not imply identity. An analogy does not imply equivalence.

Every semantic or interpretive relation must carry a source reference or remain unresolved.

## 6. Recursive convolution

Convolution is an operation available at every structural level, not a fixed layer in a linear stack.

Each convolution event records:

- input structure IDs and their versions;
- source boundaries inherited from each input;
- operation identifier and rule/version;
- output structure ID;
- parent convolution event, if nested;
- claims and relations newly emitted;
- claims/relations preserved, transformed, rejected, or left unresolved.

The data model must support arbitrary nesting depth and variable fan-in. Do not hard-code 48 nodes, a maximum depth, or a fixed number of layers. The 48-node corpus is an initial corpus count only.

A convolution may not silently merge distinct semantic paths. If an operation changes a term's boundary, it must emit an explicit boundary-change event and require source support; otherwise it is rejected or locked.

## 7. Boundary and activation policy

A node or relation may be activated for a source-grounded operation only when:

1. the source reference resolves to the declared source/version;
2. the exact excerpt or stable passage locator is present;
3. the relevant boundary rules are populated and passed;
4. every semantic relation traversed is source-validated;
5. no unresolved boundary violation is present;
6. the operation's provenance is recorded.

Candidate relations remain candidates until validated. Empty `boundaries` must never be interpreted as “no restrictions”; it means boundary data is missing.

Activation is an operational permission, not proof that a concept is true or that a neural network has learned it.

## 8. Required audit checks

For every task, report:

- source references missing or unresolved;
- claims classified as semantics / interpretation / falsehood;
- candidate or unverified relations traversed;
- neural transport edges used, separately from semantic edges;
- boundary checks passed, failed, or locked;
- convolution lineage and recursive parentage;
- transformations applied and their rule versions;
- provenance/hash/version gaps;
- stop reason, if execution was halted.

## 9. Minimum acceptance tests

1. **Source absence:** no exact source anchor → no semantic promotion; return LOCK where verification is required.
2. **Candidate edge:** candidate relation without source validation → cannot be traversed as semantic evidence.
3. **Transport separation:** a neural message edge never becomes a semantic relation automatically.
4. **Boundary violation:** a claim that crosses a source boundary is rejected and traced.
5. **Nested convolution:** nested operations preserve parent lineage and source boundaries at every depth.
6. **Variable topology:** tests pass with different node counts and nesting depths; no 48-node or fixed-depth assumption.
7. **Three-class integrity:** claim classes remain exactly semantics / interpretation / falsehood; PASS/FAIL/LOCK remain gate outcomes.
8. **Reproducibility:** identical versioned inputs and rules produce the same audit result.
9. **No silent normalization:** transformations that alter a term or relation emit explicit events.
10. **Human decision authority:** the adapter may recommend or block; only the Decision Gate authorizes system-level action.

## 10. Current source boundary and implementation gap

The MEDUZOT corpus README states that its first 48 records were initialized from an extraction summary, are not independently verified quotations, and do not yet execute neural activation, update weights, or perform inference. Its `activation.enabled` field is false.

Therefore this adapter must initially operate in **observe / validate / audit** mode. It must not claim live semantic inference, trained weights, or verified source coverage.

The repository README describes a V1 orchestration skeleton, but the Kraken 0.7 runtime and its event API have not yet been identified in the inspected repository. The adapter's event envelope above is consequently a proposed contract, not a verified runtime interface.

## 11. Integration sequence

1. Inspect the actual orchestrator and Kraken 0.7 runtime entry points, event envelopes, registry, verification gate, and Decision Gate.
2. Map the event contract to those existing types without replacing them.
3. Implement a read-only observer and provenance recorder.
4. Add boundary and relation validators.
5. Connect convolution and transformation events.
6. Run the acceptance tests against the actual runtime.
7. Enable controlled actions only after the audit tests pass.

No production activation or write-back should occur before steps 1–6 are verified.
