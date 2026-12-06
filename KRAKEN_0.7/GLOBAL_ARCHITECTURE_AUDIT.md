# Kraken Global Cortex — architecture audit and proposed central layer

## Scope
This addition is a proposed central integration backbone for the existing 48-node meduzah registry. It does not replace the per-meduzah processors, the source boundary, or a language model.

## Audit findings from the current 0.7 source
1. `run_demo.py` selects `list(registry.processors)[:3]`: the demo connects only three nodes, although `MEDUZOT/index.json` declares 48.
2. `NeuralBridge` requires a fixed meduzah count and performs one pooled message pass. This is adequate for a small demonstration, not yet a whole-corpus integration path.
3. `SuperMedusa` consumes a 16-value bridge vector and emits an 8-value vector, four unspecified state logits, and an integration scalar. The four-state head has no documented mapping and must not be treated as a fourth project judgment state.
4. Each meduzah processor and both Kraken networks are randomly initialized. The demo has no source-grounded training or evaluation.
5. Each meduzah processor currently exposes relation, route, boundary, and evidence heads. These are semantic/provenance-oriented signals; they do not represent the whole system's logic, analytics, memory, planning, perception, or language subsystems.

## Proposed central network
`global_cortex.py` adds a small shared Transformer encoder:
- Input: all 48 meduzah slices, each 19 values (912 values per sample before encoding).
- Per-node encoder: 19 → 32 dimensions, plus learned node identity.
- Integration: two Transformer encoder layers, 4 attention heads, feed-forward width 64.
- Global token: one learned pooled state for the whole assembly.
- Optional typed subsystem tokens: logic, analytics, memory, planning, perception, language, epistemic. These are interfaces only; producers must be implemented and connected separately.
- Outputs: 3 claim-state logits (סמנטיקה / פרשנות / שקר), 2 knowledge-status logits (ידיעה / אי־ידיעה, a separate axis), integration diagnostic, and routing scores.

This makes the central layer broader than a semantic-only classifier at the architectural interface. It becomes genuinely cross-system only when the non-semantic producers are connected and supply their own validated representations.

## Boundary protections
- Keep source IDs, quotations, locations, and provenance in an external trace object; do not compress them into an opaque neural vector.
- The neural layer may coordinate and surface candidate relationships. It may not overrule deterministic source-boundary checks.
- Missing inputs are represented by masks, not fabricated zero-meaning claims.
- The three judgment states remain exactly three. Knowledge/unknown is an independent epistemic axis, not a fourth judgment state.
- No logits or routing scores are meaningful until trained and calibrated.

## Validation gates
1. Connect all 48 meduzot and assert the tensor shape [batch, 48, 19].
2. Connect each non-semantic subsystem through a typed 32-dimensional interface.
3. Train on source-grounded and task-grounded examples with provenance.
4. Evaluate held-out terms, contexts, conflicting sources, missing nodes, shuffled nodes, and adversarial boundary drift.
5. Run ablations for each subsystem and compare against deterministic boundary checks.
6. Only after these gates, assess whether this can serve as the system's central coordination layer.

## Current status
The demo is now wired to pass all 48 registered meduzot through the slice compiler and Global Cortex. The import path was corrected for execution from the repository root. A local smoke-test harness using the same execution path completed, and four corresponding integration/unit tests passed in that harness. The exact repository checkout and GitHub Actions run have not yet been executed in this environment. Non-semantic subsystem producers remain unimplemented and unconnected. All weights remain random; no semantic or general intelligence capability is claimed.
