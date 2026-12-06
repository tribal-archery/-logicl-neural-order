# Neural Pattern Brain — Architecture

## Responsibility split

| Component | Responsibility | Must not do |
|---|---|---|
| Semantic 180 core | Source-bounded semantic definitions and constraints | Delegate meaning ownership to the organizer |
| Pattern Library | Canonical storage of pattern records and versions | Silently mutate accepted source records |
| Second-Brain controller | Index, organize, detect relations and coordinate review | Declare a proposed relation to be source semantics |
| AI organizer | Suggest clusters, links, gaps, and questions | Commit changes or rewrite source text |
| Verifier | Check schema, provenance, type compatibility, and source support | Invent missing evidence |
| Human gate | Accept/reject proposals | Hide rejected proposals from the audit trail |

## Data flow

```mermaid
flowchart TD
  A[Pattern Library repository] --> B[Ingestion + immutable snapshot]
  B --> C[Schema validation + normalization]
  C --> D[Pattern index]
  D --> E[Organizer: deterministic rules + optional AI proposals]
  E --> F[Verifier: provenance / types / boundaries]
  F --> G{Human decision gate}
  G -->|Accept| H[New version + pull request]
  G -->|Reject| I[Rejected proposal + reason]
  G -->|Needs evidence| J[LOCK queue]
  H --> K[Audit ledger]
  I --> K
  J --> K
```

## Pattern record

Each pattern record must preserve:
- stable ID;
- label and pattern family;
- original description (verbatim or source-extracted);
- source document, edition, page/section/passage and source hash;
- source claim state;
- typed incoming/outgoing relations;
- layers and medusa membership;
- implementation status (concept / schema / prototype / running / measured);
- version and parent version;
- unresolved questions.

## Relation types

Initial relation vocabulary:
- `contains`
- `part_of`
- `depends_on`
- `routes_to`
- `constrains`
- `derived_from`
- `contrasts_with`
- `same_source_as`
- `candidate_similarity`

Similarity is never identity. A relation that is not directly stated by a source must be marked `interpretation`.

## Brain-like organization functions

The metaphor “second brain” is implemented as explicit software functions, not as a claim of biological equivalence:
- working index: active patterns and current tasks;
- long-term store: versioned pattern corpus;
- associative retrieval: tag/source/type indexes;
- consolidation: proposed clusters and duplicate candidates;
- metacognitive monitor: missing evidence, contradiction and drift reports;
- episodic memory: run traces and review decisions;
- executive control: task queue and human decision gate.

## AI organizer contract

Input: validated, immutable pattern records plus allowed source context.

Output: JSON proposals only:
- cluster suggestions;
- typed relation suggestions;
- possible duplicates;
- missing metadata;
- contradictions or boundary risks;
- questions requiring source review.

Every proposal must include:
- `proposal_id`;
- referenced record IDs;
- relation/cluster type;
- claim state;
- evidence anchors;
- confidence (if model provides one);
- explanation;
- organizer/model/version metadata.

The model cannot write directly to the canonical library. It submits proposals to the verifier and human gate.

## Deployment stages

1. Schema + deterministic organizer (this commit).
2. Child repository creation and corpus import.
3. Search/index service and audit ledger.
4. AI provider adapter behind environment variables/secrets.
5. Evaluation on manually adjudicated pattern sets.
6. Optional learned ranking only after labeled data and reproducible evaluation.
