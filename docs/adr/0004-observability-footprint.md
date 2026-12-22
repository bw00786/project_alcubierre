# ADR-0004: File-based traces first, observability servers later

- Status: Accepted
- Date: 2026-12-22

## Context

Section 28 requires OpenTelemetry, Langfuse, MLflow, Prometheus and Grafana, but also asks to minimise
memory overhead. Self-hosted Langfuse needs several services of its own, including ClickHouse and
object storage. Memory is the scarcest resource on this machine.

## Decision

In Phase 0, export OpenTelemetry spans to `var/traces.jsonl` by default, or to a local OTLP collector
when configured. Use MLflow with a local SQLite store and no server. Deploy Langfuse, Prometheus and
Grafana in Phase 5 as separate, optional services (P5-B1.2).

## Alternatives

- Deploy everything now: rejected. It would compete with the model for memory before any agent exists.
- Drop Langfuse: rejected. The work order requires it.

## Consequences

- Every model call can be traced from the first day without running a server.
- There is no agent trace viewer until Phase 5. The trace file is not rotated yet.
- Metrics are recorded in-process but not exposed until the API exists (P1-C1.1).

## Approval

Approved by the project owner on 2026-12-22. It moves parts of section 28 from Phase 0 to Phase 5.
