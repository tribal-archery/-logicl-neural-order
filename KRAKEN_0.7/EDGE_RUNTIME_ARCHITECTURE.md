# Kraken 0.7 + Termux + Llama Edge Runtime

## Correct interpretation
The "spark" means a neural network that actually runs as a persistent local process on the Android device, not a notebook demonstration.

Llama is the **edge language model**. Kraken 0.7 is a separate neural/epistemic subsystem that Llama consults. Llama does not replace Kraken's network, and Kraken does not replace Llama's language generation.

## Runtime topology
```mermaid
flowchart LR
  U[User] --> L[Llama GGUF model<br/>llama-server on Termux]
  L --> G[Kraken adapter / local API]
  G --> S[Selected meduzah slices]
  S --> B[Neural Bridge]
  B --> M[Super-Medusa]
  M --> R[Epistemic record + diagnostics]
  R --> G
  G --> L
  L --> U
```

## Request lifecycle
1. The user sends a prompt to the local Llama endpoint.
2. The edge orchestrator extracts a bounded candidate task/claim payload for Kraken. It must retain the original text and source reference; extraction is a proposal, not authoritative semantics.
3. Kraken compiles only the configured meduzah slices.
4. The Neural Bridge computes inter-meduzah messages and normalized connection weights.
5. Super-Medusa emits its compact prototype vector, state logits, and integration scalar.
6. Kraken returns a structured record with input trace, selected meduzot, per-node contributions, bridge weights, output, and prototype status.
7. Llama receives that record as additional context and generates the user-facing response.
8. The record is persisted locally for replay and drift inspection.

## Critical truth about the current prototype
The current bridge and Super-Medusa are randomly initialized. The synthetic run validates tensor flow and shape contracts only. Until source-grounded examples, target definitions, training, and ablation tests exist, their values must be labelled experimental activations—not epistemic judgments, truth scores, or learned knowledge.

## Termux deployment decision
Use llama.cpp as the local Llama runtime because its official project documents a Termux build path and provides a local HTTP server with OpenAI-compatible chat endpoints. The GGUF model choice and quantization must be selected after checking the phone's RAM, free storage, CPU/accelerator, and Android ABI.

Kraken's existing neural modules use PyTorch. Do not claim the full Kraken stack runs on Termux until a compatible PyTorch runtime is installed and a real-device smoke test passes. If PyTorch is unavailable or impractical on the device, port the small bridge inference path to an Android-compatible runtime (e.g. ONNX Runtime where a compatible package is available) or a small NumPy implementation, while preserving identical weights and numerical tests. Do not silently substitute random outputs.

## API boundary
- Llama server: loopback only, e.g. `127.0.0.1:8080`.
- Kraken adapter: loopback only, separate port.
- Never expose either service to the public network by default.
- Llama is the language-model endpoint; Kraken is a called subsystem.
- Store provenance and outputs as JSONL so every inference can be replayed.

## Acceptance tests before calling it operational
- [ ] Llama GGUF loads locally in Termux and answers a prompt.
- [ ] Kraken network loads on the same device without OOM or process termination.
- [ ] One request traverses Llama → Kraken → Llama.
- [ ] The exact meduzah slices and their source IDs are recorded.
- [ ] Bridge weights are finite, nonnegative, and sum to 1.
- [ ] Repeated identical inputs with fixed weights produce repeatable outputs.
- [ ] Ablation of one slice changes only the expected contribution and is logged.
- [ ] Output is explicitly labelled untrained until training and validation are completed.

## Official implementation references
- llama.cpp Android / Termux instructions: https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md
- llama.cpp HTTP server and OpenAI-compatible endpoints: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
