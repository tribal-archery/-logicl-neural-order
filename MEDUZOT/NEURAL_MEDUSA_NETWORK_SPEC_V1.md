# NEURAL MEDUSA NETWORK — Engineering Build Specification v1

Status: engineering scaffold; semantic payloads pending source files.
Owner: project maintainers.
Scope: 175 independent term repositories + 14 chapter teams/medusot + typed cross-links.

## 1. Non-negotiable boundaries
- This repository defines engineering structure only; it does not define source semantics.
- No term name, chapter assignment, definition, or semantic relation may be invented.
- Preserve original wording, sequence, locator, and textual boundary.
- Claim classification is limited to: סמנטיקה / פרשנות / שקר. If evidence is insufficient, abstain; abstention is a processing outcome, not a fourth claim class.
- A relation is verified only with a source locator and review record.
- External LLM calls are optional, on-demand, and advisory. They cannot alter source text, boundary, or verification status.

## 2. Target topology
- 175 independent repositories: one per source-verified term, with immutable unit ID MED-001…MED-175.
- 14 chapter-level Medusot/teams: chapter IDs CH-01…CH-14. Actual chapter titles and assignments must come from the supplied source workbooks.
- One integration repository (this repository) maintains the registry, schemas, cross-repository graph, validation workflows, and audit reports.
- Each term repository connects vertically to exactly one chapter Medusa only after chapter assignment is verified.
- Horizontal links connect term repositories across or within chapters only when a typed relation is evidenced.

## 3. Unit repository contract
Required files:
- README.md — unit status and human-readable overview.
- medusa.yaml — canonical structured record.
- source/locators.yaml — exact source IDs and locators; quotations only when needed and permitted.
- processor/policy.yaml — local nano-processor configuration.
- relations/outgoing.yaml — typed links with evidence and verification.
- tests/ — structural and boundary tests.
- audit/changelog.md — review and change history.

## 4. Local Nano Semantic Processor
The nano-processor is a small local software component, not a claim of physical nanoscale hardware.
Pipeline:
1. SourceReader: retrieve only registered source artifacts and exact locators.
2. Classifier: classify a proposed claim as semantics / interpretation / falsehood; abstain if evidence is insufficient.
3. BoundaryGuard: compare claim scope to the recorded source boundary.
4. RelationEngine: validate typed links and evidence.
5. AntiDriftGate: enforce source lock, name-collision handling, three-layer check, directionality, human review.
6. OutputOrAbstain: emit an evidence-linked result or abstain.

The processor must not synthesize missing definitions. Model invocation is opt-in per task and logged.

## 5. Typed relation contract
Allowed types: Parent, Semantic, Logical, Linguistic, Source, Contrast, Dependency, CrossChapter.
Every edge must include: relation_id, from_unit, to_unit, type, direction, source_refs[], evidence_excerpt_or_locator, status (proposed/verified/rejected), reviewer, reviewed_at.
A verified edge without source_refs and a review record is invalid.
Similarity of names, embeddings, or co-occurrence alone cannot establish semantic identity.

## 6. Anti-drift gates
- G1 Source lock: source artifact and version recorded.
- G2 Name collision: homonyms/polysemy distinguished by source context.
- G3 Three-layer check: source wording / normalized representation / claim kept separate.
- G4 Directionality: direction and scope of each relation checked.
- G5 Human review: required before a semantic definition or edge becomes verified.
Any failed or pending gate blocks verified output.

## 7. 14 chapter Medusot
Each chapter Medusa owns its verified term membership, chapter boundary, internal relations, and cross-chapter proposals. It may not overwrite a term's source definition. Chapter labels remain pending until source evidence is delivered.

## 8. Acceptance tests
- 175 unique unit IDs, no duplicate IDs.
- 14 unique chapter IDs.
- Every verified unit has at least one exact source locator.
- Every assigned unit has a verified chapter mapping.
- Every verified relation has source evidence and human review.
- All pending/failed gates force abstention.
- Round-trip serialization preserves source wording and locators.
- Integration graph contains no dangling unit IDs.
- Cross-chapter links are separately reported.
- No claim of zero drift; report measured drift rates and test coverage.

## 9. Inputs required before semantic population
1. Authoritative 175-term workbook/list.
2. Authoritative 14-chapter map.
3. Source corpus or exact bibliographic/source locators.
4. Weight Blocks workbook and their formal meaning.
5. Gate-13 specification and atomization.
6. Relations workbook and Unifying Hub definitions (003, 041, 070, 104, 106, 153).
7. Mermaid diagrams and explicit statement of whether each edge is source-defined or interpretive.

## 10. Repository creation limitation
The connected GitHub actions currently expose repository read/write file operations but no create-repository or create-team action. Therefore this integration scaffold can be committed now; the 175 repositories and 14 GitHub Teams must be created using GitHub UI or an enabled repository-administration action. No repository creation is claimed until GitHub confirms it.
