# Neural Thinking Machine / WANGA

A research and engineering workspace for a provider-neutral Neural Thinking Machine (NTM) architecture.

## What this repository contains

The project is building a coordination layer above individual AI models. Models are treated as replaceable compute nodes; the system identity lives in the shared protocol, orchestration, verification, provenance, and audit layers.

Core pipeline:

`Priority → Context → Intent → Semantic Routing → Project → Evidence → Capability → Orchestrator → Machines → Critic/Verifier → Synthesizer → Decision Gate → Neural OS → Execution → Audit/Provenance → Self-Audit`

## Current implementation

- 28 explicit reasoning/orchestration modes.
- Deterministic V1 computation allocation.
- Task and result envelopes.
- Machine registry with capability-based routing.
- Provider-neutral model adapter interface.
- Verification gate.
- Audit recorder.
- Provenance and input hashing.
- Automated orchestration tests.
- Architecture and onboarding documentation.

The M100+ registry is a scaling target for logical machines. It does **not** mean that 100 live model connections are currently deployed.

## Repository map

- `NEURAL_ORCHESTRATION/` — executable orchestration kernel, schemas, registry, tests, and architecture.
- `SEMANTIC_MEDUSA/` — source-grounded, layered semantic knowledge representation; first prototype: מקום.
- `AGENTS.md` — agent execution contract.
- `.github/copilot-instructions.md` — repository operating contract.
- `.github/agents/` — specialized agent profiles.
- `ORGANIZATION_INDEX.md` — organization-level architecture index.
- `CONTACT_AND_COLLABORATION.md` — public route for technical, research, and partnership inquiries.

## Semantic Medusa prototype

The first medusa prototype is maintained separately from the neural orchestration kernel:

- [Semantic Medusa README](SEMANTIC_MEDUSA/README.md)
- [Prototype status and verification boundaries](SEMANTIC_MEDUSA/PROTOTYPE_STATUS.md)
- [Machine-readable record for מקום](SEMANTIC_MEDUSA/data/makom.v0.1.json)
- [Medusa JSON Schema](SEMANTIC_MEDUSA/schema/medusa.schema.json)

A semantic medusa is a source-grounded knowledge representation, not a neural network. It may later supply structured input to computational systems, but its meanings and source boundaries remain independently governed.

## Design principles

1. Priority before execution.
2. Context before intent interpretation.
3. Intent before computation.
4. Observation is distinct from interpretation.
5. Evidence and provenance travel with results.
6. Verification is separate from generation.
7. Model/provider identity is replaceable.
8. Failed computation must be diagnosable.
9. Drift is recorded rather than silently normalized.
10. No capability is claimed as connected unless it has actually been verified.

## Scope

This repository documents and implements an evolving research architecture. It does not by itself establish that the resulting system is AGI, autonomous, production-ready, or independently validated. Those are empirical and engineering questions.

## Security

Do not commit API keys, passwords, access tokens, recovery codes, session cookies, or private credentials. See [SECURITY.md](SECURITY.md).

## Development status

The current branch contains the V1 orchestration skeleton and supporting documentation. Provider adapters, parallel task execution, persistent audit storage, learned routing, and broader verification remain roadmap work.

## Maintainer

The repository is maintained by the `tribal-archery` organization.


## Semantic 180 — Cognitive Autonomy Research

This repository also tracks a proposed source-bounded semantic and epistemic architecture. Its social objective is **cognitive autonomy**: people and institutions should be able to inspect sources, distinguish source statements from interpretation, see uncertainty, and retain human decision authority.

- [Semantic 180 strategic proposal](docs/SEMANTIC180_COGNITIVE_AUTONOMY_PROPOSAL.md)
- [Semantic 180 architecture maps](docs/SEMANTIC180_ARCHITECTURE_MAPS.md)
- [Bat-Ayin typed graph architecture addendum](docs/SEMANTIC180_BAT_AYIN_GRAPH_ARCHITECTURE_ADDENDUM.md)
- [Place Medusa — source-bounded specification and halakhic test case](docs/PLACE_MEDUSA_SOURCE_BOUNDED_SPEC.md)
- [Strategic Position Paper — The Semantic Layer v1.1](docs/SEMANTIC_LAYER_STRATEGIC_POSITION_V1_1.md)

The proposal is a research hypothesis, not a claim of demonstrated AGI or an endorsement by the State of Israel, the United Nations, or any company. Parameter-scale figures discussed as possibilities remain unvalidated until specified and measured. The first gate is a reproducible one-term prototype with source references, typed relations and independent evaluation.


## Semantic 180 — 360-Point Epistemic Place Atlas

The atlas is organized as 360 indexed point-slots arranged around a 360-degree visualization field: 30 modules × 12 planned slots. The angular positions are display coordinates only, not 360 established meanings or epistemic dimensions. Its research objective is to prototype and test whether a neural network can represent the epistemic structure of מקום while preserving source-specific meanings, boundaries, evidence, interpretation and uncertainty. Existing module contents remain research placeholders until individually verified.

- [Open the 360-point epistemic place atlas](docs/SEMANTIC180_360_POINT_EPISTEMIC_PLACE_ATLAS.md)

## Semantic 180 — Source inventory and persona operating specification

- [GitHub source/repository inventory (2026-12-10)](docs/SEMANTIC180_GITHUB_SOURCE_INVENTORY_2026-12-10.md)
- [Semantic 180 Persona operating specification](docs/SEMANTIC180_PERSONA_OPERATING_SPEC_V1.md)
- [Contemporary Kabbalah diagrams and graphs — authority-quarantine dossier](docs/SEMANTIC180_CONTEMPORARY_KABBALAH_DIAGRAMS_AUTHORITY_DOSSIER_V1.md)
- [Cognitive overwrite — extraction from Kabbalah diagram failures](docs/SEMANTIC180_COGNITIVE_OVERWRITE_DIAGRAM_FAILURE_EXTRACTION_V1.md)

The inventory records the relevant repositories and source locations visible through the connected GitHub account, including the medusa/orchestration workspace, source-corpus repositories, and adjacent implementation repositories. It distinguishes files indexed in GitHub from files uploaded only to a ChatGPT project session. Use the source inventory before requesting a source upload.
