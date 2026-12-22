"""CPU and GPU measurements used to recalibrate the work order's research volume targets.

The throughput kernel integrates the Eulerian energy density of the Alcubierre metric
(Alcubierre 1994, geometrised units, wall function f)::

    rho = -(v^2 / 32 pi) (sin(theta) f'(r))^2
    E   = -(v^2 / 12) * integral of f'(r)^2 r^2 dr

It stands in for Tier 1 screening so that throughput and GPU precision are measured on a
relevant workload. It is not the RP-001 baseline reproduction, which is Phase 2 work.
"""

import time
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray

from acprl.acceptance.results import Check, Criterion, Measurement, Status
from acprl.resources.monitor import sysctl

FloatArray = NDArray[np.float64]

RADIAL_POINTS = 513
WALL_HALF_WIDTHS = 20.0


def alcubierre_energy(xp: Any, velocity: Any, radius: Any, sigma: Any, unit_grid: Any) -> Any:
    """Total Eulerian energy per candidate. ``xp`` is numpy or torch; inputs are 1-D arrays."""
    velocity, radius, sigma = velocity[:, None], radius[:, None], sigma[:, None]
    inner = xp.clip(radius - WALL_HALF_WIDTHS / sigma, 0, None)
    outer = radius + WALL_HALF_WIDTHS / sigma
    r = inner + (outer - inner) * unit_grid[None, :]

    def sech_squared(argument: Any) -> Any:
        return 1 / xp.cosh(xp.clip(argument, -40, 40)) ** 2

    slope = (
        sigma
        * (sech_squared(sigma * (r + radius)) - sech_squared(sigma * (r - radius)))
        / (2 * xp.tanh(sigma * radius))
    )
    integrand = (slope * r) ** 2
    step = (outer - inner)[:, 0] / (unit_grid.shape[0] - 1)
    integral = step * (integrand.sum(1) - (integrand[:, 0] + integrand[:, -1]) / 2)
    return -(velocity[:, 0] ** 2) / 12 * integral


def sample_candidates(count: int, seed: int = 0) -> tuple[FloatArray, FloatArray, FloatArray]:
    rng = np.random.default_rng(seed)
    return rng.uniform(0.1, 2.0, count), rng.uniform(5, 50, count), rng.uniform(0.5, 8, count)


def _best_time(function: Callable[[], object], repeats: int = 5) -> float:
    function()
    times = []
    for _ in range(repeats):
        started = time.perf_counter()
        function()
        times.append(time.perf_counter() - started)
    return min(times)


def check_cpu(candidates: int = 20_000) -> Check:
    import torch

    parameters = sample_candidates(candidates)
    grid = np.linspace(0, 1, RADIAL_POINTS)
    numpy_s = _best_time(lambda: alcubierre_energy(np, *parameters, grid))
    tensors = [torch.from_numpy(values) for values in (*parameters, grid)]
    torch_s = _best_time(lambda: alcubierre_energy(torch, *tensors))
    matrix = torch.rand(2048, 2048, dtype=torch.float64)
    matmul_s = _best_time(lambda: matrix @ matrix)
    return Check(
        name="cpu",
        criterion=Criterion.COMPUTE,
        status=Status.PASS,
        detail="float64 throughput measured",
        measurements={
            "chip": sysctl("machdep.cpu.brand_string"),
            "performance_cores": _as_int(sysctl("hw.perflevel0.physicalcpu")),
            "efficiency_cores": _as_int(sysctl("hw.perflevel1.physicalcpu")),
            "numpy_float64_candidates_per_s": round(candidates / numpy_s),
            "torch_float64_candidates_per_s": round(candidates / torch_s),
            "float64_matmul_gflops": round(2 * 2048**3 / matmul_s / 1e9),
        },
    )


def check_mps(candidates: int = 20_000) -> Check:
    import torch

    if not torch.backends.mps.is_available():
        return Check(
            name="gpu-mps",
            criterion=Criterion.COMPUTE,
            status=Status.NOT_EVALUATED,
            detail="PyTorch reports no MPS device; CPU execution remains available",
        )
    parameters = (*sample_candidates(candidates), np.linspace(0, 1, RADIAL_POINTS))
    exact = alcubierre_energy(np, *parameters)
    tensors = [torch.tensor(values, dtype=torch.float32, device="mps") for values in parameters]

    def run() -> Any:
        result = alcubierre_energy(torch, *tensors)
        torch.mps.synchronize()
        return result

    elapsed = _best_time(run)
    error = np.abs(run().cpu().numpy().astype(np.float64) / exact - 1)
    matrix = torch.rand(4096, 4096, dtype=torch.float32, device="mps")

    def multiply() -> None:
        _ = matrix @ matrix
        torch.mps.synchronize()

    measurements: dict[str, Measurement] = {
        "float32_candidates_per_s": round(candidates / elapsed),
        "float32_matmul_gflops": round(2 * 4096**3 / _best_time(multiply) / 1e9),
        "max_relative_error_vs_cpu_float64": float(error.max()),
        "median_relative_error_vs_cpu_float64": float(np.median(error)),
        "supports_float64": _supports(lambda: torch.ones(1, dtype=torch.float64, device="mps")),
    }
    return Check(
        name="gpu-mps",
        criterion=Criterion.COMPUTE,
        status=Status.PASS,
        detail="Metal acceleration works in float32 only; float64 must run on the CPU (ADR-0005)",
        measurements=measurements,
    )


def check_mlx() -> Check:
    try:
        import mlx.core as mx
    except ImportError as error:
        return Check(
            name="gpu-mlx",
            criterion=Criterion.COMPUTE,
            status=Status.NOT_EVALUATED,
            detail=f"MLX is not available on this platform: {error}",
        )

    def add(dtype: Any, device: Any) -> None:
        mx.eval(mx.add(mx.array([1.0], dtype=dtype), 1.0, stream=device))

    works = _supports(lambda: add(mx.float32, mx.gpu))
    return Check(
        name="gpu-mlx",
        criterion=Criterion.COMPUTE,
        status=Status.PASS if works else Status.FAIL,
        detail="MLX runs float32 on the GPU" if works else "MLX cannot run float32 on the GPU",
        measurements={
            "gpu_float64": _supports(lambda: add(mx.float64, mx.gpu)),
            "cpu_float64": _supports(lambda: add(mx.float64, mx.cpu)),
        },
    )


def _supports(operation: Callable[[], object]) -> bool:
    try:
        operation()
    except (RuntimeError, TypeError, ValueError):
        return False
    return True


def _as_int(value: str | None) -> int | None:
    return int(value) if value and value.isdigit() else None
