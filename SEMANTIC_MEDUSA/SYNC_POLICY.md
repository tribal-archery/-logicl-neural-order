# Semantic 180 — Website / Blog / GitHub Synchronization Rule

Status: project working rule  
Applies to: Wix site pages, Wix Blog posts, semantic medusot, source transcriptions, diagrams, schemas, and research notes.

## Canonical rule

Whenever content or structure is created, edited, published, or removed on the Semantic 180 Wix site or blog, make the corresponding GitHub repository update in the same work session.

GitHub is the versioned research record and source archive. Wix is the public presentation and publishing surface. Neither surface silently replaces the other.

## Required sequence

1. Identify the exact Wix change and its source material.
2. Preserve the relevant source text, citation/location, and source boundary.
3. Update the matching repository artifact (Markdown, JSON, Mermaid, SVG/source assets, or structured data).
4. Record version/date and a commit message describing the change.
5. Verify the GitHub commit and the Wix result independently.
6. Report both outcomes.

## Failure handling

- If Wix succeeds but GitHub fails, report: `Wix updated; GitHub sync pending`.
- If GitHub succeeds but Wix fails, report: `GitHub updated; Wix publication pending`.
- Never claim the pair is synchronized until both sides have been checked.
- Do not fabricate a URL, commit, publication status, source text, or verification result.
- Do not overwrite a source or prior version merely to make the two surfaces appear consistent. Preserve history and explain genuine differences.

## Semantic integrity requirements

For every meduzah or concept-map update, retain:
- source identifier and exact location where available;
- the source's own term and wording;
- distinction between source semantics and interpretation;
- explicit unknowns and unresolved relations;
- provenance for each node and edge;
- version information.

A visual edge, grouping, or hierarchy must not imply identity, causality, or authority unless the source supports it. Interpretive edges must be marked as interpretive.

## Automation boundary

This rule is an operational requirement. Fully automatic Wix-to-GitHub synchronization requires a supported Wix event/webhook or scheduled export, GitHub credentials, and a tested integration. Until that automation is implemented and verified, updates must be performed and checked as a paired manual workflow.

## Completion report template

- Wix: updated / published / pending / failed
- GitHub: committed / pending / failed
- GitHub branch and commit: exact values
- Source/version: exact values
- Drift or unresolved differences: list, or state none found
