# Security

Report vulnerabilities to the repository owner privately, not in a public issue.

## In place

- Service URLs that are not loopback addresses are rejected at startup.
- PostgreSQL and Redis listen on loopback only. `acprl doctor` reports any exposed service.
- Passwords are masked in settings and left out of validation errors.
- The model gateway ignores proxy settings, and model output is validated but never executed.
- MLflow usage telemetry is disabled.
- Dependencies are locked, and container images are pinned by digest.

## Not in place yet

These controls are required by the work order and are tracked in the
[backlog](docs/work-orders/BACKLOG.md). Do not run generated code or unattended campaigns before then.

- Agent tool permissions (P1-B1.3), API authorisation (P1-C1.1) and the audit log (P1-A1.2)
- Outbound network allowlist (P2-C1.1) and prompt-injection defences (P2-C1.2)
- Sandboxed execution (P3-A1.1)
- Human approval gates (P4-B1.1)
