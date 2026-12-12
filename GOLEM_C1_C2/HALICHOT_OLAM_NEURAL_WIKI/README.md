# הליכות עולם — Johnson Neural Wikipedia

**Status:** PARTIAL PRIMARY-SOURCE EXTRACTION  
**Johnson layer:** non-executable knowledge graph draft  
**Primary source:** אתר דעת, מהדורה על פי מנטובה שנ״ג, PDF בן 89 עמודים  
**Scope:** five gates, fourteen chapters, 33 initial term records, and a typed integration schema for the Gemara corpus.

## Main entry
- `wiki/הליכות-עולם.md` — neural Wikipedia article for הליכות עולם.
- `graph/halichot_olam.johnson.yaml` — Johnson knowledge graph, including Gemara integration slots.
- `graph/source-map.primary-edition.v0.1.yaml` — source map and chapter structure.
- `lexicon/terms.primary-scan.v0.1.yaml` — 33 partial source-checked terms.
- `ledger/extraction_status.md` — extraction coverage and verification status.

## Architecture
הליכות עולם is represented as a rule-and-concept layer that will connect to concrete Gemara units. Abstract concepts are kept separate from tractate passages. A link to a sugya is not considered established until the tractate, daf, side, exact text unit, role in the sugya, and review status are recorded.

## Provenance constraints
- Primary working source: Daat PDF only.
- Wikisource is excluded from extraction, corroboration, and adjudication.
- The uploaded three-page Wikipedia article is not the source text of the work and is excluded from source authority.
- `PRIMARY_TEXT_LAYER_CHECKED` means checked against the text layer of the identified Daat edition; it does not mean manuscript-collated or cross-witness verified.
- Do not promote a concept to an executable Johnson operator without source-backed inputs, preconditions, operation, output, and exceptions.
- Do not begin tractate extraction until the complete work has been extracted and reviewed.
