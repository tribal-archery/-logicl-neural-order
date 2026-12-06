# Semantic 180 — Distributed Medusa Compute Architecture (Draft v0.1)

Status: architecture proposal; not a deployed neural network.

## Goal
Build the Semantic 180 system as three staged processing hierarchies:
1. **Mילות ההיגיון** — foundational definitions, distinctions, typed relations and source boundaries.
2. **מורה הנבוכים** — source-grounded concept structures and deeper semantic relations.
3. **אבולעפיה** — later expansion into letter, phonetic, permutation and linguistic-conceptual systems.

The first two hierarchies are the initial implementation and evaluation gate. Abulafia is integrated only after the first two pass source-grounded tests.

## Important resource distinction
“2 GB” is a planning budget, not evidence that a neural model or hardware has been provisioned. Storage for model weights, weights loaded in RAM, working memory, CPU/GPU compute and the source corpus are different resources.
A weight file stored on disk does not consume RAM until loaded; once loaded, it does. Therefore no design can promise “no RAM or CPU disadvantage” from a 2 GB figure alone. Runtime profiling on the actual host is required.

## Proposed initial budget
Treat 2 GiB as the initial **resident RAM ceiling for the prototype**, not as 2 GiB of weights plus additional RAM:
- Up to 1.0 GiB: resident model weights / inference engine allocations.
- Up to 0.5 GiB: active working set (context, activations, temporary tensors, routing buffers).
- Up to 0.25 GiB: orchestration, queues, indexes and caches.
- 0.25 GiB: safety reserve for runtime, fragmentation and OS variability.

The model weights may be stored separately on disk/object storage; loading must be lazy and bounded by the resident budget. The source corpus and provenance records are stored separately and are not trained into weights by default.

## Three processing hierarchies
Each hierarchy is a logical service with small worker modules, not a physical CPU or “nanoprocessor”. Start with sequential or bounded-concurrency execution; do not start all workers simultaneously.

### H1 — Mילות ההיגיון (first gate)
Workers:
- source_ingest: ingest exact text, edition/page/line references and hashes.
- term_boundary: identify terms and preserve source definitions.
- relation_typer: create typed relations; distinguish identity, analogy, inclusion, contrast and dependency.
- source_auditor: mark each claim as source semantics, interpretation or contradiction/unsupported claim.

### H2 — מורה הנבוכים (second gate)
Workers:
- passage_locator: locate exact passages and context.
- concept_mapper: map terms to source-bounded concepts without collapsing distinct uses.
- cross_reference: connect passages while preserving the direction and type of each relation.
- interpretation_auditor: separate explicit source statements from proposed readings.

H2 may call H1's validated distinction and relation services. It must not overwrite H1 source records.

### H3 — אבולעפיה (later gate)
Workers:
- text_ingest: preserve manuscript/edition and passage provenance.
- grapheme_phoneme_mapper: represent letters, vocalization and phonetic features only where supported by the source.
- permutation_mapper: represent documented combinations and operations without assuming equivalence.
- source_auditor: verify each mapping and keep uncertain readings unresolved.

H3 remains disabled until H1 and H2 pass acceptance tests.

## Distributed execution and resource manager
- One central scheduler assigns work by hierarchy, priority and available memory.
- Workers are stateless where practical; state is persisted as versioned, content-addressed records.
- Use bounded queues, back-pressure, timeouts, cancellation and per-worker memory limits.
- Load only the model/adapter needed for the current task; unload or evict inactive modules.
- Prefer CPU-friendly quantized small models or deterministic symbolic routines for routing and validation. Model choice must follow benchmarks, not assumption.
- Avoid duplicate copies of weights; share one read-only model instance where the runtime supports safe sharing.
- Do not parallelize memory-heavy workers unless measurements show adequate headroom.
- Preserve source text, citations, hashes and audit trails outside model weights.

## Evaluation gate: the Makom prototype
Use “מקום” as the first end-to-end test term:
1. Ingest exact source passages from Mילות ההיגיון and מורה הנבוכים.
2. Create distinct, typed senses/relations only where the sources support them.
3. Test a Shabbat-halakhic question as an external-domain transfer task.
4. Require exact source citations, separation of source semantics and interpretation, and explicit unknowns.
5. Compare against a baseline model without the Medusa graph.
6. Measure accuracy, unsupported-link rate, citation precision, peak RAM, CPU time, latency and repeatability.

A successful answer generated while the model is guided by the graph is not, by itself, proof that the graph independently performed the reasoning. The evaluation must log which nodes and source records were actually retrieved and used.

## Acceptance criteria before expansion
- H1 and H2 source records are reproducible and versioned.
- No silent replacement of source wording or definitions.
- Every edge has a relation type, provenance and confidence/status.
- Unverified lexical candidates are never presented as established definitions.
- Makom tests pass a predeclared rubric and independent review.
- Peak memory remains within the measured host budget under load.
- H3 is enabled only after these criteria are met.

## Deployment status
This document specifies a staged architecture. It does not add trained weights, allocate physical processors, deploy a neural runtime, or establish that a 2 GiB system is currently running. Those require model artifacts, a host/runtime, dependency configuration, tests and measured deployment evidence.
