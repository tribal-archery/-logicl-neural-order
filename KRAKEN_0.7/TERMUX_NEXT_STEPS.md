# Termux bring-up — Kraken 0.7 + Llama edge model

This is a staged bring-up plan, not a claim that deployment has already happened.

## Stage 1 — Device facts
In Termux run:
```sh
uname -m
getprop ro.product.model
getprop ro.build.version.release
free -h
df -h "$HOME"
```
Record available RAM and storage before choosing a GGUF. Do not choose a parameter size or quantization without these facts.

## Stage 2 — Install/build llama.cpp
Follow the current upstream Termux instructions:
https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md

The documented baseline packages include git, cmake, and libandroid-spawn. Build llama.cpp following its current CMake instructions. The project also documents the CLI and HTTP server.

## Stage 3 — Start Llama locally
Example after building and selecting a compatible GGUF:
```sh
./build/bin/llama-server -m "$HOME/models/edge-model.gguf" -c 4096 --host 127.0.0.1 --port 8080
```
The context length is a starting example, not a universal setting. Lower it if memory pressure occurs.

## Stage 4 — Bring up Kraken
The current Kraken prototype depends on PyTorch. First test whether a compatible PyTorch build is available for the actual Termux/Android ABI. If not, do not pretend the current Python modules are deployable unchanged; port the compact inference modules and test numerical parity.

## Stage 5 — Integrate
Run a loopback-only Kraken adapter. The edge orchestrator calls Kraken with structured candidate slices, receives a traceable epistemic record, and supplies that record to Llama as context. Preserve the original prompt and source boundaries.

## Stage 6 — Device smoke test
Run all acceptance tests in EDGE_RUNTIME_ARCHITECTURE.md and save the output, device facts, model metadata, memory use, latency, and failures.

## Do not do yet
- Do not download a large model before checking device resources.
- Do not expose the local API to LAN or internet.
- Do not call untrained network activations "understanding" or "knowledge".
- Do not claim the integration is live until the complete round trip passes on the phone.
