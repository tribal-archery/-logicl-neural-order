# Semantic 180 — 360-Point Epistemic Place Atlas

**Purpose:** a research and visualization plan for examining whether a neural network can construct, preserve, and evaluate an epistemic representation of the concept מקום (*makom*, place).

**Structure:** 30 modules × 12 planned point-slots = 360 indexed points arranged around a 360° visualization space. The angular positions are an organizing and display convention only. They are **not** 360 established meanings, epistemic categories, dimensions, or source-defined relations. Each point remains a placeholder until its source, boundary, and function are specified and reviewed.

This atlas preserves the existing module plan and its unfinished research placeholders. It does not claim that 360 points have been populated, that the epistemic-place model has been demonstrated, or that a neural network already performs epistemology.

## Research question

Can a neural network represent *place* epistemically while preserving the differences between source contexts, the boundaries stated by each source, the relations actually supported by those sources, and what remains unknown?

The initial test must distinguish at least:
- the source and exact passage;
- the term and its context-specific sense;
- what the source explicitly defines or states;
- relations explicitly established by the source;
- interpretation added by the researcher or model;
- contradiction, unsupported assertion, or boundary shift;
- unresolved questions and missing evidence.

The term *makom* must not be treated as having one universal meaning merely because the same written form appears in different works. In particular, the work with מילות ההיגיון is a distinct source layer and may be required for analysis, but it must not be used to overwrite the terminology or boundaries of מורה הנבוכים.

## Visualization model

The display may arrange 360 point-slots around a circular 360° field:

- one point-slot per degree as a visual index;
- each point can remain EMPTY / NOT_SCANNED until supported;
- populated points must link to source records and typed relations;
- candidate links must be visually distinct from verified links;
- interpretation must be visually distinct from source semantics;
- absence of evidence must remain unknown, not be rendered as negation;
- the center may represent the investigated epistemic object, *place*, while the ring represents indexed records and tests. This center/ring arrangement is a visualization proposal, not a source-derived ontology.

No point receives a semantic meaning from its angle alone. Any grouping, ordering, axis, causal relation, or hierarchy requires an explicit source or a clearly marked design decision.

## Architecture map

```mermaid
flowchart TD
  SRC["Primary source editions and exact passages"]
  REG["Source registry and provenance"]
  TERM["Context-specific makom records"]
  BOUND["Source boundary extraction"]
  REL["Evidence-linked typed relations"]
  EPI["Epistemic status and uncertainty"]
  VIEW["360-point / 360-degree visualization"]
  TEST["Boundary, attribution, drift and abstention tests"]
  REVIEW["Human source review"]

  SRC --> REG --> TERM --> BOUND
  BOUND --> REL --> EPI
  EPI --> VIEW
  EPI --> TEST --> REVIEW
  REVIEW --> REG
  CAND["Candidate relation"] -. "must not be rendered as verified" .-> REL
```

## The 30 modules

Each module has 12 planned point-slots. The slots are planning placeholders, not completed research pages.

1. [יסודות סמנטיקה 180](atlas/01-foundation.md)
2. [מרשם מקורות וגרסאות](atlas/02-source-registry.md)
3. [היווצרות שפה ומושגים](atlas/03-language-formation.md)
4. [מילות ההיגיון — 14 שערים](atlas/04-ml-logic.md)
5. [שערי מילות ההיגיון](atlas/05-ml-gates.md)
6. [סיווג שמות ושיתוף השם](atlas/06-naming-classes.md)
7. [גדר ורושם](atlas/07-definition-impression.md)
8. [קונסטלציית אנלוגיה](atlas/08-analogy.md)
9. [השכבה האנליטית](atlas/09-analytic-layer.md)
10. [השכבה הלוגית](atlas/10-logical-layer.md)
11. [השכבה הסמנטית](atlas/11-semantic-layer.md)
12. [ייצוג סימני וסמיוטי](atlas/12-semiotic-representation.md)
13. [מבנה המדוזה הקוגניטיבית](atlas/13-medusa-unit.md)
14. [משקולות וקונפיגורציה](atlas/14-medusa-weights.md)
15. [קשרים, ניתוב והפעלה](atlas/15-edges-routing.md)
16. [קונסטלציות מדוזות](atlas/16-constellations.md)
17. [זיכרון, אחזור והקשר](atlas/17-memory-retrieval.md)
18. [מצבי ידיעה אפיסטמיים](atlas/18-epistemic-state.md)
19. [מדוזת־על אפיסטמית](atlas/19-epistemic-super.md)
20. [אי־ניתוק תלת־שכבתי](atlas/20-threefold-integrity.md)
21. [בקרת דריפט](atlas/21-drift-control.md)
22. [מקרה מבחן: מקום](atlas/22-case-makom.md)
23. [אבולעפיה ומבני צירוף](atlas/23-abulafia-corpus.md)
24. [תרגול תלמודי ושפת עומק](atlas/24-talmudic-practice.md)
25. [תזמור מודלים](atlas/25-model-orchestration.md)
26. [קנה מידה ומשאבי חישוב](atlas/26-compute-scaling.md)
27. [הערכה ומבחני הפרכה](atlas/27-evaluation.md)
28. [אוטונומיה קוגניטיבית](atlas/28-human-autonomy.md)
29. [ממשל, אחריות וביקורת](atlas/29-governance.md)
30. [מסלול מחקרי והרחבה](atlas/30-research-roadmap.md)

## Point-slot record template

Every planned point-slot should eventually use a record with these fields:

| Field | Required content |
|---|---|
| Point ID | Stable identifier from 001 to 360 |
| Angle | Display position from 0° through 359°; no semantic meaning implied |
| Status | AVAILABLE / MISSING / NOT_SCANNED |
| Source | Exact edition, location, passage, and version |
| Term/context | Source wording and local context |
| Boundary | What the source establishes and what it does not |
| Relation | Typed relation with evidence, or explicitly marked candidate |
| Claim state | Semantics / Interpretation / Falsehood |
| Uncertainty | Missing evidence and unresolved questions |
| Review | Reviewer, date, and decision record |

## Source basis and boundaries

The workbook `Semantic_AntiDrift_Compilation_Master.xlsx`, the PDF `לוגיקה נוירונית - Google Search(1).PDF`, and the working PDF concerning מקום and מילות ההיגיון are project working materials. The latter is a secondary working map, not a substitute for the primary editions. Exact source passages and editions must be checked before any interpretation is declared source-defined.

The atlas preserves the existing 30 module links and their unfinished contents. Existing module pages are not silently upgraded to verified research by inclusion in this index.

## First proof gate: one epistemic place

1. Register exact primary editions and passages for each selected use of מקום.
2. Keep source contexts separate before proposing cross-source relations.
3. Extract boundaries and definitions without filling gaps from general knowledge.
4. Build a small set of typed, evidence-linked records.
5. Test whether the network distinguishes source semantics from interpretation.
6. Plant boundary shifts, false equivalences, unsupported relations, and missing passages.
7. Measure attribution, boundary preservation, drift detection, abstention, and reproducibility against baselines.
8. Only after this proof gate, expand the visual index toward all 360 point-slots.

**Success is not filling 360 positions. Success is demonstrating that every populated position preserves its source boundary and that the network can stop when the evidence is insufficient.**
