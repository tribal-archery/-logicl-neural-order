# הליכות עולם — Johnson Neural Wikipedia

**Status:** SOURCE-BOUNDED / INITIAL EXTRACTION  
**Language layer:** Johnson-IR draft (not yet compiler-validated)  
**Primary uploaded source:** הליכות עולם (כללים) – ויקיפדיה.pdf (3 pages; captured 2026-12-12)  
**Scope:** bibliographic and topical structure only. This file does not claim to contain the complete rules of הליכות עולם.

## Purpose

Represent the source's claims and structure as a provenance-preserving neural knowledge graph. Every rule node must retain its exact source location and must not be promoted from a topic heading into an operational rule without inspecting the underlying text of the book.

## Source-supported top-level domains

The uploaded article explicitly names three domains:

1. **Seder Rav u-Talmid** — clarification of teacher/student relations among Tannaim and Amoraim to assist halakhic determination.
2. **Leshonot ha-Talmud** — explanation of Talmudic expressions and their intended meanings.
3. **Kelalei ha-Nituach** — explanation of ordinary analytical rules used in a Talmudic sugya.

These are source categories, not a complete chapter list and not yet executable operators.

## Johnson representation

See:
- graph/halichot_olam.johnson.yaml — source nodes, concept nodes, typed edges, confidence boundaries.
- ledger/extraction_status.md — what is extracted, what remains unavailable, and promotion rules.

## Non-negotiable provenance constraints

- Preserve the wording and classification of the source.
- Do not infer five gates or five sections: the uploaded article supports three topical domains only.
- Do not convert a term into a compiler operation solely because it appears in the article.
- Distinguish author-reported provenance from later scholarly criticism.
- The article reports that the author based the work on teachings of his teacher, R. Yaakov HaKohen Ashkenazi, and Sefer ha-Keritot by R. Shimshon of Chinon; it also reports a dispute over the degree of originality. This is a report in the article, not an independently verified textual comparison.
- A node can become a Johnson rule only after the book's actual wording, location, scope, conditions, result, exceptions, and parallel versions have been inspected.

## Next source requirement

Acquire and inspect a complete, identified edition of Halichot Olam. Record edition, printer, year, pagination, and whether supplements from other works are included. Compare at least one additional witness before treating variant wording as stable.
