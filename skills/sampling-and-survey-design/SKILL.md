---
name: sampling-and-survey-design
description: Design samples, sample size calculations, survey instruments and fieldwork protocols for household, facility and phone surveys. Use when sizing a sample, choosing a sampling method, drafting a questionnaire, or planning enumerator training and fieldwork.
---

# Sampling and Survey Design

Evidence status: TIPS 12 supports the representativeness rules below (equal chance of selection, adequate size, consult a sampling expert when accuracy matters). Formulae are standard statistics. Survey module guidance (DHS, MICS, LSMS) is status L in docs/sources.md.

## Step 0: Context
Ask: unit of analysis, population and frame, key indicators, disaggregation needs, geography, budget, mode.

## Step 1: Sampling
- Representative samples need every unit to have a known chance of selection and adequate size; required size depends on unit of analysis, population size, variance and number of characteristics analysed.
- Probability designs where possible: simple random, stratified, multistage cluster with probability proportional to size.
- Non-probability designs (purposive, quota, snowball) only with stated limits.
- Proportion: n = Z^2 p(1-p) / e^2, multiplied by the design effect for clustering (take it from prior surveys of the same topic) and inflated for expected non-response. Comparisons need a power calculation (alpha, power, minimum detectable effect, intra-cluster correlation).
- Size each disaggregation group that needs its own precision.

## Step 2: Instrument
Derive questions from indicators; reuse validated modules; keep short; translate and back-translate; pilot; programme skip logic and validation. Avoid leading questions and sensitive questions asked in group settings (TIPS 12 bias sources).

## Step 3: Fieldwork
Enumerator selection and training, supervision, back-checks at a rate fixed in the protocol, daily data review, consent, safeguarding and referral.

## Step 4: Analysis prep
Weights, cleaning log, codebook, missing-data rules.

## Pitfalls
No sampling frame; ignoring design effect; non-response bias; phone surveys that exclude women or the poorest.
