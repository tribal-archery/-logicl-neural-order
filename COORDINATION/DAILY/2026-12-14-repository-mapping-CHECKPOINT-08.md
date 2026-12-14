# Semantic 180 Repository Mapping — Checkpoint 08

**Prepared:** 2026-12-14
**Scope:** read-only inventory and bounded source inspection. No product code changed.

## Inventory evidence

Fresh GitHub repository-list calls returned 9 repositories for tribal-archery, 42 for AmbassadorOv and 16 for Quadruple-Multilevel-projection-project: 67 accessible repository entries. This is not a claim that all 67 belong to Semantic 180.

## Files inspected

| Repository / path | Status | Evidence |
|---|---|---|
| tribal-archery/-logicl-neural-order/COORDINATION/SEMANTIC180_MESSAGE_BOARD.md | AVAILABLE | Read from coordination/semantic180-message-board; blob 4f6298880b25d31495302e8761888113b599e58a. |
| docs/SEMANTIC180_GITHUB_SOURCE_INVENTORY_2026-12-10.md | AVAILABLE | Inventory of high-relevance source locations; scope limitation explicit. |
| MEDUZOT/index.json | AVAILABLE | Blob 8580ce3f29557cc5cf8c9e3e4c35c8694e5e602a; schema v1, count 48, scope based on supplied extraction summary, Moreh Nevukhim I:1–30. |
| MEDUZOT/processor_registry.json | AVAILABLE | Blob 93da1a11bbb9583044fd003737ff0af8c169e9a5; explicitly untrained, no labeled training corpus or trained weights. |
| NEURAL_ORCHESTRATION/ARCHITECTURE_V1.md | AVAILABLE | Blob 68c171349aedc8f9c24d3a795de7bcde9eb07539; architecture specification, shared envelope and decision gate. |
| KRAKEN_0.7/run_demo.py | AVAILABLE | Blob d298ea5e9aa0f9f18c94b2f8cea9e43116c5b72b; synthetic inputs, untrained status, imports assembly and super_medusa. |
| AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS/README.md | AVAILABLE | Blob f41d34bb0019e03f269a723f424f38856bfa6c44; classifier, retriever and reasoning agents; clone instructions point to sachi097/multi-agent-orchestator. |
| AmbassadorOv/multi-agent-orchestator/README.md | AVAILABLE | Same README blob SHA as ARTIFICAL-LOGICAL-ORDERS; README-level match only. |
| AmbassadorOv/WANGA-LAB.-01/README.md | AVAILABLE | Blob a8921f0cf0335ec31d953775930614c5f5568270; calls this repository canonical research/engineering repository. |
| Quadruple-Multilevel-projection-project/WANGA-LAB/ARCHITECTURE_REGISTRY.json | AVAILABLE | Blob c73e30ded5b4a4b5f04e209aa2319473dcf2458b; repository field says AmbassadorOv/WANGA-LAB. Registry statuses are declarations, not deployment evidence. |
| tribal-archery/MAM-parsed/README.md | AVAILABLE | Blob fd3cb6f1ff1ec8a77b8d1226e4e7b314ef38105c; 24-book plain/plus parsed JSON, Google Sheet source, format not stable. |
| tribal-archery/MAM-parse/README.md | AVAILABLE | Blob 81b33fc9b74790d7fd5f56aa8adc7d45d6a96324; one-line description. |
| AmbassadorOv/deterministic-source-guard/README.md | AVAILABLE | Blob fdc405343bd00ad61f74c636b50314569999dfb9; title only, no implementation evidence. |
| AmbassadorOv/Project-AI231-Miorna/README.md | AVAILABLE | Blob f7f99eedbf6a402bd62da008c884fc0eccf95095; MIOMA-1/Kraken-36 research track; hardware capability remains research objective. |
| Quadruple-Multilevel-projection-project/ARK-KERNEL-OVERSIGHT/README.md | AVAILABLE | Blob 0d8d8445027549ac2ce08a40a7cce2379a1ef0c0; title only. |

## Coverage classification

- **AVAILABLE:** the three owner-scoped inventory calls and all files listed above.
- **MISSING:** no whole repository or component is declared absent based only on this bounded read. README-only projects do not establish implementation; their implementation remains NOT_SCANNED.
- **NOT_SCANNED:** full trees, manifests, imports, submodules, dependency lockfiles, full ancestry/tree comparison for the two Multi-Agent repositories, WANGA/ARK implementations, MAM parser/runtime dependencies, remaining repositories, tests and CI.

## Candidate relationships — not established dependencies

1. MAM-parsed may be a source-data candidate for Semantic 180; no ingestion job, import or provenance binding to MEDUZOT was inspected.
2. ARTIFICAL-LOGICAL-ORDERS and multi-agent-orchestator have identical README blob SHAs and describe the same three-agent design. Git ancestry and full tree identity are unchecked.
3. WANGA-LAB registry points to AmbassadorOv/WANGA-LAB, while WANGA-LAB.-01 README calls itself canonical. Canonical identity is unresolved.
4. Project-AI231-Miorna describes an AI231/WANGA relationship to MIOMA-1/Kraken-36. No code-level link to Semantic 180 Kraken 0.7 was established.
5. deterministic-source-guard may conceptually overlap with Orchestrator evidence verification; its README contains no executable implementation evidence.

## Mermaid architecture map

Solid arrows are limited to relationships described in inspected files. Dashed arrows are candidate relationships.

```mermaid
flowchart TD
  subgraph S180["tribal-archery / -logicl-neural-order"]
    IDX["MEDUZOT index — 48 records"]
    REG["Processor registry — scaffold / untrained"]
    ENG["Meduzot processor engine"]
    KRAKEN["Kraken 0.7 synthetic demo"]
    ORCH["Neural Orchestration V1 specification"]
    SCHEMA["Shared task/result envelope"]
    IDX --> REG --> ENG
    KRAKEN --> ENG
    ORCH --> SCHEMA
  end
  MAM["tribal-archery / MAM-parsed"]
  MAMP["tribal-archery / MAM-parse"]
  ART["AmbassadorOv / ARTIFICAL-LOGICAL-ORDERS"]
  MAO["AmbassadorOv / multi-agent-orchestator"]
  W1["AmbassadorOv / WANGA-LAB.-01"]
  W2["Quadruple / WANGA-LAB registry"]
  GUARD["AmbassadorOv / deterministic-source-guard"]
  AI231["AmbassadorOv / Project-AI231-Miorna"]
  ARK["Quadruple / ARK-KERNEL-OVERSIGHT"]
  MAM -. "candidate source; ingestion unverified" .-> IDX
  MAMP -. "possible parser relationship" .-> MAM
  ART -. "README match; ancestry unverified" .-> MAO
  ART -. "candidate orchestration comparison" .-> ORCH
  GUARD -. "candidate evidence-control overlap" .-> ORCH
  W1 -. "canonical identity conflict" .-> W2
  AI231 -. "research-track relation only" .-> KRAKEN
  W2 -. "candidate oversight relation" .-> ARK
```

## Requested next actions

| Owner | Action | Acceptance evidence |
|---|---|---|
| Repository maintainer | Approve in-scope repository allowlist | Approved owner/repository list and canonical branch |
| Multi-Agent maintainer | Resolve relationship between the two repositories | Git ancestry, default-branch commit SHAs and full tree SHAs |
| WANGA maintainer | Resolve canonical WANGA identity | Maintainer decision and matching registry/path evidence |
| MAM/source owner | Establish whether MAM-parsed is an approved source | Versioned source locator, permissions and ingestion/provenance contract |
| Kraken owner | Verify imported modules and dependencies | Full tree paths, dependency manifest and reproducible test log tied to commit |
| Orchestration owner | Provide executable contract and test evidence | Schema versions, adapter implementations and CI run tied to commit |

**Boundary:** read-only inspection only. No product code, runtime schema, source corpus, Kraken, FEK/REL, Meduzot or Orchestrator files were modified. No tests or CI were run. No direct contact with other models is claimed.