# Model 3 — Full project repository inventory and staged file handoff

## Instruction
For every project in the Semantic 180 / prototype / 400-sites portfolio, identify the GitHub repositories that belong to it and provide a complete, verifiable file inventory. The user should not have to copy, paste, upload, or manually locate files.

## Stage 1 — Project and repository index
For each project, provide:
- Project name and purpose as documented in the repository.
- Every related repository (owner/name and direct URL).
- Default branch and all relevant active branches.
- Latest commit SHA/date and whether the repository is archived.
- A short map of top-level directories.
- Related repositories or dependencies that are referenced but not included.

## Stage 2 — Complete file manifests
For each repository, provide a complete recursive file manifest, preferably machine-readable (JSON or CSV), containing:
- path
- type (source, docs, data, assets, tests, config, generated, archive, etc.)
- size
- last commit / last modified commit where available
- branch
- direct GitHub URL
- whether it is binary, Git LFS, generated, or unavailable

Do not silently omit large, old, inactive, hidden, or apparently irrelevant files. Mark them so they can be filtered later.

## Stage 3 — File handoff
Provide direct links to the actual files in manageable batches, grouped by project and directory. Start with source code, architecture, schemas, prototype, website code, tests, data models, and source corpora. Include older branches and historical material in the inventory; do not assume old means irrelevant.

If full file contents cannot be returned in one message, provide a paginated manifest and stable links. Do not claim that all files were delivered merely because a directory listing was returned.

## Stage 4 — Project-specific handoff
For each project include:
- current objective and implementation status, grounded in repository evidence
- runnable entry points and build/test instructions
- current blockers
- existing reusable components
- duplicate or superseded components (label only; do not delete)
- integration dependencies and interfaces
- missing sources or inaccessible files

## Stage 5 — Source-library materials
Search project repositories and branches for books and source corpora. Also search Sefaria, Wikisource / ויקיטקסט, and other relevant libraries. Return direct links, edition, completeness, language, and whether each item is source text, scan, OCR, transcription, translation, or commentary.

## Priority order
1. Logic Book: 14 chapters and 175 terms; all original source files and supporting extractions.
2. Prototype and jellyfish schemas/implementations.
3. 400-site portfolio: site list, common platform/templates, per-site configuration/content, deployment and editing mechanism.
4. Semantic 180 architecture and all existing depth-layer materials.
5. Other historical and supporting projects that may contain reusable components.

## Handoff format
Maintain one consolidated index in COORDINATION/ with:
- PROJECT_INDEX.md
- REPOSITORY_MANIFEST.csv or .json per repository
- FILE_BATCHES.md with direct links
- BLOCKERS.md listing only verified access or completeness problems

## Rules
- Do not ask the user for files.
- Do not fabricate repository names, paths, branches, or file contents.
- Do not modify, delete, or reorganize project files during inventory.
- Preserve original repositories and branches.
- If a repository is inaccessible, state exactly which one and the access error.
- Deliver incrementally; do not wait to finish every repository before providing the first verified batch.
- Model 1 and Model 2 will inspect and filter the delivered material. Model 3's responsibility is discovery and complete source handoff, not deciding unilaterally what is irrelevant.
