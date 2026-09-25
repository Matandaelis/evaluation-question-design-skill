# Evaluation Question Design

[![Validate](https://github.com/dutchy313/evaluation-question-design-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/dutchy313/evaluation-question-design-skill/actions/workflows/validate.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/dutchy313/evaluation-question-design-skill)](https://github.com/dutchy313/evaluation-question-design-skill/releases)

**A Claude skill and Claude Code plugin for designing, prioritising and quality-assuring evaluation questions and evaluation matrices for development and humanitarian programmes.**

The usual problem with evaluation Terms of Reference is not that they lack questions but that they have too many: 30 to 60 "to what extent" questions copied from a DAC template, none tied to a decision, a theory of change or a budget. This skill helps Claude produce **a small number of real evaluative questions**, each tied to a user and a decision, answerable with the resources available, and each with an explicit standard for what "good" looks like.

It applies **OECD-DAC (2019)** criteria and **UNEG** norms by default, and adapts them to the commissioner's own framework: **EU, World Bank, UNICEF, UN agencies, FCDO, IFAD, GEF/GCF, AfDB/IsDB/ADB, ALNAP humanitarian criteria** and national evaluation systems.

## What it does

- **Designs key evaluation questions (KEQs)** from a programme's theory of change, following an 8-step method: context → criteria → evaluation type → long list → prioritise → draft → match designs → matrix → QA.
- **Reviews ToR questions** against a 12-point quality checklist, rates them (Strong / Adequate / Needs revision) and rewrites them.
- **Builds the evaluation matrix**: sub-questions, ToC links, judgement criteria and rubrics, indicators, data sources, methods, analysis and evidence strength.
- **Integrates cross-cutting requirements**: gender and human rights (UN-SWAP), disability (UNDIS), Leave No One Behind, environment, conflict sensitivity and ethics are built into the questions, not added as an annex.
- **Keeps causal claims honest**: it downgrades attribution to contribution when there is no credible counterfactual.

## What's in the repository

```text
.
├── skills/evaluation-question-design/
│   ├── SKILL.md                     # The core method (loaded when the skill triggers)
│   ├── references/
│   │   ├── donor-adapters.md        # Criteria and mandatory questions by commissioner
│   │   ├── evaluation-types.md      # How evaluation type shapes the question mix
│   │   └── bibliography.md          # Full reference list
│   ├── examples/
│   │   ├── worked-matrix-mnh-nigeria.md   # UNICEF final evaluation matrix (abridged)
│   │   └── tor-review-example.md          # EU mid-term ToR review, end to end
│   └── templates/
│       ├── evaluation-matrix.md
│       └── evaluation-matrix.csv
├── agents/                          # Claude Code subagents
│   ├── tor-question-reviewer.md
│   ├── evaluation-matrix-builder.md
│   └── evaluation-guidance-checker.md
├── .claude-plugin/                  # Plugin and marketplace manifests
└── scripts/validate.py              # Repository checks (run in CI)
```

Claude reads only `SKILL.md` when the skill triggers. It opens the files in `references/`, `examples/` and `templates/` only when a task needs them, which keeps the skill fast and cheap to run.

### Agents

| Agent | Use it to |
|---|---|
| `tor-question-reviewer` | Review the evaluation questions in a ToR or inception report: QA table, disposition log, rewritten KEQs. |
| `evaluation-matrix-builder` | Turn a ToC, logframe and ToR into a complete evaluation matrix written to a file. |
| `evaluation-guidance-checker` | Check whether the cited agency policies and donor requirements are still current (uses web search). |

## Installation

### Claude Code (plugin: skill and agents)

```text
/plugin marketplace add dutchy313/evaluation-question-design-skill
/plugin install evaluation-question-design@cloneshouse-mel
```

### Claude Code (manual)

Copy the skill folder, and optionally the agents, into your personal or project Claude directory:

```bash
git clone https://github.com/dutchy313/evaluation-question-design-skill.git
cp -r evaluation-question-design-skill/skills/evaluation-question-design ~/.claude/skills/
cp evaluation-question-design-skill/agents/*.md ~/.claude/agents/
```

To share the skill and agents with a team through a project repository instead, use `.claude/skills/` and `.claude/agents/` in that repository.

### Claude.ai

1. Download `evaluation-question-design.zip` from the [latest release](https://github.com/dutchy313/evaluation-question-design-skill/releases/latest).
2. In Claude.ai, open **Settings → Capabilities → Skills** and upload the zip.

### Claude API / Agent SDK

Upload the `skills/evaluation-question-design` folder through the Skills API. See Anthropic's Agent Skills documentation for details.

## Example prompts

- *"Here is the ToR for a mid-term evaluation of our EU-funded governance programme. Review the evaluation questions and rewrite them."*
- *"Build an evaluation matrix for a UNICEF-commissioned final evaluation of a cash transfer programme in northern Ghana. The ToC and logframe are attached."*
- *"We have 45 days and no baseline. Which of these 12 questions can we credibly answer?"*
- *"Convert these DAC-based questions to World Bank ICR format, with efficacy framed per PDO."*
- *"Draft judgement criteria and a rubric for our sustainability question."*

### What the output looks like

For a ToR review, Claude returns **Context & assumptions → QA table → rewritten questions → matrix → notes**. An extract:

| Weak (typical ToR) | Problem | Strong rewrite |
|---|---|---|
| "Is the project sustainable?" | Speculative, no criteria | "Which programme-supported services show evidence of continued financing, staffing and ownership by state and local government, and what are the main risks to their continuation after 2027?" |

See [the full ToR review example](skills/evaluation-question-design/examples/tor-review-example.md).

## Companion skills

The skill works on its own. If these skills are also installed, it hands tasks off to them:

- **indicator-design**: for indicator wording, definitions and disaggregation in the matrix.
- **xlsx** / **docx**: to export the matrix to Excel or to a Word inception-report section.

## Important note

This skill supports professional judgement; it does not replace it. Agency evaluation policies and donor requirements are revised periodically. **Confirm current versions with the commissioner** before finalising an inception report. The `evaluation-guidance-checker` agent can help. Do not paste confidential or personal data about programme participants into prompts.

## Contributing

Corrections, new donor adapters and further worked examples are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

If you use this skill in an evaluation, training or publication, please cite it. GitHub's **"Cite this repository"** button uses [CITATION.cff](CITATION.cff).

> Babayemi, O. (2026). *Evaluation Question Design: a Claude skill for development and humanitarian evaluation* (Version 1.0.0) [Computer software]. Cloneshouse. <https://github.com/dutchy313/evaluation-question-design-skill>

## License

[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt this material for any purpose, including commercially, provided you give appropriate credit.

## Author

**Oludotun Babayemi**, [Cloneshouse](https://github.com/dutchy313)
