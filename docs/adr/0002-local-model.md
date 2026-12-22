# ADR-0002: Qwen3.8 27B through one shared gateway

- Status: Proposed, pending the model benchmark (P0-B1.2)
- Date: 2026-12-22

## Context

The work order prefers `qwen3.8:27b`. That tag is not installed here, but `qwen3.8:latest` is, and its
metadata names `qwen3.8:27b-q4_K_M` as its parent (27.3B parameters, Q4_K_M). Ollama tags are mutable,
so a tag alone does not identify the weights an experiment used.

## Decision

Use `qwen3.8:latest` and pin its digest with `OLLAMA_MODEL_DIGEST`. The gateway refuses to run if the
digest differs. All agents share the gateway, which allows one request at a time and will not load the
model unless `config/resource_limits/default.toml` leaves enough headroom.

Thinking is chosen per request. In a trial, schema-constrained output worked with thinking on and off.

## Alternatives

- Download the `qwen3.8:27b` tag: unnecessary while the parent model is the same.
- `gemma4:latest` (7.5B, Q4_K_M): not adopted, because the work order asks for a Qwen model. The same
  benchmark ran on it to test the harness and passed every threshold: 43.7 tokens/s, 9 of 10 valid
  structured outputs, 5 of 5 tool choices and 4 of 5 reasoning answers. Samples this small cannot
  judge research quality, but the run shows that models can be swapped by configuration alone.
- A smaller Qwen model: the fallback if the benchmark fails or memory stays short. It needs only a
  configuration change (R05-04).

## Consequences

- A model update is a deliberate change of digest, followed by `make accept`.
- With one request at a time, agents wait for each other. Generation speed limits the laboratory.
- The model cannot load while other applications hold most of the memory.

## Approval

The project owner should confirm this after reviewing the benchmark results.
