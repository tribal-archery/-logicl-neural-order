# Semantic Medusa — Prototype V0.1

## Purpose

A source-grounded, layered knowledge representation for concepts. The first demonstration unit is the Hebrew term **מקום**, using the project working document that cites *מורה נבוכים*, חלק א׳, פרק ח׳.

This module is deliberately separate from the neural orchestration kernel. A medusa is a semantic knowledge structure; it is not itself a neural network, a model, or a set of learned weights.

## Architectural boundary

- The semantic record stores terms, source passages, distinctions, and explicitly evidenced relations.
- Each claim is classified as one of the project’s three states: `semantic`, `interpretation`, or `lie`.
- Unresolved matters are recorded as open questions and are not converted into a fourth epistemic class.
- A graph edge must carry its textual evidence. Visual proximity or graph layout is not evidence.
- No model may silently replace a source definition with a familiar dictionary meaning.
- Neural systems may consume this representation later, but they do not own or silently rewrite its meaning.

## Prototype contents

- `schema/medusa.schema.json` — initial JSON Schema for a medusa, its nodes, relations, and source records.
- `data/makom.v0.1.json` — first source-bounded concept record for מקום.
- `PROTOTYPE_STATUS.md` — what is present and what remains unverified.

## Source boundary

The data file is based on the uploaded working PDF:
`בוא ניקח את המילה מקום אצל המורה נבוכים...`, especially its pages 1–2 and 6–7.

The PDF contains both a transcription of a passage attributed there to *מורה נבוכים*, חלק א׳, פרק ח׳, and explanatory mapping written in the working document. These are kept separate. The transcription has not yet been collated against an independently verified edition. The PDF also refers to *מילות ההיגיון*, שער י״ג; the primary text of that work has not yet been added to this prototype.

## Non-goals of V0.1

- No claim of a complete semantic layer.
- No claim that the concept has been fully resolved.
- No automatic inference of missing relations.
- No neural conversion or training.
- No claim that the Wix display is a verified scholarly edition.

## Next validation steps

1. Collate the transcribed passage against the exact edition selected by the project.
2. Add the relevant primary text from *מילות ההיגיון*, שער י״ג, and preserve its own terminology.
3. Validate every node and edge with a source locator.
4. Test the schema on a second concept before generalizing it.


## Integrated master diagram

- [Mermaid source](diagrams/makom-master.mmd)
- [Diagram notes and source boundaries](diagrams/makom-master.md)

The diagram connects the Rambam passage, the classification framework of *Milot ha-Higayon*, and the Abulafia working-transcription units. Dashed cross-source edges are research/interpretive links, not identity claims.
