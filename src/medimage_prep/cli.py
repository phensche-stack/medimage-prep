import json
from importlib.metadata import version
from pathlib import Path

import typer

from medimage_prep.inspection import NiftiInspector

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


@app.command("inspect")
def inspect_image(
    path: Path,
    json_output: bool = typer.Option(
        False,
        "--json",
        help="Display the result as versioned JSON.",
    ),
) -> None:
    """Display safe technical metadata from a NIfTI image."""
    try:
        inspector = NiftiInspector(path)
        inspector.inspect_nifti()
    except (
        FileNotFoundError,
        ValueError,
    ) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=2) from error
    if json_output:
        nifti_dict = inspector.to_dict()
        message = json.dumps(nifti_dict, indent=2)
    else:
        dims = inspector.dimensions
        voxel_spc = inspector.voxel_spacing
        origin = inspector.origin
        affine = inspector.affine
        message = (
            f"Format: {inspector.format_name}\n"
            f"Voxel Spacing: {voxel_spc[0]} x {voxel_spc[1]} x {voxel_spc[2]}\n"
            f"Spatial Units: {inspector.spatial_units}\n"
        )
        if len(dims) == 3:
            message += f"Dimensions: {dims[0]} x {dims[1]} x {dims[2]}\n"
        elif len(dims) == 4:
            message += (
                f"Dimensions: {dims[0]} x {dims[1]} x {dims[2]} x {dims[3]}\n"
                f"Temporal Spacing: {inspector.temporal_spacing}\n"
                f"Temporal Units: {inspector.temporal_units}\n"
            )
        message += (
            f"Data Type: {inspector.data_type}\n"
            f"Orientation: {''.join(inspector.orientation)}\n"
            f"Origin: {origin[0]} x {origin[1]} x {origin[2]}\n"
            f"Affine:\n"
            f"{affine[0][0]} {affine[0][1]} {affine[0][2]} {affine[0][3]}\n"
            f"{affine[1][0]} {affine[1][1]} {affine[1][2]} {affine[1][3]}\n"
            f"{affine[2][0]} {affine[2][1]} {affine[2][2]} {affine[2][3]}\n"
            f"{affine[3][0]} {affine[3][1]} {affine[3][2]} {affine[3][3]}\n"
            f"qform Code: {inspector.qform_code}\n"
            f"sform Code: {inspector.sform_code}\n"
        )
        if inspector.qform_code == 0 and inspector.sform_code == 0:
            typer.echo(
                "Warning: No declared qform or sform; "
                "orientation uses a fallback affine.",
                err=True,
            )
    typer.echo(message)
