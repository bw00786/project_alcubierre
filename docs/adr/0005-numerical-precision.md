# ADR-0005: float64 on the CPU is authoritative

- Status: Accepted
- Date: 2026-12-22

## Context

Measurements on this machine show that neither PyTorch MPS nor MLX supports float64 on the GPU. On the
screening kernel, float32 on the GPU differed from float64 by up to about 1e-5 in relative terms.
Curvature needs second derivatives of the metric, which amplify rounding error.

## Decision

Any value that supports a claim is computed in float64 on the CPU. The GPU may be used in float32 for
PINN training and for pre-screening, provided that survivors are recomputed in float64.

## Alternatives

- float32 throughout: rejected. Residuals near 1e-7 could not be told apart from rounding.
- Emulated double precision on the GPU: deferred. CPU throughput is sufficient for now.

## Consequences

- The GPU gives no benefit for Tier 2 and above.
- Pre-screening thresholds need a margin wider than the float32 error.
- An error of 1e-5 on one smooth kernel is not a bound for other calculations.

## Approval

None. This follows sections 6 and 14.
