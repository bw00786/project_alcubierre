# ADR-0001: Python 3.12 with uv dependency groups

- Status: Accepted
- Date: 2026-12-22

## Context

The work order asks for Python 3.12 or a compatible version, with pinned dependencies. The host
defaults to Python 3.14.

## Decision

Use Python 3.12 only (`>=3.12,<3.13`), managed by uv with one lockfile. Dependencies are split into
groups: core, `science`, `ml`, `platform`, `tracking` and `dev`.

## Alternatives

- Python 3.14 (host default): rejected. The work order names 3.12 and NumPy still supports it.
- Separate environments per engine: rejected. All groups resolve together, so the extra work buys nothing yet.

## Consequences

- Everyone gets identical versions, and CI can skip the large `ml` and `tracking` groups.
- NumPy 2.5 already requires 3.12 or later, so a move to 3.13 must be planned.
- A new runtime dependency needs human approval (work order section 25).

## Approval

None. This follows the work order.
