# Semantic 180 — Repository Mapping Checkpoint (run 2)
**Date:** 2026-12-08  
**Scope:** Read-only repository and dependency inspection. No product code changed.

## 1. Organization inventory
GitHub organization `tribal-archery` returned 9 accessible repositories:
- `-logicl-neural-order` — public, default branch `master`, indexed.
- `MAM-parsed` — public, default branch `main`, indexed.
- `MAM-parse` — private, default branch `main`, indexed.
- `Qdprojects` — public, default branch `master`, indexed.
- `AI231.meta.io` — private, unusual default-branch name returned by GitHub; indexed.
- `mermaid` — public, default branch `develop`, not code-search indexed.
- `copilot-cli` — public, default branch `main`, not code-search indexed.
- `unetbootin` — public, default branch `master`, not code-search indexed.
- `vscode-azure-blockchain-ethereum` — public, default branch `master`, not code-search indexed.

The repository list is an organization inventory, not proof that all nine are Semantic 180 components.

## 2. Central repository — inspected paths
Repository: `tribal-archery/-logicl-neural-order`, default branch `master`.

Inspected:
- Root directory listing and `ORGANIZATION_INDEX.md`, `PROJECT_STATUS_V1.md`.
- `MEDUZOT/README.md`, `MEDUZOT/index.json`, `MEDUZOT/processor_registry.json`, `MEDUZOT/engine/`.
- `KRAKEN_0.7/README.md`, `KRAKEN_0.7/run_demo.py`, directory listing.
- `NEURAL_ORCHESTRATION/orchestrator.py`, `PROTOTYPE_READINESS_V1.md`, `schemas/`, `tests/`.
- `.github/workflows/`.

## 3. Coverage
| Area | Status | Evidence / boundary |
|---|---|---|
| Organization repository list | AVAILABLE | 9 repositories returned by GitHub API |
| Central architecture/status docs | AVAILABLE | Root docs fetched |
| Meduzot corpus index | AVAILABLE | 48 entries in `MEDUZOT/index.json` |
| Meduzot primary-source validation | MISSING in current corpus | README says records originate from an extraction summary; not independently verified against primary text |
| Meduzot trained weights/evaluation | MISSING | Registry says scaffold/untrained; weights not initialized, not trained, not evaluated |
| Meduzot engine source | AVAILABLE | `MEDUZOT/engine/meduzah_processor.py` exists |
| Kraken default-branch demo | AVAILABLE as files; incomplete dependency set | README and `run_demo.py` exist |
| Kraken demo imports | MISSING on default branch | `run_demo.py` imports `assembly`, `super_medusa` and `KRAKEN_0.7/requirements.txt` is referenced by README; directory listing contains only README and run_demo.py |
| Kraken schema alignment | BLOCKED / conflict | Default README says 19 values per meduzah × 3 = 57; coordination handoff reports separate branch README at 9 × 3 = 27. No canonical owner decision or compatibility test verified |
| Neural orchestration code/docs | AVAILABLE | `orchestrator.py`, schemas and readiness document exist |
| Neural orchestration tests | AVAILABLE as test source; NOT EXECUTED | `tests/test_orchestrator.py` exists; no checkout/runtime execution in this run |
| CI workflow definitions | AVAILABLE | `prototype-ci.yml`, `place-medusa-pages.yml` listed; workflow run success not checked |
| FEK/REL live integration | NOT VERIFIED | Epistemic handoff says live REL subscription is not wired; no implementation link established here |
| Other 8 repositories' full contents/dependency manifests | NOT_SCANNED | Inventory metadata only in this run |

## 4. Evidence-backed internal dependency map
- Kraken `run_demo.py` imports `MEDUZOT.engine.meduzah_processor.MeduzahProcessorRegistry`: this is a direct code-level dependency.
- Kraken `run_demo.py` imports local `assembly.EpistemicSliceCompiler` and `super_medusa.SuperMedusa`: the referenced modules were not present in the default-branch `KRAKEN_0.7/` directory listing.
- The Neural Orchestration package has its own orchestrator, schemas and tests. No direct import or runtime event subscription between Kraken and this orchestrator was established by the files inspected.
- `MAM-parsed` / `MAM-parse` are candidate source-corpus inputs only; no import, URL, manifest or runtime edge into Semantic 180 was verified.
- `Qdprojects` is a candidate research relation only; no runtime edge verified.
- `mermaid` and `copilot-cli` are potential developer-tooling candidates, not product dependencies established by this inspection.

## 5. Mermaid map
```mermaid
flowchart TD
  subgraph CORE["tribal-archery/-logicl-neural-order — master"]
    IDX["MEDUZOT/index.json — 48 records"]
    REG["MEDUZOT/processor_registry.json — untrained"]
    ENG["MEDUZOT/engine/meduzah_processor.py"]
    KR["KRAKEN_0.7/run_demo.py"]
    ORC["NEURAL_ORCHESTRATION/orchestrator.py"]
    SCH["NEURAL_ORCHESTRATION/schemas"]
    TEST["NEURAL_ORCHESTRATION/tests"]
    CI[".github/workflows"]
    IDX --> REG --> ENG
    KR --> ENG
    ORC --> SCH
    ORC --> TEST
    CI -. "workflow definitions; run status not checked" .-> ORC
    KR -. "imports assembly.py / super_medusa.py; files not present in listed Kraken directory" .-> GAP["Missing default-branch demo modules"]
    KR -. "README references requirements.txt; file not listed" .-> GAP
  end
  MAM["MAM-parsed / MAM-parse"]
  QD["Qdprojects"]
  MER["mermaid"]
  CLI["copilot-cli"]
  MAM -. "candidate source corpus; unverified" .-> IDX
  QD -. "candidate research link; unverified" .-> IDX
  MER -. "possible documentation tooling; unverified" .-> CI
  CLI -. "possible developer tooling; unverified" .-> ORC
```

## 6. Checkpoint and requested owners
- **Kraken owner:** supply the complete canonical Kraken branch/commit, resolve 27D vs 57D, and provide a runnable dependency set with an execution log.
- **Meduzot owner:** attach primary-source locators/verification state for each record; provide training/evaluation status separately from registry existence.
- **Orchestrator owner:** document and test the actual REL event contract; do not imply integration from architecture diagrams alone.
- **Repository owners:** provide authoritative scope labels for the eight other repositories; until then, keep them in organization inventory, not dependency graph.
- **Model 3:** continue staged scanning of remaining repositories and manifests; preserve all unverified links as candidates.

## 7. Verification limits
No tests were executed, no CI run was inspected, no provider connection was tested, and no source-binary corpus was audited. No product code, runtime schema, FEK/REL, Kraken, Meduzot or orchestrator files were modified. This checkpoint is documentation based on GitHub API file/directory reads.
