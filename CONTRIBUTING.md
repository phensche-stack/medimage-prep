# Contributing

Thank you for helping improve `medimage-prep`.

This is an educational, non-clinical project. Contributions should favor
clear, well-tested code and established medical-imaging libraries over custom
format implementations or unnecessary abstractions.

## Development workflow

1. Create a branch from an up-to-date `main` branch.
2. Use a focused name such as `feature/image-inspection` or
   `fix/orientation-validation`.
3. Make one logically related change at a time.
4. Add or update focused tests.
5. Run Ruff and pytest locally.
6. Open a pull request explaining what changed and why.

Recommended commands:

```powershell
git switch main
git pull
git switch -c feature/descriptive-name
python -m ruff check .
python -m pytest
```

## Medical-image requirements

- Use only synthetic or properly de-identified public test data.
- Do not include identifiable metadata in code, fixtures, logs, screenshots,
  issues, or pull requests.
- Do not claim that this project guarantees complete de-identification.
- Preserve and test voxel spacing, orientation, origin, and affine metadata.
- Make spatial and intensity transformations explicit to users.
- Do not describe results as suitable for clinical decisions.

## Code style

- Add type hints and concise docstrings.
- Prefer small functions with direct names.
- Keep command-line handling separate from image-processing logic.
- Do not rewrite working code without a clear reason.
- Do not change tests merely to make an implementation pass.

## Commit messages

Use a short imperative summary:

```text
Add NIfTI metadata inspection
Fix affine validation error
Document local development setup
```

## Pull requests

Each pull request should describe:

- The problem or goal
- The implemented approach
- How the change was tested
- Any medical-imaging assumptions or limitations

