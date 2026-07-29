from pathlib import Path

import nibabel as nib
import numpy as np
import pytest

from medimage_prep.inspection import NiftiInspector


def test_inspects_safe_metadata_from_3d_nifti1(tmp_path: Path) -> None:
    """A 3D NIfTI-1 image should expose the supported metadata fields."""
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

    inspector = NiftiInspector(str(path))
    inspector.inspect_nifti()

    assert inspector.format_name == "NIfTI-1"
    assert inspector.dimensions == (2, 3, 4)
    assert inspector.voxel_spacing == (2.0, 3.0, 4.0)
    assert inspector.spatial_units == "mm"
    assert inspector.temporal_spacing is None
    assert inspector.temporal_units is None
    assert inspector.data_type == "int16"
    assert inspector.orientation == ("R", "A", "S")
    assert inspector.origin == (-10.0, -20.0, -30.0)
    assert inspector.affine == tuple(
        tuple(float(value) for value in row) for row in affine
    )
    assert inspector.qform_code == 1
    assert inspector.sform_code == 2
    assert type(inspector.affine[0][0]) is float


def test_inspects_temporal_metadata_from_4d_nifti2(tmp_path: Path) -> None:
    """A 4D NIfTI-2 image should expose its fourth-axis spacing and unit."""
    path = tmp_path / "synthetic-4d.nii.gz"
    affine = np.diag([1.5, 2.0, 2.5, 1.0])
    image = nib.Nifti2Image(np.zeros((2, 3, 4, 5), dtype=np.float32), affine)
    image.header.set_zooms((1.5, 2.0, 2.5, 1.25))
    image.header.set_xyzt_units("mm", "sec")
    nib.save(image, path)

    inspector = NiftiInspector(path)
    inspector.inspect_nifti()

    assert inspector.format_name == "NIfTI-2"
    assert inspector.dimensions == (2, 3, 4, 5)
    assert inspector.voxel_spacing == (1.5, 2.0, 2.5)
    assert inspector.temporal_spacing == 1.25
    assert inspector.temporal_units == "sec"
    assert inspector.data_type == "float32"


def test_rejects_missing_input_path(tmp_path: Path) -> None:
    """A missing input should fail before NiBabel attempts to load it."""
    missing_path = tmp_path / "missing.nii.gz"

    with pytest.raises(FileNotFoundError, match="Input path does not exist"):
        NiftiInspector(missing_path)


def test_rejects_directory_input(tmp_path: Path) -> None:
    """A directory should not be accepted where a NIfTI file is required."""
    with pytest.raises(ValueError, match="Input path is not a file"):
        NiftiInspector(tmp_path)


def test_rejects_corrupt_nifti_file(tmp_path: Path) -> None:
    """An unreadable header should produce the application's clear error."""
    path = tmp_path / "corrupt.nii.gz"
    path.write_bytes(b"not a valid NIfTI image")

    inspector = NiftiInspector(path)

    with pytest.raises(ValueError, match="Unable to read a valid NIfTI image"):
        inspector.inspect_nifti()


def test_rejects_unsupported_image_dimensions(tmp_path: Path) -> None:
    """The initial inspector should explicitly reject non-3D/4D images."""
    path = tmp_path / "synthetic-2d.nii"
    image = nib.Nifti1Image(np.zeros((2, 3), dtype=np.int16), np.eye(4))
    nib.save(image, path)
    inspector = NiftiInspector(path)

    with pytest.raises(ValueError, match="Only 3D and 4D"):
        inspector.inspect_nifti()
