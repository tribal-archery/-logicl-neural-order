# Semantic 180 — Makom neural prototype (v0.1)

This is a deliberately narrow concept demonstrator for one semantic node: **מקום / Makom**.
It does not implement the full books of *Mילות ההיגיון*, *מורה הנבוכים*, or Abulafia.
It borrows only the distinctions needed to demonstrate source-bounded navigation from the Makom node.

## What it demonstrates

1. **Lexical entry** — recognize the query's term and domain cues.
2. **Logical distinction layer** — separate person-relative four cubits, public-domain transfer of four cubits, and the four-by-four handbreadth criterion for a private domain.
3. **Source routing** — attach each path to a named halachic source anchor.
4. **Verification layer** — keep source statements distinct from interpretive explanations and unresolved conceptual questions.
5. **Activation flow** — a small deterministic, neural-inspired spreading-activation graph activates related nodes and records the path. This is a prototype of routing, not a trained neural network and not evidence of biological neural behavior.

## Scope and epistemic limits

- The prototype models only the **Makom** concept and a small set of Shabbat-related paths.
- Source anchors identify where the primary text should be checked. This prototype does not embed a verified critical edition or full transcription.
- The claim that a person's four cubits constitute their "private domain" in the full legal sense is **not** asserted as settled. It is represented as an interpretive hypothesis alongside the independent-measure account.
- The model must not collapse *amot* into *tefachim*, or person-relative space into *reshut hayachid*.
- The demo's activation values are routing weights, not learned semantic truth.

## Run

Requires Node.js 18+.

```sh
node SEMANTIC180_MAKOM_PROTOTYPE/makom-network.mjs
node --test SEMANTIC180_MAKOM_PROTOTYPE/makom-network.test.mjs
```

## Next gate

Replace source anchors with verified quotations and exact editions/page references from the project's primary-source corpus; then evaluate the graph against a small set of adversarial questions about the different meanings of *Makom*.
