# First verified repository pass — methodology demo and 400-site scope

Date: 2026-12-06
Repository inspected: https://github.com/tribal-archery/-logicl-neural-order
Inspected refs: master, archive/semantic180-project-history, prototype/semantic-medusa-makom-v0.1
This is a partial, read-only discovery report. It is not a claim that all repositories or all 400 sites have been inventoried.

## Verified assets found

### 1. Existing methodology and architecture material
- `docs/SEMANTIC180_300_PAGE_ATLAS.md` — 30 modules / 300 planned content units; explicitly warns that the index does not mean all units are complete.
- `docs/SEMANTIC180_ARCHITECTURE_MAPS.md` — architecture maps, medusa metadata, source-boundary and evaluation concepts; explicitly describes maps as proposed organization/hypotheses, not proof of operational architecture.
- `docs/SEMANTIC180_PORTAL_REPORT.md` — current portal report, layer descriptions, known prototype status, and named portal roles.
- `docs/SEMANTIC180_WIKI_HOME.md` — knowledge-base entry point and links to the above.
- `research/SEMANTIC_180_MEDUSA_NEURAL_ARCHITECTURE_V0_1.md` and `research/SEMANTIC_180_MEDUSA_CONSTELLATIONS_V0_1.svg` — existing medusa architecture text and visual.
- `docs/PLACE_MEDUSA_SOURCE_BOUNDED_SPEC.md` — source-bounded place medusa specification.

### 2. Existing prototype and site-like interface
- `prototypes/place-medusa/README.md`
- `prototypes/place-medusa/index.html`
- `prototypes/place-medusa/medusa.json`

These files establish an existing browser-based Place-medusa demo slice in the default branch. This report has not yet run it in a browser or executed its tests.

### 3. Older prototype branch
The branch `prototype/semantic-medusa-makom-v0.1` contains a `SEMANTIC_MEDUSA` structure with README, prototype status, sync policy, data, diagrams, schema, and sources directories. This is a promising source of reusable material, but its files still require inspection and comparison with master before reuse.

### 4. Historical branch
The branch `archive/semantic180-project-history` exists and contains older project material. It must be inventoried rather than discarded as obsolete.

## Critical gap: 400-site evidence

In this first pass, no auditable list of 400 distinct website URLs or site records was found in the inspected repository paths. The portal report names three project spaces:
- Semantic 180 — Cognitive
- Semantic 180 — Makom
- Semantic 180 Architecture

Those three named spaces are not evidence of a 400-site portfolio. GitHub code searches for `400 sites`, `400 websites`, `site inventory`, `400`, and `website` in this repository returned no matching indexed code results. This is not proof that the 400-site list does not exist elsewhere; other repositories, branches, external hosting dashboards, and model-3 source handoff remain to be checked.

## Immediate next work

1. Locate the authoritative 400-site roster and ownership/source of truth.
2. Inventory all repositories and branches that contain the 400 sites.
3. For each site, record: canonical URL, repository, branch, framework, deployment target, template/component family, content source, current status, last verified date, and evidence link.
4. Group sites into shared architectures and reusable templates before editing individual sites.
5. Select a small representative set for the first end-to-end engineering pass; do not change all 400 blindly.
6. Turn the existing architecture atlas and portal material into a beginner-first navigation and explanation layer, preserving the source/interpretation boundary.
7. Inspect and run the existing Place-medusa demo as a candidate for the proof-of-concept walkthrough.

## Beginner-first presentation requirement

Every page or diagram in the demonstration should answer:
- Where am I?
- What am I looking at?
- What is this part for?
- How does it connect to the other parts?
- What can I do next?

Use progressive disclosure: a simple first view, then optional deeper explanation. "Understandable to a four-year-old" means easy orientation and plain labels, not removal or distortion of technical substance.

## Status vocabulary
- VERIFIED: directly inspected artifact or behavior.
- PARTIAL: artifact exists but not fully inspected or tested.
- PROPOSED: architecture or design described but not implemented/verified.
- NOT FOUND IN THIS PASS: not found in the specific inspected scope; not a global absence claim.
- BLOCKED: exact access or source limitation recorded.

## Evidence links
- [300-page atlas](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_300_PAGE_ATLAS.md)
- [Architecture maps](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_ARCHITECTURE_MAPS.md)
- [Portal report](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_PORTAL_REPORT.md)
- [Knowledge base home](https://github.com/tribal-archery/-logicl-neural-order/blob/master/docs/SEMANTIC180_WIKI_HOME.md)
- [Place-medusa prototype](https://github.com/tribal-archery/-logicl-neural-order/tree/master/prototypes/place-medusa)
- [Older semantic-medusa prototype branch](https://github.com/tribal-archery/-logicl-neural-order/tree/prototype/semantic-medusa-makom-v0.1)
- [Historical archive branch](https://github.com/tribal-archery/-logicl-neural-order/tree/archive/semantic180-project-history)
