# medimage-prep

`medimage-prep` is an educational command-line tool for reproducible
medical-image preprocessing.

The project is being built to explore medical imaging and software
development. It is not validated for clinical use and must not be used to
make clinical decisions.

## Project status

The project is in its initial development stage. The command-line interface
can report its installed version and inspect safe technical metadata from 3D
and 4D NIfTI-1/NIfTI-2 images. Planned support includes DICOM inspection,
conversion, spatial validation, resampling, reorientation, normalization, and
reproducibility manifests.

Only synthetic or properly de-identified public data should be used during
development. The software does not guarantee complete de-identification.

## Requirements

- Python 3.12 or newer
- Git

## Development setup

Clone the repository and enter its directory:

```powershell
git clone https://github.com/phensche-stack/medimage-prep.git
cd medimage-prep
```

Create and activate a virtual environment on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project and development tools:

```powershell
python -m pip install -e ".[dev]"
```

Run the CLI:

```powershell
medimage-prep --help
medimage-prep version-info
medimage-prep inspect path\to\image.nii.gz
medimage-prep inspect path\to\image.nii.gz --json
```

## NIfTI inspection

Inspect a local `.nii` or `.nii.gz` image:

```powershell
medimage-prep inspect path\to\image.nii.gz
```

The command reports an allowlisted set of technical fields: format,
dimensions, voxel and temporal spacing, declared units, stored data type,
orientation, origin, selected affine, and qform/sform codes. It does not print
the complete header or materialize the voxel array.

The initial implementation supports only 3D and 4D NIfTI-1/NIfTI-2 images. A
successful inspection means the header and required metadata could be read; it
does not prove that the complete voxel payload is uncorrupted or that the
declared spatial metadata is scientifically correct.

If both qform and sform codes are zero, the command warns that orientation is
based on NiBabel's fallback affine.

### JSON output

Add `--json` to produce a versioned, machine-readable representation of the
same allowlisted metadata:

```powershell
medimage-prep inspect path\to\image.nii.gz --json
```

The JSON object includes `schema_version`, format, dimensions, spatial and
temporal metadata, data type, orientation, origin, affine, qform/sform codes,
and a `warnings` array. Schema version `1` identifies the structure of this
output; it is separate from the installed `medimage-prep` version.

For 3D images, temporal fields are present with JSON `null` values. If the
image has no declared qform or sform, the fallback-affine warning is included
in the `warnings` array instead of being written separately to stderr. Errors
still use stderr and a nonzero exit code.

Run the quality checks:

```powershell
python -m ruff check .
python -m pytest
```

## Safety principles

- Use only synthetic or properly de-identified public data.
- Never expose identifiable patient metadata in normal output or logs.
- Preserve and validate spacing, orientation, origin, and affine information.
- Never silently change spatial metadata or intensity values.
- Treat every output as research data, not as clinical evidence.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the development workflow and review
expectations.

## Security and sensitive data

Do not report vulnerabilities or accidental data exposures in a public issue.
Follow the instructions in [SECURITY.md](SECURITY.md).

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).

