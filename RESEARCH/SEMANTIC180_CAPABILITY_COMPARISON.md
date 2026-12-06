# Semantic 180 — Capability Comparison Atlas
## Comparative diagrams, current implementation status, and research hypotheses

**Status date:** 2026-12-06  
**Repository branch:** `feat/neural-pattern-second-brain`  
**Purpose:** Compare Semantic 180's proposed meaning-centered architecture with established AI system families, distinguish implemented capabilities from design hypotheses, and define tests that could establish a measurable advantage.

> **Positioning rule:** This document does not claim that Semantic 180 has solved AGI, outperforms existing systems, or is the first project to combine neural and symbolic methods. It identifies a potentially distinctive architecture: independent *meduzot* (meaning units) whose internal semantic pathways, boundaries, evidence anchors, and relations are explicitly represented and coordinated. Priority claims require a systematic prior-art review.

---

## 1. Executive comparison

| Capability | LLM-only | Vector RAG | GraphRAG / KG-RAG | Neuro-symbolic KG | Modular / multi-agent cognition | Semantic 180 |
|---|---|---|---|---|---|---|
| Fluent language generation | Strong | Inherited from LLM | Inherited from LLM | Depends on LLM component | Depends on component models | Not its own language model |
| Retrieval from external sources | Context-window dependent | Core capability | Core capability | Often supported | Architecture-dependent | Source-anchored corpus planned |
| Explicit entities and typed relations | Mostly implicit | Usually limited | Strong | Strong | Varies | Explicit in node/relation records |
| Multiple pathways inside one concept | Often latent / distributed | Not a core primitive | Usually graph-neighborhood structure | Possible, not defining | Possible | **Central design hypothesis** |
| Each meaning unit has an independent neural processor | No standard requirement | No | No standard requirement | Varies | Modules may be independent | **Prototype code creates per-node MLP instances; untrained** |
| Explicit semantic boundary / inhibition | Mostly learned behavior | Retrieval filters | Graph/schema constraints possible | Logical constraints possible | Controller-dependent | **Explicit design goal; node boundaries still incomplete** |
| Source provenance | Prompt / citation dependent | Retrieved chunk provenance | Often graph-to-source links | Can be explicit | Depends on architecture | Schema and review contract require it |
| Epistemic state per claim / relation | Not guaranteed | Not guaranteed | Can be modeled | Can be modeled | Can be modeled | Explicit claim-state vocabulary in pattern schema |
| Cross-unit coordination | Attention / latent representation | Retrieval + generation | Graph traversal + generation | Rules / embeddings | Module or agent orchestration | Second-brain organizer prototype; not yet neural integration |
| Adaptive learned coordination | Model-dependent | Retriever/reranker training | Query/ranking components | Training-dependent | Controller-dependent | Not implemented |
| Measured generalization advantage | Varies by benchmark | Domain-dependent | Domain-dependent | Domain-dependent | Task-dependent | No comparative results yet |

**Reading the table:** Bold items identify design emphases or code artifacts, not demonstrated superiority. Semantic 180's strongest present differentiation is its explicit data model and prototype organization, not measured cognitive performance.

---

## 2. Diagram A — The architectural distinction

```mermaid
flowchart TB
  subgraph COMMON["Common structured-AI pattern"]
    SRC1["Documents / data"] --> EXTRACT["Extraction / embeddings"]
    EXTRACT --> GRAPH["Knowledge graph or vector index"]
    GRAPH --> RETRIEVE["Retrieval / traversal"]
    RETRIEVE --> LLM["LLM reasoning and generation"]
    LLM --> OUT1["Answer"]
  end

  subgraph S180["Semantic 180 — proposed architecture"]
    SRC2["Source passages + exact anchors"] --> UNIT["Meaning-unit / Meduza records"]
    UNIT --> PATHS["Internal semantic pathways"]
    PATHS --> GATES["Typed gates + boundary / inhibition rules"]
    GATES --> LOCAL["Independent Meduza processors"]
    LOCAL --> COORD["Second-brain coordination"]
    COORD --> VERIFY["Provenance + epistemic verifier"]
    VERIFY --> EPIS["Temporary epistemic integration"]
    EPIS --> OUT2["Auditable task result"]
  end
```

**Difference being tested:** whether representing a concept as a structured, internally differentiated meaning unit—and coordinating such units without collapsing their distinctions—improves semantic fidelity, compositional reasoning, and transfer.

---

## 3. Diagram B — Meduza as a meaning unit

```mermaid
flowchart TD
  CORE["Stable concept identity"] --> P1["Pathway A"]
  CORE --> P2["Pathway B"]
  CORE --> P3["Pathway C"]
  CORE --> P4["Pathway N"]
  P1 --> G["Context + source-bound transition gates"]
  P2 --> G
  P3 --> G
  P4 --> G
  G --> ALLOW["Allowed activation / transition"]
  G --> BLOCK["Inhibit unsupported merge or inference"]
  ALLOW --> REL["Typed relations to other Meduzot"]
  REL --> EVID["Evidence anchors + claim state"]
  EVID --> MEM["Versioned memory / audit"]
```

A Meduza is not merely a picture, a word embedding, or an ordinary graph node. In the proposed specification it is a modular semantic record with internal pathways, typed relations, source anchors, epistemic state, and (in the intended implementation) a dedicated processor. The current repository contains scaffolding toward this design; it does not yet implement all these functions as a trained, working cognitive unit.

---

## 4. Diagram C — Two-brain coordination and epistemic integration

```mermaid
flowchart LR
  A["Semantic 180 core\nSource meaning + boundaries"] --> B["Pattern library\nVersioned Meduzot"]
  B --> C["Second-brain organizer\nIndex + candidate relations"]
  C --> D["Verifier\nSchema + provenance + boundary checks"]
  D --> E{"Human / acceptance gate"}
  E -->|Accept| F["Versioned update"]
  E -->|Reject| G["Rejected proposal + reason"]
  E -->|Insufficient source| H["LOCK / evidence queue"]
  F --> I["Temporary epistemic Meduza\nTask-specific integration"]
  G --> J["Audit ledger"]
  H --> J
  I --> J
```

The second brain must not become an authority over source meaning. It organizes and proposes; source-bounded verification and the acceptance gate decide what enters the canonical corpus. This preserves the project's distinction between source semantics and interpretation.

---

## 5. Where Semantic 180 may have an architectural advantage

| Candidate advantage | Why it may matter | What must be demonstrated |
|---|---|---|
| Meaning is internally multi-path, not one undifferentiated label | Can preserve distinct senses and contextual routes | Better sense discrimination on held-out contexts |
| Boundaries and inhibition are first-class data | May reduce unsupported semantic transitions | Lower rate of invalid inferences without excessive false blocking |
| Meduzot preserve local identity while coordinating globally | May support modular expansion and fault isolation | Add/remove units without degrading unrelated concepts |
| Evidence anchors travel with semantic relations | May improve auditability and source fidelity | Higher evidence traceability and fewer unsupported claims |
| Epistemic states are explicit | May prevent interpretation from silently becoming fact | Better calibration and correct abstention on unresolved cases |
| Per-unit processors are possible | May permit specialized local learning | Ablation showing per-unit processors add value over a shared model |

These are **testable hypotheses**, not current performance claims.

---

## 6. Where Semantic 180 is currently behind or unproven

| Area | Established alternatives / current state | Gap to close |
|---|---|---|
| Language understanding and generation | Frontier LLMs are extensively trained and evaluated | Semantic 180 has no foundation language model of its own |
| Retrieval at scale | Mature RAG and GraphRAG systems have production tooling | Build indexing, retrieval, ranking, refresh, and corpus evaluation |
| Learned semantic representations | Existing neural-symbolic systems train embeddings and reasoning components | Current per-Meduza MLPs are randomly initialized and untrained |
| Learned coordination | Multi-agent and cognitive architectures have tested controllers | Current organizer is deterministic and tag/family based |
| Benchmark evidence | Existing methods have published evaluations | No controlled Semantic 180 benchmark results yet |
| Scale and efficiency | Established systems measure latency, memory, throughput, and cost | Measure per-unit parameter count, activation cost, total memory, and routing overhead |
| Source coverage | Mature systems have ingestion and provenance pipelines | Verify the actual primary texts, editions, passage anchors, and hashes |

---

## 7. Current repository evidence — implementation status

Repository inspection on 2026-12-06 found:

- `MEDUZOT/index.json` declares **48** initial concept records.
- `MEDUZOT/engine/meduzah_processor.py` instantiates a separate MLP for each indexed node. The processor has an encoder and relation, route, boundary, and evidence heads.
- The processor explicitly marks the models as `not_trained`; random initialization is not semantic competence.
- `MEDUZOT/nodes/makom.json` marks the source text as awaiting word-for-word verification; its listed relations are candidate relations requiring source validation, and activation is disabled.
- `NEURAL_PATTERN_BRAIN/organizer/organize_patterns.py` is a deterministic rules-only organizer. It groups by explicit family and shared tags and emits candidate-similarity proposals; it is not an AI model.
- `NEURAL_PATTERN_BRAIN/ARCHITECTURE.md` specifies a source-bounded semantic core, pattern library, second-brain controller, verifier, AI-organizer contract, and human decision gate.

Therefore the current implementation status is **schema + prototype scaffolding**, not a trained network of 48 semantically competent processors and not an operational AGI system.

---

## 8. Proposed benchmark — how to establish an advantage

Use the same source corpus, questions, context budget, and compute budget across these baselines:

1. LLM-only (no retrieval).
2. Standard vector RAG.
3. GraphRAG / KG-RAG.
4. Neuro-symbolic KG baseline.
5. Modular neural or multi-agent baseline.
6. Semantic 180 full system.
7. Semantic 180 ablations: without internal pathways; without boundary gates; without per-Meduza processors; without second-brain coordination; without source provenance.

### Evaluation dimensions

| Metric | Operational definition |
|---|---|
| Sense/path selection accuracy | Correct pathway selected for an ambiguous or polysemous term |
| Boundary violation rate | Unsupported transitions or claims per task |
| Evidence traceability | Fraction of material claims linked to exact source anchors |
| Distinction preservation | Whether related but non-identical concepts remain distinct |
| Compositional transfer | Performance on unseen combinations of known concepts |
| Novel-concept adaptation | Performance after adding a new Meduza with limited examples |
| Calibration / abstention | Whether unresolved cases remain unresolved rather than guessed |
| Latency and compute | Wall time, peak memory, parameters, FLOPs where measurable, and energy only with instrumentation |
| Robustness | Performance under paraphrase, distractors, missing evidence, and conflicting sources |

Pre-register test sets and scoring rules. Include human-adjudicated gold labels. Report confidence intervals and failures, not only aggregate scores.

---

## 9. Prior-art references

These works establish that important neighboring capabilities already exist:

1. **Neurosymbolic reasoning over knowledge graphs** — DeLong, Fernandez Mir & Fleuriot (2025), *IEEE Transactions on Neural Networks and Learning Systems*. Survey and taxonomy of logically informed embeddings, logical constraints, and rule learning. https://pubmed.ncbi.nlm.nih.gov/39024082/
2. **A semantic framework for neurosymbolic computation** — Odense & d'Avila Garcez (2025), *Artificial Intelligence*. Formalizes semantic encoding of knowledge bases into neural networks. https://doi.org/10.1016/j.artint.2024.104273
3. **Microsoft GraphRAG** — graph extraction, community hierarchy, and graph-informed retrieval over text corpora. https://www.microsoft.com/en-us/research/project/graphrag/
4. **SOFAI: Fast, slow, and metacognitive thinking in AI** — Bergamaschi Ganapini et al. (2025), *npj Artificial Intelligence*. Multi-agent architecture with fast/slow solvers and a metacognitive module, evaluated on constrained navigation decisions. https://www.nature.com/articles/s44387-025-00027-5
5. **Ontology-guided neuro-symbolic GraphRAG for grounded query answering** — Benfenati & Rinaldi (2026), *Neural Computing and Applications*. Combines ontology-driven knowledge graphs, explicit provenance, and neural language processing. https://doi.org/10.1007/s00521-026-12495-0

This is a focused comparison set, not an exhaustive systematic literature review. It is enough to rule out broad claims such as “no one has combined neural and symbolic reasoning,” but not enough to settle priority for the exact Meduza specification.

---

## 10. Research conclusion

The defensible current claim is:

> Semantic 180 is developing a source-bounded, multi-path semantic architecture in which a concept is represented as a modular meaning unit (“Meduza”) with explicit internal pathways, typed relations, boundaries, provenance, and epistemic state. The repository contains a 48-record initial corpus, per-record neural processor scaffolding, and a deterministic second-brain organizer. The proposed novelty lies in the particular integration and operationalization of these elements—not in the general ideas of neural-symbolic AI, graphs, modularity, provenance, or metacognition, which are established research areas. Whether this architecture produces superior depth, transfer, or reliability remains an empirical question.

**Recommended next milestone:** implement one fully source-verified Meduza (beginning with MAKOM), train and evaluate its pathway and boundary heads on adjudicated examples, then compare it against a shared-encoder baseline and a graph-based baseline before scaling to all 48 units.
