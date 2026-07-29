# medimage-prep roadmap

## Purpose

`medimage-prep` is an educational Python command-line application for
reproducible medical-image preprocessing. It is intended for learning,
research workflows, and later preparation for reproducible medical-imaging AI
experiments.

The project is not validated for clinical use and must not be used for
clinical decisions. Development must use only synthetic or properly
de-identified public data. The software must never claim to guarantee complete
de-identification.

## Working approach

The project owner is writing both the application logic and CLI code as a
guided learning exercise. The AI assistant should explain unfamiliar concepts,
guide and review the implementation, and handle most unit-test and
documentation writing. The assistant should not write application or CLI code
unless the project owner explicitly requests it.

Work in small stages:

1. Plan the stage before implementing it.
2. Create a focused branch from an up-to-date `main`.
3. Implement only that stage.
4. Update the appropriate `[Unreleased]` section in `CHANGELOG.md`.
5. Run Ruff and pytest.
6. Review and commit the changes.
7. Push the branch and merge it through a GitHub pull request.

Use squash merging for a branch that represents one logical change. Preserve
individual commits with rebase or a merge commit only when those commits are
independently useful.

## Decisions

- GitHub repository: `phensche-stack/medimage-prep`
- Distribution and command name: `medimage-prep`
- Python import package: `medimage_prep`
- License: Apache-2.0
- Supported Python: 3.12 or newer
- Current development Python: 3.14
- Initial interface: command-line commands and flags
- Initial image formats: DICOM series and NIfTI volumes
- Initial audience: the project owner and medical-imaging researchers
- Initial data policy: synthetic or properly de-identified public data only
- Configuration: command-line options first; saved YAML pipelines may come
  later
- Reproducibility: automatically write versioned JSON manifests
- Application design: keep processing logic independent of the CLI so a
  graphical application can reuse it later

## Architecture

Keep CLI functions small. They should validate user-facing arguments, call
ordinary Python functions, and display safe results. Medical-image operations
belong in separate modules.

The planned package responsibilities are:

```text
src/medimage_prep/
├── cli.py             CLI commands and user-facing errors
├── inspection.py      Safe DICOM and NIfTI inspection
├── conversion.py      DICOM-to-NIfTI conversion and validation
├── spatial.py         Orientation, spacing, and resampling operations
├── intensity.py       Explicit intensity transformations
├── provenance.py      Versioned JSON run manifests
└── validation.py      Input and output integrity checks
```

Add modules only when their milestone begins. Do not create empty abstractions
in advance.

Planned established libraries:

- Typer for the command-line interface
- Pydicom for controlled DICOM inspection
- NiBabel for NIfTI data and affine metadata
- SimpleITK for established spatial image operations
- `dcm2niix` as the preferred external DICOM-to-NIfTI converter
- pytest and Ruff for tests and code quality

Medical-imaging dependencies should be added with the first feature that uses
them, not all at once.

## Safety invariants

These requirements apply to every milestone:

- Never print unrestricted DICOM metadata, patient fields, or identifying
  information in normal output, logs, exceptions, fixtures, or manifests.
- Never silently change image orientation, voxel spacing, origin, affine
  information, or intensity values.
- Record every requested transformation and relevant tool version.
- Validate spatial metadata before and after conversion or transformation.
- Refuse ambiguous DICOM series instead of guessing.
- Use nearest-neighbour interpolation for label masks and preserve label
  values.
- Write outputs to new paths by default; do not overwrite source data.
- Keep all processing local, with no telemetry or uploads.

Decisions that require medical-imaging knowledge must be explained to the
project owner rather than silently selected.

## Milestones

### Foundation — completed

- Initialized Git with a `main` branch and GitHub remote.
- Created the `src/medimage_prep` package layout.
- Added a Typer CLI and `version-info` command.
- Added editable development installation through `pyproject.toml`.
- Configured pytest and Ruff.
- Added README, Apache-2.0 license, contribution guide, security policy,
  changelog, and citation metadata.
- Established a branch, pull-request, squash-merge, and synchronization
  workflow.

### 0.1 — Safe image inspection

Create `medimage-prep inspect INPUT`.

- Recognize a DICOM directory or `.nii`/`.nii.gz` file.
- Report only safe technical properties: format, dimensions, voxel spacing,
  orientation, origin, affine, pixel type, and modality when safe.
- Support a human-readable result and a `--json` result.
- Detect unsupported files, corrupt input, mixed DICOM series, and missing or
  inconsistent spatial metadata.
- Do not read pixel data when metadata alone is sufficient.
- Add Pydicom and NiBabel only when their responsibilities are implemented.

Acceptance criteria:

- A synthetic NIfTI image and a safe synthetic DICOM series can be inspected.
- Output contains no common patient-identifying fields.
- Invalid and ambiguous inputs produce clear errors and nonzero exit codes.
- Focused pytest tests cover success, failure, and metadata-safety behavior.

### 0.2 — Conversion and spatial validation

Create `medimage-prep convert INPUT OUTPUT`.

- Use `dcm2niix` rather than implementing DICOM conversion from scratch.
- Require explicit series selection when more than one series exists.
- Preserve and compare spacing, origin, orientation, affine, dimensions, and
  slice order.
- Fail clearly if the converter is unavailable or validation fails.
- Write a versioned JSON run manifest without patient metadata.

### 0.3 — Explicit preprocessing operations

Add `resample`, `reorient`, and `normalize` commands.

- Require explicit parameters for every spatial or intensity change.
- Make interpolation selection visible.
- Distinguish continuous images from discrete label masks.
- Start with transparent percentile and z-score normalization methods.
- Validate finite values, spatial output, and label integrity.

### 0.4 — End-to-end preprocessing

Create `medimage-prep preprocess INPUT OUTPUT`.

- Combine selected operations through command-line flags.
- Add `--dry-run` to describe operations without writing images.
- Produce the processed image, validation report, and JSON manifest.
- Add deterministic batch ordering and per-input failure reporting.
- Return a nonzero exit status for partial batch failures.

### 0.5 — Reproducible release

- Test against small synthetic fixtures and documented public,
  de-identified samples.
- Add cross-platform GitHub Actions for supported Python versions.
- Document supported formats, limitations, and conversion backend versions.
- Build a wheel and create a tagged `v0.1.0` GitHub release.
- Consider PyPI publication only after installation and cross-platform tests
  are reliable.

### Later application and AI work

- Add saved YAML pipelines after the command interface stabilizes.
- Add dataset manifests and deterministic train/validation/test splits.
- Add optional visual quality-control views.
- Reuse the processing library from a future desktop or web interface.
- Keep model training outside the preprocessing core.
- For study reproduction, pin the dataset, preprocessing manifest, model,
  seeds, and evaluation method.

## Current status

The documentation foundation, roadmap, and initial CLI tests have been merged
into `main`. Safe NIfTI metadata inspection is being developed on branch
`feature/nifti-inspection`.

The current CLI supports:

```powershell
medimage-prep --help
medimage-prep version-info
python -m medimage_prep --help
```

NiBabel is now a project dependency. The `inspect` command and its internal
inspector support safe human-readable metadata extraction from 3D and 4D
NIfTI-1/NIfTI-2 images without materializing the voxel array. Tests use
generated synthetic images and cover valid spatial/temporal metadata, fallback
affines, missing paths, directories, corrupt headers, and unsupported
dimensions.

The next task is to add versioned JSON output to
`medimage-prep inspect INPUT`. DICOM support remains out of scope until the
NIfTI inspection slice is complete.

## New-chat handoff

When starting a new AI chat, open the repository root and use this prompt:

> Read `AGENTS.md` and `docs/ROADMAP.md` completely, inspect the repository and
> Git status, then continue from the Current status section. Explain each stage
> in beginner-friendly language. I will write the application logic and CLI
> code; you should guide and review that work, then write unit tests and
> documentation.

Before beginning work, confirm the active branch and working tree:

```powershell
git status
git branch -vv
```

Do not assume a milestone is complete solely because it is listed here.
Confirm the implementation, tests, and merged Git history.
Before committing work, confirm that `CHANGELOG.md` records the change under
`[Unreleased]`.
