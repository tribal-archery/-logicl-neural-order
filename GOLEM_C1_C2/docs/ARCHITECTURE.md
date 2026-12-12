# Golem C1 + C2 — Architecture

## Claim-state transition
~~~mermaid
flowchart TD
  IN["Claim candidate"] --> PG{"SourceReference valid?"}
  PG -->|No| EP["E_PROVENANCE"]
  PG -->|Yes| C1["C1 Attribution Gate"]
  C1 -->|Different author / voice| ND["NO_DIRECT_CONTRADICTION"]
  C1 -->|Same author| C2["C2 Temporal Revision Gate"]
  C2 -->|Different stage or explicit retraction| RV["REVISION"]
  C2 -->|Same stage, no retraction| CF["ACTUAL_CONFLICT"]
  ND --> TR["Trace + preserve claim states"]
  RV --> TR
  CF --> FOL["Minimal FOL only; no C3+"]
  FOL --> TR
  TR --> OUT["Structured result; no neural truth assignment"]
~~~

The fixed order is Provenance Guard → C1 → C2 → minimal FOL only if conflict remains open. Shev prior may be attached after a successful C1/C2 exit; it cannot alter truth.

## State vector
S(C) = (T, P, A, V)

| Field | Domain | Meaning | Writer |
|---|---|---|---|
| T | U / 0 / 1 | Unknown / False / True | No Golem operator may set T from a score |
| P | 0 / 1 / 2 | Untested / Provisional / Committed | Commit controller after successful C1/C2 resolution |
| A | 0 / 1 / 2 | Missing / Partial / Resolved attribution | C1 only |
| V | 0 / 1 / 2 | Single / Superseded / Chronology-OK | C2 only |

Invariants:
- C1 must not mutate V, T, or claim text.
- C2 must not mutate A, T, or claim text.
- Different source-supported authors close only the direct same-author contradiction test; they do not erase a preserved dispute between legal positions.
- Anonymous or uncertain authorship is not guessed. Preserve unresolved attribution.
- Different source-supported stages or explicit retraction are recorded as REVISION, not same-stage contradiction.
- Same author + same stage + no retraction remains an open conflict.
- No unresolved record is committed.

## Active operators

| Token | Opcode | Scope | Contract |
|---|---|---|---|
| מי אמר / מני | K_ATTRIBUTE | C1 | Identify speaker/attribution from source evidence |
| היכי תני / היכי כתיב | K_SOURCE | C1 | Locate exact wording and source position |
| הא גופא קשיא | K_DISTINGUISH | C1→C2 | Mark apparent conflict for attribution/stage examination |
| מעיקרא / השתא | K_TEMPORAL_STAGE | C2 | Record explicit temporal stages |
| הדר ביה | K_VERSION | C2 | Record explicit retraction/revision evidence |
| לא קשיא | K_RESOLVE_C1 / K_RESOLVE_C2 | C1/C2 | Record resolution only after relevant gate evidence |
| תריץ | K_COMMIT | C1/C2 | Accept a previously supported resolution; never originate it |
| איכא דאמרי | K_ATTRIBUTE + branch | C1 | Preserve multiple attributed alternatives as separate branches |

## Blocked operators
מתיבי, רמינהי, איבעיא להו, מאי בינייהו, לא צריכא, תסתיים, ופליג return E_SCOPE. A blocked token cannot partially mutate state.

## C1 — Attribution Gate
Inputs: claim IDs, exact source references and positions, source-supported speaker/author fields, and attribution evidence.
- Distinct source-supported authors: A=2; result NO_DIRECT_CONTRADICTION for this same-author test; stop.
- Same source-supported author: A≥1; pass to C2.
- Missing or ambiguous author: retain A=0 or A=1; result UNRESOLVED_ATTRIBUTION; stop or request evidence.
Attribution is not inferred from style similarity or embeddings.

## C2 — Temporal Revision Gate
Precondition: C1 established same author sufficiently to compare stages.
- Different source-supported stages OR explicit retraction: V=2; result REVISION; stop.
- Same stage and no retraction: result ACTUAL_CONFLICT; pass to minimal FOL.
- Missing/uncertain stage: result UNRESOLVED_TEMPORAL_STAGE; do not assume simultaneity.

## Shev prior
W = diag(0.45, 0.35, 0.20). These supplied weights are a project prior; calibration and interpretation require separate validation. They may adjust confidence metadata only after successful C1/C2 exit. They cannot set T, change source authority, alter attribution/chronology, or commit an unresolved claim.

## Mishnah as knowledge object
The Mishnah is ingested as a source object containing cases, rules, attributed positions, anonymous/stama material, and preserved disputes. The compiler gates operate on extracted claim records; the Mishnah is not itself the reasoning engine.
- C1 checks speaker identity and whether attribution is explicit, anonymous, or unresolved.
- C2 checks whether source-supported chronology or retraction evidence establishes distinct stages.
- Majority/minority status is source metadata where established; it is not silently converted into temporal revision.
- A dispute remains preserved unless the limited C1/C2 test actually applies.

## 320° abstract-point projection
Each claim, gate, and trace may be projected into an abstract-point graph as a view, not as a new source or semantic authority.

Point classes: SOURCE_POINT, CLAIM_POINT, AUTHOR_POINT, STAGE_POINT, OPERATOR_POINT, STATE_POINT, TRACE_POINT, WEIGHT_POINT, UNRESOLVED_POINT.

Each point stores point_id, point_type, source_refs, status, scope, and version. Typed edges: ATTRIBUTED_TO, LOCATED_IN, STAGED_AT, REVISED_BY, TRANSITIONED_BY, TRACED_AS, WEIGHTED_BY, BRANCHED_AS. No edge is verified without source reference and review status.

The label 320° is retained as the project's requested projection name. Its coordinate count and geometry are not specified in the supplied material; no 320-node or 320-axis geometry is invented.

## Audit and failure behavior
Every operator writes before/after state, source references, registry version, result, timestamp, actor/component, and validation messages. No silent state change. Provenance and scope failures are hard stops. Replaying the same immutable input and registry version must reproduce the same deterministic transition.
