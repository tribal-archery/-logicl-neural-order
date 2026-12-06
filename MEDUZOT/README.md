# Semantic 180 — Meduzot Corpus

This folder contains one independently addressable meduzah data record per extracted Hebrew term.

## Entry points
- [Corpus index](index.json)
- [Node records](nodes/)

## Node model
Each node stores: Hebrew term and stable slug; source work and chapter locator; provisional semantic candidate; relevant logic-gate references; candidate relations to other terms; boundary field reserved for source-grounded restrictions; epistemic status and validation note; runtime activation status.

## Source discipline
The first 48 nodes are initialized from the extraction summary supplied in the project conversation. They are not represented as independently verified quotations from the primary sources. Their semantic candidates and relations remain provisional until checked line-by-line against the original text and the relevant gate definitions. Missing source evidence must remain missing; it must not be completed by inference.

## Implementation status
These are structured knowledge records in GitHub, not separate GitHub repositories and not a trained neural network. They do not yet execute neural activation, update weights, or perform inference. The activation.enabled field is therefore false.

## Coverage boundary
The initial corpus covers the terms listed in the supplied summary for the opening and Part I, chapters 1–30 (D-00 through D-01d as summarized). Part I, chapters 31–49 (D-01e) and D-02 through D-10 remain outside this initial extraction.
