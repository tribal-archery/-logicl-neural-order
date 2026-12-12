# Talmudic Operators — Golem Stage (C1 + C2)

Status: PROVISIONAL research scaffold. Execution scope: C1 Attribution and C2 Temporal Revision only. C3+ dialectical operators remain blocked. This package is not yet an implemented or independently validated compiler.

## Purpose
A source-grounded deterministic operator layer for claims extracted from Mishnah and related corpora. Operators are state-transition instructions, not free-form reasoning prompts. Every transition preserves provenance and writes an auditable trace.

## Hard constraints
1. A claim cannot enter a gate without a valid source reference (E_PROVENANCE).
2. Neural components may propose candidates only; they cannot assign truth or commit claims.
3. C1 changes attribution state A only.
4. C2 changes temporal/version state V only.
5. T is never inferred from a neural score or Shev weight.
6. P=COMMITTED is permitted only after successful C1/C2 resolution.
7. C3+ operators always return E_SCOPE without mutation.
8. Source wording, normalized extraction, and interpretation remain separate records.
9. Outputs are replayable from input, source references, operator registry version, and trace.
10. Missing authorship or chronology is preserved as unknown, not guessed.

## Package map
- docs/ARCHITECTURE.md — state machine, gates, Mishnah knowledge-object role, 320° abstract-point projection.
- schemas/claim-state.schema.json — claim and state envelope.
- schemas/operator-registry.yaml — active and blocked operator registry.
- src/golem_engine.py — deterministic C1/C2 pair-gate prototype (not yet integrated into a service).
- tests/ — acceptance matrix and unit tests (written; not yet executed in CI).
- api/INTERFACE.md — proposed TNRL / Language Logic adapter contract.
- sources/SOURCE_CATALOG.md — Sefaria, Wikisource, MAM, and corpus-intake rules.
- research/EMERGENT_PATTERNS.md — candidate patterns and validation plan.

## Source discipline
The user-supplied Golem C1/C2 specification is the current design source for this compiler stage. Primary text editions and source revisions are evidence for individual claims. Structured exports are retrieval/indexing sources, not interchangeable editions. Derived corpora and embeddings are discovery aids only, never primary evidence.

Status vocabulary: PROPOSED, SOURCE_LOCATED, EXTRACTED, C1_CHECKED, C2_CHECKED, RESOLVED, UNRESOLVED, BLOCKED, HUMAN_REVIEWED.
