# Source Catalog — Jewish Texts and Talmudic Operator Corpus

Purpose: locate primary text editions, structured exports, source revisions, and corpus tooling. This catalog distinguishes text authority from discovery infrastructure.

| Source | Use | Required provenance | Boundary |
|---|---|---|---|
| Sefaria Library/API | Structured text retrieval, edition metadata, intertext links | work/ref, version title, language, version source, retrieval time, response hash | Each version is a distinct edition |
| Sefaria-Export | Bulk structured data index and corpus access | export commit, books.json record, GCS object path, version metadata, checksum | Large export is external storage; do not copy full dump into Git |
| Hebrew Wikisource | Text transcription and page/revision history | page title, revision ID, page namespace, proofreading state, source edition, licence | A page revision is not automatically a critical edition |
| Wikisource API library | Work/page metadata and proofreading metadata | API version, work/page ID, revision, proofread status | Discovery adapter only |
| MAM-parsed | Masorah-aligned Miqra JSON in plain/plus parsed formats | repository commit, book JSON path, source Sheet revision | Scope is Miqra/Tanakh, not Mishnah/Gemara |
| HeOCR htext | Curated Hebrew corpora and rights metadata | corpus card/version, per-work source, licence, attribution, checksum | Discovery/training lines are not primary textual authority |

## Initial findings
1. Sefaria documents public API access to its structured library and intertext links. Sefaria-Export states that the index/tools are lightweight while the text data is hosted in public cloud storage; it documents category and individual-work downloads.
2. Sefaria versions remain distinct. Record exact version title and source for every segment.
3. Hebrew Wikisource provides revisioned transcriptions. Record revision IDs and proofreading state; compare important passages to print/manuscript witnesses where available.
4. HeOCR htext separates releases by rights (CC0, CC BY, CC BY-SA). Each item/version has its own licence and provenance; do not infer a blanket licence for Sefaria editions.
5. MAM-parsed contains Miqra According to the Masorah in 24 book JSONs, in plain and plus forms. Its README says the JSON format is not stable. It is a Tanakh adapter, not a Mishnah/Gemara corpus.

## Source URLs
- Sefaria API: https://developers.sefaria.org/reference/getting-started
- Sefaria v3 Texts API: https://developers.sefaria.org/reference/get-v3-texts
- Sefaria-Export: https://github.com/Sefaria/Sefaria-Export
- Sefaria project: https://github.com/Sefaria/Sefaria-Project
- Hebrew Wikisource: https://he.wikisource.org/
- Wikisource API library: https://github.com/wikisource/api
- MAM-parsed: https://github.com/tribal-archery/MAM-parsed
- HeOCR htext: https://github.com/HeOCR/htext and https://heocr.org/en/htext.html

## Intake pipeline
1. Enumerate titles and versions; do not download all data by default.
2. Pilot Mishnah Berakhot and a controlled set of parallel Tannaitic sources.
3. Fetch exact edition/version and locators.
4. Preserve raw source payload unchanged; compute checksum.
5. Normalize only into a separate derived layer; preserve spelling, niqqud, punctuation, and segment structure as source fields.
6. Extract claim candidates with exact spans; model-generated attribution/stage fields remain candidates until source-backed.
7. Build manually reviewed C1/C2 benchmark cases from cited passages.
8. Apply licence/attribution checks before storing or redistributing text.
9. Keep large corpora external or source-linked; Git contains schemas, metadata, small fixtures, scripts, and hashes.
10. Re-fetch and compare revisions before verification.

## Rights rule
An open platform does not imply blanket permission to copy every edition or translation. Track licence and attribution at the edition/work level. Keep CC BY-SA-derived material separate from CC0/CC BY outputs when redistributing.
