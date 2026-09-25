# Contributing

Thank you for helping improve this skill. Contributions from evaluators, commissioners and M&E practitioners are especially welcome.

## Ways to contribute

- **Report outdated guidance**: a policy, handbook or donor requirement has been superseded. Use the *Outdated guidance* issue template.
- **Propose a donor adapter**: support another commissioner's framework (e.g. Global Fund, Gavi, Sida, JICA, a national evaluation system). Use the *New donor or commissioner adapter* template.
- **Add a worked example**: a new sector, region or commissioner in `skills/evaluation-question-design/examples/`.
- **Report a weak output**: Claude produced a poor question set or matrix. Use the *Problem with Claude's output* template.

## Content standards

1. **Cite your sources.** Every new claim about a framework, criterion or requirement needs a citation (author/body, year, title). Link the issuing body's official website in the pull request.
2. **Keep `SKILL.md` lean.** Put the core method in `SKILL.md`. Put commissioner-specific detail in `references/donor-adapters.md`, long tables in `references/`, and examples in `examples/`. `SKILL.md` must stay under 500 lines.
3. **Keep examples illustrative.** Examples must be fictional or fully anonymised. Never include real respondent data or confidential ToR content.
4. **Use British/international English**, and use each commissioner's own vocabulary ("judgement criteria", "PDO", "rights-holders").
5. **Date anything time-sensitive**, e.g. "*Status as at 2025:*".

## Workflow

1. Fork the repository and create a branch: `git checkout -b update/unicef-policy-2026`.
2. Make your changes.
3. Run the checks locally:

   ```bash
   python scripts/validate.py
   npx markdownlint-cli2 "**/*.md"
   ```

4. Add an entry under **Unreleased** in `CHANGELOG.md`.
5. Open a pull request and complete the checklist.

## Testing a change with Claude

Install your working copy as a local plugin and try it on a real (anonymised) ToR:

```text
/plugin marketplace add ./path/to/your/clone
/plugin install evaluation-question-design@cloneshouse-mel
```

Describe what you tested in the pull request.

## Releases (maintainers)

1. Update the version in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `CITATION.cff` (`validate.py` checks they match).
2. Move the **Unreleased** changelog entries under the new version heading.
3. Tag and push: `git tag v1.1.0 && git push origin v1.1.0`. The release workflow builds the Claude.ai zip and publishes the GitHub release.

## Licence of contributions

By contributing, you agree that your contributions are licensed under [CC BY 4.0](LICENSE).
