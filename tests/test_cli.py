import json
from importlib.metadata import version
from pathlib import Path

import nibabel as nib
import numpy as np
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


def test_inspect_displays_safe_3d_nifti_metadata(tmp_path: Path) -> None:
    """The inspect command should display approved metadata for a 3D image."""
    path = tmp_path / "synthetic.nii"
    affine = np.diag([2.0, 3.0, 4.0, 1.0])
    image = nib.Nifti1Image(np.zeros((2, 3, 4), dtype=np.int16), affine)
    image.header.set_xyzt_units("mm", "sec")
    image.set_qform(affine, code=1)
    image.set_sform(affine, code=2)
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path)])

    assert result.exit_code == 0
    assert "Format: NIfTI-1" in result.stdout
    assert "Dimensions: 2 x 3 x 4" in result.stdout
    assert "Voxel Spacing: 2.0 x 3.0 x 4.0" in result.stdout
    assert "Spatial Units: mm" in result.stdout
    assert "Data Type: int16" in result.stdout
    assert "Orientation: RAS" in result.stdout
    assert "Temporal Spacing:" not in result.stdout
    assert result.stderr == ""


def test_inspect_displays_temporal_metadata_for_4d_image(tmp_path: Path) -> None:
    """The inspect command should display fourth-axis metadata for 4D input."""
    path = tmp_path / "synthetic-4d.nii.gz"
    affine = np.diag([1.5, 2.0, 2.5, 1.0])
    image = nib.Nifti2Image(np.zeros((2, 3, 4, 5), dtype=np.float32), affine)
    image.header.set_zooms((1.5, 2.0, 2.5, 1.25))
    image.header.set_xyzt_units("mm", "sec")
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path)])

    assert result.exit_code == 0
    assert "Format: NIfTI-2" in result.stdout
    assert "Dimensions: 2 x 3 x 4 x 5" in result.stdout
    assert "Temporal Spacing: 1.25" in result.stdout
    assert "Temporal Units: sec" in result.stdout


def test_inspect_warns_when_no_qform_or_sform_is_declared(
    tmp_path: Path,
) -> None:
    """The CLI should identify orientation based on a fallback affine."""
    path = tmp_path / "fallback.nii"
    image = nib.Nifti1Image(np.zeros((2, 3, 4), dtype=np.int16), np.eye(4))
    image.set_qform(None, code=0)
    image.set_sform(None, code=0)
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path)])

    assert result.exit_code == 0
    assert "qform Code: 0" in result.stdout
    assert "sform Code: 0" in result.stdout
    assert "orientation uses a fallback affine" in result.stderr


def test_inspect_reports_missing_input_as_cli_error(tmp_path: Path) -> None:
    """A missing input should produce a concise error and exit code 2."""
    missing_path = tmp_path / "missing.nii"

    result = runner.invoke(app, ["inspect", str(missing_path)])

    assert result.exit_code == 2
    assert result.stdout == ""
    assert "Error: Input path does not exist" in result.stderr


def test_inspect_reports_corrupt_input_as_cli_error(tmp_path: Path) -> None:
    """A corrupt header should produce a concise error and exit code 2."""
    path = tmp_path / "corrupt.nii.gz"
    path.write_bytes(b"not a valid NIfTI image")

    result = runner.invoke(app, ["inspect", str(path)])

    assert result.exit_code == 2
    assert result.stdout == ""
    assert "Error: Unable to read a valid NIfTI image" in result.stderr


def test_inspect_json_outputs_parseable_safe_3d_metadata(tmp_path: Path) -> None:
    """JSON mode should emit only a versioned, parseable metadata document."""
    path = tmp_path / "synthetic.nii"
    affine = np.array(
        [
            [2.0, 0.0, 0.0, -10.0],
            [0.0, 3.0, 0.0, -20.0],
            [0.0, 0.0, 4.0, -30.0],
            [0.0, 0.0, 0.0, 1.0],
        ]
    )
    image = nib.Nifti1Image(np.zeros((2, 3, 4), dtype=np.int16), affine)
    image.header.set_xyzt_units("mm", "sec")
    image.set_qform(affine, code=1)
    image.set_sform(affine, code=2)
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path), "--json"])

    assert result.exit_code == 0
    assert result.stderr == ""
    metadata = json.loads(result.stdout)
    assert metadata["schema_version"] == 1
    assert metadata["format"] == "NIfTI-1"
    assert metadata["dimensions"] == [2, 3, 4]
    assert metadata["voxel_spacing"] == [2.0, 3.0, 4.0]
    assert metadata["temporal_spacing"] is None
    assert metadata["temporal_units"] is None
    assert metadata["orientation"] == ["R", "A", "S"]
    assert metadata["origin"] == [-10.0, -20.0, -30.0]
    assert metadata["warnings"] == []
    assert "path" not in metadata


def test_inspect_json_outputs_4d_temporal_metadata(tmp_path: Path) -> None:
    """JSON mode should retain fourth-axis values instead of treating them as 3D."""
    path = tmp_path / "synthetic-4d.nii.gz"
    image = nib.Nifti2Image(
        np.zeros((2, 3, 4, 5), dtype=np.float32),
        np.diag([1.5, 2.0, 2.5, 1.0]),
    )
    image.header.set_zooms((1.5, 2.0, 2.5, 1.25))
    image.header.set_xyzt_units("mm", "sec")
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path), "--json"])

    assert result.exit_code == 0
    assert result.stderr == ""
    metadata = json.loads(result.stdout)
    assert metadata["dimensions"] == [2, 3, 4, 5]
    assert metadata["temporal_spacing"] == 1.25
    assert metadata["temporal_units"] == "sec"


def test_inspect_json_embeds_fallback_warning_without_stderr(
    tmp_path: Path,
) -> None:
    """JSON warnings should stay inside the document for reliable piping."""
    path = tmp_path / "fallback.nii"
    image = nib.Nifti1Image(np.zeros((2, 3, 4), dtype=np.int16), np.eye(4))
    image.set_qform(None, code=0)
    image.set_sform(None, code=0)
    nib.save(image, path)

    result = runner.invoke(app, ["inspect", str(path), "--json"])

    assert result.exit_code == 0
    assert result.stderr == ""
    metadata = json.loads(result.stdout)
    assert metadata["qform_code"] == 0
    assert metadata["sform_code"] == 0
    assert metadata["warnings"] == [
        "No declared qform or sform; orientation uses a fallback affine."
    ]


def test_inspect_json_preserves_error_stream_and_exit_code(tmp_path: Path) -> None:
    """Requesting JSON must not disguise an invalid input as successful output."""
    missing_path = tmp_path / "missing.nii"

    result = runner.invoke(app, ["inspect", str(missing_path), "--json"])

    assert result.exit_code == 2
    assert result.stdout == ""
    assert "Error: Input path does not exist" in result.stderr
