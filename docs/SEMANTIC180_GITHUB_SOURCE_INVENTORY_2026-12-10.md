# Semantic 180 — GitHub Source & Repository Inventory

**Inventory date:** 2026-12-10  
**Purpose:** make the currently located Semantic 180 source locations discoverable from one place. This is an index, not a claim that every external source has been copied into this repository.

## 1. Repositories identified in the connected GitHub account

| Repository | Branch | Role / contents | Inventory state |
|---|---|---|---|
| [tribal-archery/-logicl-neural-order](https://github.com/tribal-archery/-logicl-neural-order) | master | Main Semantic 180 / neural-order coordination workspace; medusot, orchestration, atlas, research, governance, prototypes | Indexed; 19 directories, 145 files at inventory time |
| [AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS](https://github.com/AmbassadorOv/ARTIFICAL-LOGICAL-ORDERS) | main | Executable multi-agent/orchestration project, Masorah system, retriever, tests, research | Indexed; 16 directories, 60 files |
| [Quadruple-Multilevel-projection-project/-logicl-neural-order](https://github.com/Quadruple-Multilevel-projection-project/-logicl-neural-order) | master | Earlier architecture handoff and compact architecture file | Root indexed |
| [AmbassadorOv/SEMANTIC_AXIOM.md](https://github.com/AmbassadorOv/SEMANTIC_AXIOM.md) | master | Semantic-axiom app/API/hooks and governance-related code | Root indexed |
| [tribal-archery/MAM-parsed](https://github.com/tribal-archery/MAM-parsed) | main | Parsed source corpus, plain/plus representations, extraction summary, source topology | Indexed; source corpus files retained in place |
| [tribal-archery/MAM-parse](https://github.com/tribal-archery/MAM-parse) | main | Parser repository | Root indexed |
| [Quadruple-Multilevel-projection-project/MNM](https://github.com/Quadruple-Multilevel-projection-project/MNM) | master | Legacy/auxiliary repository with handoff material and imported path artifacts | Root indexed; inspect before treating as canonical |
| [AmbassadorOv/Nanomathematics](https://github.com/AmbassadorOv/Nanomathematics) | master | Auxiliary repository | Root indexed; currently minimal |
| [Quadruple-Multilevel-projection-project/Qualia](https://github.com/Quadruple-Multilevel-projection-project/Qualia) | main | Auxiliary conceptual/research material | Root indexed |

The inventory is limited to repositories visible through the connected GitHub account and identified by project name, ownership, or direct architecture relevance. It does not imply access to every private repository, external drive, Wix site, Second Brain, or local machine.

## 2. Main Semantic 180 repository — directory inventory

Repository: [tribal-archery/-logicl-neural-order](https://github.com/tribal-archery/-logicl-neural-order), branch `master`.

Directories present at inventory time:

- `.github/` — issue templates, agent profile, Copilot instructions, workflows.
- `COORDINATION/` — Semantic 180 message board.
- `GLOBAL_ALGORITHMIC_NEURAL_GOVERNANCE/` — governance architecture, assurance, roles, standards, roadmap.
- `KRAKEN_0.7/` — Kraken handoff/demo materials.
- `MEDUZOT/` — medusa registry, 175-unit registry template, network specification, engine, node records, processor registry.
- `NEURAL_ORCHESTRATION/` — orchestration architecture, model/machine registries, schemas, tests, routing and verification.
- `docs/` — Semantic 180 architecture, source-bounded specifications, strategic material, portal report, atlas.
- `docs/atlas/` — source registry, semantic layer, medusa unit/weights and related atlas modules.
- `governance/` — project governance material.
- `prototypes/` — prototypes, including `place-medusa/`.
- `research/` — neural architecture research and diagrams.

Other root files include `AGENTS.md`, `README.md`, `ORGANIZATION_INDEX.md`, `PROJECT_STATUS_V1.md`, `INVESTOR_BRIEF_V1.md`, `CONTACT_AND_COLLABORATION.md`, `De architecture`, `SECURITY.md`, and `CONTRIBUTING.md`.

## 3. High-value source and architecture entry points

- [Main README](https://github.com/tribal-archery/-logicl-neural-order/blob/master/README.md)
- [Project status](https://github.com/tribal-archery/-logicl-neural-order/blob/master/PROJECT_STATUS_V1.md)
- [14-chapter Medusot registry](https://github.com/tribal-archery/-logicl-neural-order/blob/master/MEDUZOT/14_CHAPTER_MEDUSOT_REGISTRY.md)
- [175-unit registry template](https://github.com/tribal-archery/-logicl-neural-order/blob/master/MEDUZOT/175_UNIT_REGISTRY_TEMPLATE.csv)
- [Neural Medusa network specification](https://github.com/tribal-archery/-logicl-neural-order/blob/master/MEDUZOT/NEURAL_MEDUSA_NETWORK_SPEC_V1.md)
- [Medusa index](https://github.com/tribal-archery/-logicl-neural-order/blob/master/MEDUZOT/index.json)
- [Processor registry](https://github.com/tribal-archery/-logicl-neural-order/blob/master/MEDUZOT/processor_registry.json)
- [Semantic 180 architecture maps](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_ARCHITECTURE_MAPS.md)
- [300-page architecture atlas](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_300_PAGE_ATLAS.md)
- [Source-bounded Place Medusa specification](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/PLACE_MEDUSA_SOURCE_BOUNDED_SPEC.md)
- [Source registry / atlas module](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/atlas/02-source-registry.md)
- [Orchestration architecture](https://github.com/tribal-archery/-logicl-neural-order/blob/master/NEURAL_ORCHESTRATION/ARCHITECTURE_V1.md)
- [Orchestration tests](https://github.com/tribal-archery/-logicl-neural-order/tree/master/NEURAL_ORCHESTRATION/tests)
- [Semantic 180 message board](https://github.com/tribal-archery/-logicl-neural-order/blob/master/COORDINATION/SEMANTIC180_MESSAGE_BOARD.md)

## 4. Source corpus repositories

### MAM-parsed
The repository contains two parallel source representations, `plain/` and `plus/`, with book-level JSON files, plus an architecture topology note and a dated source-extraction summary. Preserve these source files in their existing repository and link to exact book files from future term records. Do not duplicate the corpus into the orchestration repository without a deliberate versioning/storage decision.

### ARTIFICAL-LOGICAL-ORDERS
The repository contains executable orchestration code, agents, classifiers, chat storage, relay, retrievers, Masorah system, research, tests and screenshots. Its `retrievers/data.json` is a large source/data artifact; keep it in place and reference its path and Git blob/version rather than copying it into this repository.

### SEMANTIC_AXIOM.md
The repository contains application and API code. It is an adjacent implementation repository, not automatically the authoritative source for the 175 terms or 14 chapter boundaries.

## 5. Important source-boundary finding

The currently committed files `MEDUZOT/14_CHAPTER_MEDUSOT_REGISTRY.md` and `MEDUZOT/175_UNIT_REGISTRY_TEMPLATE.csv` explicitly contain PENDING / awaiting_source assignments. The separate `NEURAL_MEDUSA_NETWORK_SPEC_V1.md` also says semantic payloads and chapter assignments must come from supplied source workbooks.

Therefore:
- The 14 medusot and 175 unit IDs are represented structurally.
- The complete authoritative mapping of all 175 term names to exact source locators and chapter medusot is not yet present in those two registry files.
- A prior conversation-level routing table must not overwrite this source boundary unless its authoritative source is located and reviewed.
- Preserve the uploaded source files and source workbooks as independent artifacts until their provenance and canonical status are reconciled.

## 6. Session-uploaded source artifacts to reconcile with GitHub

These files were present in the ChatGPT project session at inventory time; their presence in the session does not mean they are committed to GitHub:

- `Branch · Branch · חילוץ מונחים מהמקור.txt`
- `ETZ CHAIM Architectural Illustration.docx`
- `תיקון טב.docx`
- `DOC-20261001-WA0015.docx.PDF`
- `sefer_tagin_links.xlsx`
- `Branch · תיקון מבנה פרק 14.txt`

The Excel workbook was inspected as a structured dataset in this session. It should be retained as a source artifact and referenced with its own version/hash when added to a canonical source store. The other files require content-level comparison to the repository before any overwrite or deduplication.

## 7. Synchronization rules

1. Do not overwrite source files to make the inventory appear complete.
2. Every copied source artifact receives a source ID, original repository/file URL, branch/commit or blob SHA, retrieval date, and content hash.
3. Keep original wording and locators intact; normalized/extracted content is a separate derived artifact.
4. Record duplicate candidates as links until byte/content identity is checked.
5. Keep term registry status source-driven; never replace `awaiting_source` with `verified` based on an inferred mapping.
6. Before a future update, re-fetch the repository tree and target blob SHA; use revision-aware updates.
7. This inventory is a dated snapshot. Re-run the tree scan before declaring the repository set complete.

## 8. Current handoff

Start work from this inventory, then open the source registry, 14-chapter registry, 175-unit template, medusa index, processor registry, and the MAM-parsed extraction summary. For source-level completion, reconcile those records against the six session-uploaded artifacts listed above.
