# Neural Pattern Brain — Second-Brain Prototype

**Status:** design + deterministic prototype scaffold. No trained neural network or live AI provider is connected yet.

## Purpose

The Neural Pattern Brain is the organizing and metacognitive layer for a separate repository, **Neural Pattern Library**. It ingests versioned pattern records and proposes organization, relations, clusters, duplicate candidates, missing provenance, and review queues.

It does not own or rewrite source meaning. It does not silently alter the Semantic 180 core repository.

## Two-repository arrangement

- Parent repository: `tribal-archery/-logicl-neural-order`
  - hosts the Second-Brain controller, schemas, governance rules, tests, and integration contract.
- Intended child repository: `tribal-archery/neural-pattern-library`
  - stores the full pattern corpus: medusot, graph configurations, node/edge patterns, layer configurations, experiments, traces, and version history.
- The child repository has not been created by this commit. The connected GitHub actions available in this session support reading and writing files/branches but do not expose repository creation. The bootstrap specification is in `NEURAL_PATTERN_BRAIN/CHILD_REPOSITORY_BOOTSTRAP.md`.

## Components

1. **Ingestion** — accepts JSON/JSONL pattern records and preserves source IDs, source hashes, timestamps, and original payloads.
2. **Normalizer** — validates required fields and canonicalizes only structural metadata; never rewrites source text.
3. **Pattern index** — indexes pattern IDs, types, tags, relations, source anchors, and versions.
4. **Organizer agent** — proposes clusters, typed links, duplicate candidates, gaps, and review tasks.
5. **Verifier** — rejects unsupported relations, missing provenance, hidden type changes, and unmarked interpretations.
6. **Human decision gate** — accepts/rejects proposals; accepted changes become new versions.
7. **Audit ledger** — records input hash, organizer version, model/provider metadata, proposal, reviewer decision, and resulting commit.

## Three claim states

- `semantics`: directly supported by the source boundary.
- `interpretation`: proposed relation or inference, explicitly marked.
- `falsehood`: contradicted by the source or a hidden boundary shift.

Missing evidence is an unresolved/LOCK state, not a fourth claim state.

## Current implementation boundary

The included Python organizer is deterministic and rule-based. It groups records by explicit pattern type and shared tags, and emits candidate relations for human review. It is not an AI model, does not learn weights, and does not claim neural cognition. A provider-neutral AI adapter contract is specified separately and remains unconnected until a model endpoint and credentials are configured securely.

## Run

```bash
python NEURAL_PATTERN_BRAIN/organizer/organize_patterns.py \
  --input NEURAL_PATTERN_BRAIN/examples/patterns.json \
  --output /tmp/pattern-organization-proposals.json
```

## Safety invariants

- Original source records are immutable.
- All proposed edges are typed and carry provenance or are marked interpretation.
- No automatic promotion of interpretations to semantics.
- No automatic overwrite of the child corpus.
- Human approval required for writes.
- Model/provider identity is replaceable and recorded.
- No credentials are committed.
