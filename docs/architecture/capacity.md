# Capacity estimates

This revises the planning figures in sections 13, 26 and 27 of the work order. Only measured values are
used. Targets without a measurement are listed as not revised.

**Status: incomplete.** The model benchmark has not run yet because the memory guard refused to load
the model. The inference figures below come from four short trial calls made while the machine was
swapping. They must be replaced after a successful `make accept`.

## Measured

| Quantity | Value | Source |
| --- | --- | --- |
| Screening kernel, CPU float64 | about 650,000 candidates/s | Exploratory run |
| Screening kernel, GPU float32 | about 2,400,000 candidates/s | Exploratory run |
| GPU float32 error against CPU float64 | up to about 1e-5 relative | Exploratory run |
| Model memory with a 16,384-token context | 16.1 GiB, all on the GPU | Trial, preliminary |
| Generation speed | 7.3 to 11.7 tokens/s | Trial, preliminary |
| Prompt processing speed | 40 to 110 tokens/s | Trial, preliminary |
| Swap growth when loading the model | about 13 GB, starting with about 10 GB available | Trial, preliminary |

The kernel integrates the Alcubierre energy density over 513 radial points for each candidate. The
latest acceptance run is in [phase-0-results.md](phase-0-results.md).

## Evaluation funnel (section 13.1)

| Tier | Target | Assessment |
| --- | --- | --- |
| 0 and 1 | 1,000,000 | Feasible: the kernel alone needs about 1.5 s. Real screening will check more, so measure again in P3-B1.1 before raising the target |
| 2 to 5 | 50,000 / 1,000 / 100 / 10-25 | Not revised: these engines do not exist yet |

## Inference (section 27.1)

Time to generate each token budget at the trial speeds, if every token were output. Prompt tokens are
processed faster, so real times will be shorter.

| Phase | Token budget | Generation time |
| --- | --- | --- |
| 0 | 100,000-300,000 | 2-11 h |
| 1 | 500,000-1,000,000 | 12-38 h |
| 2 | 1-3 million | 24-114 h |
| 3 | 2-5 million | 47-190 h |
| 4 | 1-3 million | 24-114 h |
| 5 | 500,000-1 million | 12-38 h |

Inference, not numerical throughput, is the bottleneck. This supports the rule that the model proposes
families while deterministic workers evaluate candidates. A 72-hour run can generate about 1.9 to
3.0 million tokens at most.

## Memory (section 26.1)

- The model fits: 16.1 GiB against 24 GB planned for weights, context and cache.
- The plan gives macOS and system processes 6 GB, which assumes a dedicated machine. As a daily
  workstation this one had 10 to 20 GB available without the model, and 25 to 38 GB of swap in use.
- The plan gives services 3 GB, but Docker Desktop's virtual machine may use up to 7.7 GB. Its limit
  should be lowered, or the services moved out of Docker, before Mode C is built (P3-A1.3).

Unattended research needs either a dedicated machine or a routine of closing other applications first.
