# Emergent Pattern Exploration — C1/C2 Corpus

Status: hypotheses to test, not discovered laws or verified emergent properties.

## Candidate patterns
| ID | Candidate configuration | Observable signal | Falsification/control |
|---|---|---|---|
| EP-01 | Attribution ambiguity clusters around anonymous/stama statements | repeated missing/partial author fields across editions or parallel passages | control for corpus-specific metadata quality; do not infer authorship |
| EP-02 | Temporal revision is sparse but structurally decisive | explicit retraction/stage markers resolve same-author conflicts | blind expert annotation; measure false revision assignments |
| EP-03 | Parallel-source alignment reveals edition-specific wording drift | same work/ref across versions with differing segment text | separate textual variant from authorial revision |
| EP-04 | Branch markers preserve alternative traditions | איכא דאמרי branches remain distinct through extraction and graph projection | test whether branch is textual, editorial, or formatting artifact |
| EP-05 | Provenance completeness predicts safe gate execution | valid source refs correlate with replayable C1/C2 traces | holdout tests with deliberately invalid/missing references |
| EP-06 | Operator co-occurrence forms stable local sequences | K_SOURCE → K_ATTRIBUTE → K_TEMPORAL_STAGE patterns | compare with shuffled-token and generic-language baselines |
| EP-07 | Mishnah/Gemara layering changes attribution density | named/anonymous attribution rates differ by corpus layer | stratify by tractate, edition, and editorial layer |
| EP-08 | Shev prior ranks may correlate with confidence calibration | weights improve calibration without changing truth labels | compare weighted/unweighted results; freeze truth labels |

## Configuration model
A candidate configuration is a typed subgraph of claim, source/edition/segment, speaker, stage, operator, transition, trace, and uncertainty nodes.

Promote a candidate only when all edges have locators, edition/revision identity is stable, the pattern repeats in independent passages, expert review confirms it, baseline comparison shows measurable value, and counterexamples are included.

## 320° integration
Until the coordinate schema is supplied, use semantic point types and typed relations only. Do not generate 320 axes, dimensions, or point IDs from the label alone.

## Evaluation metrics
- source locator precision/recall;
- author attribution accuracy and abstention rate;
- stage/retraction precision/recall;
- false conflict and false revision rates;
- blocked-operator rejection accuracy;
- trace completeness and replay determinism;
- source-version drift detection;
- Shev confidence calibration.

## Next pass
Start with a small, source-controlled Mishnah and parallel Tannaitic corpus. Add Gemara operator occurrences only when exact text, edition, and context are available. Raw token frequency alone does not prove an operator's logical function.
