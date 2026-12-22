# Instructions for coding agents

[ACPRL-WO-001](docs/work-orders/ACPRL-WO-001.md) is the master specification. Read the section behind
a task before you implement it.

## Workflow

1. Take the next unblocked task from [BACKLOG.md](docs/work-orders/BACKLOG.md). One task per change.
2. Implement it with tests that show its acceptance criterion is met.
3. Run `make check`, plus `make up && make test-integration` when services are involved.
4. Update the task's status in `docs/work-orders/backlog.toml`, then run `make plan`.
5. Write an ADR in `docs/adr/` when a decision materially changes the work order.

## Rules

- Never present placeholder calculations as finished. Leave the task open instead.
- Never invent test results, measurements or citations.
- Never replace an exact calculation with an approximation without saying so.
- Never change acceptance thresholds, `config/resource_limits/` or security controls to make a test
  pass. These changes need human approval, as do new dependencies.
- Values that support a scientific claim are computed in float64 on the CPU (ADR-0005).
- Model access goes through `acprl.model_gateway`. Never evaluate model output as code.
- `src/acprl/scientific/` contains the domain engines. The orchestration packages must not import it
  directly (R40-01).
- Service URLs must be loopback addresses.
- The repository is public. Do not commit credentials, host names or personal data.
