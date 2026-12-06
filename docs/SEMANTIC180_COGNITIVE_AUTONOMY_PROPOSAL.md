# Semantic 180 — Cognitive Autonomy Proposal

**Status:** Research proposal / initial architecture hypothesis  
**Audience:** State of Israel; United Nations and international organizations; AI, cloud, software and research companies; universities and independent research institutes.  
**Public demonstration:** https://headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com

> This document is an independent proposal. It does not represent endorsement, adoption, funding, partnership or policy by the Government of Israel, the United Nations, or any named company.

## Executive proposition

Semantic 180 proposes a research direction in which the next step in AI is not only a larger language model, but a better organized cognitive architecture: source-bounded semantic representations, explicit analytical and logical operations, provenance, and an epistemic layer that tracks what is known, inferred, disputed or unknown.

The social objective is **cognitive autonomy**: the capacity of people and institutions to examine sources, distinguish a source's own claims from interpretations, understand uncertainty, challenge automated conclusions, and retain control over consequential decisions.

This is a research hypothesis and a program for prototyping. It is not a demonstrated AGI architecture or a claim of proven superiority over existing models.

## 1. The problem statement

Many AI workflows combine source material, model-generated synthesis and inferred context in one fluent response. That can make it difficult to determine:
- which statement is directly supported by a source;
- which statement is an interpretation or extrapolation;
- what the source does not establish;
- whether a term's meaning or boundary shifted during summarization;
- which model, tool or transformation contributed to a conclusion.

Semantic 180 treats these as architecture and governance problems, not merely writing-style problems.

## 2. Foundational rules

1. **Boundary before explanation.** Establish the source and the scope of its claims before deriving a conclusion.
2. **Source before conclusion.** Do not alter a source to preserve a preferred conclusion.
3. **Semantics before interpretation.** Preserve what a source defines or states; label additional readings as interpretations.
4. **Three claim states:** Semantics (source-defined or source-stated), Interpretation (inference, extension or hypothesis), and Falsehood (contradiction, hidden boundary shift, or unsupported assertion presented as knowledge).
5. **50/50 knowledge discipline:** what the source establishes may be stated; what it does not establish remains open. Absence of evidence is not proof of the opposite.
6. **No authority substitution.** Academic, institutional, commercial or model authority does not replace inspection of the underlying source.
7. **Anti-drift.** Detect silent term replacement, unmarked expansion or narrowing, false equivalence, analogy presented as identity, and diagrams that invent hierarchy or causality.
8. **Human decision authority.** The system can assist analysis; it does not acquire public, legal, moral or democratic authority by technical capability.

## 3. Proposed architecture

The visual metaphor of a **medusa** represents a bounded knowledge unit: a concept or concept-family, its source passages, definitions, constraints, relations, provenance and unresolved questions. Multiple units may form functional constellations.

### 3.1 Analytical constellation
Identifies structure, patterns, categories and candidate relations. Every discovered relation must retain its evidence and confidence status.

### 3.2 Logical constellation
Checks consistency, conditions, implications, contradictions and valid transformations. It must not silently convert similarity into identity.

### 3.3 Semantic constellation
Maintains source-grounded definitions, distinctions, contextual scope and allowed relations between concepts.

### 3.4 Epistemic super-constellation
Coordinates the outputs of the other layers and records:
- source and provenance;
- claim state: source statement, interpretation or contradiction;
- confidence and uncertainty;
- missing evidence and unresolved questions;
- validation history and human review;
- reasons for accepting, rejecting or suspending a conclusion.

The architecture is intended to sit above or alongside replaceable models and tools. Model-provider neutrality, routing, auditability and verification are compatible with the repository's existing Neural Thinking Machine direction, but the integration must be implemented and tested rather than assumed.

## 4. Research questions

- Can source-bounded concept graphs reduce semantic drift in defined tasks?
- Can explicit claim states improve the detection of unsupported assertions?
- Can a layered graph coordinate specialized models more reliably than a single-model baseline?
- What graph schema preserves the distinction between source, term, relation, inference and uncertainty?
- How should learned weights or routing policies be trained, calibrated and audited?
- Which workloads benefit from modular routing, and which do not?
- What are the latency, memory, energy, storage and maintenance costs at different scales?

## 5. Initial prototype

Start with one term and a small, auditable corpus. The first candidate is the Hebrew term **מקום** (“place”), studied in distinct source contexts. Do not merge meanings from different works merely because the same written term appears.

Prototype sequence:
1. Select and register exact source editions and passages.
2. Extract source-defined boundaries and preserve quotations/references.
3. Create concept nodes and typed, evidence-linked relations.
4. Add analytical and logical checks.
5. Add a semantic representation that preserves distinctions between source contexts.
6. Add an epistemic record for known, interpreted, contradicted and unresolved claims.
7. Compare against a language-model baseline and a conventional knowledge-graph baseline.
8. Publish test cases, error analysis, limitations and reproducible results.

## 6. Compute and parameter claims

Earlier discussions considered hypothetical configurations with very large neural subnetworks assigned to medusa units, potentially including trillion-parameter scales and large numbers of interconnections. These figures are **unvalidated design hypotheses**, not a specification, measured requirement or evidence of feasibility.

The prototype must first test whether modular specialization, sparse activation, routing, parameter sharing, retrieval, graph operations or smaller specialist models can achieve the intended behavior. Do not infer that more parameters are necessary, sufficient or cheaper. Any claim about compute savings, hardware needs or performance requires measurements.

## 7. Proposal to the State of Israel

Invite the relevant public research, innovation, education, digital-government and cybersecurity stakeholders to consider a bounded feasibility program.

Suggested work packages:
- establish an independent scientific steering group;
- map relevant Israeli academic, language, AI and systems-engineering capabilities;
- select a low-risk public-knowledge pilot;
- define privacy, security, data-governance and human-oversight requirements;
- fund an initial prototype and independent evaluation;
- publish positive and negative findings;
- consider a national research infrastructure only if evidence supports it.

Potential public-interest domains include multilingual public information, archival and legal-source navigation, educational source literacy, research synthesis and institutional knowledge management. High-stakes decisions should remain outside the initial pilot.

## 8. Proposal to the United Nations and international organizations

Invite exploratory dialogue on principles and interoperability, not adoption of an untested system.

Potential contributions:
- a working group on source traceability and cognitive autonomy in AI-assisted knowledge systems;
- multilingual evaluation protocols that preserve culturally and linguistically specific distinctions;
- shared vocabulary for provenance, uncertainty, interpretation and source-grounded claims;
- open test corpora and reproducible benchmarks, subject to rights and privacy;
- pilot exchanges between public institutions and independent researchers.

No UN body is represented as having approved, adopted or sponsored this proposal.

## 9. Proposal to international technology companies

Invite AI developers, cloud providers, enterprise software firms and research labs to evaluate a technical interface between existing models and a source-grounded semantic/epistemic coordination layer.

A collaboration should define:
- one measurable use case;
- permitted datasets and data boundaries;
- integration interface and model-provider neutrality;
- baseline systems and evaluation criteria;
- security, privacy and IP arrangements;
- publication rights and independent replication;
- exit criteria if the hypothesis is not supported.

The proposition is not that companies must adopt the system, but that they can test whether source-bounded semantic organization creates measurable value in selected workflows.

## 10. Social change: cognitive autonomy

Cognitive autonomy is the central social objective. It is not isolation from expertise or rejection of institutions. It is the ability to inspect reasons and evidence, understand the limits of a claim, and retain meaningful agency.

- **Individual:** source literacy, critical examination and informed use of AI.
- **Community:** shared knowledge with visible provenance and contestable interpretations.
- **Institution:** accountable records, auditable decisions and durable organizational memory.
- **State:** sovereign capacity to evaluate systems, preserve public knowledge and change providers.
- **International community:** interoperable principles that support pluralism and multilingual knowledge.

## 11. Governance and safeguards

- Minimize personal and sensitive data.
- Preserve source rights, attribution and version information.
- Maintain human review for consequential decisions.
- Record model and tool contributions.
- Make uncertainty visible.
- Provide correction, appeal and audit mechanisms.
- Evaluate bias, language coverage and unequal impacts.
- Do not present the system as conscious, human-equivalent or AGI without appropriate evidence.
- Separate research claims from commercial projections and policy recommendations.

## 12. Roadmap and gates

| Stage | Deliverable | Gate |
|---|---|---|
| 1. Source definition | One term, exact sources, boundary records | Independent source audit |
| 2. Graph prototype | Typed concept nodes and evidence-linked edges | Schema and traceability tests |
| 3. Layered operations | Analytical, logical, semantic and epistemic functions | Unit and integration tests |
| 4. Comparative evaluation | Baselines, task suite, error analysis | Reproducible improvement on pre-registered metrics |
| 5. Pilot | One bounded institutional workflow | Privacy, security and human-oversight review |
| 6. Expansion | Additional terms, languages and domains | External replication and governance approval |

## 13. Success measures

Measure source attribution accuracy, boundary preservation, semantic drift rate, unsupported-claim rate, contradiction detection, calibration of uncertainty, retrieval precision, reproducibility, latency, total compute cost, maintainability and human reviewer outcomes.

Metrics must be defined before evaluation. Publish failures and regressions, not only successful examples.

## 14. Invitation

Semantic 180 invites Israeli and international researchers, public institutions, AI companies and civil-society organizations to challenge the proposal, help define the first test, and participate in an evidence-led prototype.

**The first deliverable is not a claim of AGI. It is a reproducible demonstration that a source-bounded, layered knowledge architecture can preserve distinctions and improve verifiable reasoning on a clearly defined task.**
