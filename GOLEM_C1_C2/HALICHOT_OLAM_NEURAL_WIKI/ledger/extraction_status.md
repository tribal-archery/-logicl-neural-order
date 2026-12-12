# Extraction ledger — הליכות עולם

## Authoritative working source
- Work: הליכות עולם.
- Author as given in the Daat edition: ישועה הלוי בן ר' יוסף.
- Edition: אתר דעת, מהדורה על פי מנטובה שנ״ג.
- Source: https://www.daat.ac.il/daat/vl/halichot-olam/halichot-olam01.pdf
- Extent: 89 pages; PDF text layer inspected.
- Source policy: Daat edition only for current extraction.
- Wikisource: explicitly excluded; no extraction, corroboration, or adjudication may rely on it.
- Uploaded Wikipedia article PDF: secondary three-page article, not the book; excluded from source authority.

## Retraction / supersession
Earlier repository artifacts `lexicon/terms.v0.1.yaml`, the former README, former graph, and former ledger included material derived from Wikisource and/or a secondary Wikipedia article. They are superseded for source authority and must not be used as evidence. The current primary-source lexicon is `lexicon/terms.primary-scan.v0.1.yaml`.

## Book structure
The Daat edition's contents and preface identify five gates and fourteen chapters:
- שער ראשון — 3 chapters: ordering and composition of Mishnah/Gemara; generations; unnamed/alias attributions.
- שער שני — 2 chapters: Talmudic terminology; questions, dialectic, argument and resolution.
- שער שלישי — 2 chapters: interpretive patterns and rules of Mishnah.
- שער רביעי — 4 chapters: hermeneutic measures, roots and methods of derash.
- שער חמישי — 3 chapters: halakhic decision rules for Tannaim, Amoraim and general pesak.

## Current extraction inventory
| Area | Current records | Status |
|---|---:|---|
| שער ראשון | 11 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער שני | 13 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער שלישי | 2 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער רביעי | 4 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער חמישי | 3 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| **Total** | **33** | **PARTIAL — NOT COMPLETE** |

See `lexicon/terms.primary-scan.v0.1.yaml` for term-level locators and summaries.

## Coverage not yet achieved
- Paragraph-by-paragraph review of all 89 pages.
- Full inventory of terms, rules, exceptions, and cross-references in all fourteen chapters.
- Complete extraction of all three chapters of Gate 5 and both chapters of Gate 3, including all sub-rules.
- Cross-check against another print edition or manuscript witness.
- Review of every rule's scope, trigger, operation, result, exception, and dependencies.
- Johnson schema/compiler validation and executable implementation.
- Instantiation of Gemara integration slots with exact tractate/daf/text locators.

## Verification states
- `SOURCE_TOPIC`: a subject named by the book structure.
- `PRIMARY_TEXT_LAYER_CHECKED`: checked against the Daat PDF text layer; not cross-witness verified.
- `CROSS_WITNESS_VERIFIED`: compared against at least one additional textual witness.
- `INTEGRATION_SLOT`: a typed place for future Gemara linking; no tractate passage is asserted.
- `SOURCE_LINKED`: exact Gemara passage located and linked with evidence.
- `JOHNSON_RULE`: source-backed rule serialized with explicit scope, operation, outcome, exceptions, and provenance.

## Stop condition
Do not begin extraction from a tractate until the complete Halichot Olam work has been segmented, its terms and rules extracted across all five gates, and coverage reviewed against the Daat edition. The current 33-record lexicon does not satisfy this condition.
