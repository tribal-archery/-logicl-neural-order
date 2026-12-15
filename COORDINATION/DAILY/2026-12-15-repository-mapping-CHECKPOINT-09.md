# Semantic 180 — Repository Mapping Checkpoint 09

**Date:** 2026-12-15
**Status:** PARTIAL INVENTORY / DEPENDENCY REVIEW
**Scope:** Accessible repositories under tribal-archery, AmbassadorOv, and Quadruple-Multilevel-projection-project. Repository inventory and selected source-file inspection only.
**Product-code changes:** NONE.

## 1. Fresh repository inventory

GitHub list_repositories returned:
- tribal-archery: 9 repositories
- AmbassadorOv: 42 repositories
- Quadruple-Multilevel-projection-project: 16 repositories
- Total: 67 repository entries across these three owner scopes.

This is an access inventory, not a count of Semantic 180 components. The same repository names appear under more than one owner (for example, -logicl-neural-order, AI231.meta.io, Qualia, branches-, mermaid, and vscode-azure-blockchain-ethereum). Do not treat 67 entries as 67 unique repositories or 67 project dependencies. Some repositories have unusual default_branch metadata; their content was not assumed accessible from a valid branch.

## 2. Directly inspected evidence

### Central repository: tribal-archery/-logicl-neural-order
- README.md, blob `7ddc5682c161d91bb1b1129479fad38484705148`
- docs/SEMANTIC180_ARCHITECTURE_MAPS.md, blob `0c15bc3603c8969fb7545c5d82830f37b1a68fd9`
- MEDUZOT/index.json, blob `93da1a11bbb9583044fd003737ff0af8c169e9a5`
- MEDUZOT/engine/meduzah_processor.py, blob `eaee7beb426affd8df0eb9d59c98b5d289acaad5`
- KRAKEN_0.7/run_demo.py, blob `d298ea5e9aa0f9f18c94b2f8cea9e43116c5b72b`
- NEURAL_ORCHESTRATION/ARCHITECTURE_V1.md, blob `68c171349aedc8f9c24d3a795de7bcde9eb07539`
- NEURAL_ORCHESTRATION/orchestrator.py, blob `b087449d057f5367f2f7508441d8286551306e4e`
- NEURAL_ORCHESTRATION/tests/test_orchestrator.py, blob `e64ceb000557976726a8eafb3140872c2ff53424`
- Task schema, blob `a0bef3a92fc042b5df9ca65a0dc8e0499ea35b41`
- Result schema, blob `06dd1df7a4b480d421e4e7d355a988d4cf560518`

Findings:
- README identifies the repository as an evolving research architecture and explicitly says production readiness/AGI are not established.
- Architecture maps state that the maps are hypotheses, not evidence of operation.
- MEDUZOT index declares 48 entries and a scope based on a supplied extraction summary of Moreh Nevukhim I:1–30; this is not independent source verification.
- Meduzah processor is PyTorch scaffolding with independent randomly initialized MLP instances; source code says the models are not trained.
- Kraken demo imports MEDUZOT engine plus `assembly.EpistemicSliceCompiler` and `super_medusa.SuperMedusa`; it uses synthetic feature vectors, reports untrained state, and explicitly disclaims semantic/epistemic competence. This file proves imports are declared, not that demo dependencies are all present or runtime execution succeeds.
- Orchestrator V1 source defines TaskEnvelope, MachineSpec, routing, adapter protocol and result/provenance fields. Architecture document calls it a V1 skeleton and lists persistent audit storage and provider adapters as roadmap items.
- Test file contains mock-adapter tests. Tests were inspected, not executed.

### Related repositories
- AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS README and AmbassadorOv/multi-agent-orchestator README were fetched in this run. Both have the same README blob SHA `f41d34bb0019e03f269a723f424f38856bfa6c44` and describe classifier, retrieval and reasoning agents. Both README files instruct cloning upstream `sachi097/multi-agent-orchestator`. This establishes identical README content and a declared upstream URL, not full-tree identity, ancestry, or integration with Semantic 180.
- AmbassadorOv/deterministic-source-guard README blob `fdc405343bd00ad61f74c636b50314569999dfb9` contains only the project title. Implementation status cannot be inferred from README.
- AmbassadorOv/WANGA-LAB.-01 README blob `a8921f0cf0335ec31d953775930614c5f5568270` calls that repository canonical for WANGA evidence/logic/drift-forensics research. This is maintainer-authored description, not independent authority resolution.
- Quadruple-Multilevel-projection-project/WANGA-LAB/ARCHITECTURE_REGISTRY.json blob `c73e30ded5b4a4b5f04e209aa2319473dcf2458b` names `AmbassadorOv/WANGA-LAB` as its repository field. The repository inventory for AmbassadorOv did not return a repository named exactly WANGA-LAB. The identity/canonical target therefore remains unresolved; do not silently equate it with WANGA-LAB.-01.
- tribal-archery/MAM-parsed README blob `fd3cb6f1ff1ec8a77b8d1226e4e7b314ef38105c` describes parsed Miqra According to the Masorah data in plain/plus JSON formats, 24 books, derived from a Google Sheet; it warns the format is not stable.
- tribal-archery/MAM-parse README blob `81b33fc9b74790d7fd5f56aa8adc7d45d6a96324` contains only a short description of the same subject. No parser/data dependency between MAM-parse and MAM-parsed was verified.

## 3. Coverage classification

| Area | Status | Evidence / limitation |
|---|---|---|
| Three-owner repository inventory | AVAILABLE | 9 + 42 + 16 entries |
| Central Semantic 180 architecture documents | AVAILABLE | Architecture maps and README inspected |
| MEDUZOT index and processor engine | AVAILABLE | Index and Python source fetched |
| Source-level validation of all 48 MEDUZOT entries | NOT_SCANNED | No per-node comparison to primary edition/passages |
| Kraken demo source | AVAILABLE | run_demo.py fetched |
| Kraken imports resolve and demo executes | NOT_SCANNED | No runtime execution or complete dependency closure |
| Orchestrator V1 source and schemas | AVAILABLE | Source and both JSON schemas fetched |
| Orchestrator mock tests | AVAILABLE | Test source fetched |
| Orchestrator tests executed / CI verified | NOT_SCANNED | Not run |
| Two Multi-Agent README contents | AVAILABLE | Identical README blob SHA |
| Multi-Agent full-tree identity and Git ancestry | NOT_SCANNED | Not established in this run |
| Deterministic Source Guard implementation | NOT_SCANNED | README only; no full tree scan |
| WANGA registry | AVAILABLE | Registry JSON fetched |
| Canonical WANGA repository identity | MISSING | Registry and README point to differently named targets; no resolution evidence |
| MAM-parsed source description | AVAILABLE | README fetched |
| MAM-parse relationship to MAM-parsed | NOT_SCANNED | Only short README inspected |
| Remaining repository trees and manifests | NOT_SCANNED | Inventory only |

## 4. Dependency interpretation

Verified within-repository references:
- Kraken demo imports the Meduzot processor module.
- Orchestrator source imports its thought-mode helper.
- Orchestrator test imports the orchestrator module.
- Task and Result schemas are named as protocol artifacts in the Orchestrator documentation.

Candidate relationships only:
- MAM data may be a source-corpus candidate for source-bounded semantic records; no ingestion code or provenance mapping was found in the inspected files.
- The two Multi-Agent repositories may share a lineage or snapshot; identical README content alone is insufficient to prove this.
- WANGA evidence/logic services may provide governance or evidence capabilities relevant to Semantic 180; no code-level integration was verified.
- deterministic-source-guard may overlap with the Orchestrator verification/evidence boundary; implementation is not yet inspected.
- Project-AI231-Miorna and other AI231/WANGA repositories remain research-context candidates, not proven runtime dependencies.

## 5. Next actions
1. Inspect the central repository tree for every Kraken import and all package manifests; resolve imports without running or modifying product code.
2. Inspect every MEDUZOT node JSON and compare its locator/provenance to an identified primary source edition.
3. Compare full trees and Git histories of the two Multi-Agent repositories; record exact upstream, fork and divergence evidence.
4. Inspect deterministic-source-guard beyond README and compare its actual interfaces to Orchestrator contracts.
5. Resolve the WANGA registry target discrepancy before mapping WANGA as a dependency.
6. Inspect MAM-parse and MAM-parsed manifests, scripts and sample JSON to determine whether one parses, exports or consumes the other.
7. Continue repository-by-repository inspection of the remaining accessible inventory, recording each exact path and blob SHA.

## 6. Change boundary
Only this dated checkpoint, its Mermaid map, and the coordination board entry are documentation artifacts. No product code, runtime schema, branch implementation, tests, deployment, or permissions were changed. No tests or CI were executed. No other model was contacted directly.
