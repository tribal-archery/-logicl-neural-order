# Semantic 180 — Layer and Constellation Maps

These maps describe a proposed organization. They are hypotheses for implementation, not evidence that the architecture is already operational.

## Map A — Layer relationships

```mermaid
flowchart TD
  SRC["Source corpus + exact passages"] --> SEM["Semantic constellation<br/>definitions, boundaries, context"]
  SRC --> ANA["Analytical constellation<br/>patterns, categories, candidate relations"]
  SEM --> LOG["Logical constellation<br/>consistency, conditions, inference"]
  ANA --> LOG
  LOG --> EPI["Epistemic super-constellation<br/>provenance, claim state, uncertainty"]
  SEM --> EPI
  ANA --> EPI
  EPI --> HUMAN["Human review / decision authority"]
  HUMAN --> AUDIT["Audit trail, correction, versioning"]
  AUDIT --> SRC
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

## Map C — Three claim states

```mermaid
flowchart TD
  CLAIM["Candidate claim"] --> CHECK["Compare with source boundary"]
  CHECK -->|Explicitly stated / defined| SEM["Semantics"]
  CHECK -->|Inference / extension / hypothesis| INT["Interpretation"]
  CHECK -->|Contradicts source or hides a boundary shift| FALSE["Falsehood"]
  CHECK -->|Source does not decide| OPEN["Remain unresolved"]
  OPEN --> REVIEW["Seek source / preserve uncertainty"]
```

## Map D — National and international engagement

```mermaid
flowchart TD
  CORE["Semantic 180 research prototype"] --> IL["Israel: feasibility group + bounded pilot"]
  CORE --> UN["UN / international bodies: principles + multilingual evaluation"]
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
