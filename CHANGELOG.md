# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project intends to follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Initial Python package and Typer command-line interface.
- Initial CLI tests for help and installed-version output.
- Safe metadata inspection for 3D and 4D NIfTI-1 and NIfTI-2 images using
  NiBabel, with synthetic tests for supported inputs and expected failures.
- Schema-versioned JSON output for NIfTI inspection, including structured
  fallback-affine warnings and stable null temporal fields for 3D images.
- Focused JSON inspection tests covering the exact safe metadata schema,
  incomplete inspection state, 3D and 4D output, warning isolation, and CLI
  failure behavior.
- Project safety, contribution, security, and citation documentation.
- Project roadmap, architecture direction, milestones, new-chat handoff, and
  required changelog-maintenance policy for future work.

### Changed

- Clarified that the project owner implements both application and CLI code,
  while the AI assistant guides, reviews, and handles most tests and
  documentation.
- Established a lesson-first collaboration approach in which the AI teaches
  reusable concepts with examples unrelated to project code before the owner
  writes all application and CLI implementation.
