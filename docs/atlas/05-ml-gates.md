# שערי מילות ההיגיון

**Module:** 05-ml-gates  
**Status:** Research architecture proposal  
**Scope:** 18 אבחנות ML-01 עד ML-18 כפי שמופו בקובץ העבודה; שערים א׳–י״ד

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

**Terms in scope:** 18 אבחנות ML-01 עד ML-18 כפי שמופו בקובץ העבודה; שערים א׳–י״ד.  
**Inputs:** gate_id, input_phrase, grammatical_role, logical_role.  
**Source-bounded rule:** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה..  
**Failure condition:** החלת שער שאינו מתאים למבנה המשפט..  
**Verification:** בדיקת התאמה מקומית ושמירת אי־ידיעה.

## Ten linked research pages

### 41. גבול והגדרת המקור

**Purpose.** Register the exact source, passage and claim boundary for שערי מילות ההיגיון.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-01.

### 42. מזהה מושג ומזהה מובן

**Purpose.** Separate a written token from its context-dependent sense and concept identifier.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-02.

### 43. מבנה הצומת

**Purpose.** Specify the internal fields of a node and the invariants it must preserve.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-03.

### 44. סוגי קשרים

**Purpose.** Define allowed edge types and prohibit unsupported relation upgrades.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-04.

### 45. כיוון ועוצמת הקשר

**Purpose.** Record direction, weight, activation condition and evidence for every edge.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-05.

### 46. משקולות וקונפיגורציה

**Purpose.** Separate learned tensors and routing parameters from source-defined constraints.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-06.

### 47. ממשק קלט ופלט

**Purpose.** Define the contract between input source, processing stage and traceable output.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-07.

### 48. בקרת שגיאות

**Purpose.** Specify fail-closed behavior for ambiguity, contradiction and missing evidence.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-08.

### 49. מבחני יחידה

**Purpose.** Create positive, negative and boundary test cases for this component.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-09.

### 50. מפת תלות ושאלות פתוחות

**Purpose.** Record dependencies, assumptions, unverified claims and next experiments.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: gate_id, input_phrase, grammatical_role, logical_role. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** כל אבחנה מופעלת רק במקום שבו המקור והטקסט תומכים בה. בדיקת התאמה מקומית ושמירת אי־ידיעה.

**Drift stop.** החלת שער שאינו מתאים למבנה המשפט. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 05-ml-gates-10.

## Module exit criteria

1. Every semantic claim has a source locator or is explicitly marked as interpretation/unknown.
2. Every edge has a declared type and direction.
3. Every learned weight has a defined training or calibration procedure.
4. Every failure path can abstain and record why.
5. Every result can be independently audited and reproduced.
