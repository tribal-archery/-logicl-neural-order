# מילות ההיגיון — 14 שערים

**Module:** 04-ml-logic  
**Status:** Research architecture proposal  
**Scope:** נושא ונשוא, כמות, איכות, סתירה, היקש, מדרגות הוכחה, סיבות, מאמרות, גדר ורושם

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

**Terms in scope:** נושא ונשוא, כמות, איכות, סתירה, היקש, מדרגות הוכחה, סיבות, מאמרות, גדר ורושם.  
**Inputs:** subject, predicate, quantifier, negation, syllogism, category.  
**Source-bounded rule:** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני..  
**Failure condition:** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת..  
**Verification:** בדיקה לפי השער הרלוונטי ותיעוד גבולו.

## Ten linked research pages

### 31. גבול והגדרת המקור

**Purpose.** Register the exact source, passage and claim boundary for מילות ההיגיון — 14 שערים.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-01.

### 32. מזהה מושג ומזהה מובן

**Purpose.** Separate a written token from its context-dependent sense and concept identifier.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-02.

### 33. מבנה הצומת

**Purpose.** Specify the internal fields of a node and the invariants it must preserve.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-03.

### 34. סוגי קשרים

**Purpose.** Define allowed edge types and prohibit unsupported relation upgrades.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-04.

### 35. כיוון ועוצמת הקשר

**Purpose.** Record direction, weight, activation condition and evidence for every edge.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-05.

### 36. משקולות וקונפיגורציה

**Purpose.** Separate learned tensors and routing parameters from source-defined constraints.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-06.

### 37. ממשק קלט ופלט

**Purpose.** Define the contract between input source, processing stage and traceable output.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-07.

### 38. בקרת שגיאות

**Purpose.** Specify fail-closed behavior for ambiguity, contradiction and missing evidence.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-08.

### 39. מבחני יחידה

**Purpose.** Create positive, negative and boundary test cases for this component.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-09.

### 40. מפת תלות ושאלות פתוחות

**Purpose.** Record dependencies, assumptions, unverified claims and next experiments.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: subject, predicate, quantifier, negation, syllogism, category. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** מילות ההיגיון משמשות מערכת הבחנות לבדיקת המבנה; אין להחליף את לשון המקור במילון מודרני. בדיקה לפי השער הרלוונטי ותיעוד גבולו.

**Drift stop.** היקש משיתוף צליל, בלבול בין הגדרה לטענה, או סיבה לא מבוססת. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 04-ml-logic-10.

## Module exit criteria

1. Every semantic claim has a source locator or is explicitly marked as interpretation/unknown.
2. Every edge has a declared type and direction.
3. Every learned weight has a defined training or calibration procedure.
4. Every failure path can abstain and record why.
5. Every result can be independently audited and reproduced.
