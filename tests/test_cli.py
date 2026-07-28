from importlib.metadata import version

from typer.testing import CliRunner

from medimage_prep.cli import app

runner = CliRunner()


def test_help_describes_project_and_lists_version_command() -> None:
    """The root help should identify the project and its available command."""
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "Reproducible medical-image preprocessing" in result.stdout
    assert "version-info" in result.stdout


def test_version_info_displays_installed_package_version() -> None:
    """The version command should report the installed package metadata."""
    result = runner.invoke(app, ["version-info"])

    assert result.exit_code == 0
    assert result.stdout.strip() == f"medimage-prep {version('medimage-prep')}"
