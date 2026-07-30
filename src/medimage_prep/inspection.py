from pathlib import Path

import nibabel as nib


class NiftiInspector:
    """Inspects safe technical metadata from a NIfTI image."""

    def __init__(self, path: Path | str) -> None:
        """Constructs attributes of the NiftiInspector class."""
        self.path: Path = Path(path)
        if not self.path.exists():
            raise FileNotFoundError(f"Input path does not exist: {self.path}")
        if not self.path.is_file():
            raise ValueError(f"Input path is not a file: {self.path}")
        self.format_name: str | None = None
        self.dimensions: tuple[int, ...] | None = None
        self.voxel_spacing: tuple[float, float, float] | None = None
        self.spatial_units: str | None = None
        self.temporal_spacing: float | None = None
        self.temporal_units: str | None = None
        self.data_type: str | None = None
        self.orientation: tuple[str, str, str] | None = None
        self.origin: tuple[float, float, float] | None = None
        self.affine: tuple[tuple[float, float, float, float], ...] | None = None
        self.qform_code: int | None = None
        self.sform_code: int | None = None

    def inspect_nifti(self) -> None:
        """Loads and stores safe technical metadata without loading voxel data."""
        try:
            nifti = nib.load(str(self.path))
        except (
            nib.filebasedimages.ImageFileError,
            nib.spatialimages.HeaderDataError,
            OSError,
            EOFError,
        ) as error:
            raise ValueError("Unable to read a valid NIfTI image") from error
        if isinstance(nifti, nib.Nifti2Image):
            self.format_name = "NIfTI-2"
        elif isinstance(nifti, nib.Nifti1Image):
            self.format_name = "NIfTI-1"
        else:
            raise ValueError("The image format is not supported")
        if len(nifti.shape) not in (3, 4):
            raise ValueError("Only 3D and 4D NIfTI images are currently supported")
        self.dimensions = tuple(int(value) for value in nifti.shape)
        zooms = nifti.header.get_zooms()
        units = nifti.header.get_xyzt_units()
        self.voxel_spacing = tuple(float(value) for value in zooms[:3])
        self.spatial_units = units[0]
        if len(self.dimensions) > 3:
            self.temporal_spacing = float(zooms[3])
            self.temporal_units = units[1]
        self.data_type = str(nifti.get_data_dtype())
        affine = nifti.affine
        self.origin = (
            float(affine[0][3]),
            float(affine[1][3]),
            float(affine[2][3]),
        )
        self.orientation = nib.aff2axcodes(affine)
        affine_rows = []
        for row_idx in range(len(affine)):
            row_values = []
            for col_idx in range(len(affine[row_idx])):
                row_values.append(float(affine[row_idx][col_idx]))
            affine_rows.append(tuple(row_values))
        self.affine = tuple(affine_rows)
        self.qform_code = int(nifti.get_qform(coded=True)[1])
        self.sform_code = int(nifti.get_sform(coded=True)[1])

    def to_dict(self) -> dict[str, object]:
        """Returns inspected NIfTI data as a dict."""
        if self.sform_code is None:
            raise ValueError("Image has not yet been inspected")
        warning_list = []
        if self.qform_code == 0 and self.sform_code == 0:
            warning_list.append(
                "No declared qform or sform; orientation uses a fallback affine."
            )
        json_dict = {
            "schema_version": 1,
            "format": self.format_name,
            "dimensions": self.dimensions,
            "voxel_spacing": self.voxel_spacing,
            "spatial_units": self.spatial_units,
            "temporal_spacing": self.temporal_spacing,
            "temporal_units": self.temporal_units,
            "data_type": self.data_type,
            "orientation": self.orientation,
            "origin": self.origin,
            "affine": self.affine,
            "qform_code": self.qform_code,
            "sform_code": self.sform_code,
            "warnings": warning_list,
        }
        return json_dict
