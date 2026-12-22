# Contributing

Setup is described in the [README](README.md), and the workflow and rules in [AGENTS.md](AGENTS.md).
They apply to people and coding agents alike.

| Command | Purpose |
| --- | --- |
| `make check` | Lint, types, planning data and all tests that need no services |
| `make test-integration` | Tests that need PostgreSQL and Redis |
| `make plan` | Regenerate the backlog and traceability documents |
| `make accept` | Phase 0 acceptance; loads the model |

Tests should fail without the change they accompany. Scientific tests need an independent expected
value, such as an analytic result or a different numerical method.
