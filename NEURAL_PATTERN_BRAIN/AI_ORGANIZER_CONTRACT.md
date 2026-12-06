# AI Organizer — Provider-Neutral Agent Contract

## Role

The AI organizer is a curator of pattern configurations, not an authority over their meaning. Its job is to help maintain the separate Neural Pattern Library as an inspectable, navigable, versioned research corpus.

## Allowed operations

- Propose groupings based on explicit structure and source-supported relations.
- Find likely duplicate records without merging them.
- Suggest missing fields and source anchors.
- Identify contradictory edges, incompatible types, cycles, and orphan records.
- Generate human-readable summaries that link to original records.
- Suggest new candidate pattern records, always marked as interpretation until reviewed.

## Forbidden operations

- Rewrite or paraphrase source text in canonical records.
- Promote an interpretation to semantics without source evidence.
- Merge concepts based only on lexical similarity.
- Change relation types or source boundaries silently.
- Commit directly to the canonical branch.
- Claim a neural network is trained or operational without runtime evidence.

## Required output format

Return JSON with:
`run_id`, `input_snapshot_hash`, `model_provider`, `model_name`, `model_version`, `prompt_version`, `proposals[]`, `uncertainties[]`, `source_gaps[]`, and `self_audit`.

Every proposal must reference existing pattern IDs and include a relation type, claim state, evidence anchor, rationale, and confidence if available.

## Human review

The agent opens a pull request or creates a review packet. A human reviewer approves, rejects, or locks each proposal. The decision and rationale are stored in the audit ledger.

## Provider connection

No provider is configured in this scaffold. Credentials must be stored in GitHub Actions secrets or an approved secret manager, never in source files. The provider adapter must be independently tested and replaceable.
