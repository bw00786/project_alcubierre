"""Entry point for the ``acprl`` command."""

import asyncio
from collections.abc import Coroutine
from pathlib import Path
from typing import Annotated, Any

import typer
from pydantic import ValidationError

from acprl.acceptance.phase0 import quick_checks, render_report, run_phase0, save_report
from acprl.acceptance.results import AcceptanceReport, Check, Status
from acprl.config import REPO_ROOT, get_settings
from acprl.model_gateway import GatewayError, OllamaGateway
from acprl.observability.logging import configure_logging
from acprl.observability.tracing import configure_tracing

app = typer.Typer(no_args_is_help=True, add_completion=False, pretty_exceptions_enable=False)
model_app = typer.Typer(no_args_is_help=True, help="Inspect the local model.")
phase0_app = typer.Typer(no_args_is_help=True, help="Phase 0 acceptance testing.")
app.add_typer(model_app, name="model")
app.add_typer(phase0_app, name="phase0")

RESULTS_DOC = REPO_ROOT / "docs/architecture/phase-0-results.md"


@app.callback()
def main() -> None:
    """Autonomous Computational Physics Research Laboratory."""
    try:
        settings = get_settings()
    except ValidationError as error:
        typer.echo(f"Invalid configuration:\n{error}", err=True)
        raise typer.Exit(2) from error
    configure_logging(settings.log_level)
    configure_tracing(settings)


def _run[T](operation: Coroutine[Any, Any, T]) -> T:
    try:
        return asyncio.run(operation)
    except GatewayError as error:
        typer.echo(f"error: {error}", err=True)
        raise typer.Exit(1) from error


def _print_checks(checks: list[Check]) -> None:
    for check in checks:
        typer.echo(f"{check.status:<14}{check.name:<20}{check.detail}")


@app.command()
def doctor() -> None:
    """Check services, memory and network exposure without loading the model."""
    checks = quick_checks(get_settings())
    _print_checks(checks)
    if any(check.status is Status.FAIL for check in checks):
        raise typer.Exit(1)


@model_app.command("status")
def model_status() -> None:
    """Show the configured model, its digest and whether it is loaded."""

    async def status() -> None:
        async with OllamaGateway(get_settings()) as gateway:
            version = await gateway.server_version()
            model = await gateway.resolve_model()
            loaded = await gateway.loaded_model()
        typer.echo(f"ollama        {version}")
        typer.echo(f"model         {model.name} ({model.parameter_size}, {model.quantization})")
        typer.echo(f"digest        {model.digest}")
        typer.echo(f"capabilities  {', '.join(model.capabilities)}")
        typer.echo(f"loaded        {f'{loaded.size_gb:.1f} GB' if loaded else 'no'}")

    _run(status())


@model_app.command("unload")
def model_unload() -> None:
    """Release the memory held by the model."""

    async def unload() -> None:
        async with OllamaGateway(get_settings()) as gateway:
            await gateway.unload()

    _run(unload())


@phase0_app.command("accept")
def phase0_accept(
    ignore_memory_limits: Annotated[
        bool,
        typer.Option(help="Load the model even if the resource policy would refuse it."),
    ] = False,
) -> None:
    """Run every Phase 0 acceptance test. Loads the model and takes several minutes."""
    settings = get_settings()
    report = _run(run_phase0(settings, enforce_memory_limits=not ignore_memory_limits))
    path = save_report(report, settings.artifact_dir)
    RESULTS_DOC.write_text(render_report(report))
    _print_checks(report.checks)
    typer.echo(f"\n{'ACCEPTED' if report.accepted else 'NOT ACCEPTED'}: {path}")
    if not report.accepted:
        raise typer.Exit(1)


@phase0_app.command("render")
def phase0_render(report: Path) -> None:
    """Render a saved JSON report as Markdown."""
    typer.echo(render_report(AcceptanceReport.model_validate_json(report.read_text())), nl=False)


if __name__ == "__main__":
    app()
