# Semantic 180 — Repository Mapping Checkpoint
**Date:** 2026-12-07  
**Workstream:** Model 3 — repository mapping / independent supervisor  
**Status:** PARTIAL INVENTORY; core repository structures inspected; cross-repository dependencies mostly unverified  
**Scope:** 9 repositories visible under `tribal-archery`; read-only inspection. No product code changed.

## 1. Inventory and coverage

| Repository | Coverage | Evidence / observed role | Dependency status |
|---|---|---|---|
| `-logicl-neural-order` | AVAILABLE | Root tree, architecture docs, orchestration code/tests, Meduzot, Kraken 0.7, project status inspected | Central Semantic 180 repository |
| `MAM-parsed` | AVAILABLE | README, `ARCHITECTURE/MASORAH_REPOSITORY_TOPOLOGY.md`, root tree; canonical parsed MAM/Tanakh data with plain/plus formats | Candidate source corpus only; no runtime import/link verified |
| `MAM-parse` | AVAILABLE | Root tree and README; short description of Miqra JSON formats | Possible related/duplicate data project; relationship to MAM-parsed not audited beyond names/README |
| `Qdprojects` | AVAILABLE | README and governance directory; README identifies Nanomathematics and WANGA atlas URL | Candidate research association; no code dependency verified |
| `AI231.meta.io` | PARTIAL / NOT_SCANNED | Private repository; root tree and README only | Unknown |
| `mermaid` | PARTIAL / NOT_SCANNED | Root tree and package.json; Mermaid monorepo with pnpm workspace and diagram tooling | Could render architecture diagrams; no project-specific import/workflow found |
| `copilot-cli` | PARTIAL / NOT_SCANNED | Root tree and README; CLI tooling | Developer-tool candidate only; no runtime dependency verified |
| `unetbootin` | PARTIAL / NOT_SCANNED | Root tree and package.json | No Semantic 180 relation found in inspected files |
| `vscode-azure-blockchain-ethereum` | PARTIAL / NOT_SCANNED | Root tree and package.json; VS Code Azure Blockchain/Ethereum extension | No Semantic 180 relation found in inspected files |

All nine repositories are accessible to the connected GitHub identity. Root listing does not equal full content review. The four non-core repositories remain NOT_SCANNED beyond selected top-level files. `AI231.meta.io` is private and its default branch name is unusual; only its root listing/README were read.

## 2. Core repository findings

### Meduzot
- `MEDUZOT/index.json` declares 48 nodes.
- `MEDUZOT/nodes/makom.json` marks its source text as awaiting word-by-word verification against the original edition; its listed relations are `requires_source_validation`; activation is disabled.
- `MEDUZOT/engine/README.md` and `meduzah_processor.py` describe independent per-node MLP instances with random initialization and `training_status=not_trained`.
- The Meduzot README explicitly states that these are structured knowledge records, not separate GitHub repositories or a trained neural network.
- The engineering specification describes a target of 175 term repositories and 14 chapter Medusot, but that is a target topology; this run did not find 175 independent term repositories in the accessible organization list.

### Kraken 0.7
- The default-branch README labels Kraken as an experimental assembly/synthetic demo, not a trained epistemic model.
- `KRAKEN_0.7/run_demo.py` creates synthetic feature tensors, uses the first three selected Meduzot, compiles 19 values per node (57 total), and runs an untrained SuperMedusa.
- It explicitly says no semantic or epistemic competence is established.
- `KRAKEN_0.7/requirements.txt` was not found at the inspected path.
- A separate coordination handoff reports a different Kraken branch/schema (27D vs 57D); this is a documented compatibility discrepancy, not resolved here.

### Neural Orchestration
- `NEURAL_ORCHESTRATION/orchestrator.py` contains executable task envelopes, capability routing, model adapter protocol, verification gate, audit recorder and provenance fields.
- `NEURAL_ORCHESTRATION/tests/test_orchestrator.py` contains tests using mock EchoAdapter instances. The tests were read, not executed.
- `PROJECT_STATUS_V1.md` describes the implementation as a V1 control-plane skeleton, not a production multi-model fabric.
- No verified REL event subscription, external provider connection or durable event bus was established in this inspection.

## 3. Candidate relationships (not verified dependencies)
1. `MAM-parsed` → central source registry / Meduzot: plausible source-corpus candidate because its repository contains parsed canonical text and its topology specifies source locators/provenance. No runtime import, submodule, package, or workflow edge found.
2. `MAM-parse` ↔ `MAM-parsed`: names and README descriptions suggest related datasets; no commit lineage or canonical/duplicate status established.
3. `Qdprojects` ↔ Semantic 180: README links a WANGA atlas and names Nanomathematics; association is documentary, not technical dependency evidence.
4. `mermaid` → documentation workflow: suitable external diagram tooling, but no dependency or build workflow connecting it to the central repository was identified.
5. `copilot-cli` → developer workflow: tool could support development, but no automation or runtime link was found.
6. `AI231.meta.io`, `unetbootin`, `vscode-azure-blockchain-ethereum`: no relation established.

## 4. Mermaid architecture map
See sibling file: `COORDINATION/DAILY/2026-12-07-repository-map.mmd`. Solid edges represent relationships described inside the central repository; dashed edges are candidates only.

## 5. Evidence files inspected
Central repository:
- `ORGANIZATION_INDEX.md`
- `docs/SEMANTIC180_ARCHITECTURE_MAPS.md`
- `docs/SEMANTIC180_COGNITIVE_AUTONOMY_PROPOSAL.md`
- `docs/SEMANTIC180_300_PAGE_ATLAS.md`
- `PROJECT_STATUS_V1.md`
- `KRAKEN_0.7/README.md`
- `KRAKEN_0.7/run_demo.py`
- `MEDUZOT/README.md`
- `MEDUZOT/NEURAL_MEDUSA_NETWORK_SPEC_V1.md`
- `MEDUZOT/engine/README.md`
- `MEDUZOT/engine/meduzah_processor.py`
- `MEDUZOT/index.json`
- `MEDUZOT/nodes/makom.json`
- `NEURAL_ORCHESTRATION/ARCHITECTURE_V1.md`
- `NEURAL_ORCHESTRATION/PROTOTYPE_READINESS_V1.md`
- `NEURAL_ORCHESTRATION/orchestrator.py`
- `NEURAL_ORCHESTRATION/tests/test_orchestrator.py`

Other repositories:
- MAM-parsed: README, ARCHITECTURE/MASORAH_REPOSITORY_TOPOLOGY.md
- MAM-parse: README
- Qdprojects: README, root listing, governance listing
- mermaid: root listing, package.json
- copilot-cli: README, root listing
- AI231.meta.io: README, root listing
- unetbootin: package.json, root listing
- vscode-azure-blockchain-ethereum: package.json, root listing

## 6. Tests and verification
- GitHub organization repository listing: PASS (9 visible repositories).
- Root tree listing: PASS for all 9 repositories.
- Selected file reads: PASS as listed above.
- GitHub code search for FEK, REL, epistemic, source_id in central repo: no matches returned; search indexing/search behavior is not sufficient to prove absence.
- Unit tests: NOT RUN.
- Kraken synthetic demo: NOT RUN.
- CI: NOT VERIFIED.
- Cross-repository imports, submodules, workflow dispatch, API calls, and package dependencies: NOT FULLY SCANNED.

## 7. Next checkpoint
1. Inspect complete central repository tree, especially `KRAKEN_0.7`, `MEDUZOT`, `NEURAL_ORCHESTRATION`, `prototypes`, `docs/atlas`, and `GLOBAL_ALGORITHMIC_NEURAL_GOVERNANCE`.
2. Inspect manifests/workflows and import references across the remaining eight repositories.
3. Compare MAM-parsed and MAM-parse history/content to determine whether one is a mirror, derivative or independent.
4. Resolve the Kraken 27D/57D branch discrepancy against the authoritative branch and schema owner.
5. Do not promote candidate repository edges to verified until a manifest/import/workflow/API contract or explicit owner-approved integration record is found.

**Boundary:** Read-only. No product code, FEK/REL, Kraken, Meduzot runtime, schema or model-owned artifact changed. Documentation checkpoint only.
