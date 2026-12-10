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
- `AGENTS.md` — agent execution contract.
- `.github/copilot-instructions.md` — repository operating contract.
- `.github/agents/` — specialized agent profiles.
- `ORGANIZATION_INDEX.md` — organization-level architecture index.
- `INVESTOR_BRIEF_V1.md` — research/funding positioning and internal valuation scenarios.
- `CONTACT_AND_COLLABORATION.md` — public route for technical, research, and partnership inquiries.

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

## Strategic value thesis

The project deliberately separates **current technical evidence** from **future strategic value**.

The opening strategic value scenario for a fully demonstrated system is framed at **$1 trillion**. This is a long-term scenario, not a present market valuation.

The $1T figure is therefore treated as a **starting strategic valuation thesis, not a ceiling**. If a working prototype demonstrates a genuinely differentiated architecture, measurable general capability, scientific verification, reliability, provenance, orchestration, and scalable enterprise utility, higher multi-trillion-dollar scenarios can be evaluated.

The commercial thesis is based on **strategic urgency**, not an assumption that every company will automatically sign a contract. If the system creates a material competitive advantage, organizations may have strong incentives to evaluate, integrate, license, partner with, or otherwise obtain access to the capability before competitors do.

Any future valuation must remain evidence-based and should be updated using:
- working-model performance;
- independent evaluation;
- reproducibility;
- enterprise adoption;
- revenue and contract evidence;
- infrastructure/scaling economics;
- defensibility and switching costs;
- measurable competitive advantage.

### Scientific-value layer

A central research objective is to connect AI capability with a rigorous evidence and verification layer. The broader vision includes a digital value mechanism whose basis would be **scientifically measurable and auditable properties**, rather than an unsupported financial claim.

This is a research architecture and future-value thesis. It is not a claim that such a valuation, currency, market position, or scientific superiority has already been established.

## Scope

This repository documents and implements an evolving research architecture. It does not by itself establish that the resulting system is AGI, autonomous, production-ready, or independently validated. Those are empirical and engineering questions.

## Security

Do not commit API keys, passwords, access tokens, recovery codes, session cookies, or private credentials. See [SECURITY.md](SECURITY.md).

## Development status

The current branch contains the V1 orchestration skeleton and supporting documentation. Provider adapters, parallel task execution, persistent audit storage, learned routing, and broader verification remain roadmap work.

## Funding and collaboration

The project is seeking qualified research funding and technical/scientific collaboration. The platform is not being offered for sale as a whole through this repository. See [INVESTOR_BRIEF_V1.md](INVESTOR_BRIEF_V1.md) for the current internal funding position and valuation scenarios.

For organizations interested in technical or research collaboration, use the public contact route in [CONTACT_AND_COLLABORATION.md](CONTACT_AND_COLLABORATION.md).

## Maintainer

The repository is maintained by the `tribal-archery` organization.


## Semantic 180 — Cognitive Autonomy Research

This repository also tracks a proposed source-bounded semantic and epistemic architecture. Its social objective is **cognitive autonomy**: people and institutions should be able to inspect sources, distinguish source statements from interpretation, see uncertainty, and retain human decision authority.

- [Semantic 180 strategic proposal](docs/SEMANTIC180_COGNITIVE_AUTONOMY_PROPOSAL.md)
- [Semantic 180 architecture maps](docs/SEMANTIC180_ARCHITECTURE_MAPS.md)
- [Bat-Ayin typed graph architecture addendum](docs/SEMANTIC180_BAT_AYIN_GRAPH_ARCHITECTURE_ADDENDUM.md)
- [Place Medusa — source-bounded specification and halakhic test case](docs/PLACE_MEDUSA_SOURCE_BOUNDED_SPEC.md)
- [Strategic Position Paper — The Semantic Layer v1.1](docs/SEMANTIC_LAYER_STRATEGIC_POSITION_V1_1.md)
- [Public Wix atlas](https://headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com)
- [Strategic architecture page](https://headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com/strategic-layer.html)

The proposal is a research hypothesis, not a claim of demonstrated AGI or an endorsement by the State of Israel, the United Nations, or any company. Parameter-scale figures discussed as possibilities remain unvalidated until specified and measured. The first gate is a reproducible one-term prototype with source references, typed relations and independent evaluation.


## Semantic 180 — 300-page Architecture Atlas

The expanded atlas contains 30 technical modules and 300 linked research-page units covering source boundaries, the 14 gates of Mילות ההיגיון, analytic/logical/analogical/semantic constellations, cognitive medusa internals, weights and routing, the epistemic super-constellation, cognitive autonomy, public governance, evaluation and the research path toward AGI.

- [Open the 300-page atlas index](docs/SEMANTIC180_300_PAGE_ATLAS.md)
- [Explore the published Wix atlas](https://headless-vnhwnrbkdkx-artsemcontract-140e.wix-site-host.com)

All trillion-scale parameter counts remain hypothetical until total/active parameters, training, routing, hardware, communication and benchmark results are specified and measured.


## Semantic 180 — Source inventory and persona operating specification

- [GitHub source/repository inventory (2026-12-10)](docs/SEMANTIC180_GITHUB_SOURCE_INVENTORY_2026-12-10.md)
- [Semantic 180 Persona operating specification](docs/SEMANTIC180_PERSONA_OPERATING_SPEC_V1.md)

The inventory records the relevant repositories and source locations visible through the connected GitHub account, including the medusa/orchestration workspace, source-corpus repositories, and adjacent implementation repositories. It distinguishes files indexed in GitHub from files uploaded only to a ChatGPT project session. Use the source inventory before requesting a source upload.
