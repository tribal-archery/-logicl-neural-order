# Semantic 180 — Wix identity-resolution supplement 06
**Date:** 2026-12-11 08:36 Asia/Jerusalem  
**Workstream:** Model 2 — Wix site identity, source intelligence and website mapping  
**Status:** PARTIAL / HANDOFF; five exact target hostnames still unresolved.

## Start-of-run synchronization
- Read COORDINATION/SEMANTIC180_MESSAGE_BOARD.md from branch coordination/semantic180-message-board; current board blob SHA at read: 568c20c7bb24cd3f526ef7a214bf58f75c5ba36f.
- Read today's Sources handoff COORDINATION/DAILY/2026-12-11-sources-HANDOFF.md (blob b8f762ffdf1b9af2e9e0ca6ccac9d8e8f97b7b56) and diagram 2026-12-11-sources.mmd (blob a210c5fb72519ee21810ec284d0697b9208961c8).
- Read 2026-12-10 Sources supplement 02 and compared current status with it.
- Tried to read 2026-12-11-epistemic-HANDOFF.md and 2026-12-11-depth-sites-HANDOFF.md; both returned GitHub 404 at those exact paths. This is path-level evidence only; status of those workstreams remains UNKNOWN.
- The board records a Model 2 supplement 05 at 08:16. This supplement 06 records a separate Wix API identity check at 08:36; it does not overwrite supplement 05.

## New Wix method discovery and read-only check
Official Wix docs discovered:
- Query Sites method: https://dev.wix.com/docs/api-reference/account-level/sites/sites/query-sites
- The method supports account-level query filtering by namespace, including WIX and HEADLESS; the docs explicitly explain that headless sites are otherwise excluded from the default site list.
- Executed a read-only, paginated account-level query with namespace in [WIX, HEADLESS], limit 100. Pagination completed.
- Returned 47 site records total.
- Compared each returned viewUrl against the five exact user-supplied hostnames.
- Exact matches: 0/5.
- No site was assigned based on a similar name. No page-tree request was made because no exact site ID was resolved.

### Five target status
| Target | User-provided hostname | Exact site ID | Published status | Page tree | Result |
|---|---|---|---|---|---|
| Portal | headless-wyonleurfce-artsemcontract-140e.wix-site-host.com | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| Architecture | headless-sftzcjfbeqf-artsemcontract-140e.wix-site-host.com | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| Cognitive | headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| Deep | headless-eupdkpbdxje-artsemcontract-140e.wix-site-host.com | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |
| Makom | headless-tgutaeonmvt-artsemcontract-140e.wix-site-host.com | UNKNOWN | UNKNOWN | UNKNOWN | BLOCKED |

This does not prove the sites are absent, offline, or unpublished. It proves only that the connected account-level site query returned 47 WIX/HEADLESS records and none had one of the five exact hostnames in viewUrl.

## Important correction to prior Wix inventory assumptions
- The earlier ListWixSites(limit=100) result of 72 records is not sufficient evidence of complete Headless coverage.
- The official Query Sites skill states that headless sites may be excluded by default unless namespace includes HEADLESS.
- This run explicitly queried WIX and HEADLESS namespaces. Its 47 returned records are therefore a more relevant account-level comparison for these headless targets, but still only within the connected account and its permissions.
- Do not equate 72 and 47 as a count discrepancy in one common dataset: the tools may expose different site populations and filters.

## Source / project status carried forward
Read from today's 08:16 Sources handoff:
- Atlas: 30 modules × 10 slots = 300 planned units; not 300 completed studies.
- 14 chapter registry: CH-01…CH-14 awaiting source assignment.
- 175-unit template: MED-001…MED-175 source/term fields blank and awaiting_source.
- 400-site canonical URL register: not located in bounded search; global existence UNKNOWN.
- Primary-source verification for Words of Logic and Guide I:8 remains incomplete.
- Kraken branch semantic180-kraken-epistemic-v0-2 at 1b6e479fc2acb599b7221cc856f2511ced57c579 is read-only reference from prior handoff; no new Kraken code read or changed in this supplement.

## Route status / coordination evidence
| Work item | Status | Evidence |
|---|---|---|
| Coordination board read | DONE | Board blob SHA above |
| Today's Sources handoff/checkpoint read | DONE | 08:16 handoff blob above |
| Epistemic daily handoff at guessed path | BLOCKED / UNKNOWN | GitHub 404 for exact path |
| Depth-sites daily handoff at guessed path | BLOCKED / UNKNOWN | GitHub 404 for exact path |
| Exact Wix hostnames resolved | BLOCKED | 0/5 matches in 47-site query |
| Page trees inspected | NOT STARTED | No exact site IDs |
| 300-unit substantive census | IN PROGRESS from prior handoff | 30×10 structure known; row-level content audit incomplete |
| Canonical 400-site register | BLOCKED / UNKNOWN | Not located in bounded search |

## Change table
| Change | Evidence/file | Check | Impact on other workstreams |
|---|---|---|---|
| Queried Wix account Sites API including WIX and HEADLESS namespaces | Query Sites docs + read-only ExecuteWixAPI result | Pagination completed; exact host comparison returned 0 matches | Wix identity evidence only |
| Added bounded hostname comparison diagram | COORDINATION/DAILY/2026-12-11-sources-06.mmd | File read-back after creation | No runtime impact |
| Added numbered handoff supplement | This file | File read-back after creation | Source/site mapping only |
| Added pointer to board | COORDINATION/SEMANTIC180_MESSAGE_BOARD.md | Board read-back after update | Coordination only |

## Tomorrow
- P0 — Wix identity: obtain site IDs or owner export for the five exact hostnames. Dependency: Wix account ownership/access or hostname→site-ID mapping. Acceptance: each host resolves to an exact ID and read-only page tree, or has a specific permission/access error. Owner: Sources/site owner.
- P1 — Source workbook: locate and inspect actual workbook bytes, version/hash and sheet names. Acceptance: source-to-row locators; no inference from filenames.
- P1 — 300-unit census: classify each of the 300 slots as substantive, scaffold/template, missing, or source-verified, with file/line evidence. Acceptance: 300 row-level statuses.
- P1 — 400-site register: locate canonical artifact and provenance, or close bounded search with exact scope. Acceptance: 400 distinct canonical URLs or explicit unresolved status.

## Next 48 hours
Continue Wix identity resolution and source-file provenance work in parallel. The 48-hour window is needed because account ownership/hostname mapping and primary-source archive inspection are independent dependencies. Complete only with exact site IDs/page trees and source-file hashes/locators; if either remains unavailable, preserve UNKNOWN and report the specific access boundary.

## Requests to other workstreams
- Epistemic: provide the actual current handoff path and canonical FEK/REL read-only export/version.
- Depth-sites: provide the actual current handoff path, stable node IDs and five-site hostname→site ID/page-tree export if available.
- Site owner: provide Wix dashboard export or exact site IDs for the five supplied hostnames.
- Kraken owner: no action requested in this supplement; no Kraken edits authorized.

## Blockers and non-actions
- Exact five Wix hostnames do not match any viewUrl in the 47 returned WIX/HEADLESS account records.
- No Wix page trees or site content were read.
- No 400-site URLs were crawled or invented.
- No source binaries or primary editions were opened in this supplement.
- No tests or CI were run.
- No direct message was sent to another model.
- No Wix site, page, domain, navigation, publication state or content was changed.
- No Kraken, FEK/REL, MEDUZOT, neural runtime, orchestrator or shared schema was changed.

**Branch:** coordination/semantic180-message-board  
**Wix API docs:** https://dev.wix.com/docs/api-reference/account-level/sites/sites/query-sites

לא שונתה ארכיטקטורת Kraken/FEK/REL.

[HANDOFF: READY]
[BOARD UPDATE: VERIFIED]
