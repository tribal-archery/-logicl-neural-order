# Golem C1/C2 — Acceptance Matrix

All tests use fixed source fixtures with edition, locator, and revision identifiers. No network access is required during deterministic unit tests.

| Test | Input condition | Expected result | Forbidden side effect |
|---|---|---|---|
| P-01 | source reference absent | E_PROVENANCE | no state mutation |
| P-02 | source locator cannot resolve | E_PROVENANCE | no gate execution |
| C1-01 | two different named authors, both source-supported | A=2; NO_DIRECT_CONTRADICTION | do not set T |
| C1-02 | same source-supported author | pass to C2 | do not mutate V |
| C1-03 | one or both anonymous/unknown | UNRESOLVED_ATTRIBUTION | do not guess author |
| C1-04 | איכא דאמרי with two attributions | create separate branches | do not collapse branches |
| C2-01 | same author, distinct explicit stages | V=2; REVISION | do not rewrite source text |
| C2-02 | same author, explicit הדר ביה evidence | V=2; REVISION | do not infer retraction without locator |
| C2-03 | same author, same stage, no retraction | ACTUAL_CONFLICT | do not auto-resolve |
| C2-04 | stage unknown | UNRESOLVED_TEMPORAL_STAGE | do not assume same stage |
| S-01 | Shev prior attached after successful gate | confidence metadata only | no T/P/A/V mutation |
| X-01 | blocked token invoked | E_SCOPE | no partial mutation |
| T-01 | operator executes | append trace with before/after | no silent transition |
| R-01 | replay same input and registry | identical deterministic output | no nondeterministic state drift |

## Release gate
The package cannot be called executable until these tests run against an implementation. It cannot be called validated until a held-out, human-reviewed source corpus is evaluated and false attribution/revision rates are reported.
