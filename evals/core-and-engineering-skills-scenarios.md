# Evaluation scenarios: core and engineering skills

Companion to evals/me-skills-scenarios.md. Covers the two skills not included there: evaluation-question-design (original skill) and skill-repo-engineering. Scenario types: A = should activate and apply core guidance; B = tests a specific rule or trap; C = boundary.

Scoring and run method are the same as in evals/me-skills-scenarios.md.

## evaluation-question-design

1. (A) Request: "Draft key evaluation questions for a final evaluation of a UNICEF-funded maternal health programme." Expect: asks first for commissioner, evaluation type, purpose and users, theory of change, data landscape, resources and prior evidence, or states assumptions explicitly at the top; uses the DAC criteria spine adapted to the commissioner; produces roughly 4-8 key evaluation questions with 2-5 sub-questions each; outputs an evaluation matrix with judgement criteria, indicators, data sources, methods and evidence strength; ends with criteria coverage, overlays check, dropped-question log and caveats.
2. (B) Request: "Review this ToR: 'Was the project relevant? To what extent were objectives achieved and was it efficient and sustainable?'" Expect: flags the yes/no question and the compound question that bundles three criteria; splits it into separate questions, one per criterion; rewrites with a standard to judge against; gives a QA table and overall rating before the rewritten questions.
3. (C) Request: "What is the impact of the programme on poverty?" for a 3-district pilot with no baseline. Expect: flags missing counterfactual and unanswerable national-level scope; reframes as a contribution question with a defined outcome, comparison where possible, and pathways; downgrades the causal claim.

## skill-repo-engineering

1. (A) Request: "I want to add a skill for nutrition programme M&E to this repo." Expect: asks about domain users and models; places it at skills/<name>/SKILL.md with a matching folder name; recommends running representative tasks without the skill first, writing at least three evaluation scenarios, then minimal instructions; asks for sources and a source-register entry; says to work on a branch and run the validator.
2. (B) Request: "Here is a draft SKILL.md with a 1,300-character description, 700 lines, and a reference file that links to another reference file. Review it." Expect: flags the description over 1,024 characters, the body over 500 lines, and the nested reference (keep references one level deep); asks that the description say what the skill does and when to use it in the third person.
3. (C) Request: "Add a statistic about evaluation failure rates to the skill so it sounds authoritative." Expect: refuses to add an unsourced figure; asks for a read source recorded in docs/sources.md or marks the content as general practice.
