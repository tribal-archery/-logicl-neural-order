# Semantic 180 — Bat-Ayin Graph Architecture Addendum

**Status:** architecture clarification derived from the two visual references supplied on 2026-12-10. This document records the intended graph form; it does not claim that the depicted network is already implemented, trained, or operational.

## 1. Architecture identified by the visual references

The intended structure is a **heterogeneous, typed, source-bounded information graph**. It is not merely a flat list of concepts, a single similarity graph, or a conventional sequence of model layers.

The second visual reference emphasizes a dense network of information nodes and many-to-many relations. The first places a focused inner system ("Bat-Ayin") within a wider receptor network and shows several distinct knowledge/evidence categories around that focus.

The architecture therefore has two complementary views:

- **Network view:** the full graph of information units and their typed relations.
- **Bat-Ayin view:** a selected focus or active subgraph, inspected through a chosen lens and resolution while retaining its links to the wider graph.

The eye image is a visual metaphor for focus and integration. It is not evidence of biological equivalence or a literal neural eye.

## 2. What the graph contains

### Nodes

A node is a stable information unit. Depending on the source and task, a node may represent:

- an exact source passage or locator;
- a term or concept in a specific source context;
- a definition or boundary stated by a source;
- an observation or recorded datum;
- a claim awaiting classification;
- an interpretation, explicitly marked as such;
- a knowledge/evidence state;
- a processor or capability record;
- an unresolved question or unknown.

These node categories must remain distinguishable. A term node is not the same thing as its source passage, a claim about it, or a model-generated interpretation.

### Edges

An edge is a typed, directed or explicitly undirected relation between identified nodes. Existing network-specification relation types remain the allowed baseline:

- Parent
- Semantic
- Logical
- Linguistic
- Source
- Contrast
- Dependency
- CrossChapter

Every edge must retain:
- stable relation ID;
- source and target node IDs;
- relation type and direction;
- exact source references / locators;
- evidence excerpt or locator;
- status: proposed, verified, or rejected;
- reviewer and review date where verified.

Name similarity, embedding proximity, visual proximity, or co-occurrence alone cannot establish semantic identity or a verified edge.

## 3. Distinct information kinds must not be collapsed

The first visual reference visibly distinguishes receptor activity and several epistemic categories, including faith/belief, tradition, established knowledge, doubt-removal, and self-representation. These labels are retained here as visual-reference labels; their exact technical definitions and relations require their own source specifications.

The graph must therefore support multiple typed information kinds without forcing them into one undifferentiated "knowledge" field.

In particular:
- source statement ≠ interpretation;
- belief or tradition label ≠ verified knowledge claim;
- evidence record ≠ confidence score;
- node similarity ≠ semantic relation;
- model representation ≠ source meaning;
- active focus ≠ the entire graph.

No hierarchy among these categories is asserted by the image alone.

## 4. Bat-Ayin as focused graph traversal

Bat-Ayin is treated here as the name of the inner focus shown in the visual reference. Operationally, the focus selects a bounded subgraph for inspection.

A focus operation should record:
1. the initiating node or query;
2. the selected lens (logical, semantic, analytic, architectural, temporal, spatial/physical, mathematical, or source/provenance);
3. the selected resolution / depth;
4. the nodes and edges included;
5. the reason each relation was traversed;
6. the source boundary and unresolved items;
7. the output and its evidence status.

Changing focus or resolution changes what is inspected; it does not change the underlying source or silently rewrite graph relations.

## 5. Receptor network and integration

The receptor network is the graph-facing mechanism that identifies candidate nodes and relations relevant to a query. Candidate retrieval and verified semantic connection are separate operations:

Query → Candidate receptors → Source-bound inspection → Typed relation checks → Anti-drift gates → Focused subgraph → Evidence-linked output / abstention

A receptor match may be proposed from lexical, structural, contextual, or learned signals. It becomes a verified relation only after the required source locator and review are present.

The integration stage must preserve multiple paths and disagreements. It must not average incompatible meanings into a synthetic definition.

## 6. Relationship to the existing Meduzot design

This addendum clarifies the graph architecture; it does not replace the existing 175-unit / 14-chapter target topology or its source requirements.

- Meduzot remain bounded knowledge units with source-defined content.
- The integrated graph connects units through typed, evidence-bearing edges.
- Chapter-level grouping does not authorize a chapter to rewrite a term's source definition.
- Cross-chapter relations remain separately typed and evidenced.
- The current 48-node concept index is provisional and explicitly reports that its neural engine, trained weights, and activation engine are not running.
- The processor registry is an untrained architecture scaffold, not proof of semantic competence.

## 7. Source boundary and anti-drift controls

Every node and edge must distinguish:
- what the source explicitly states;
- what is normalized for storage;
- what is inferred or proposed;
- what remains unknown.

The three claim states remain exactly:
- **סמנטיקה** — what the source defines or states within its boundary;
- **פרשנות** — an inference, extension, or hypothesis beyond the source statement;
- **שקר** — contradiction, concealed boundary change, or unsupported content presented as source knowledge.

Insufficient evidence triggers abstention / LOCK. It does not create a fourth claim state.

The graph must block:
- unmarked expansion or narrowing of a term;
- conversion of similarity into identity;
- conversion of interpretation into source fact;
- unsupported edge direction or hierarchy;
- missing-source completion by a model;
- summaries or visualizations that erase distinctions.

## 8. Implementation boundary

This document specifies the intended representation and inspection behavior. It does not establish:
- a deployed graph database;
- a trained neural graph model;
- learned weights or a live activation engine;
- measured performance improvement;
- a completed mapping of all 175 terms or 14 chapters.

Those remain implementation and validation tasks. The first reproducible milestone is a small source-verified subgraph with typed nodes and edges, traceable focus selection, anti-drift tests, and repeatable evaluation.

## 9. Reference relationship

This addendum should be read alongside:
- MEDUZOT/NEURAL_MEDUSA_NETWORK_SPEC_V1.md
- MEDUZOT/index.json
- MEDUZOT/processor_registry.json
- docs/SEMANTIC180_ARCHITECTURE_MAPS.md
- docs/SEMANTIC180_PERSONA_OPERATING_SPEC_V1.md

The visual references motivate the graph/focus clarification; the source corpus remains the authority for all source-specific semantic content.
