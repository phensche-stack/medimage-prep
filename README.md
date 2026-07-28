# medimage-prep

`medimage-prep` is an educational command-line tool for reproducible
medical-image preprocessing.

The project is being built to explore medical imaging and software
development. It is not validated for clinical use and must not be used to
make clinical decisions.

## Project status

The project is in its initial development stage. The current command-line
interface only reports the installed package version. Planned support includes
DICOM and NIfTI inspection, conversion, spatial validation, resampling,
reorientation, normalization, and reproducibility manifests.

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
```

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

