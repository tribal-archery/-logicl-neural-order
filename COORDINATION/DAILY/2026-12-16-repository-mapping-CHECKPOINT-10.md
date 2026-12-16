# Semantic 180 Repository Mapping — Checkpoint 10
Date: 2026-12-16

## Scope and method
Fresh GitHub inventory retrieved through the connected account. Three owner scopes returned 9 (tribal-archery), 42 (AmbassadorOv), and 16 (Quadruple-Multilevel-projection-project) entries: 67 entries total. This is an access inventory, not a count of Semantic 180 components or necessarily unique repositories. No product code was changed.

## Fresh evidence
- `MEDUZOT/index.json` fetched; blob `8580ce3f29557cc5cf8c9e3e4c35c8694e5e602a`. It declares schema `semantic180-meduzot-index/v1`, count 48, and scope based on a supplied extraction summary for Moreh Nevukhim I:1–30. This establishes the index declaration, not source-level validation of all 48 entries.
- `KRAKEN_0.7/run_demo.py` fetched; blob `d298ea5e9aa0f9f18c94b2f8cea9e43116c5b72b`. It imports the Meduzot processor plus local `assembly.EpistemicSliceCompiler` and `super_medusa.SuperMedusa`; its docstring says deterministic synthetic assembly and explicitly says outputs are not semantic evidence. Runtime closure and execution were not tested.
- `NEURAL_ORCHESTRATION/orchestrator.py` fetched; blob `b087449d057f5367f2f7508441d8286551306e4e`. It defines TaskEnvelope and MachineSpec and imports thought-mode selection. This is direct internal code evidence, not proof of connection to Kraken.
- `AmbassadorOv/deterministic-source-guard/README.md` fetched; blob `fdc405343bd00ad61f74c636b50314569999dfb9`; it contains only the heading `# deterministic-source-guard`. Implementation status remains NOT_SCANNED because the full tree was not inspected.
- `tribal-archery/MAM-parsed/README.md` fetched; blob `fd3cb6f1ff1ec8a77b8d1226e4e7b314ef38105c`. It describes 24 Miqra book JSON files in plain and plus parsed formats and identifies a Google Sheet as source.
- `tribal-archery/MAM-parse/README.md` fetched; blob `81b33fc9b74790d7fd5f56aa8adc7d45d6a96324`; short description only. A code-level parser-to-output dependency has not been established.

## Coverage
| Area | Status | Basis |
|---|---|---|
| Three-owner repository inventory | AVAILABLE | 67 accessible entries returned |
| MEDUZOT index declaration | AVAILABLE | file fetched; 48 declared entries |
| All 48 Meduzot source records validated | NOT_SCANNED | no systematic source comparison |
| Kraken demo source | AVAILABLE | run_demo.py fetched |
| Kraken local import closure | NOT_SCANNED | imported modules not all fetched |
| Orchestrator core source | AVAILABLE | orchestrator.py fetched |
| Orchestrator tests / CI execution | NOT_SCANNED | not run in this pass |
| MAM-parsed source-format description | AVAILABLE | README fetched |
| MAM-parse implementation and relation to MAM-parsed | NOT_SCANNED | README only |
| Deterministic Source Guard implementation | NOT_SCANNED | README only; tree not inspected |
| Cross-repository runtime integrations | NOT_SCANNED | no integration evidence retrieved |

No new MISSING classification is asserted: the bounded file reads do not prove a component is absent from a complete repository tree.

## Mermaid architecture map
```mermaid
flowchart TD
  subgraph CORE["tribal-archery/-logicl-neural-order"]
    IDX["MEDUZOT/index.json — 48 declared entries"]
    ENG["MEDUZOT processor"]
    KR["KRAKEN_0.7/run_demo.py"]
    ORC["NEURAL_ORCHESTRATION/orchestrator.py"]
    MODES["thought_modes module"]
    IDX --> ENG
    KR --> ENG
    ORC --> MODES
  end
  MAM["tribal-archery/MAM-parsed — 24-book JSON formats"]
  PARSE["tribal-archery/MAM-parse"]
  DSG["AmbassadorOv/deterministic-source-guard"]
  MAM -. "candidate source corpus; no ingestion link verified" .-> IDX
  PARSE -. "candidate parser/output relation; not verified" .-> MAM
  DSG -. "candidate evidence-control role; implementation not scanned" .-> ORC
  KR -. "no direct Orchestrator integration established" .-> ORC
```

Solid arrows are limited to imports/declarations visible in fetched files. Dashed arrows are candidates only.

## Requested actions / owners
1. **Kraken maintainer:** fetch and verify `assembly.py`, `super_medusa.py`, dependency manifests and a reproducible run; report exact branch/commit.
2. **Meduzot/source maintainer:** audit all 48 node files against primary text passages and record locators/provenance.
3. **MAM maintainer:** inspect both repository trees and establish whether MAM-parse generates the MAM-parsed formats.
4. **Evidence/Guard maintainer:** inspect the complete deterministic-source-guard tree and classify implementation separately from documentation.
5. **Orchestration maintainer:** inspect tests, adapters and CI; establish whether any real caller connects Orchestrator to Kraken.

## Boundaries
Read-only inspection plus coordination documentation. No product-code, runtime-schema, MEDUZOT, Kraken, FEK/REL or Orchestrator changes. No tests or CI were run. No direct communication with other models.
