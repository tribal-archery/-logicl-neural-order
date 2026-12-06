# Place Medusa — Source-Bounded Working Specification

**Status:** working research specification; not a completed semantic proof or a trained neural component.  
**Primary term:** מקום (makom / place).  
**Book-specific domain:** Maimonides, *Guide of the Perplexed*, Part I, Chapter 8.  
**Related tool domain:** Maimonides, *Words of Logic* (*Mילות ההיגיון*), especially Gate XIII on names and transferred technical usage, plus the project's neural-logic compilation.

## 1. Boundary before interpretation

This medusa is a source-indexed representation. It does not give the model ownership of the meaning of מקום. It records:

- what a source explicitly states;
- what a working analysis infers from that statement;
- what remains unknown or requires checking against the primary edition.

A scholar, institution, diagram, or model output is not itself a semantic source. The primary passage is the boundary against which each claim is checked.

The project uses three claim states only:

1. **Semantics** — stated or defined within the source boundary.
2. **Interpretation** — an inference, comparison, or extension beyond the source's explicit statement.
3. **Falsehood** — contradiction of the source, hidden boundary shift, or presentation of unsupported material as established knowledge.

A missing source anchor is not a fourth claim state. It is an unresolved item that must remain open.

## 2. Two separate medusa systems

### A. Moreh Nevukhim medusa

This is a book-specific knowledge structure. Its chapters and diagrams are represented as distinct source units. Its internal terms are not automatically identical to terms in the project's deep-language medusot.

The current working branch includes:

- **מקום — Guide I:8** as a chapter-level medusa;
- **כסא — Guide I:9** as a separate chapter-level medusa;
- **נצב / יצב — Guide I:15** as a separate chapter-level medusa;
- **צור — Guide I:16** as a separate chapter-level medusa.

Cross-links between these chapter medusot must be typed and supported by an explicit passage or marked as interpretation. The grouping does not make their definitions interchangeable.

### B. Deep-language medusa

This is the separate language-and-logic system. It contains the project's analysis of names, technical transfers, logical forms, source language and semantic boundaries.

The two systems may connect through typed relations. The deep-language medusa supplies analytical tools; it does not replace or rewrite the book's own structure.

## 3. Internal structure of the Place medusa

The current design gives the Place node two named branches:

- **מקום מיוחד** — the particular/specific place branch.
- **מקום כולל** — the encompassing/general place branch.

These are kept together under one Place node, not turned into two unrelated lexical entries. Their exact relation and scope must be checked against the full text of Guide I:8 before being treated as a final source definition.

The working map also records candidate usage branches that need primary-text verification before final status is assigned:

- transferred or technical use: ממלא מקום אבותיו;
- a dispute remaining in its place: מחלוקת במקומה עומדת;
- divine attribution: ברוך כבוד ה׳ ממקומו;
- the expression הנה מקום אתי.

These are **working extraction labels**, not a substitute for the full chapter text. The exact wording, context, and relation of each occurrence must be verified against a reliable edition of Guide I:8. In particular, no physical-location meaning may be carried into a non-physical or intellectual context without a source-supported transition.

## 4. What the neural-logic compilation contributes

The uploaded project compilation, *לוגיקה נוירונית - Google Search(1) (1).PDF*, records a proposed connection between *Words of Logic* and Guide I:8.

Relevant items in that compilation include:

- Gate XIII and the distinction between a name's original linguistic use and a stable technical transfer into another field;
- the statement that technical terms in logic can be transferred from everyday language into a craft-specific vocabulary;
- a proposed analysis of the word מקום in Guide I:8 through that lens;
- a four-stage procedure for examining Guide I:8: lock the source text; analyze grammatical/logical structure; classify the name's use; then check the resulting claim against the source boundary.

The compilation also presents a cross-reference diagram associating Guide I:8 with Mount Sinai, Guide I:9 with the Temple, and Guide I:10 with the dwelling of the Divine Presence. This is a diagrammatic proposal in the compilation; each relation must be checked against the relevant chapter before being promoted to source semantics.

**Important source distinction:** the PDF is a project compilation containing excerpts, diagrams and prior analytical text. It is not itself the critical edition of *Guide of the Perplexed* or *Words of Logic*. It can document the project's extraction history, but quotations and chapter-level claims must ultimately be checked against the primary works.

## 5. Halakhic test case: קונה בארבע אמותיו

The phrase “ארבע אמות של אדם קונות לו” is a halakhic rule discussed in Bava Metzia 10a. It is a legal acquisition mechanism: under its relevant conditions, an object entering a person's four cubits is acquired for that person.

For this test, the Place medusa must not collapse three different items:

1. **The person** — the legal subject to whom the acquisition is attributed.
2. **The four cubits** — the measured spatial range used by the halakhic rule.
3. **The acquisition** — the legal consequence assigned by the rule.

The legal result is not produced merely by the ordinary lexical meaning of the word מקום. It depends on the halakhic source, its conditions, and its legal mechanism.

Therefore the analysis proceeds in this order:

- retrieve the halakhic source and exact passage;
- identify the subject, object, spatial measure, and legal act;
- identify the rule's conditions and exceptions from the relevant halakhic sources;
- classify the use of four cubits as a legal-spatial construct;
- connect it to the Place medusa only through a typed relation such as **legal instantiation of spatial measure**;
- do not infer that the halakhic rule is the definition of מקום in Guide I:8.

This must also remain distinct from the Shabbat laws of domains and carrying. The shared measurement “four cubits” does not make the acquisition rule and the Shabbat rule identical.

## 6. Retrieval and analysis trace

This is the reproducible, user-visible audit trace for applying the medusa. It is not a transcript of hidden model reasoning.

| Step | Operation | Output retained |
|---|---|---|
| 1 | Identify the requested term and task: מקום / halakhic acquisition | Query record |
| 2 | Retrieve the Place node | Node ID, version, source links |
| 3 | Open the Moreh Nevukhim branch separately from the deep-language branch | Source-domain boundary |
| 4 | Retrieve מקום מיוחד and מקום כולל | Two named sub-branches under one node |
| 5 | Retrieve relevant Gate XIII material from *Words of Logic* | Candidate name-use classification |
| 6 | Compare the halakhic expression with the relevant legal source | Subject, measure, object, legal effect |
| 7 | Add only supported typed links | Relation type, passage, provenance |
| 8 | Classify each resulting statement as Semantics / Interpretation / Falsehood | Claim status |
| 9 | Preserve missing conditions and missing passages as unresolved | Unknowns register |
| 10 | Produce the answer with citations and no unsupported completion | Auditable response |

## 7. Four-dimensional representation — proposed schema

The four dimensions are a proposed architecture for organizing the same source-bounded node, not four independent definitions of the word:

1. **Source dimension** — work, chapter, passage, edition, provenance.
2. **Semantic dimension** — source-defined boundaries, special/general branches, term usage.
3. **Logical-analytic dimension** — subject/predicate, name classification, relation type, permitted inference.
4. **Epistemic dimension** — claim status, evidence, uncertainty, version and audit history.

A time/version coordinate can be recorded as metadata across all four dimensions: when a node or relation changed, what changed, which source justified the change, and who reviewed it. Time is not silently treated as a fifth semantic definition.

## 8. Diagram inventory and status

The earlier working map recorded four diagram roles for the Place branch:

1. Connection of *Words of Logic* tools to Guide I:8.
2. A cross-source structure involving six beginnings of existence.
3. Positive/negative distinctions and cross-links involving the throne/place material.
4. A five-level summary lexicon.

These are **inventory labels from the working map**, not proof that four complete primary-source diagrams have been extracted. Diagrams 2 and 3 were already marked as cross-source material. Their full source images, exact captions, and references must be checked before they can be represented as complete or source-authenticated.

## 9. Required node and edge record

Every node should retain:

- stable ID and canonical label;
- source work, part, chapter, passage and edition;
- exact excerpt or a stable pointer to it;
- boundary / scope;
- relation type and direction;
- source-stated versus interpretive status;
- confidence or unresolved state;
- version history and reviewer.

Every edge must answer: **what is the relation, who or what asserts it, and where is its source?**

## 10. Current limits and next validation gate

The Place medusa is currently a structured conceptual map and documentation specification. It is not yet evidence of a live neural network, learned weights, autonomous semantic understanding, or a verified halakhic decision engine.

Before calling this a validated prototype:

1. transcribe and verify Guide I:8 against a primary edition;
2. verify the Gate XIII passages in *Words of Logic*;
3. recover the original diagrams and their complete source references;
4. verify the acquisition rule and its conditions from Bava Metzia and the relevant codifiers;
5. test the same query with and without retrieval of the Place node;
6. compare source accuracy, distinction preservation, unsupported inferences, and abstention behavior.

The test succeeds only if the node improves source-grounded distinction and traceability without causing the system to import the meaning of one source into another.
