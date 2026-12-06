# משקולות וקונפיגורציה

**Module:** 14-medusa-weights  
**Status:** Research architecture proposal  
**Scope:** משקל, פרמטר, שערוך, אימון, כיול, קישור, הקפאה, גרסה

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

**Terms in scope:** משקל, פרמטר, שערוך, אימון, כיול, קישור, הקפאה, גרסה.  
**Inputs:** parameter_id, tensor_shape, initialization, update_rule.  
**Source-bounded rule:** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות..  
**Failure condition:** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו..  
**Verification:** בדיקת ablation, calibration, reproducibility.

## Ten linked research pages

### 131. גבול והגדרת המקור

**Purpose.** Register the exact source, passage and claim boundary for משקולות וקונפיגורציה.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-01.

### 132. מזהה מושג ומזהה מובן

**Purpose.** Separate a written token from its context-dependent sense and concept identifier.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-02.

### 133. מבנה הצומת

**Purpose.** Specify the internal fields of a node and the invariants it must preserve.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-03.

### 134. סוגי קשרים

**Purpose.** Define allowed edge types and prohibit unsupported relation upgrades.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-04.

### 135. כיוון ועוצמת הקשר

**Purpose.** Record direction, weight, activation condition and evidence for every edge.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-05.

### 136. משקולות וקונפיגורציה

**Purpose.** Separate learned tensors and routing parameters from source-defined constraints.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-06.

### 137. ממשק קלט ופלט

**Purpose.** Define the contract between input source, processing stage and traceable output.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-07.

### 138. בקרת שגיאות

**Purpose.** Specify fail-closed behavior for ambiguity, contradiction and missing evidence.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-08.

### 139. מבחני יחידה

**Purpose.** Create positive, negative and boundary test cases for this component.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-09.

### 140. מפת תלות ושאלות פתוחות

**Purpose.** Record dependencies, assumptions, unverified claims and next experiments.

**Technical record.** Store a stable identifier, source reference, scope, typed relations, configuration version and validation status. For a medusa implementation, represent nodes and edges separately; keep learned parameters distinct from source text, definitions and hard constraints.

**Input → operation → output.** Input: parameter_id, tensor_shape, initialization, update_rule. Operation: apply the module rule only after checking source and context. Output: a traceable record containing the result, supporting evidence, uncertainty and unresolved fields.

**Boundary test.** הבדל בין מדוזות יכול להתבטא בקונפיגורציה ובמשקולות; נדרש להגדיר איך הן נלמדות ומתעדכנות. בדיקת ablation, calibration, reproducibility.

**Drift stop.** הנחה שמשקל מייצג משמעות בלי בדיקת תפקידו. If the term changes meaning, if an inference is presented as source wording, or if a relation is upgraded without evidence, stop the operation, preserve the prior state and return to the exact source location.

**Open question.** Which representation and test suite demonstrate that this operation preserves the source boundary better than a conventional model or graph baseline?

Page ID: 14-medusa-weights-10.

## Module exit criteria

1. Every semantic claim has a source locator or is explicitly marked as interpretation/unknown.
2. Every edge has a declared type and direction.
3. Every learned weight has a defined training or calibration procedure.
4. Every failure path can abstain and record why.
5. Every result can be independently audited and reproduced.
