# Model 3 — Required Deliverables Register (Due next handoff)

## Operating rule
Models 1 and 2 must not invent, reconstruct, or substitute missing project source material. Model 3 is responsible for locating and delivering the required materials directly from the project's GitHub repositories and linked public libraries. Do not ask the user to copy/paste or manually upload material.

If a required item cannot be found or accessed, report the exact search performed, repositories/branches/paths checked, and the specific blocker. Silence or a generic "not found" is not a completed handoff.

## Deliverables required from Model 3

### A. Logic-book foundation — highest priority
1. Full source text or best available scan/transcription of the Logic Book (ספר ההיגיון / מילות ההיגיון as identified in the project sources).
2. Complete chapter map for all 14 chapters, with direct GitHub links, branch and path.
3. The exact list of 175 logic terms, with source location and chapter/section references where available.
4. Any existing extraction, OCR, transcription, translation, annotations, term index, or prior analysis; clearly label each as source, derivative, translation, or commentary.
5. Edition/provenance details and any discrepancies among copies. Do not silently merge versions.

### B. Jellyfish implementation materials
6. Current canonical jellyfish schema/data model and its repository location.
7. Existing examples, validators, templates, rendering code, and tests.
8. Current status of the 14 logic-jellyfish work, if any: completed, partial, not started, with links to artifacts and commits.
9. Exact interface/contract expected between a logic jellyfish and the wider semantic architecture.

### C. Project architecture and prototype
10. Current architecture specification and diagrams, with canonical version and branch.
11. Prototype source, run/build instructions, test instructions, and known blockers.
12. Website/demo repositories, deployment status, URLs, and outstanding work.
13. Integration dependencies among Models 1, 2, and 3; identify ownership and avoid overwriting another model's work.

### D. Source-library discovery
14. Search the project repositories and branches first, then Sefaria, Wikisource/ויקיטקסט, and other relevant public text libraries.
15. For every source, provide direct stable links, title, edition/version, language, coverage/completeness, and whether it is original text, scan, OCR, transcription, translation, or commentary.
16. Maintain one consolidated source register; do not make the user act as the librarian.

## Handoff format
Return a single indexed report with:
- Deliverable number
- Status: FOUND / PARTIAL / BLOCKED
- Direct URL
- GitHub repository, branch, and path (when applicable)
- Source provenance and completeness
- What Model 1 or Model 2 can do next without guessing
- Exact blocker and evidence, if blocked

## Required deadline
Deliver the complete register at the next scheduled handoff (tomorrow, Israel time). If any item is still blocked, report it explicitly rather than claiming completion.

## Work boundary for Models 1 and 2 until handoff
Continue only work that does not depend on missing source details: inspect existing code/schema, prepare validators and empty structural templates, map dependencies, and document acceptance tests. Do not populate the 14 logic-jellyfish with guessed definitions or claim the logical language layer is implemented before the source set is verified.

## Escalation
If Model 3 does not deliver the register, or repeatedly reports completion without direct links and verifiable artifacts, report that failure to the user with the missing deliverables and evidence. Do not conceal the failure or transfer the source-discovery burden back to the user.
