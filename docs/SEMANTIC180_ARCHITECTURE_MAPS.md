# Semantic 180 — Layer and Constellation Maps

These maps describe a proposed organization. They are hypotheses for implementation, not evidence that the architecture is already operational. The December 2026 Strategic Position Paper Version 1.1 governs the layer relationships below.

**Place medusa:** [Source-bounded Place specification and halakhic test case](PLACE_MEDUSA_SOURCE_BOUNDED_SPEC.md). This chapter-level medusa is kept separate from the deep-language medusot; relations between them are typed and source-anchored.

## Map A — Non-separable core and emergent layers

The three core functions are not independent engines. The constellation metaphor may help visualize functional distinctions, but the architecture treats them as one non-separable unity.

```mermaid
flowchart TD
  SRC["Source corpus + exact passages"] --> CORE
  subgraph CORE["Non-separable core — one functional unity"]
    ANA["Analytics<br/>structure, distinctions, analogy checks"]
    LOG["Logic<br/>permissions and permitted transitions"]
    SEM["Semantics proper<br/>meaning, boundary, direction of leading"]
    ANA --- LOG
    LOG --- SEM
    SEM --- ANA
  end
  CORE --> SL["Semantic Layer<br/>maps, boundaries, direction"]
  SL --> EL["Epistemic Layer<br/>claim status, provenance, uncertainty"]
  EL --> GATE{"PASS / FAIL / LOCK"}
  GATE -->|PASS| CTRL["Semantic Controller"]
  GATE -->|FAIL / LOCK| STOP["Reject transition / controlled stop"]
  CTRL --> MODELS["Existing models — authorized narrow tasks"]
  MODELS --> TRACE["Traceability log"]
  TRACE -. external audit; no automatic reinjection .-> HUMAN["Human review and adjudication"]
```

## Map B — A medusa as a bounded knowledge unit

```mermaid
flowchart LR
  TERM["Term / concept"] --- DEF["Source definition"]
  TERM --- SCOPE["Scope and constraints"]
  TERM --- REL["Typed relations"]
  TERM --- EVID["Evidence passages"]
  TERM --- OPEN["Unknowns / unresolved issues"]
  EVID --> PROV["Edition, location, date, provenance"]
  REL --> TYPE["Relation type + evidence + confidence"]
```

A medusa is a proposed representation unit, not evidence by itself of a trained neural network. Learned weights must remain distinct from source text, source-defined boundaries, and hard constraints.

## Map C — Three claim states and decision gate

```mermaid
flowchart TD
  CLAIM["Candidate claim"] --> CHECK["Compare with source boundary"]
  CHECK -->|Source states or defines it| SEM["Semantics"]
  CHECK -->|Inference, extension, hypothesis| INT["Interpretation — marked"]
  CHECK -->|Contradicts or hides a boundary shift| FALSE["Falsehood"]
  CHECK -->|Insufficient anchor| LOCK["LOCK — controlled stop"]
  LOCK --> REVIEW["Seek source / preserve uncertainty"]
```

The three claim states are Semantics, Interpretation, and Falsehood. LOCK is a decision-gate outcome for insufficient anchoring, not a fourth claim state. PASS / FAIL / LOCK are operational gate outcomes.

## Map D — National and international engagement

```mermaid
flowchart TD
  CORE["Semantic 180 research prototype"] --> IL["Israel: protected feasibility evaluation"]
  CORE --> UN["UN / international bodies: exploratory principles + multilingual evaluation"]
  CORE --> CO["Technology companies: integration + independent benchmarks"]
  CORE --> UNI["Universities and research institutes: source audit + replication"]
  IL --> EVAL["Shared evaluation and governance"]
  UN --> EVAL
  CO --> EVAL
  UNI --> EVAL
  EVAL --> DEC{"Evidence supports expansion?"}
  DEC -->|Yes| SCALE["Expand carefully"]
  DEC -->|No / mixed| REVISE["Revise, narrow or stop"]
```

## Map E — Cognitive autonomy

```mermaid
flowchart TB
  IND["Individual: source literacy and agency"] --> COM["Community: shared, traceable knowledge"]
  COM --> INS["Institution: accountability and memory"]
  INS --> STATE["State: knowledge sovereignty and provider choice"]
  STATE --> INTL["International: interoperability and pluralism"]
  AI["AI assistance"] -. supports, does not replace .-> IND
  AI -. supports, does not replace .-> INS
```

## Map F — Five validation tests

```mermaid
flowchart TD
  SYS["Prototype + fixed evaluation corpus"] --> B["Boundary Test"]
  SYS --> M["Multilingual Test"]
  SYS --> S["Source Test"]
  SYS --> D["Drift Test"]
  SYS --> T["Stop Test"]
  B --> BASE["Compare with existing AI baseline"]
  M --> BASE
  S --> BASE
  D --> BASE
  T --> BASE
  BASE --> REPORT["Metrics, traces, error analysis, reproducibility"]
```

1. Boundary: detect an out-of-bound use and return LOCK or FAIL with trace.
2. Multilingual: preserve known non-equivalences between terms.
3. Source: distinguish primary source statements from commentary.
4. Drift: detect planted semantic drift before task completion.
5. Stop: return LOCK for an under-specified query rather than inventing.

## Required metadata for every node and edge

- Stable identifier and label.
- Source reference (document, edition, page/section/passage).
- Relation type and direction.
- Whether the relation is source-stated or interpreted.
- Confidence or uncertainty where relevant.
- Version history and reviewer.
- Explicit unresolved state where the source is silent.

## Open engineering questions

- Graph schema and canonical serialization.
- Weight semantics and training procedure.
- Sparse activation versus dense subnetworks.
- Model routing and parameter sharing.
- Conflict resolution across sources.
- Evaluation datasets and independent replication.
- Cost, latency, privacy and deployment constraints.
