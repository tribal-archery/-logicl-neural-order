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
- שער שלישי — 2 chapters: contents pages identify chapters 1 and 2, but their chapter headings and full content still require extraction.
- שער רביעי — 4 chapters: hermeneutic measures, roots and methods of derash.
- שער חמישי — 3 chapters: halakhic decision rules for Tannaim, Amoraim and general pesak.

## Current extraction inventory
| Area | Current records | Status |
|---|---:|---|
| שער ראשון | 62 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער שני | 20 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער שלישי | 2 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער רביעי | 4 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| שער חמישי | 3 | PARTIAL_PRIMARY_TEXT_LAYER_CHECKED |
| **Total** | **84** | **PARTIAL — NOT COMPLETE** |

See `lexicon/terms.primary-scan.v0.1.yaml` for term-level locators and summaries.

## Chapter-page status
Fourteen chapter pages exist under `wiki/chapters/`. They are working pages, not a declaration of complete extraction. Every page remains open until its full chapter has been checked paragraph by paragraph against the Daat text. Chapters whose headings or boundaries are not explicitly given in the contents are marked unknown rather than guessed.

## Isolated neural graph
- File: `graph/halichot-olam.neural-graph.v0.1.yaml`.
- Status: `EXTRACTION_IN_PROGRESS`.
- This graph represents only the internal structure of הליכות עולם.
- Allowed edges are limited to book-structural relations such as `CONTAINS`, `PRECEDES`, and `SOURCE_LOCATES`.
- Semantic merging, cross-corpus edges, Kabbalah links, and Gemara corpus links are prohibited at this stage.
- Node records must preserve exact source text, source locator, extraction status, and separately labelled notes.
- The earlier epistemic-eye integration contract is not an instruction to merge corpora; no integration is authorized or being performed.

## Coverage not yet achieved
- Paragraph-by-paragraph review of all 89 pages.
- Full inventory of terms, rules, exceptions, examples, and cross-references in all fourteen chapters.
- Complete extraction of all three chapters of Gate 5 and both chapters of Gate 3, including all sub-rules.
- Cross-check against another print edition or manuscript witness.
- Review of every rule's scope, trigger, operation, result, exception, and dependencies.
- Validation of the isolated graph against a Johnson runtime/schema.
- Instantiation of Gemara links; this remains outside the current extraction stage.

## Verification states
- `SOURCE_TOPIC`: a subject named by the book structure.
- `PRIMARY_TEXT_LAYER_CHECKED`: checked against the Daat PDF text layer; not cross-witness verified.
- `CROSS_WITNESS_VERIFIED`: compared against at least one additional textual witness.
- `EXTRACTION_IN_PROGRESS`: partial extraction exists; completeness not established.
- `EXTRACTED_CHAPTER`: every paragraph in a chapter has been segmented and represented.
- `REVIEWED_CHAPTER`: extraction reviewed for omissions and locator accuracy against the primary text.
- `JOHNSON_NODE`: source-backed node serialized with explicit provenance; not a semantic merge.

## Stop condition
Do not begin tractate extraction or cross-corpus integration until the complete Halichot Olam work has been segmented, its terms and rules extracted across all five gates, and coverage reviewed against the Daat edition. The current 33-record lexicon does not satisfy this condition.


## Automated extraction checkpoint — 2026-12-12
- Chapter 1 page `wiki/chapters/01-שער-ראשון-פרק-01.md` was expanded with seven source-bounded extraction units, a non-executable Johnson IR block, a Mermaid structure diagram, a context-bound placeholder register, and a multidimensional review table.
- Source checked for this increment: Daat PDF, PDF pages 5–9, text-layer lines 110–213.
- Chapter 1 remains `PARTIAL_SOURCE_GROUNDED`; this increment does not certify paragraph-by-paragraph completeness.
- No new tractate passages were extracted.
- No semantic merge or cross-corpus edge was created.
- Repository branch: `research/talmudic-golem-c1-c2`.
- Commit: `b923fc5cdb96c70c6aea7c9ca71bed6228b00f38`.
- Next unit: continue paragraph-level coverage audit of chapter 1, then move to the next unreviewed chapter unit; update this ledger and the chapter page in the same change set.

## Automated extraction checkpoint — 2026-12-12 (chapter 2)

- Read the repository README, extraction ledger, source map, isolated neural graph, primary-scan lexicon, main index, and all fourteen existing chapter pages before editing.
- Reopened the exact Daat PDF source. Chapter 2 boundary and text were checked at PDF pages 9–10, source lines 214–247.
- Expanded `wiki/chapters/02-שער-ראשון-פרק-02.md` with the full fourteen-generation Tannaitic list, seven-generation Amoraic list, post-Amoraic groups, authorial reference, non-executable Johnson IR, Mermaid structure, unresolved/context-bound terms, and a multidimensional review matrix.
- Added six source-located lexicon records: `HO1-012` through `HO1-017`.
- Added chapter 2 extraction-unit nodes and provenance-bearing structural relations to `graph/halichot-olam.neural-graph.v0.1.yaml`. No cross-corpus or semantic edge was created.
- Chapter 2 remains `PARTIAL_SOURCE_GROUNDED`: text-layer segment extracted; visual scan/cross-witness review and whole-book regression remain open.
- No tractate extraction, Kabbalah integration, or 360-point mapping was performed.
- Remaining: paragraph-by-paragraph coverage and review of the other thirteen chapters, full 89-page audit, graph/lexicon validation, and whole-book regression.
- Next source unit: chapter 3, beginning at PDF page 10, line 248.


## Automated extraction checkpoint — 2026-12-12 (chapter 3)

- Re-read the project README, ledger, source map, isolated graph, primary-scan lexicon, main index, and all fourteen existing Markdown chapter pages plus the chapter-specific Johnson records and term-resolution policy before editing.
- Reopened the Daat Mantua 553 PDF and checked the full chapter boundary and text: PDF pages 10–13, source lines 248–345; chapter begins at line 248 and ends before שער שני at line 346.
- Expanded `wiki/chapters/03-שער-ראשון-פרק-03.md` into seven paragraph-bounded extraction units, preserving the author’s attributions, alternatives, caveats, internal references, and unresolved identities.
- Added 45 chapter-3 alias/attribution entries to `lexicon/terms.primary-scan.v0.1.yaml`; all are explicitly constrained to `UNRESOLVED_PLACEHOLDER` pending examination of the relevant Talmudic contexts. The prior 39 entries were retained.
- Added seven source-located chapter-3 extraction-unit nodes, 45 source-term nodes, and 52 provenance-bearing structural relations to the isolated neural graph. Every newly added node/edge carries a source locator and status. No cross-corpus relation was instantiated.
- Chapter 3 remains `PARTIAL_SOURCE_GROUNDED`: source text segmentation is recorded, but image-level collation, verification of cited Talmudic occurrences, lexicon deduplication, and whole-book regression remain open.
- No tractate extraction, Kabbalah integration, or 360-degree mapping was performed.
- Next source unit: שער שני, פרק א, beginning at PDF page 13, source line 352.

## Automated extraction checkpoint — 2026-12-13 (שער שני, פרק א, יחידה 1)

- נקראו README, ledger, source map, הגרף המבודד, הלקסיקון, הערך הראשי ודפי הפרקים הקיימים לפני השינוי. מזהה הפרק הוא HO.CH.04.
- נפתח מחדש מקור דעת על פי מנטובה שנ״ג (89 עמודים). נבדקו שורות 352–368, PDF עמ׳ 13–14.
- דף פרק 4 הורחב ביחידת חילוץ רציפה ראשונה: מתיבי/תיובתא, רמיא, אתקפתא; פריך/מגדף וייחוסם נשארו לא מוכרעים.
- נוספו 7 רשומות לקסיקון, 8 צומתי גרף (יחידה + 7 מונחים) ו-9 קשתות עם locator וסטטוס.
- רק שורות 352–368 נבדקו ברצף; פרק 4 נשאר PARTIAL_SOURCE_GROUNDED. יש להמשיך משורה 369 עד תחילת פרק ב בשורה 626.
- בדיקות: התאמת locators בין דף/לקסיקון/גרף נבדקה ידנית; ספירת התוספות: 7 רשומות, 8 צמתים, 9 קשתות. Parser YAML/Markdown וקולציה חזותית לא הורצו.
- אין מיזוג סמנטי, קישור למסכת, לקבלה או ל-360, ואין חילוץ מסכת.
