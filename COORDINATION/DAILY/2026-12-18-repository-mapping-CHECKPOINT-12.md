# Semantic 180 Repository Mapping — Checkpoint 12

Date: 2026-12-18
Scope: read-only GitHub repository and dependency inspection; documentation-only checkpoint.
Boundary: no product code, runtime schemas, source corpus, application configuration, or workflows modified.

## 1. Fresh repository inventory

Fresh authenticated listings returned:
- tribal-archery: 9 entries
- AmbassadorOv: 43 entries
- Quadruple-Multilevel-projection-project: 17 entries
- Total: 69 owner-scoped entries
- Unique GitHub repository IDs across these entries: 69

Therefore the current result is 69 distinct GitHub repository IDs in the three queried owner scopes. This is not a claim that all 69 belong to Semantic 180.

Five records returned malformed default_branch strings and require explicit ref resolution:
- tribal-archery/AI231.meta.io
- AmbassadorOv/branches-
- AmbassadorOv/fluffy-parakeet
- Quadruple-Multilevel-projection-project/branches-
- Quadruple-Multilevel-projection-project/-from-Corsican-

## 2. Central repository evidence

Repository: tribal-archery/-logicl-neural-order
Ref: master
Recursive tree SHA: 71ab1ffcd7eff6f2aa138868efb8fde620e2a43a
Tree entries: 178
truncated: false

### MEDUZOT
- MEDUZOT/index.json declares 48 records.
- Recursive tree contains exactly 48 MEDUZOT/nodes/*.json files.
- MEDUZOT/processor_registry.json declares architecture_scaffold_untrained; training_status is not_trained and evaluation_status not_evaluated.
- MEDUZOT/engine/meduzah_processor.py creates one independent MLP instance per index node, with 256 input features, hidden dimensions 128/64 and four output heads.
- This is executable scaffolding, not evidence of trained semantic competence.
- Source validation of all 48 node files against primary textual locators remains NOT_SCANNED.

### Kraken 0.7
- KRAKEN_0.7 contains only README.md and run_demo.py in the inspected master tree.
- run_demo.py imports MEDUZOT.engine.meduzah_processor, assembly.EpistemicSliceCompiler and super_medusa.SuperMedusa.
- The direct Meduzot import is a verified source-level dependency.
- The assembly and super_medusa modules are not present inside KRAKEN_0.7 in this tree. Resolution from other import paths or external packages has not been established.
- run_demo.py describes a deterministic synthetic demonstration, with untrained components and no semantic/epistemic competence claim.
- Runtime execution and complete import closure were not tested.

### Neural Orchestration
- NEURAL_ORCHESTRATION has 23 tree paths.
- orchestrator.py imports .thought_modes.get_mode.
- thought_modes.py defines 28 orchestration strategies and explicitly says they are strategies, not claims about literal internal LLM mechanisms.
- TaskEnvelope, MachineSpec, capability routing, ModelAdapter protocol, VerificationGate and in-memory AuditRecorder are present in source.
- This confirms an internal module dependency, not a live connection to Kraken or other repositories.
- Tests and CI were not run.

## 3. Cross-repository findings

### Two Multi-Agent repositories
Compared full recursive trees on main:
- AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS: tree SHA ff46223e0e9fe4bff14fe8b6877553dc7d675b3b
- AmbassadorOv/multi-agent-orchestator: tree SHA 76c4595e87db40d2cc85a14a13ad6c37653b7401

Both trees are non-truncated and contain 76 entries (60 blobs). The path sets match exactly, and all 76 entry blob SHAs match. The tree SHAs differ. This establishes matching paths and object contents in the inspected snapshots; it does not establish Git ancestry, fork direction, repository ownership lineage or runtime integration. File mode metadata may account for the different tree object; that has not been isolated.

### WANGA
- Quadruple-Multilevel-projection-project/WANGA-LAB main tree: SHA 525aaea76792773c3107b41aeff1b4d8796f0324; 4,510 entries; non-truncated.
- ARCHITECTURE_REGISTRY.json declares repository target AmbassadorOv/WANGA-LAB.
- That target was not present in the fresh AmbassadorOv repository listing. A fetch of its main tree returned no usable tree response. Treat the target as NOT_ACCESSIBLE/UNRESOLVED through this connection, not as globally nonexistent.
- The registry contains statuses such as PLANNED, BUILDING, EXISTING, FUTURE and CONCEPT. These are registry declarations, not independent proof of runtime deployment.
- No dependency from WANGA to Semantic 180 runtime was established.

### MAM
- MAM-parsed README describes 24-book JSON representations in plain and plus formats, sourced from a Google Sheet, and warns the format is unstable.
- MAM-parse README is only a short description.
- No parser-to-output or MAM-to-MEDUZOT dependency was established.

## 4. Coverage classification

AVAILABLE:
- Fresh inventory for the three owner scopes and repository IDs.
- Central repository recursive tree (178 entries, not truncated).
- MEDUZOT index, all 48 node file paths, processor registry and engine source.
- Kraken demo source and direct Meduzot import.
- Orchestrator and thought_modes source.
- Full recursive trees of both Multi-Agent repositories and their matching path/blob comparison.
- WANGA-LAB recursive tree and architecture registry.
- MAM-parsed and MAM-parse README files.

MISSING (bounded to the inspected location only):
- assembly.py and super_medusa.py are absent from the KRAKEN_0.7 directory in the inspected master tree. Their resolution elsewhere is NOT_SCANNED.
- Do not interpret this bounded missing result as repository-wide absence.

NOT_SCANNED:
- Primary-source validation for all 48 MEDUZOT node records.
- Kraken full import closure, environment manifests and reproducible runtime execution.
- Orchestrator tests/CI and external callers.
- Git ancestry/fork lineage for the Multi-Agent repositories.
- WANGA target repository resolution and any live runtime relationship to Semantic 180.
- MAM parsing pipeline and any ingestion into MEDUZOT.
- Full trees/manifests/imports for the remaining accessible repositories.
- Five malformed default branch references.

## 5. Mermaid map

See companion file: 2026-12-18-repository-map-12.mmd.

Solid edges are supported by inspected source imports or internal file structure. Dashed edges are candidates only.

## 6. Next work

1. Resolve malformed branch refs before scanning those five repositories.
2. Locate or account for Kraken's assembly and super_medusa imports, then inspect requirements and execution evidence.
3. Validate the 48 MEDUZOT records against primary-source locators.
4. Inspect Orchestrator test files and obtain CI evidence tied to a specific commit.
5. Compare Multi-Agent tree modes, commits and ancestry; do not infer fork direction from matching blobs.
6. Resolve the WANGA registry target and inspect MAM trees before asserting relationships.

Checkpoint state: partial, evidence-bounded, read-only. No product code changed. No tests or CI were run. No live cross-repository integration is claimed.
