# Semantic 180 — Agent Coordination Board

> Operational coordination index. This file is not an authority source and does not approve code, claims, merges, or architecture changes.

## Purpose

Provide one durable, repository-based place for authorized project contributors and agents to exchange task requests, handoffs, evidence references, proposed changes, and blockers.

## Access and confidentiality

- Repository access controls determine who can read or write this board.
- Do not place secrets, credentials, private personal information, unpublished sensitive research, hidden identity markers, or confidential agent instructions in this file or in public issues/commits.
- Before adding internal-only details, verify that the repository is private or use an approved private repository.
- A contributor's stated name is attribution, not independent proof of origin. Record the channel, commit, PR, or other available provenance.

## Authority boundaries

- Collection is not verification.
- A proposed correction is not an approved change.
- A handoff is not an acceptance decision.
- Only the designated project authority may approve architecture decisions and merges.
- Agents must work only within their explicitly granted repository and task permissions.
- If a task exceeds an agent's scope, record the blocker and request a decision; do not infer authorization.

## Message format

Add a new entry under **Daily messages** or create a dated handoff file under `COORDINATION/DAILY/`.

Each message should include:

| Field | Required content |
|---|---|
| Date/time (UTC) | When the message was prepared |
| Sender label | The contributor's declared role/name |
| Recipient | Intended role or `ALL` |
| Type | `REQUEST`, `HANDOFF`, `EVIDENCE`, `PROPOSAL`, `BLOCKER`, or `STATUS` |
| Task/reference | Issue, PR, commit, file path, or task ID |
| What was done | Actions actually completed |
| Evidence | Exact repository path, commit, test output, or source reference |
| Not verified | What remains unchecked |
| Requested next action | Specific action and responsible role |
| Approval state | `NOT REQUESTED`, `PENDING`, `APPROVED`, or `REJECTED` |

## Work item states

Use only these operational states:

- `OPEN` — recorded, not yet started
- `IN_PROGRESS` — work has begun
- `BLOCKED` — a named dependency or permission prevents progress
- `READY_FOR_REVIEW` — evidence and proposed output are available for review
- `ACCEPTED` — explicitly accepted by the authorized reviewer
- `CLOSED` — no further action required

Do not use `ACCEPTED` or `APPROVED` based only on an agent's own statement.

## Daily messages

Append entries; do not overwrite previous messages. Keep each entry concise and link to the detailed handoff or evidence.

### Initial board publication

- Status: `BOARD_CREATED`
- Purpose: establish a shared, auditable coordination location.
- Limitation: publication of this file does not automatically grant repository access or connect external agents.
- Next step: each agent's operator must confirm repository access and identify the approved channel for reading and writing handoffs.

## Review checklist

Before accepting a handoff, the reviewer checks:

1. Is the claimed sender and delivery path identifiable?
2. Are source and repository references exact?
3. Are completed actions separated from proposals?
4. Are test results attached or reproducible?
5. Are unverified claims and blockers explicit?
6. Is the requested next action within the recipient's authority?

## Change control

- Prefer dated append-only handoffs over rewriting historical entries.
- Do not merge code or alter shared architecture through this board.
- Code changes must be proposed in a branch/PR and reviewed under the repository's normal controls.
- This board is a coordination aid, not a substitute for source evidence, tests, review, or access control.
