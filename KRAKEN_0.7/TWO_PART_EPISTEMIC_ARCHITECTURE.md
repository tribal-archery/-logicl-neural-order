# Semantic 180 — Two-Part Epistemic Architecture
Version: 0.1
Status: architecture proposal for review; not yet wired into the live orchestrator.

## Core invariant

An epistemic runtime cannot operate without an epistemic basis. The running layer is not permitted to invent its own standards of evidence, source identity, boundary, or truth-status while it is executing. It must start from a fixed epistemic kernel.

The architecture therefore has two cooperating parts:

1. **Fixed epistemic layer (FEK)** — the versioned, non-self-modifying rules and schemas that define how epistemic evaluation is allowed to happen.
2. **Renewing epistemic layer (REL)** — the runtime process that observes events, evaluates claims under the fixed kernel, accumulates new evidence, detects changes and proposes updates.

The REL depends on the FEK for every evaluation. The FEK does not derive its authority from REL's runtime outputs.

## A. Fixed epistemic layer (FEK)

The FEK is loaded before task execution and pinned to an immutable version for the duration of a run.

It contains:

- The three and only three epistemic claim classes: `semantics`, `interpretation`, `falsehood`.
- Separate operational gate outcomes: `PASS`, `FAIL`, `LOCK`. These are not epistemic classes.
- Source identity, source version/hash, passage locator and boundary schema.
- Rules for source match, explicit contradiction, boundary violation and inference.
- The rule that missing evidence remains unresolved and produces `LOCK`; it is neither a fourth class nor evidence of negation.
- Typed relations: semantic relation, interpretive relation, neural transport, containment and convolution lineage.
- The rule that neural transport, similarity, activation and lineage are not semantic evidence.
- Authority policy: institutional or academic status cannot replace source validation.
- Drift taxonomy and stop conditions.
- Audit-event schema, provenance requirements and decision-gate contract.
- Versioning and promotion policy.

**Mutation rule:** no runtime event, neural score, model output or accumulated hypothesis may modify the FEK during the same run. A proposed change becomes a candidate amendment and can enter a later FEK version only after explicit review, source validation, tests and version increment.

## B. Renewing epistemic layer (REL)

The REL is active during execution. It does not define its own epistemic rules; it applies the pinned FEK to the changing task state.

It continuously:

1. Receives task, node, model and orchestration events.
2. Captures claims, source references, boundary references and lineage.
3. Checks whether required source/boundary evidence exists.
4. Applies FEK rules to classify claims as semantics, interpretation or falsehood, or to LOCK when evidence is incomplete.
5. Tracks unresolved items without converting them into denials.
6. Detects contradictions, boundary crossings, term shifts, unsupported expansions and format-induced drift.
7. Maintains a versioned runtime evidence graph and append-only event history.
8. Detects when new evidence changes the assessment of a claim.
9. Emits alerts and proposed amendments to the FEK; it cannot apply those amendments itself.

Runtime state includes:
- current task/run ID and FEK version;
- observed events and their timestamps;
- source and boundary references;
- claim assessments and reasons;
- unresolved evidence requirements;
- typed relations and convolution lineage;
- detected drift and contradictions;
- candidate updates awaiting review.

## C. Runtime dependency and execution order

```text
BOOT
  |
  v
LOAD + PIN FIXED EPISTEMIC KERNEL (FEK vN)
  |
  v
VALIDATE KERNEL PACKAGE / SCHEMA / VERSION
  |
  v
START RENEWING EPISTEMIC LAYER (REL)
  |
  +---- subscribe to orchestrator and node events
  |
  +---- observe claims, sources, boundaries, lineage
  |
  +---- evaluate each event under FEK vN
  |
  +---- update runtime evidence graph + audit log
  |
  +---- emit PASS / FAIL / LOCK and drift alerts
  |
  +---- queue candidate FEK amendments (not live mutations)
  |
  v
RUN DECISION GATE USING VERIFIED STATE
  |
  v
END RUN: SEAL AUDIT + FEK VERSION + RUNTIME STATE
  |
  v
REVIEW CANDIDATE AMENDMENTS -> POSSIBLE FEK vN+1
```

## D. The bootstrap boundary

The fixed kernel is the epistemic precondition for running the renewing layer. This avoids the circular design in which an epistemic engine is expected to decide, during execution, what counts as evidence or valid meaning without already having such criteria.

The FEK is not claimed to prove itself. It is an explicit, inspectable and versioned starting contract. Its own revision is handled at the meta-level: compare the kernel's rules against the project's declared source boundaries, test for internal contradiction, review changes, and publish a new version. This is controlled revision, not runtime self-authorization.

## E. Interaction with Kraken 0.7 and Neural Orchestration

- Kraken's neural assembly supplies auxiliary signals (activation, relation/route scores, boundary-risk signals). These can direct attention in REL but cannot adjudicate meaning.
- The current deterministic guard is a partial FEK implementation: it already expresses the three claim classes, separate gate outcomes, missing-evidence LOCK, typed relations and convolution audit.
- The runtime adapter is a partial REL implementation: it records neural signals and applies deterministic claim checks.
- The orchestration architecture supplies the event-producing system and decision gate. The REL must subscribe to its shared result envelope and audit/provenance events; this document does not claim that this subscription is already implemented.
- The current neural assembly and Meduzot processors remain synthetic/untrained as documented in Kraken 0.7. Their outputs are not semantic evidence.

## F. Required interfaces

Minimum event envelope:
`event_id, run_id, task_id, machine_id, event_type, timestamp, subject_id, input_hash, output_hash, source_refs[], boundary_refs[], parent_event_id, payload, FEK_version`

Minimum REL outputs:
`claim_id, epistemic_class|null, gate_outcome, reason, source_refs[], boundary_refs[], FEK_version, audit_event_ids[]`

Every event and assessment must retain the FEK version used. A run may not silently mix FEK versions. A version change requires closing or explicitly segmenting the current run and recording the transition.

## G. Acceptance tests

1. REL refuses to start if FEK version or required schemas are absent/invalid.
2. Missing source or boundary produces LOCK, not falsehood.
3. Neural confidence cannot promote a claim to semantics.
4. Runtime discoveries cannot mutate the pinned FEK.
5. New evidence can change a runtime assessment while preserving the prior assessment in the audit trail.
6. FEK amendment proposals remain pending until separately reviewed and versioned.
7. A run records exactly which FEK version governed every assessment.
8. Convolution lineage may be arbitrarily nested and variable fan-in; lineage itself is not semantic evidence.
9. Contradictions and drift trigger review/stop behavior defined by FEK.

## H. What remains unverified

- The live orchestrator event API and exact subscription point.
- Persistent storage and atomic sealing of runtime audit state.
- A source-validated FEK package populated from the project's primary documents.
- Trained, source-grounded Meduzot outputs.
- End-to-end integration and tests against the real orchestrator.

Until those interfaces are connected and tested, this is a specified two-part architecture, not a claim of a running integrated system.
