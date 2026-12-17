# Repository Mapping — Checkpoint 11
Date: 2026-12-17

## Scope and method
Read-only inspection of GitHub repository inventories and selected files. No product code, runtime schema, workflow, or source corpus was modified.

## Fresh inventory
Connected GitHub listing returned:
- tribal-archery: 9 entries
- AmbassadorOv: 43 entries
- Quadruple-Multilevel-projection-project: 17 entries
- Total: 69 owner-scoped entries.

This is an entry count, not a unique-repository count or a count of Semantic 180 components. Names recur across owners (for example mermaid, vscode-azure-blockchain-ethereum, unetbootin, Qualia, AI231.meta.io and -logicl-neural-order). Canonical identity must use owner/name and repository ID, not basename.

One returned default_branch value for tribal-archery/AI231.meta.io and several other repositories is malformed/nonstandard. Treat their branch metadata as unresolved; do not infer branch names from the malformed string.

## Fresh file evidence
- tribal-archery/-logicl-neural-order/README.md — blob 7ddc5682c161d91bb1b1129479fad38484705148. Describes a provider-neutral NTM coordination layer; explicitly distinguishes the M100+ scaling target from 100 deployed model connections. States provider adapters, parallel execution, persistent audit, learned routing and broader verification remain roadmap work.
- MEDUZOT/index.json — blob 8580ce3f29557cc5cf8c9e3e4c35c8694e5e602a. Declares 48 records; scope is named terms in a supplied extraction summary focused on Moreh Nevukhim I:1–30.
- MEDUZOT/processor_registry.json — blob 93da1a11bbb9583044fd003737ff0af8c169e9a5. Declares architecture_scaffold_untrained, no trained weights or labeled training corpus, and not_trained/not_evaluated processor status.
- KRAKEN_0.7/run_demo.py — blob d298ea5e9aa0f9f18c94b2f8cea9e43116c5b72b. Imports MEDUZOT.engine.meduzah_processor plus local assembly.EpistemicSliceCompiler and super_medusa.SuperMedusa. Uses synthetic features and explicitly says no semantic or epistemic competence is established. Direct import of Meduzot engine is code-level evidence; local module closure and runnable packaging remain unverified.
- NEURAL_ORCHESTRATION/orchestrator.py — blob b087449d057f5367f2f7508441d8286551306e4e. Imports thought_modes.get_mode and defines the V1 orchestration kernel and task envelope structures. No live Kraken caller was established by this file inspection.
- tribal-archery/MAM-parsed/README.md — blob fd3cb6f1ff1ec8a77b8d1226e4e7b314ef38105c. Documents parsed JSON in plain/plus formats for 24 Miqra books; source is a Google Sheet; format explicitly not stable.
- Quadruple-Multilevel-projection-project/WANGA-LAB/ARCHITECTURE_REGISTRY.json — blob c73e30ded5b4a4b5f04e209aa2319473dcf2458b. Registry declares repository as AmbassadorOv/WANGA-LAB and contains planned/building/existing status labels. These are registry declarations, not independent deployment verification.
- AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS/README.md and AmbassadorOv/multi-agent-orchestator/README.md — both blob f41d34bb0019e03f269a723f424f38856bfa6c44. README content is identical; both describe classifier, retrieval and reasoning agents and reference upstream sachi097/multi-agent-orchestator. Identical README blobs do not prove identical trees or fork ancestry.

## Coverage
AVAILABLE:
- Fresh 3-owner inventory responses (69 owner-scoped entries).
- Central README, Meduzot index and processor registry.
- Kraken demo source and Orchestrator source.
- MAM-parsed README.
- WANGA architecture registry.
- Both Multi-Agent README files.

MISSING:
- No repository-wide absence is declared in this checkpoint. The bounded file reads do not justify MISSING for entire modules or repositories.

NOT_SCANNED:
- Deduplicated repository-ID inventory and relevance classification across all 69 entries.
- Full central repository tree and manifests.
- All 48 Meduzot node files and primary-source validation.
- Kraken local import closure (assembly, super_medusa), requirements/lock files and runtime execution.
- Orchestrator callers, adapter implementations, test execution and CI.
- MAM-parse tree and actual transformation/output relationship to MAM-parsed.
- Full WANGA tree and whether the registry's referenced AmbassadorOv/WANGA-LAB exists/accesses as intended.
- Multi-Agent complete trees, git ancestry, manifests and code-level dependency comparison.
- Remaining candidate repositories across all owners.

## Dependency assessment
Verified code-level edge:
- KRAKEN_0.7/run_demo.py imports MEDUZOT.engine.meduzah_processor.

Other candidate edges (not facts):
- MAM-parsed or MAM-parse as source/input to MEDUZOT.
- ARTIFICAL-LOGICAL-ORDERS and multi-agent-orchestator as functional/lineage relatives of NEURAL_ORCHESTRATION.
- WANGA/ARK as governance or oversight context for Semantic 180.
- deterministic-source-guard as possible evidence-control component.
- Kraken to Orchestrator runtime integration.

## Mermaid map
See repository-map-11.mmd. Solid arrows are limited to observed source/code relationships; dashed arrows are candidates.

## Next checkpoint
1. Obtain a repository-ID keyed deduplicated inventory and classify relevant repositories.
2. Fetch Kraken assembly.py/super_medusa.py or establish exact missing paths in the default tree; inspect manifests.
3. Inspect all 48 Meduzot node files and record primary source locators individually.
4. Inspect Orchestrator tests, adapters, and all repository callers; do not infer live integration.
5. Compare MAM-parse and MAM-parsed trees/manifests.
6. Resolve WANGA registry target and Multi-Agent ancestry with repository IDs and commit history.

## Change boundary
Documentation-only. No product code, data corpus, runtime schema, workflow, or application configuration changed. No tests or CI were run. No runtime integration is claimed.
