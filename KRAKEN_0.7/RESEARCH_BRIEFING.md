# Kraken 0.7 — Technical Research Briefing

**Purpose:** technical briefing on the current architecture and the recent development stage.  
**Branch:** `feat/neural-pattern-second-brain`  
**Status:** integrated synthetic prototype scaffold; epistemic capability not yet validated.

## 1. Research problem

The project investigates whether deep human-language structures can be represented in a neural architecture, processed without losing their source-defined semantic boundaries, weighed across multiple structures, and reconstructed in human language while preserving meaning, relations and uncertainty.

The research target is a complete round trip:

`deep human-language source -> source-bounded semantic structure -> neural representation -> epistemic weighing -> human-language reconstruction`

The round trip is a target for implementation and evaluation, not a capability already demonstrated.

## 2. Architectural separation

### Semantic layer

The semantic layer is intended to construct and hold the source-bounded structures: terms, definitions, relations, contexts, source locations and permissible transitions. It must distinguish what the source defines from what is inferred beyond it.

### Epistemic layer

The epistemic layer is intended to weigh the collection of semantic structures, their evidence, relations, disagreements and missing information. It is not intended to attach one universal confidence number to every output. Weighting is parameter-dependent: the relevant parameters depend on the meduzah, task, domain and source conditions.

The epistemic layer must not collapse unresolved disagreement into an average or convert absence of evidence into evidence of negation.

### Source-boundary rule

Neural outputs do not override deterministic source-boundary checks. Provenance (source identifiers, quotations, locations and transformation trace) must remain inspectable outside opaque neural embeddings.

## 3. Implemented Kraken 0.7 path

The current end-to-end prototype path is:

`48 registered Meduzah processors -> 19-value slice per Meduzah -> task/node-specific profile -> Global Cortex`

### 3.1 Meduzah processors

The demo enumerates all 48 processors declared in `MEDUZOT/index.json`, executes each processor and retains its node ID.

### 3.2 Slice compiler

Each processor output is compiled into 19 values:

| Signal | Width | Actual current meaning |
|---|---:|---|
| Relation signature | 8 | adaptive-pooled activation signature |
| Route signature | 6 | adaptive-pooled activation signature |
| Boundary signal | 1 | sigmoid of boundary-violation logit |
| Evidence signature | 4 | softmax of evidence-status logits |
| Total | 19 | one inspectable slice per meduzah |

These are neural feature signatures, not yet decoded semantic relations, routes or calibrated evidence.

### 3.3 Parameter-dependent profile registry

A selected profile specifies coefficients for relation, route and evidence signals separately for each meduzah.

Validation rules:
- every selected meduzah ID must appear exactly once in the profile;
- missing or extra IDs cause execution to stop;
- coefficients must be finite and non-negative;
- at least one coefficient per meduzah must be positive;
- the boundary signal is passed through unchanged and is never attenuated.

The runtime trace records profile ID, task ID, coefficients per node and the immutable-boundary policy.

The demo uses equal coefficients in a profile explicitly marked `synthetic_test_only`. This is a tensor-flow fixture, not a trained profile, semantic judgment, confidence value or truth measure.

### 3.4 Global Cortex

The Global Cortex accepts `[batch, 48, 19]`:
- each slice is encoded from 19 to 32 dimensions;
- learned node identity embeddings are added;
- a shared two-layer Transformer encoder integrates node tokens;
- the encoder uses four attention heads and feed-forward width 64;
- a learned global token produces an aggregate state.

Outputs:
- three claim-state logits: סמנטיקה / פרשנות / שקר;
- two knowledge-status logits: ידיעה / אי־ידיעה, on a separate axis;
- per-node routing scores;
- an integration-health diagnostic.

These output heads are untrained interfaces. Their logits and diagnostics are not validated epistemic judgments.

## 4. Other system channels

The Global Cortex exposes optional typed 32-dimensional interfaces for logic, analytics, memory, planning, perception, language and epistemic processing.

These are interface definitions only. The corresponding producers are not implemented or connected in the current end-to-end demo. The current integrated run covers the 48 Meduzah processors, not the complete AI stack.

## 5. What has been achieved

- A concrete runnable path through all 48 registered Meduzah processors.
- A fixed-width, inspectable 19-value slice contract per processor.
- Explicit task- and node-dependent coefficient profiles rather than one universal weighting rule.
- An immutable boundary signal that profile coefficients cannot attenuate.
- A shared Global Cortex that integrates the 48 slices.
- Separate output interfaces for three claim states and two knowledge statuses.
- Tests and a synthetic smoke test for execution, shape contracts, profile coverage and coefficient validation.

## 6. What has not been achieved

The current prototype does not yet demonstrate:
- source-grounded semantic understanding;
- human-defined meaning for every slice dimension;
- trained or calibrated profile coefficients;
- validated contradiction resolution;
- evidence sufficiency or truth detection;
- epistemic competence;
- connected logic, analytics, memory, planning, perception and language subsystems;
- preservation of deep human-language meaning through a full round trip.

All neural weights are randomly initialized in the current demo; inputs are synthetic. A passing smoke test proves tensor flow and numerical/shape contracts only.

## 7. Research questions requiring review

1. What source-grounded feature definitions are required for each Meduzah and each domain?
2. How should task-specific parameters be derived, reviewed, versioned and calibrated?
3. How should the epistemic layer compare evidence while preserving provenance and source-defined boundaries?
4. How should contradictions, missing evidence and unresolved states be represented without averaging them away?
5. How can the system measure whether the neural representation preserves the source's semantic structure?
6. What benchmark can test the full human-language -> neural representation -> epistemic weighing -> human-language round trip?
7. What baselines and ablations are needed to establish that the architecture adds value beyond deterministic source checks and existing neuro-symbolic methods?

## 8. Priority order for the next development stage

1. Define and annotate source-grounded semantic structures.
2. Define the meaning and provenance of each neural feature.
3. Establish task/domain-specific profiles from explicit criteria.
4. Implement the central epistemic weighing and contradiction-preservation mechanism.
5. Train and calibrate the Meduzah processors and Global Cortex.
6. Connect the typed non-semantic system channels.
7. Build round-trip evaluation with held-out sources and human review.
8. Report preservation, omission, unsupported addition, contradiction handling and uncertainty calibration separately.

## 9. Central research proposition

The proposition under investigation is not simply that a language model can be combined with a knowledge graph or a symbolic reasoner. It is that a source-bounded semantic structure can be represented and processed neurally, weighed epistemically across a set of distinct structures, and returned to human language without losing the semantic boundaries and distinctions established by the source.

Kraken 0.7 provides an initial engineering scaffold for testing this proposition. The proposition itself remains to be demonstrated empirically.
