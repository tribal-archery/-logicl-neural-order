# אי־ניתוק תלת־שכבתי

**Module:** 20-threefold-integrity  
**Status:** Research architecture proposal  
**Scope:** אנליטיקה, יחס/אנלוגיה, משמעות; מחשב, מבטא, מכתב

> Source discipline: source-derived definitions are separated from engineering proposals. This module does not claim that the proposed architecture has been implemented or validated.

## Constellation map

```mermaid
flowchart TD
 S["Source + boundary"] --> N["Concept / medusa unit"]
 N --> A["Analytical operation"]
 N --> L["Logical operation"]
 A --> M["Semantic coordination"]
 L --> M
 M --> E["Epistemic state"]
 E --> H["Human review / appeal"]
 H --> V["Versioned audit record"]
```

## Module definition

**Terms in scope:** אנליטיקה, יחס/אנלוגיה, משמעות; מחשב, מבטא, מכתב.  
**Inputs:** alignment_check, analytic_result, relational_result, semantic_result.  
**Source-bounded rule:** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל..  
**Failure condition:** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים..  
**Verification:** בדיקה אנכית ורוחבית של שלושת המרכיבים.

## Ten linked research pages

### 191. גבול והגדרת המקור

**Purpose.** Register the exact source, passage and claim boundary for אי־ניתוק תלת־שכבתי.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-01.

### 192. מזהה מושג ומזהה מובן

**Purpose.** Separate a written token from its context-dependent sense and concept identifier.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-02.

### 193. מבנה הצומת

**Purpose.** Specify the internal fields of a node and the invariants it must preserve.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-03.

### 194. סוגי קשרים

**Purpose.** Define allowed edge types and prohibit unsupported relation upgrades.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-04.

### 195. כיוון ועוצמת הקשר

**Purpose.** Record direction, weight, activation condition and evidence for every edge.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-05.

### 196. משקולות וקונפיגורציה

**Purpose.** Separate learned tensors and routing parameters from source-defined constraints.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-06.

### 197. ממשק קלט ופלט

**Purpose.** Define the contract between input source, processing stage and traceable output.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-07.

### 198. בקרת שגיאות

**Purpose.** Specify fail-closed behavior for ambiguity, contradiction and missing evidence.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-08.

### 199. מבחני יחידה

**Purpose.** Create positive, negative and boundary test cases for this component.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-09.

### 200. מפת תלות ושאלות פתוחות

**Purpose.** Record dependencies, assumptions, unverified claims and next experiments.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: alignment_check, analytic_result, relational_result, semantic_result. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הקובץ מגדיר אי־ניתוק בין אנליטיקה, יחס ומשמעות; יש לבדוק סנכרון בפועל. בדיקה אנכית ורוחבית של שלושת המרכיבים.

**Drift stop.** שכבה אחת קובעת במקום האחרות או סתירה בין הייצוגים. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 20-threefold-integrity-10.

## Module exit criteria

1. Every semantic claim has a source locator or is explicitly marked as interpretation/unknown.
2. Every edge has a declared type and direction.
3. Every learned weight has a defined training or calibration procedure.
4. Every failure path can abstain and record why.
5. Every result can be independently audited and reproduced.
