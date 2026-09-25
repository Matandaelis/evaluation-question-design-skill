# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.0.0] - 2026-09-25

### Added

- `evaluation-question-design` skill: an 8-step method for context, criteria, evaluation type, long list, prioritisation, drafting, design matching, evaluation matrix and QA.
- Reference files: donor and commissioner adapters, evaluation types, full bibliography.
- Worked examples: UNICEF maternal and newborn health matrix (Nigeria); EU mid-term ToR review (Malawi, illustrative).
- Evaluation matrix templates (Markdown and CSV).
- Claude Code subagents: `tor-question-reviewer`, `evaluation-matrix-builder`, `evaluation-guidance-checker`.
- Claude Code plugin and marketplace manifests.
- CI validation, Markdown linting and automated release packaging for Claude.ai.

### Changed

- Split the original single-file `SKILL.md` into a core file plus reference files that Claude loads only when needed.
- Standardised the UNEG utility citation to "UNEG Norm 2" throughout.
- Dated the USAID status note ("as at 2025").

[Unreleased]: https://github.com/dutchy313/evaluation-question-design-skill/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/dutchy313/evaluation-question-design-skill/releases/tag/v1.0.0
