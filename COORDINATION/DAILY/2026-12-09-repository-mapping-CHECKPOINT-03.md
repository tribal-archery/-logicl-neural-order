# Semantic 180 — Repository Mapping Checkpoint 03

**Date:** 2026-12-09  
**Scope:** Read-only product inspection; documentation-only checkpoint.  
**Organization inventory:** 8 repositories returned by the connected GitHub account for `tribal-archery` in this run. This corrects earlier handoffs that reported 9; the current API listing returned 8.

## Inventory

| Repository | Coverage | Evidence / current understanding |
|---|---|---|
| `-logicl-neural-order` | AVAILABLE | README, organization index, Meduzot index, Kraken 0.7 README/demo, Semantic 180 architecture maps and cognitive autonomy proposal fetched. |
| `MAM-parsed` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `MAM-parse` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `Qdprojects` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `mermaid` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `copilot-cli` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `AI231.meta.io` | NOT_SCANNED | Repository visible; unusual default-branch metadata returned. Contents not fetched. |
| `unetbootin` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |
| `vscode-azure-blockchain-ethereum` | NOT_SCANNED | Repository visible in listing; contents not fetched in this run. |

**Important:** MISSING means an expected artifact was checked and not found. NOT_SCANNED means no adequate inspection was performed. Do not treat these as equivalent.

## Confirmed central-repository findings

1. `MEDUZOT/index.json` identifies schema `semantic180-meduzot-index/v1`, count 48, and scope limited to named terms in an extraction summary focused on Moreh Nevukhim Part I, chapters 1–30 (D-01a through D-01d). The index is not evidence that all 48 nodes are source-verified or trained.
2. `KRAKEN_0.7/README.md` explicitly calls Kraken 0.7 an experimental assembly / synthetic demo, not a trained epistemic model. It documents 19 values per meduzah and 57 concatenated values for three meduzot.
3. `KRAKEN_0.7/run_demo.py` imports `MEDUZOT.engine.meduzah_processor`, plus `assembly.EpistemicSliceCompiler` and `super_medusa.SuperMedusa`. It uses seeded synthetic tensors and explicitly sets trained flags to false. The README expects `KRAKEN_0.7/requirements.txt`; this file was not fetched or verified in this run. Do not conclude it is absent without directory listing.
4. `docs/SEMANTIC180_ARCHITECTURE_MAPS.md` says the maps are proposed organization/hypotheses, not proof of an operational architecture. It defines source corpus → non-separable analytic/logical/semantic core → semantic layer → epistemic layer → PASS/FAIL/LOCK → controller / controlled stop → models → traceability and human review.
5. `docs/SEMANTIC180_COGNITIVE_AUTONOMY_PROPOSAL.md` identifies the work as a research proposal and explicitly disclaims demonstrated AGI or proven superiority.
6. `NEURAL_ORCHESTRATION/README.md` returned 404 at the guessed path. The root README says the directory contains the orchestration kernel, schemas, registry, tests and architecture. The directory itself was not enumerated; classify detailed orchestration coverage as NOT_SCANNED, not MISSING.

## Dependency map

Solid edges below are documented in the central repository's README / architecture documents or imports. Dashed edges are hypotheses only.

```mermaid
flowchart TD
  SRC["Source corpus / exact passages"]
  CORE["Non-separable analytic + logical + semantic core"]
  SL["Semantic Layer"]
  EL["Epistemic Layer"]
  GATE{"PASS / FAIL / LOCK"}
  CTRL["Semantic Controller / controlled stop"]
  MODELS["Authorized replaceable models"]
  TRACE["Traceability / provenance"]
  HUMAN["Human review"]

  SRC --> CORE --> SL --> EL --> GATE
  GATE -->|PASS| CTRL
  GATE -->|FAIL or LOCK| HUMAN
  CTRL --> MODELS --> TRACE --> HUMAN

  IDX["MEDUZOT/index.json — 48 entries"]
  ENGINE["Meduzot processor registry / engine"]
  KRAKEN["Kraken 0.7 synthetic assembly demo"]
  IDX --> ENGINE
  ENGINE --> KRAKEN

  MAM["MAM-parsed / MAM-parse"]
  QD["Qdprojects"]
  IDX -. "possible source-corpus input — unverified" .-> MAM
  CORE -. "possible research relation — unverified" .-> QD
```

## Coverage classifications

- **AVAILABLE:** Central README, organization index, Meduzot index, Kraken 0.7 README and demo source, Semantic 180 architecture maps and cognitive autonomy proposal.
- **MISSING:** No artifact is classified MISSING solely from this run. The guessed path `NEURAL_ORCHESTRATION/README.md` returned 404, but that does not establish the directory or its contents are absent.
- **NOT_SCANNED:** Full repository trees for all eight repositories; complete Meduzot node files and engine; Kraken assembly/super-medusa modules and requirements; orchestration code/tests; CI workflows and test execution; all other repository contents; cross-repository imports and dependency manifests; runtime integration and source-level validation of all 48 records.

## Next checkpoint

1. Enumerate repository trees for all eight accessible repositories; preserve default branch and commit SHA for each.
2. In the central repository, enumerate `MEDUZOT/`, `KRAKEN_0.7/`, `NEURAL_ORCHESTRATION/`, `.github/workflows/`, and test directories.
3. Fetch each relevant manifest and import target; distinguish local Python imports from actual cross-repository dependencies.
4. Inspect MAM repositories before considering them source inputs; require source identifiers and provenance compatibility.
5. Record test/CI results only after execution; do not equate test files with passing tests.
6. Preserve product-code boundaries: no source changes, merges, or runtime modifications.

**Change boundary:** This checkpoint adds documentation only. No product code, FEK/REL, Kraken implementation, runtime schema, or other workstream artifact was changed.
