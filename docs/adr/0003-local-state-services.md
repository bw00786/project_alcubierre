# ADR-0003: PostgreSQL and Redis in Docker Compose on loopback

- Status: Accepted
- Date: 2026-12-22

## Context

PostgreSQL with pgvector and Redis are required. The host already runs other PostgreSQL
containers, and Docker has about 7.7 GB of memory shared by all of them.

## Decision

Run both in Docker Compose, with images pinned by digest. Bind them to `127.0.0.1` on ports 55434 and
56379. Cap PostgreSQL at 1 GB and Redis at 384 MB. Redis uses `noeviction` and append-only
persistence.

## Alternatives

- Homebrew services: rejected. They would share the host's PostgreSQL 18 with other projects.
- Default ports: rejected. They tend to collide with other local projects.
- An evicting Redis policy: rejected. It could drop queued research tasks without an error.

## Consequences

- When Redis is full, writes fail visibly and producers must apply backpressure (P1-B1.2).
- The default password only protects against accidents. Loopback binding is the actual control.
- Docker Desktop's virtual machine uses memory outside the container limits.

## Approval

None. This follows the work order.
