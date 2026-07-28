from importlib.metadata import version

import typer

app = typer.Typer(
    name="medimage-prep",
    help="Reproducible medical-image preprocessing for educational research.",
    no_args_is_help=True,
)


@app.callback()
def main() -> None:
    """Reproducible medical-image preprocessing for educational research."""


@app.command()
def version_info() -> None:
    """Display the installed medimage-prep version."""
    typer.echo(f"medimage-prep {version('medimage-prep')}")