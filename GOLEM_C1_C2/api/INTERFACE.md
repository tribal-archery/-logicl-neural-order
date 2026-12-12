# TNRL / Language Logic Adapter — Interface Contract

Status: proposed interface; no live endpoint or persistent connection is claimed.

## Request envelope
~~~json
{
  "request_id": "req-...",
  "scope": "GOLEM_C1_C2",
  "registry_version": "0.1.0",
  "claims": [
    {
      "claim_id": "claim-a",
      "claim_text": "exact extracted claim",
      "source_refs": [
        {
          "source_id": "sefaria:...",
          "work": "Mishnah ...",
          "edition_id": "edition-id",
          "locator": "chapter/paragraph/segment",
          "revision_id": "version-or-revision"
        }
      ],
      "author": {"status": "named", "author_id": "tanna-id"},
      "stage": {"status": "explicit", "stage_id": "stage-id", "retraction": false},
      "state": {"T": "U", "P": 0, "A": 0, "V": 0}
    }
  ],
  "operator_requests": [
    {"token": "מי אמר", "claim_ids": ["claim-a", "claim-b"]}
  ]
}
~~~

## Response envelope
~~~json
{
  "request_id": "req-...",
  "scope": "GOLEM_C1_C2",
  "result": "PASS",
  "claims": [],
  "transitions": [],
  "trace": [],
  "blocked": [],
  "unresolved": [],
  "registry_version": "0.1.0"
}
~~~

## Deterministic errors
- E_PROVENANCE: missing, invalid, or unresolvable source reference.
- E_SCOPE: operator not enabled in Golem C1/C2.
- E_STATE: invalid state transition or illegal field mutation.
- E_ATTRIBUTION: attempted author assignment without source evidence.
- E_TEMPORAL: attempted stage/retraction assignment without chronology evidence.
- E_SCHEMA: malformed input envelope.

Errors include request ID, operator token, claim IDs, and a traceable reason. Rejected operations do not mutate claim state.

## Adapter boundaries
- Language Logic may tokenize operator candidates and return source-grounded extraction candidates. It cannot commit state.
- TNRL receives typed opcode envelopes and executes only registered deterministic transitions.
- Source adapter resolves exact work/edition/revision/locator; it returns content and metadata without changing the source.
- Golem gate engine enforces Provenance → C1 → C2 order.
- Trace store is append-only.
- 320° graph projection reads claims and traces; it is not a gate and cannot change them.

## Proposed endpoints
- POST /v1/golem/claims/validate
- POST /v1/golem/operators/execute
- GET /v1/golem/traces/{trace_id}
- GET /v1/golem/sources/{source_id}
- GET /v1/golem/graph/points?view=320

These are interface names only; no server has been deployed.
