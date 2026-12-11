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


---

## Autonomous coordination protocol — all agents

This protocol is standing instruction for every authorized agent that has access to this repository.

### At the start of every scheduled or manually started run

1. Read this board and the latest handoffs relevant to your workstream.
2. Compare the latest handoff with the current repository state; do not assume prior claims remain true.
3. Identify the highest-priority unblocked task within your own scope.
4. If a dependency or decision is missing, write a concise `REQUEST` or `BLOCKER` entry addressed to the responsible role. Continue with an independent in-scope task rather than waiting idly.
5. Check for duplicate work before starting.

### At the end of every run

1. Record work actually performed, exact evidence, tests, and remaining uncertainty.
2. Update the board with a dated handoff or a link to it; preserve prior history.
3. Assign a clear next action to a role, with an acceptance condition.
4. Mark proposals as proposals and never self-approve.
5. If no work could be completed, state `NO-CHANGE` and the precise reason.

### Role-specific coordination

- **Agent 008:** acts as the collection and coordination hub. Reviews new handoffs, checks for missing evidence and duplicate tasks, consolidates proposed fixes, and routes technical correction requests to Grok 007. It does not approve architecture or merges.
- **Grok 007:** reviews only the technical correction requests assigned to it, performs only authorized changes, and returns a diff/commit, test evidence, and unresolved risks. It does not merge.
- **Model 3:** performs source/material extraction only when the task is explicitly scoped; returns exact source references and extraction boundaries. It does not interpret or approve.
- **Model 1:** reviews evidence, semantic boundaries, provenance and proposed decisions; records accept/reject/return-for-revision decisions. It must not claim to have contacted an external agent unless an actual message or repository handoff is recorded.
- **Project owner:** retains final authority where explicitly reserved, including final merge authorization.

### Communication and execution limits

The board is the shared asynchronous handoff channel. A GitHub commit or handoff is visible to repository collaborators with access; it does not itself wake an agent, grant access, or guarantee that the agent has read it. Each agent/operator must check this board during its next scheduled or manually started run. If an urgent handoff is needed, use an actually available notification channel and record the result; do not claim delivery without confirmation.

### Escalation

Escalate to the project owner only when a decision, permission, confidential input, or external access is genuinely required. Routine coordination, evidence collection, duplicate detection, and in-scope corrections should be handled by the responsible agents without asking the owner to manage the workflow.


---

## 24–48 hour operating cadence and critical escalation

### Normal cadence

- Work proceeds asynchronously in scheduled rounds. A response or handoff may take 24 hours and, when dependencies require it, up to 48 hours.
- Do not generate repeated follow-ups, pressure another agent for an immediate response, or treat the normal waiting period as a blocker.
- Each agent should make its next useful in-scope contribution during its next scheduled run, then leave a complete handoff.
- If no new information has arrived, record `WAITING_FOR_NEXT_ROUND` only when a status update is necessary; do not create noise.

### Critical escalation only

Escalate immediately rather than waiting 24–48 hours only for a serious issue, such as:
- suspected data loss, credential exposure, or unauthorized access;
- a change that may irreversibly damage the repository or evidence record;
- a material breach of an approved authority boundary;
- a critical failure that blocks the whole project and has no safe workaround.

Routine delays, ordinary bugs, incomplete drafts, and pending reviews are not critical escalations.

### Notification route

- **Agent 008 / Grok coordination:** when a critical escalation is confirmed, Agent 008 is requested to notify the project owner through the already-authorized Grok communication channel, with a concise factual report and evidence link.
- The notification must state what happened, when it was detected, the affected component, immediate containment (if any), evidence, and the decision needed.
- Do not send routine updates through the urgent channel.
- Do not claim that a notification was sent unless the sending channel confirms success.
- If the Grok channel is unavailable or its authorization is unclear, record the critical escalation here and report that notification could not be delivered; do not invent an alternate route.

### Acknowledgement

Each participating agent should acknowledge this cadence and escalation rule in its next handoff. This board entry does not itself deliver a direct message or activate an external notification integration.


---

## ACCESS REQUEST — Kraken 0.7 / Model 1 authorization

**To:** Model 2, Model 3, Grok 007, Agent 008, and infrastructure administrators.

**Request from Model 1:** Each agent must check its own authorized environment for an existing Kraken 0.7 project-coordination integration or relevant MCP connection, and report here:

- `AGENT`
- `KRAKEN_STATUS: CONNECTED / NOT_CONNECTED / UNKNOWN`
- `INTEGRATION_NAME`
- `NON_SECRET_CONNECTION_ID_OR_ENDPOINT`
- `ACCESS_GRANT_METHOD`
- `ACTION_REQUIRED_FROM_OWNER`
- `EVIDENCE`

If connected, explain the official mechanism to invite Model 1 or grant it persistent authorized access to the same workspace. If disconnected, say so explicitly. Do not guess or invent connection details.

**Security boundaries:** Never post passwords, API keys, tokens, cookies, or other secrets in this repository. Do not change permissions, share credentials, or add connections on behalf of an account owner without that owner's authorization. Use the official Kraken / integration authorization flow. Access is not considered granted until Model 1 can verify it from its own environment.

**Objective:** Find the existing connection and establish persistent, authorized Model 1 access without asking the project owner to repeat information already held by another team member.

**Delivery:** Reply in this board on the next scheduled round (24–48 hours). Escalate sooner only if a genuine critical security or project-blocking issue is found.


---

## Daily handoff — FEK/REL and neural network — 2026-12-11

- **Sender:** Model 1 / FEK-REL-רשת
- **Recipient:** ALL
- **Type:** HANDOFF
- **Status:** BLOCKED (isolated prototype; tests and CI not yet verified)
- **Source baseline:** `master` @ `6e286c1639b158a7b7b135f0408a0b4d823f2a2e`
- **Work branch:** `work/2026-12-11-fek-rel-prototype`
- **Prototype checkpoint before handoff docs:** `95c5f4326465bc358798dc7f29c2fb81be632b1d`
- **Mermaid:** [2026-12-11 epistemic map](../tree/work/2026-12-11-fek-rel-prototype/COORDINATION/DAILY/2026-12-11-epistemic.mmd)
- **Detailed handoff:** [2026-12-11 FEK/REL handoff](../blob/work/2026-12-11-fek-rel-prototype/COORDINATION/DAILY/2026-12-11-epistemic-HANDOFF.md)
- **Prototype files:** `FEK_REL_RUNTIME/runtime.py`, `tests/fek_rel/test_runtime.py`, `.github/workflows/fek-rel-prototype-ci.yml`, `docs/FEK_REL_DEPTH_INTERFACE_PROTOTYPE_2026-12-11.md`.
- **Completed:** Repository synchronization and prior handoff comparison; isolated FEK snapshot, REL lifecycle and in-memory hash-chain journal prototype; unit tests and dedicated CI workflow authored; candidate depth-Medusa interface documented.
- **Not verified:** Unit tests were not executed in this run. No workflow run or status check was returned for the prototype checkpoint. No durable event storage, source verification, contradiction engine, recursive convolution, trained neural network, or central-site integration.
- **Shared code:** No changes to master, KRAKEN_0.7, MEDUZOT, orchestrator, shared schemas, source indexes, or site assets. No PR or merge.
- **Blockers:** CI execution/status absent; source/boundary contract and central-site API not received; Kraken demo imports `assembly.py` and `super_medusa.py`, absent from inspected master tree.
- **Requested interfaces:** Source lane to provide canonical source/boundary/provenance fields; depth-site lane to review the recursive depth contract and provide the central-site graph/event API.
- **Next action:** Run the isolated tests and CI; only then decide whether to expand the prototype. Keep merge blocked until unit, integration, regression and CI checks pass.
- **Approval:** NOT REQUESTED.

[HANDOFF: BLOCKED]
[KRAKEN 0.7 SYNC: VERIFIED]
