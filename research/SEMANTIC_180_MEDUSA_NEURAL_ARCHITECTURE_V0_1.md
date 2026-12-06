# Semantic 180 — Jellyfish Constellation Neural Architecture (Initial Model)

**Status:** Initial conceptual architecture and prototype specification. Not a trained neural network, not a deployed AGI system, and not independently validated.

## 1. Purpose

This proposal explores a new modular neural-network architecture in which the semantic layer is constructed from interconnected, layered knowledge structures called **medusot** (jellyfish). Each medusa is a structured semantic unit with internal depth, source provenance, typed relations, and interfaces to other medusot.

The initial demonstration uses approximately 20–30 medusot as a visual and computational model. This count is a prototype design choice, not a measured capacity requirement.

## 2. Constellations

The architecture begins with three processing constellations and one meta-constellation:

1. **Analogical constellation** — represents structural correspondences, similarities, differences, and limits of analogy. An analogy is never silently promoted to identity.
2. **Logical constellation** — represents propositions, conditions, relations, inference rules, contradictions, and validity checks.
3. **Semantic constellation** — represents concepts, definitions, source boundaries, usage contexts, and typed relations between concepts.
4. **Epistemic meta-constellation** — integrates outputs from the other constellations and tracks what is source-defined, inferred, interpreted, contradicted, or unresolved.

The epistemic meta-constellation is not merely a larger knowledge store. Its proposed role is to organize the evidential status and provenance of structures produced throughout the system.

## 3. Processing interface

A candidate processing cycle is:

`source medusot → analytics → logic → semantic synthesis → candidate medusa → epistemic review`

- **Analytics:** decomposes inputs into terms, distinctions, entities, relations, and source spans.
- **Logic:** checks whether proposed relations and inferences are licensed by the represented rules.
- **Semantic synthesis:** assembles a new candidate structure while preserving definitions, provenance, and uncertainty.
- **Epistemic review:** records the basis and status of each claim; it does not convert missing evidence into negation.

A generated medusa should retain links to the exact source structures from which it was produced. New relations should be typed and labelled as source-stated, derived, hypothesized, or unresolved.

## 4. Neural-network interpretation

The proposal treats each medusa as a possible modular processing unit and the inter-medusa links as a trainable or rule-governed coordination network. The visual 3D geometry is a representation and navigation layer; geometry alone is not computation.

The prototype must distinguish:
- internal model parameters within a medusa;
- trainable parameters on links between medusot;
- shared parameters or shared encoders;
- non-parametric graph edges and metadata;
- orchestration and verification operations.

A connection is not automatically a neural parameter. Parameter counts must be measured from an implemented model, not inferred from the number of nodes or edges.

## 5. Illustrative scale scenario — not a measured requirement

The discussion has used a hypothetical allocation of 2 trillion parameters per medusa:
- 30 foundational medusot × 2T = 60T parameters;
- 10 analogical medusot × 2T = 20T;
- 10 logical medusot × 2T = 20T;
- 10 semantic medusot × 2T = 20T.

This gives **120T parameters** across those 60 hypothetical units.

If an epistemic meta-constellation were provisionally assigned another 10 medusot at 2T each, that adds **20T**, yielding **140T** before any separately parameterized inter-medusa network.

These figures are arithmetic consequences of a hypothetical design assumption only. They are not evidence that 2T parameters per medusa are necessary, sufficient, efficient, or technically feasible. Nor is the number of inter-medusa connections equivalent to a parameter count. The prototype should begin with small executable units and measure memory, compute, latency, accuracy, provenance retention, and scaling behavior.

## 6. Initial prototype

The first demonstrator should include:
- 20–30 visible medusot distributed across the four constellations;
- 3D visualization with layers, depth, and typed links;
- selectable nodes that expose definitions, source spans, and relation types;
- an analytics/logical/semantic pipeline that generates a candidate medusa;
- an epistemic review that labels claims as source-defined, derived, interpretive, contradicted, or unresolved;
- an audit log preserving provenance and changes.

A first semantic case can use the concept **Makom / מקום**, with source materials kept distinct rather than collapsed into one definition. The exact source texts and their boundaries must govern each node.

## 7. Evaluation questions

1. Does the architecture preserve source boundaries better than a flat retrieval baseline?
2. Can it distinguish source statements from derived interpretations?
3. Do cross-medusa links improve performance on controlled semantic tasks?
4. Does the epistemic layer detect unsupported transitions and unresolved claims?
5. What are the measured parameter, memory, compute, and latency costs?
6. Can additional medusot be added without breaking provenance or relation typing?

## 8. Claims boundary

This is an initial research architecture and visualization specification. It does not establish AGI, human-level understanding, a requirement for hundreds of trillions of parameters, or lower hardware requirements. Those remain hypotheses to test through implementation and independent evaluation.

## 9. Diagram

```mermaid
flowchart TB
  subgraph A[Analogical Constellation]
    A1[Correspondence] --- A2[Difference]
    A2 --- A3[Analogy limits]
  end
  subgraph L[Logical Constellation]
    L1[Propositions] --- L2[Conditions]
    L2 --- L3[Validity / contradiction]
  end
  subgraph S[Semantic Constellation]
    S1[Concepts] --- S2[Definitions]
    S2 --- S3[Sources / usage]
  end
  A --> X[Analytics + logical checks + semantic synthesis]
  L --> X
  S --> X
  X --> N[Candidate new medusa]
  N --> E[Epistemic Meta-Constellation]
  E --> E1[Source-defined]
  E --> E2[Derived / interpreted]
  E --> E3[Contradicted / unresolved]
  E -->|audited feedback| A
  E -->|audited feedback| L
  E -->|audited feedback| S
```
