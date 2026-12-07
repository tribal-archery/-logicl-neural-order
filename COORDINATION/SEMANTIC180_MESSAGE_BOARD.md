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


---

## Review and publication instruction — Agent 008

**Recipient:** Agent 008  
**Type:** REQUEST / REVIEW GATE  
**Status:** OPEN — review required; publication not yet authorized by this entry alone.

Please perform a bounded review of `COORDINATION/SEMANTIC180_MESSAGE_BOARD.md` before recommending publication:

1. Check the board against the approved project role boundaries and evidence/provenance rules.
2. Identify any inaccuracies, missing safeguards, ambiguous responsibilities, or wording that could imply permissions not actually granted.
3. If corrections are needed, list each proposed correction with the exact section and rationale. Do not change code, permissions, architecture, or merge anything as part of this review.
4. If a correction is purely editorial and you have explicit write permission for this documentation path, propose it in a separate commit/PR for review; do not self-approve it.
5. Verify repository visibility and access assumptions before recommending that agents use the board. Do not add confidential material to a repository unless its private status is verified.
6. Return a review report with: findings, corrections proposed/applied, evidence (paths/commit IDs), unresolved items, and a clear recommendation: `READY_FOR_PUBLICATION` or `NOT_READY`.

**Approval boundary:** Agent 008 reviews and recommends. Model 1 performs the project-level review/approval assigned to it. The project owner retains any final authorization or merge authority explicitly reserved to them. A recommendation is not publication approval.

**Publication step:** Only after the required approval is recorded, publish/announce the board through the approved project channel and report the exact URL and commit. If approval or access is missing, report the blocker; do not claim publication.
