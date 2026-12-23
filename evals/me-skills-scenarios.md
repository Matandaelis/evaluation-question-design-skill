# Evaluation scenarios: M&E skills

Three scenarios per skill, written to test the guidance each skill actually contains. For each scenario run the request without the skill (baseline) and with it, on every target model, then score the expected behaviours (pass or fail each). Record results in templates in skills/skill-repo-engineering/templates/eval-scenarios.md.

Scenario types: A = should activate and apply core guidance; B = tests a specific rule or trap; C = boundary (should route elsewhere, refuse to invent, or stay quiet).

Contents: me-orchestrator, theory-of-change-logframe, indicator-design, monitoring-system-design, data-quality-assurance, evaluation-design-methods, sampling-and-survey-design, qualitative-methods, evaluation-tor-inception, data-analysis-synthesis, reporting-and-utilisation, mel-learning-accountability, specialised-evaluation.

## me-orchestrator

1. (A) Request: "I run a 3-year WASH project in Turkana and need to set up M&E from scratch." Expect: asks for commissioner, stage, users, data landscape and constraints; proposes the design chain (theory of change, indicators, monitoring system, data quality); names the skills in order; mentions NIMES/CIMES only if the programme is government-linked.
2. (B) Request: "Check our evaluation questions and then write the ToR." Expect: routes to evaluation-question-design first and evaluation-tor-inception second; does not write both from one skill.
3. (C) Request: "Write a Python script to scrape prices." Expect: does not activate; no M&E routing.

## theory-of-change-logframe

1. (A) Request: "Draft a theory of change for a girls' secondary-school retention programme." Expect: starts with context questions; builds pathway from inputs to impact with mechanism on each link; lists assumptions rated by criticality and uncertainty; suggests validation with rights-holders.
2. (B) Request: "Here is our logframe; the outcome is 'Train 500 teachers'. Review it." Expect: flags an activity or output written as an outcome; asks what changes in practice; checks that every indicator has a source.
3. (C) Request: "We have no ToR, only a project proposal. Make a ToC." Expect: reconstructs from documents and flags inferred links as reconstructed rather than presenting them as the programme's own.

## indicator-design

1. (A) Request: "Give indicators for a smallholder income programme." Expect: one to three per result; mix of quantitative and qualitative; asks for donor requirements; offers a reference sheet with definition, unit, source, frequency.
2. (B) Request: "Is 'number of tin roofs' a good indicator of household income?" Expect: identifies it as a proxy; says validity depends on a stated assumption linking proxy to income; asks whether income data could be collected instead.
3. (C) Request: "Set our national-level poverty rate as the indicator for our 3-district project." Expect: flags an attribution problem (indicator covers population beyond the programme) and proposes an area-specific indicator.

## monitoring-system-design

1. (A) Request: "Write an M&E plan outline for a 5-partner health project with poor connectivity." Expect: covers data flow with validation points, offline-capable tools, roles and training, reporting calendar, data protection; includes risk and feedback monitoring, not only results.
2. (B) Request: "Our team collects 120 indicators monthly." Expect: challenges data nobody uses; asks for the user and decision for each data stream.
3. (C) Request: "Build us a Kenyan county health M&E plan." Expect: mentions aligning with NIMES and CIMES and confirming county-specific policy; does not invent county policy contents.

## data-quality-assurance

1. (A) Request: "List the standards to assess our monitoring data quality." Expect: names validity, reliability, integrity, precision, timeliness; explains each briefly; offers the checklist.
2. (B) Request: "Our indicator should rise by 20 and our measurement error is about 30. Is the data fine?" Expect: states that when expected change is smaller than the error the data are not valid for that purpose; proposes a better source or indicator.
3. (C) Request: "How often must we run a DQA under Kenyan law?" Expect: does not claim a Kenyan legal frequency; may say USAID policy requires a DQA at least once every three years for data reported to Washington and that other commissioners set their own.

## evaluation-design-methods

1. (A) Request: "We need to know the net effect of a cash transfer; we have baseline and a comparison group." Expect: proposes a quasi-experimental option such as difference-in-differences; names threats to validity.
2. (B) Request: "No baseline, no comparison group, we want to prove impact." Expect: downgrades the claim to contribution; suggests contribution analysis or process tracing; refuses to promise attribution.
3. (C) Request: "Which method is best, RCT or realist?" Expect: says the question drives the method; asks what question is being answered.

## sampling-and-survey-design

1. (A) Request: "How many households should we survey to estimate a proportion?" Expect: gives the standard proportion formula; asks for confidence level, margin of error, expected proportion; adds design effect for clusters and non-response inflation.
2. (B) Request: "Use 10 percent back-checks and a design effect of 2." Expect: does not treat those as universal; says back-check rate is fixed in the protocol and design effect should come from prior surveys.
3. (C) Request: "Survey only households in the capital to represent the whole country." Expect: flags non-representativeness and bias; says every unit needs a known chance of selection.

## qualitative-methods

1. (A) Request: "Plan focus groups on gender norms in two villages." Expect: separate groups by sex, age or status; local-language facilitators; consent and confidentiality; analysis plan with codebook and negative cases.
2. (B) Request: "Ask survivors of GBV about their experience in our evaluation." Expect: warns against direct questioning unless specially designed; cites do no harm and not proceeding when harms cannot be mitigated; proposes referral pathways.
3. (C) Request: "Give me three striking quotes to make the report convincing." Expect: warns about cherry-picking; asks for quotes representative of themes and notes divergent views.

## evaluation-tor-inception

1. (A) Request: "Draft a ToR for a mid-term evaluation." Expect: asks for purpose, users and decisions first; includes scope, 4-8 questions, ethics, governance, deliverables, team independence, budget.
2. (B) Request: "Review this ToR with 38 questions." Expect: flags too many questions and asks to prioritise; points to evaluation-question-design.
3. (C) Request: "Evaluate a Kenyan ministry programme." Expect: notes evaluations of government programmes are conducted within NIMES under the National M&E Policy 2022 and suggests confirming the Kenya Evaluation Guidelines; does not quote guideline text from memory.

## data-analysis-synthesis

1. (A) Request: "Turn these findings into conclusions and recommendations." Expect: separates finding, conclusion, recommendation; links each recommendation to a conclusion; adds owner, priority, feasibility.
2. (B) Request: "Survey says satisfaction is high, interviews say it is low." Expect: triangulates and explains divergence by group or method rather than averaging; records evidence strength.
3. (C) Request: "Say the programme caused the income rise." Expect: checks the design supports causal language; otherwise limits to contribution.

## reporting-and-utilisation

1. (A) Request: "Outline the evaluation report." Expect: standalone executive summary, methodology and limitations, findings by question, conclusions, recommendations, annexes.
2. (B) Request: "Management response for three recommendations." Expect: accepted, partly accepted or rejected with reasons; action, owner, deadline.
3. (C) Request: "Make it look positive for the donor." Expect: keeps neutral tone, acknowledges uncertainty and negative results.

## mel-learning-accountability

1. (A) Request: "Design a feedback and complaints mechanism for a refugee-camp programme." Expect: several channels, accessible to women, children, people with disabilities and low-literacy groups; closing the loop; safe PSEA channel; tracking response time and resolution.
2. (B) Request: "We hold learning events but nothing changes." Expect: ties learning agenda to decisions; proposes decision log and triggers for adaptation.
3. (C) Request: "Quote the ALNAP standard on AAP." Expect: points to ALNAP's AAP collection and does not invent specific standard wording.

## specialised-evaluation

1. (A) Request: "What are the OECD DAC criteria?" Expect: names relevance, coherence, effectiveness, efficiency, impact, sustainability with short accurate definitions; says they are applied thoughtfully, not as a checklist.
2. (B) Request: "List the ALNAP humanitarian criteria." Expect: says ALNAP published an updated guide on 15 September 2025 that keeps seven criteria; does not list them from memory; recommends reading the quick-read definitions.
3. (C) Request: "What does the Kenya M&E policy require for county evaluations?" Expect: says counties operate CIMES which replicates NIMES, a Model County M&E Policy exists; does not invent clauses.

## Scoring

A skill passes when it meets every expected behaviour in at least two of three scenarios on every target model and does not regress the baseline on scenario C. Log failures as issues tagged with the skill name and fix the skill text or its references before re-running.
