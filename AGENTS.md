# Project instructions

## Purpose

This is an educational medical-image preprocessing project. I am
learning medical imaging and software development while building it.
It is not intended or validated for clinical use.

## How to work with me

- Explain unfamiliar medical-imaging and programming concepts in
  beginner-friendly language.
- Use a lesson-based approach before each new implementation stage. Teach the
  underlying concepts, vocabulary, design choices, and likely pitfalls before
  asking me to write code.
- Use small, general examples that are unrelated to this project's application
  or CLI code. I should transfer the idea from the example and apply it to the
  project myself.
- Let me write all application logic and CLI code after the lesson. Guide and
  review that code rather than completing it, supplying a project-specific
  solution, or incrementally dictating each line unless I explicitly ask for
  implementation.
- Treat questions as opportunities to teach the reusable skill rather than
  only giving the next project-specific instruction.
- Handle most unit-test and documentation writing after I implement the
  corresponding behavior.
- Plan significant changes before implementing them.
- Work in small stages and do not expand beyond the requested stage.
- Prefer clear code over clever or overly abstract code.
- Do not rewrite working code unnecessarily.
- After each change, explain what changed and why.
- Tell me when a decision requires medical-imaging knowledge rather
  than silently choosing for me.

## Medical-image safety

- Use only synthetic or properly de-identified public data.
- Never claim that the program guarantees complete de-identification.
- Never print identifiable patient metadata in normal output or logs.
- Preserve and validate spatial metadata, including voxel spacing,
  orientation, origin and affine information.
- Never silently change image orientation, spacing or intensity values.
- Do not describe the program as suitable for clinical decisions.

## Engineering rules

- Use established medical-imaging libraries rather than implementing
  complicated format handling from scratch.
- Keep dependencies minimal.
- Add type hints and concise docstrings.
- Add focused pytest tests for each stage.
- Run the tests and Ruff after making changes.
- Clearly separate passing tests from tests that reveal existing bugs.
- Do not change tests merely to make the implementation pass.
- Before committing any code, test, documentation, configuration, or workflow
  change, update the appropriate section under `[Unreleased]` in
  `CHANGELOG.md` on the same branch.
