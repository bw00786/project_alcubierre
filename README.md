# Project Alcubierre

The Autonomous Computational Physics Research Laboratory (ACPRL) is a local, multi-agent system for
investigating warp drive physics within general relativity.

> AI proposes. Mathematics verifies. Simulation tests. Independent review challenges. Evidence
> determines the conclusion.

The project does not assume that a physically realisable warp drive exists. A rigorous negative result
counts as success.

## Status

**Phase 0 is built but not yet accepted.** The model benchmark is outstanding; see the
[latest results](docs/architecture/phase-0-results.md). There are no agents, no campaigns and no
scientific engines yet. Packages without an implementation say so and name their backlog task.

What works today:

- A model gateway for local Ollama, with validated structured output, token budgets, bounded retries,
  digest pinning and a memory guard
- PostgreSQL with pgvector, and Redis, on loopback only
- Structured logs and OpenTelemetry traces
- Executable acceptance tests for libraries, hardware, services and the model

## Quick start

Requires macOS on Apple Silicon, [uv](https://docs.astral.sh/uv/), Docker and
[Ollama](https://ollama.com) with a Qwen3.8 model. Loading the model needs about 20.5 GB of available
memory.

```bash
make setup
cp .env.example .env
make up
uv run acprl doctor
make check
make accept    # loads the model
```

## Documentation

- [Work order](docs/work-orders/ACPRL-WO-001.md), [backlog](docs/work-orders/BACKLOG.md) and
  [traceability matrix](docs/work-orders/TRACEABILITY.md)
- [Architecture decisions](docs/adr/) and [capacity estimates](docs/architecture/capacity.md)
- [Unresolved scientific assumptions](docs/scientific/open-assumptions.md)
- [Runbook](docs/runbooks/phase-0.md), [contributing](CONTRIBUTING.md) and [security](SECURITY.md)
