# Semantic 180 — Marketing Prune and 360-Point Place Atlas Checkpoint

**Date:** 2026-12-12  
**Repository:** tribal-archery/-logicl-neural-order  
**Branch:** master  
**Scope:** remove explicit investor/valuation marketing material from the technical repository entry point; preserve research placeholders; replace the 300-page atlas index with a 360-point epistemic-place atlas.  
**Product code:** not modified.

## Actions completed

| Item | Status | Evidence |
|---|---|---|
| Investor/funding brief | MISSING (intentionally removed) | `INVESTOR_BRIEF_V1.md` deleted |
| Old 300-page atlas index | MISSING (superseded) | `docs/SEMANTIC180_300_PAGE_ATLAS.md` deleted |
| New 360-point atlas | AVAILABLE | `docs/SEMANTIC180_360_POINT_EPISTEMIC_PLACE_ATLAS.md` |
| Technical README | AVAILABLE | Updated to remove valuation/funding pitch and link to 360-point atlas |
| Existing atlas module placeholders | AVAILABLE / preserved | Existing `docs/atlas/*.md` files were not changed |
| Other historical/research proposal documents | NOT_SCANNED for deletion | Preserved; no blanket deletion performed |
| Product/runtime code | AVAILABLE / unchanged | No code paths, schemas, models, or runtime files modified |

## Atlas definition

The new atlas contains 30 modules × 12 planned point-slots = 360 indexed slots. They are displayed around a 360-degree field. The angle is a visualization coordinate only; it does not imply 360 established meanings, dimensions, or epistemic states.

Research question: can a neural network construct and evaluate an epistemic representation of מקום while preserving source-specific meanings, boundaries, evidence, interpretation, and uncertainty?

The atlas explicitly retains placeholders. It does not claim that the 360 slots are populated or that epistemological capability has been demonstrated.

## Source-boundary safeguards

- The same written term in different works is not assumed to have one meaning.
- מילות ההיגיון and מורה הנבוכים remain distinct source layers.
- A candidate relation is not a verified relation.
- Interpretation is not presented as source semantics.
- Missing evidence remains unknown, not negation.
- The primary editions must be checked before a claim is classified as source-defined.

## Mermaid architecture

```mermaid
flowchart TD
  SRC["Primary editions and exact passages"]
  REG["Source registry / provenance"]
  TERM["Context-specific מקום records"]
  BOUND["Source boundary extraction"]
  REL["Evidence-linked typed relations"]
  EPI["Epistemic status / uncertainty"]
  VIEW["360 indexed point-slots"]
  TEST["Attribution / boundary / drift / abstention tests"]
  REVIEW["Human source review"]

  SRC --> REG --> TERM --> BOUND --> REL --> EPI
  EPI --> VIEW
  EPI --> TEST --> REVIEW
  REVIEW --> REG
  CAND["Candidate relation"] -. "not verified" .-> REL
```

## Commits

- New atlas created: `9c49ab5ef1a8b6532a2b060b611db300e5fa1214`
- README updated to remove promotional content and describe the 360-point atlas: `11cbe7e2b5cd02003ad081a2de60d2c5285ec2b2`, `98722630b0c93df84687c5b960ee95a6c95a7d37`, `e2706fa7cd76fc31d8c036a5cc69bad011fd7783`, `544ee072f86c427e94eb0c1f60c0ab0091afa401`
- Investor brief deleted: `733233117abce4d2ffed1a7d963d5baff856af27`
- Old 300-page index deleted: `202fe669acaf6a8ecf75b831a9dbd22ad235dac8`

## Verification

The README and new atlas were fetched again after writing. The investor brief and old atlas index returned 404 after deletion. No product code was changed. No tests or CI were run.

## Next checkpoint

Populate the first small set of point records for מקום only after registering exact primary source editions and passages. Keep the remaining point slots empty placeholders until their source basis and purpose are established.
