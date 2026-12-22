"""Compatibility probes. Each one computes something with a known answer; imports prove little."""

import shutil
import tempfile
from collections.abc import Callable
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any, TypedDict

from acprl.acceptance.results import Check, Criterion, Status


def _expect(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def probe_sympy() -> str:
    import sympy as sp

    x = sp.symbols("x", real=True)
    residual = sp.simplify(sp.diff(sp.tanh(x), x) - (1 - sp.tanh(x) ** 2))
    _expect(residual == 0, f"d/dx tanh residual is {residual}")
    return "d/dx tanh(x) = 1 - tanh(x)^2 holds symbolically"


def probe_einsteinpy() -> str:
    from einsteinpy.symbolic import RicciTensor, RiemannCurvatureTensor
    from einsteinpy.symbolic.predefined import Schwarzschild

    metric = Schwarzschild()
    ricci = RicciTensor.from_metric(metric).simplify()
    riemann = RiemannCurvatureTensor.from_metric(metric).simplify()
    _expect(all(entry == 0 for row in ricci.tolist() for entry in row), "Ricci is not zero")
    _expect(any(entry != 0 for entry in _flatten(riemann.tolist())), "Riemann is zero")
    return "Schwarzschild is Ricci-flat but not Riemann-flat"


def _flatten(nested: Any) -> list[Any]:
    if isinstance(nested, list):
        return [leaf for item in nested for leaf in _flatten(item)]
    return [nested]


def probe_numpy() -> str:
    import numpy as np

    eigenvalues = np.linalg.eigvalsh(np.diag([-1.0, 1.0, 1.0, 1.0]))
    _expect(bool((eigenvalues < 0).sum() == 1), f"signature eigenvalues are {eigenvalues}")
    return "Minkowski metric has one negative eigenvalue"


def probe_scipy() -> str:
    import numpy as np
    from scipy.integrate import solve_ivp

    solution = solve_ivp(
        lambda _, y: [y[1], -y[0]], (0, 10), [1.0, 0.0], rtol=1e-10, atol=1e-12, method="DOP853"
    )
    error = abs(solution.y[0, -1] - np.cos(10.0))
    _expect(bool(error < 1e-8), f"oscillator error is {error:.1e}")
    return f"harmonic oscillator error at t=10 is {error:.1e}"


def probe_torch() -> str:
    import torch

    x = torch.linspace(-3, 3, 101, dtype=torch.float64, requires_grad=True)
    (gradient,) = torch.autograd.grad(torch.sin(x).sum(), x)
    error = float((gradient - torch.cos(x)).abs().max().detach())
    _expect(error < 1e-14, f"autograd error is {error:.1e}")
    return f"float64 autograd error is {error:.1e}"


def probe_deap() -> str:
    from deap import base, tools

    class Minimise(base.Fitness):  # type: ignore[misc]
        weights = (-1.0, -1.0)

    class Point(list[float]):
        def __init__(self, values: tuple[float, float]) -> None:
            super().__init__(values)
            self.fitness = Minimise(values)

    front = tools.ParetoFront()
    front.update([Point(values) for values in [(1, 4), (2, 2), (4, 1), (3, 3)]])
    _expect(len(front) == 3, f"Pareto front has {len(front)} members, expected 3")
    return "the dominated point is removed from the Pareto front"


def probe_pymoo() -> str:
    import numpy as np
    from pymoo.algorithms.moo.nsga2 import NSGA2
    from pymoo.optimize import minimize
    from pymoo.problems import get_problem

    result = minimize(get_problem("zdt1"), NSGA2(pop_size=60), ("n_gen", 200), seed=1)
    distance = float(np.max(np.abs(result.F[:, 1] - (1 - np.sqrt(result.F[:, 0])))))
    _expect(distance < 0.05, f"front deviates by {distance:.3f}")
    return f"NSGA-II is within {distance:.3f} of the analytic ZDT1 front"


def probe_reinforcement() -> str:
    import gymnasium as gym
    import numpy as np
    from stable_baselines3 import PPO

    def train() -> Any:
        model = PPO("MlpPolicy", gym.make("CartPole-v1"), n_steps=64, seed=7, device="cpu")
        model.learn(total_timesteps=128)
        return model.policy.state_dict()

    first, second = train(), train()
    same = all(np.array_equal(first[key].numpy(), second[key].numpy()) for key in first)
    _expect(same, "two runs with the same seed diverged")
    return "seeded PPO training is reproducible on the CPU"


class _GraphState(TypedDict):
    steps: list[str]


def probe_langgraph() -> str:
    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.graph import END, START, StateGraph

    graph = StateGraph(_GraphState)
    graph.add_node("propose", lambda state: {"steps": [*state["steps"], "propose"]})
    graph.add_node("verify", lambda state: {"steps": [*state["steps"], "verify"]})
    graph.add_edge(START, "propose")
    graph.add_edge("propose", "verify")
    graph.add_edge("verify", END)
    app = graph.compile(checkpointer=InMemorySaver(), interrupt_before=["verify"])
    config: Any = {"configurable": {"thread_id": "probe"}}
    app.invoke({"steps": []}, config)
    result = app.invoke(None, config)
    _expect(result["steps"] == ["propose", "verify"], f"steps are {result['steps']}")
    return "an interrupted graph resumes from its checkpoint"


def probe_fastapi() -> str:
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    app = FastAPI()
    app.get("/double/{value}")(_double)
    client = TestClient(app)
    _expect(client.get("/double/21").json() == 42, "wrong response")
    _expect(client.get("/double/x").status_code == 422, "invalid input was accepted")
    return "routing and input validation work"


def _double(value: int) -> int:
    return 2 * value


def probe_mlflow() -> str:
    from mlflow.tracking import MlflowClient

    with tempfile.TemporaryDirectory() as directory:
        client = MlflowClient(tracking_uri=f"sqlite:///{Path(directory) / 'mlflow.db'}")
        run_id = client.create_run(client.create_experiment("probe")).info.run_id
        client.log_metric(run_id, "residual", 1.5)
        _expect(client.get_run(run_id).data.metrics["residual"] == 1.5, "metric was lost")
    return "metrics round-trip through a local SQLite store with no server"


def probe_langfuse() -> str:
    from langfuse import Langfuse

    Langfuse(public_key="probe", secret_key="probe", tracing_enabled=False)  # noqa: S106
    return "client constructs with tracing disabled; no server is deployed (ADR-0004)"


PROBES: dict[str, Callable[[], str]] = {
    "sympy": probe_sympy,
    "einsteinpy": probe_einsteinpy,
    "numpy": probe_numpy,
    "scipy": probe_scipy,
    "torch": probe_torch,
    "deap": probe_deap,
    "pymoo": probe_pymoo,
    "stable-baselines3": probe_reinforcement,
    "langgraph": probe_langgraph,
    "fastapi": probe_fastapi,
    "mlflow": probe_mlflow,
    "langfuse": probe_langfuse,
}


def check_libraries() -> list[Check]:
    checks = []
    for package, probe in PROBES.items():
        try:
            detail, status = probe(), Status.PASS
        except Exception as error:
            detail, status = f"{type(error).__name__}: {error}", Status.FAIL
        try:
            installed = version(package)
        except PackageNotFoundError:
            installed = None
        checks.append(
            Check(
                name=package,
                criterion=Criterion.LIBRARIES,
                status=status,
                detail=detail,
                measurements={"version": installed},
            )
        )
    checks.append(_check_lean())
    return checks


def _check_lean() -> Check:
    found = shutil.which("lean")
    return Check(
        name="lean4",
        criterion=Criterion.LIBRARIES,
        status=Status.WARN if found else Status.NOT_EVALUATED,
        detail=(
            "Lean is installed but its integration is not tested until Phase 4"
            if found
            else "Lean 4 is not installed; Phase 4 needs it and its installation needs approval"
        ),
    )
