# Child Repository Bootstrap — Neural Pattern Library

**Target repository:** `tribal-archery/neural-pattern-library`  
**Visibility:** recommend private during corpus assembly; public only after source/licensing and security review.  
**Status:** not yet created.

## Proposed directory structure

```text
neural-pattern-library/
├── README.md
├── GOVERNANCE.md
├── schemas/
│   ├── pattern.schema.json
│   ├── relation.schema.json
│   └── experiment.schema.json
├── corpus/
│   ├── medusot/
│   ├── neural-patterns/
│   ├── graph-configurations/
│   ├── layer-configurations/
│   └── source-register/
├── relations/
│   ├── typed-edges.jsonl
│   └── candidate-edges.jsonl
├── experiments/
│   ├── runs/
│   ├── evaluations/
│   └── benchmarks/
├── snapshots/
├── audit/
└── exports/
```

## Repository rules

1. One immutable record per pattern version.
2. Keep source text and model-generated analysis in separate fields/files.
3. Store source hash and exact anchor whenever available.
4. Do not infer that the reported 48 medusot or 140,000 parameters are measured implementation facts; preserve them as project-reported values until a reproducible inventory verifies them.
5. Preserve original diagrams and source files; derived graph representations must link back to them.
6. AI proposals go to candidate files or pull requests, never directly into canonical records.
7. Use pull requests and CODEOWNERS/human review for accepted corpus changes.
8. Never store API keys, tokens, or private source material in a public repository.

## Initial import sequence

- Create the repository in GitHub.
- Copy this directory's `schemas/`, `examples/`, and `GOVERNANCE.md` starter material.
- Import source records in batches while retaining file provenance.
- Run schema validation and deterministic organization.
- Review AI-generated candidates before merging.

The current connected GitHub integration in this session has no repository-creation action. Therefore this file is a bootstrap plan, not evidence that the child repository exists.
