# ייצוג סימני וסמיוטי

**Module:** 12-semiotic-representation  
**Status:** Research architecture proposal  
**Scope:** סימן, מייצג, מיוצג, יחס ייצוג, הקשר, קידוד, פענוח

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

**Terms in scope:** סימן, מייצג, מיוצג, יחס ייצוג, הקשר, קידוד, פענוח.  
**Inputs:** sign_id, referent_id, encoding, context.  
**Source-bounded rule:** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות..  
**Failure condition:** הנחת זהות בין ייצוג לבין הדבר המיוצג..  
**Verification:** בדיקת מיפוי מפורש ומניעת איבוד מידע.

## Ten linked research pages

### 111. גבול והגדרת המקור

**Purpose.** Register the exact source, passage and claim boundary for ייצוג סימני וסמיוטי.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-01.

### 112. מזהה מושג ומזהה מובן

**Purpose.** Separate a written token from its context-dependent sense and concept identifier.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-02.

### 113. מבנה הצומת

**Purpose.** Specify the internal fields of a node and the invariants it must preserve.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-03.

### 114. סוגי קשרים

**Purpose.** Define allowed edge types and prohibit unsupported relation upgrades.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-04.

### 115. כיוון ועוצמת הקשר

**Purpose.** Record direction, weight, activation condition and evidence for every edge.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-05.

### 116. משקולות וקונפיגורציה

**Purpose.** Separate learned tensors and routing parameters from source-defined constraints.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-06.

### 117. ממשק קלט ופלט

**Purpose.** Define the contract between input source, processing stage and traceable output.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-07.

### 118. בקרת שגיאות

**Purpose.** Specify fail-closed behavior for ambiguity, contradiction and missing evidence.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-08.

### 119. מבחני יחידה

**Purpose.** Create positive, negative and boundary test cases for this component.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-09.

### 120. מפת תלות ושאלות פתוחות

**Purpose.** Record dependencies, assumptions, unverified claims and next experiments.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: sign_id, referent_id, encoding, context. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הייצוג הוא אמצעי הובלה של המושג; עליו לשמר את הגבול ולא להוסיף משמעות. בדיקת מיפוי מפורש ומניעת איבוד מידע.

**Drift stop.** הנחת זהות בין ייצוג לבין הדבר המיוצג. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 12-semiotic-representation-10.

## Module exit criteria

1. Every semantic claim has a source locator or is explicitly marked as interpretation/unknown.
2. Every edge has a declared type and direction.
3. Every learned weight has a defined training or calibration procedure.
4. Every failure path can abstain and record why.
5. Every result can be independently audited and reproduced.
