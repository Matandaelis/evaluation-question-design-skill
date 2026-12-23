---
name: skill-repo-engineering
description: Engineering rules for building, reviewing and maintaining repositories of agent skills (SKILL.md files, references, templates, scripts, CI). Use when creating a new skill, expanding a skill set such as the M&E skills, reviewing a skill pull request, or setting up validation and release practice for a skill repository.
---

# Skill Repository Engineering

Rules for building a system like the M&E skill set. Rules marked (Anthropic) come from the Claude Platform document 'Skill authoring best practices', read in full for this skill. Rules marked (practice) are general software engineering practice.

## Step 0: Context
Ask: the domain, who uses the skills, which agents or models load them, existing repo layout, who reviews, whether outputs are consulted for high-stakes decisions.

## Step 1: Repository layout (practice)
- skills/<name>/SKILL.md, one folder per skill; folder name equals the name field.
- Optional per-skill references/, templates/, examples/, scripts/.
- docs/sources.md: source register. scripts/: validators. .github/workflows/: CI.
- Keep CHANGELOG.md and README.md current when skills are added or changed.

## Step 2: Write each SKILL.md (Anthropic)
- Frontmatter requires name and description.
- Description: non-empty, at most 1,024 characters, no XML tags, written in third person, saying both what the skill does and when to use it, with specific key terms. It is the field used to choose among potentially 100+ skills, so vague descriptions fail.
- Be concise: every token competes with conversation history and other context.
- Keep the SKILL.md body under 500 lines; split detail into separate files.
- SKILL.md is an overview that points to detail, like a table of contents.
- Keep references one level deep from SKILL.md; deeper nesting leads to partial reads.
- Give reference files over 100 lines a table of contents at the top.
- Use consistent terminology, concrete examples, clear workflow steps, no time-sensitive statements.
- Scripts should solve problems and handle errors explicitly rather than defer to the model; add feedback loops for quality-critical tasks.

## Step 3: Evaluation-driven development (Anthropic)
1. Run the agent on representative tasks without the skill and record failures.
2. Write at least three evaluation scenarios that test those gaps (template: templates/eval-scenarios.md).
3. Measure the baseline without the skill.
4. Write minimal instructions to address the gaps.
5. Iterate against the baseline; test on similar tasks with a fresh instance.
6. Test with every model you plan to use (the guide names Haiku, Sonnet and Opus), and collect user feedback on whether the skill activates when expected.
There is no built-in evaluation runner; keep scenarios in the repo.

## Step 4: Evidence discipline (practice)
- Every factual definition, threshold or figure traces to a source listed in docs/sources.md with status V (read) or L (located only).
- Mark guidance without a read source as general practice in the skill's evidence-status line.
- Paraphrase; never paste copyrighted text. Record the access date for web sources.
- Remove unverified numbers rather than keep plausible-looking ones.

## Step 5: Change process (practice)
- Work on a branch; one concern per pull request; draft PR until validation passes.
- Run scripts/validate_me_skills.py locally; CI runs it on every push and pull request.
- Update CHANGELOG.md; use semantic versioning for releases and plugin manifests.
- Never commit secrets or personal data; run secret scanning before pushing.
- Review checklist: description triggers correctly; under 500 lines; links resolve and are one level deep; sources registered; templates usable; no duplicated content across skills.

## Step 6: Safety for domain content (practice)
For high-stakes domains (health, legal, financial, humanitarian), state limits, advise confirming current agency policy versions, and avoid presenting practice guidance as official standards.

## Pitfalls
Vague descriptions; monolithic SKILL.md files; nested references; unverified figures; skills written before any failing baseline exists; no CI.
