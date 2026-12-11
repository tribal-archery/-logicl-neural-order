# Semantic 180 — FEK/REL and Recursive Depth Interface Prototype

**Date:** 2026-12-11  
**Status:** isolated engineering prototype + proposed interface contract. Not production-ready.  
**Base:** master @ 6e286c1639b158a7b7b135f0408a0b4d823f2a2e

## 1. Evidence boundary

The existing repository defines typed source-bounded relations and requires source locators plus review for VERIFIED edges. The current meduzah processor creates independent, randomly initialized, untrained MLP instances. The orchestrator's AuditRecorder is in-memory. No FEK runtime lock, REL lifecycle, durable event store, recursive convolution engine, or central-site API was found in the inspected files.

The implementation below is deliberately narrower than those missing components.

## 2. Implemented isolated prototype

- `FEKSnapshot`: canonical JSON snapshot plus SHA-256 integrity digest.
- `RuntimeSession`: captures one validated FEK snapshot at run start; no runtime update method.
- `RELRelation`: immutable relation record with candidate → verified or candidate → rejected transitions. Verification requires source references and a reviewer/review-record reference.
- `InMemoryEventJournal`: append-only process-local event list with a hash chain and integrity check.

This is a workflow gate, not a source authenticity verifier or semantic truth engine. Supplying a locator string does not prove that the source exists or supports the relation. A review-record reference is a required trace field, not independent proof that a human review occurred.

## 3. Explicitly not implemented

- Durable database/file-backed event storage, concurrency control, signatures, key custody, or tamper-proof external anchoring.
- FEK schema governance, authorization to change FEK between runs, or cross-process locking.
- Source resolution, boundary extraction, or semantic verification of REL.
- Contradiction detection.
- Recursive convolution.
- Trained neural model or promotion of neural outputs to evidence.
- Production integration with Kraken, MEDUZOT, orchestrator, or central site.

## 4. Recursive depth-Medusa interface proposal (CANDIDATE)

The following fields are a proposed handoff contract only; they are not asserted to exist in another lane:

- `medusa_id`, `node_id`, `parent_node_refs[]`
- `source_refs[]`, `boundary_refs[]`
- `relation_refs[]` with relation status retained
- `convolution_inputs[]`, `convolution_output_ref`
- `depth_path[]` (unbounded sequence; no artificial layer cap)
- `validation_status`: UNKNOWN / CANDIDATE / VERIFIED / REJECTED
- `interface_version`, `created_event_id`

A depth traversal must preserve the complete path and provenance at every expansion. Cycles must be represented and handled explicitly; they must not be silently truncated into a false hierarchy. A recursive convolution result is a derived artifact and must retain its input-node, edge, source, boundary, and algorithm-version references.

## 5. Integration dependency map

- MEDUZOT index → MeduzahProcessorRegistry → independent untrained processors: VERIFIED file/code dependency.
- Kraken demo → imports `assembly.EpistemicSliceCompiler` and `super_medusa.SuperMedusa`: VERIFIED imports in code; target files absent in inspected master tree.
- Orchestrator → in-memory AuditRecorder and VerificationGate: VERIFIED code dependency.
- FEK/REL prototype → standalone Python module: implemented on isolated branch; no production caller.
- Depth Medusa → recursive convolution → central-site API: CANDIDATE contract only; implementation and external interface UNKNOWN.

## 6. Acceptance boundary

The isolated unit tests cover snapshot stability, invalid digest rejection, REL transition gates, and event hash-chain integrity. They do not establish durable auditability, semantic correctness, contradiction detection, neural competence, or end-to-end integration. Merge remains blocked until tests run, interface contracts are reviewed, and CI succeeds on the proposed commit.
