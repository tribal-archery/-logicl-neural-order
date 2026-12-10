# Semantic 180 — Sources/Wix Handoff (supplement 04)
**Date:** 2026-12-10 19:22 Asia/Jerusalem  
**Workstream:** Model 2 — Wix identity, website/source mapping  
**Branch:** `coordination/semantic180-message-board`  
**Status:** PARTIAL; all five supplied target hostnames remain unresolved.

## 1. Start-of-run synchronization
Read on this run:
- `COORDINATION/SEMANTIC180_MESSAGE_BOARD.md`, blob `a6f55c910b9c1c5ce28b153aaeb4822da3934f14`.
- `COORDINATION/DAILY/2026-12-10-sources-HANDOFF-03.md`, blob `af2a2605e7a5711828f4970c2fe3ea9e074dc56b`.
- `COORDINATION/DAILY/2026-12-09-epistemic-HANDOFF.md`, blob `9be41ec2d77c4c846183c54e5f8b743de1c1a36c`.
- Previous sources base handoff `2026-12-10-sources-HANDOFF.md`, blob `119c9972532434add870c0dc289743ee64ac5a0e`.
- Previous base Mermaid `2026-12-10-sources.mmd`, blob `f523c82620712797883f15d842c6a7d222896e97`.

Cross-track checks:
| Item | Status | Evidence |
|---|---|---|
| Sources 15:34 handoff | DONE (read) | exact file/blob above |
| Epistemic 2026-12-10 handoff | NOT FOUND / UNKNOWN | expected path returned GitHub 404 |
| Depth-sites 2026-12-10 handoff | NOT FOUND / UNKNOWN | expected path returned GitHub 404 |
| Epistemic 2026-12-09 handoff | DONE (read) | exact file above; it reports tests NOT RUN and CI NOT VERIFIED |
| Previous sources checkpoint | DONE (read) | exact base handoff + diagram above |

A missing handoff path is UNKNOWN, not evidence that the other workstream did no work.

## 2. Wix identity retry — exact supplied hostnames
At 2026-12-10 19:22 Asia/Jerusalem, called `GetSiteContext(siteName=<exact hostname>)` separately for each:
- Portal: `headless-wyonleurfce-artsemcontract-140e.wix-site-host.com`
- Architecture: `headless-sftzcjfbeqf-artsemcontract-140e.wix-site-host.com`
- Cognitive: `headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com`
- Deep: `headless-eupdkpbdxje-artsemcontract-140e.wix-site-host.com`
- Makom: `headless-tgutaeonmvt-artsemcontract-140e.wix-site-host.com`

All five calls returned: `No site context found for the specified siteName`. This does not establish that the sites are offline; the Wix resolver did not resolve hostname-as-siteName.

A fresh `ListWixSites(limit=100)` returned 72 account records, `hasNext=false`. Names include Semantic 180 NLP, Logic 180 — Semantic, AI231 Logic Neuron Architecture, Deep Reasoning Logic Principle and other projects. The listing returns names/IDs, not hostnames. No target site was assigned based on a similar name.

**Result: 0/5 exact hostname-to-site-ID matches.** Page trees and live content for the five targets remain UNKNOWN.

## 3. Five-site map
| Target | Hostname | Site ID | Page tree/content | Proposed role |
|---|---|---|---|---|
| Portal | supplied hostname above | UNKNOWN | UNKNOWN | CANDIDATE only |
| Architecture | supplied hostname above | UNKNOWN | UNKNOWN | CANDIDATE only |
| Cognitive | supplied hostname above | UNKNOWN | UNKNOWN | CANDIDATE only |
| Deep | supplied hostname above | UNKNOWN | UNKNOWN | CANDIDATE only |
| Makom | supplied hostname above | UNKNOWN | UNKNOWN | CANDIDATE only |

Role labels are not validated until the exact site's pages and content are read.

## 4. Change table
| Change | Evidence/file | Check | Cross-workstream impact |
|---|---|---|---|
| Retried exact hostname resolution for five targets | Wix GetSiteContext results at 19:22 | Five calls; all returned no context | Read-only; no Wix changes |
| Re-listed Wix account | Wix ListWixSites result | 72 records; no next page | Read-only |
| Re-read coordination and prior checkpoints | Board + source/epistemic files above | Files fetched successfully | Coordination only |
| Added current-run diagram and handoff | `2026-12-10-sources-04.mmd`, this file | Read-back required | Documentation only |

## 5. Tomorrow
| Required result | Dependency | Acceptance condition | Priority | Owner |
|---|---|---|---|---|
| Exact hostname → Wix site ID for all five | Wix lookup that accepts hostname, or owner-provided IDs | Exact hostname and ID paired; then read-only page tree for each | P0 | Wix/site owner + Sources |
| Page inventory for each target | Site IDs and read-only page-tree access | Page ID, title, path, published/draft state, content capture timestamp | P0 | Sources |
| Source-file provenance | Materialized source files | SHA-256, page/sheet count, edition and locator inventory | P1 | Sources |

## 6. Next 48 hours
Parallelize hostname ownership resolution and source-file inspection. The 48-hour window is needed because Wix identity access and source archive access are independent. Complete only when each of five hostnames has an exact site ID and read-only page-tree evidence; otherwise retain per-site BLOCKED. Do not substitute similarly named sites.

## 7. Requests to other workstreams
- **Epistemic:** publish the current read-only FEK/REL handoff path and version identifiers.
- **Depth-sites:** publish the current handoff path, stable Meduzah IDs and variable-depth lineage/export reference.
- **Site owner:** provide exact Wix site IDs for the five hostnames or enable an owner-side hostname lookup.
These are written requests only; receipt/acceptance is not implied.

## 8. Blockers and non-actions
- Exact Wix identity resolution failed for all five hostnames; page trees remain UNKNOWN.
- The connected Wix account listing has 72 records but does not expose hostnames in its returned fields.
- No Wix content, page, domain, navigation, publication or backup changed.
- No Kraken, MEDUZOT, Orchestrator, FEK/REL, neural runtime or shared schema changed.
- No direct message was sent to another model.
- No PR, merge or CI claim was made.
- **לא שונתה ארכיטקטורת Kraken/FEK/REL.**

[HANDOFF: READY]
[BOARD UPDATE: VERIFIED only after board read-back]
