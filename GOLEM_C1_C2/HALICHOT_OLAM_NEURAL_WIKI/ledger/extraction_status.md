# Extraction ledger — הליכות עולם

## Source inspected

- Primary edition anchor located: אתר דעת, הליכות עולם, על פי מהדורת מנטובה שנ״ג. The site exposes PDF and Word versions.
- Auxiliary full-text transcription located on Wikisource. The transcription explicitly marks itself "לא בדוק" and the work page says the text is incomplete.
- The primary PDF is indexed by the search source, but direct download/inspection of the scan has not yet succeeded in this runtime.
- Therefore the entries below are extracted from the visible Wikisource transcription and remain pending line-by-line verification against the primary scan.

## Extracted

| Area | Extraction | Status |
|---|---|---|
| Bibliographic/domain map | Five gates and their general subjects | TRANSCRIPTION_PENDING_PRINT_CHECK |
| שער שני, פרק א | 17 terms/expressions, including מתיבי, רמינהי, אתקפתא, מתקיף, הויה, והתנן/והתניא, תנן, קא סלקא דעתך, וסברוה, ודקארי לה אמאי קארי לה, איבעיא להו, במאי קא מיפלגי, מאי בינייהו/איכא בינייהו, תסתיים, לימא כתנאי, מאי הוי עלה, איני והא | TRANSCRIPTION_PENDING_PRINT_CHECK |
| שער שלישי, פרק א | 3 terms/interpretive rules: סתם הוראה לקולא; כדברי פלוני; לשון שוה בשני מקומות | TRANSCRIPTION_PENDING_PRINT_CHECK |
| שער חמישי, פרק א | 6 decision rules: הלכה כרבי מחברו ולא מחבריו; הלכה כרבי יוסי מחברו ולא מחבריו; הלכה כבית הלל; כלל רבן שמעון בן גמליאל וחריגיו; דבר שאינו מתכוין; מלאכה שאינה צריכה לגופה | TRANSCRIPTION_PENDING_PRINT_CHECK |

## Lexicon artifact

`lexicon/terms.v0.1.yaml` contains 26 initial entries with source wording summaries, semantic type, trigger, operation, constraints, and source locators. It is a partial extraction, not a complete inventory of the book.

## Not yet extracted or verified

- Full term inventory of all five gates and all chapters.
- Complete paragraph-by-paragraph coverage of the work.
- Verification of every transcription entry against the primary printed scan.
- Collation against a second print or manuscript witness.
- Johnson runtime validation and executable operator implementation.
- Rule hierarchy and dependency links across the whole work.

## Promotion statuses

- SOURCE_TOPIC: a subject domain named by a source.
- ARTICLE_REPORTED: a bibliographic or historical statement reported by a secondary article.
- TRANSCRIPTION_PENDING_PRINT_CHECK: extracted from an explicitly unchecked Wikisource transcription.
- TEXT_VERIFIED: checked against an identified primary edition image/text.
- CROSS_WITNESS_VERIFIED: checked against at least one additional textual witness.
- JOHNSON_RULE: a text-verified rule serialized with explicit scope, operation, outcome, exceptions, and provenance.

## Stop condition

No tractate corpus is to be ingested as the next research stage until the full Halichot Olam text has been segmented, every term/rule extracted, and the extraction reviewed against the primary edition. The present partial lexicon does not satisfy this stop condition.
