# SYNTHESIS–DOXYPEP

## Beyond conventional efficacy: absolute antimicrobial resistance burden, antibiotic exposure thresholds and multi-source evidence synthesis of doxycycline post-exposure prophylaxis

**Protocol version:** 2.2  
**Date:** 8 December 2026  
**Status:** Protocol for a public GitHub timestamp before new substantive analyses; feasibility work and prior knowledge disclosed below  
**Statistical environment:** R  
**Methodological framework:** Synthesis human-verified, AI-assisted evidence synthesis

# PART A — SYSTEMATIC REVIEW AND ADVANCED EVIDENCE SYNTHESIS

## 1. Background

Doxycycline post-exposure prophylaxis (DoxyPEP) reduces the incidence of several bacterial sexually transmitted infections (STIs). However, important uncertainties remain regarding antimicrobial resistance (AMR), cumulative antibiotic exposure, temporal changes in effectiveness and population-specific benefit–harm relationships.

Existing systematic reviews have predominantly concentrated on conventional efficacy pooling. Resistance outcomes are frequently reported as proportions among successfully cultured isolates rather than as absolute infection burdens among randomised participants.

Such conditional analyses are vulnerable to post-randomisation selection bias. An increase in the proportion of resistant organisms among breakthrough infections does not necessarily imply an increase in the absolute number of resistant infections.

Furthermore, different trials report treatment effects using different estimands, including quarterly risk ratios, recurrent-event incidence rate ratios and time-to-first-event hazard ratios. These measures may not be directly interchangeable.

This investigation will address these limitations through PubMed and ClinicalTrials.gov evidence retrieval, with linked source-document reconciliation, partial identification analysis, Bayesian evidence synthesis, survival reconstruction and antibiotic exposure modelling.

A complementary investigation will independently reanalyse publicly available molecular data to evaluate the robustness of reported antibiotic exposure thresholds and changes in the gut resistome.

## 2. Research questions

### Primary clinical question
Does assignment to DoxyPEP increase the absolute burden of tetracycline-resistant gonococcal infections among randomised participants?

### Primary molecular question
Does the available molecular evidence support a reproducible nonlinear or abrupt threshold in the relationship between cumulative doxycycline exposure and tetracycline resistance gene abundance or expression?

### Secondary questions
1. How sensitive are conclusions about AMR to missing microbiological testing?
2. Can molecular testing of NAAT-positive samples reduce uncertainty associated with incomplete culture-based resistance ascertainment?
3. Does DoxyPEP efficacy vary over time?
4. What is the additional restricted mean infection-free survival associated with DoxyPEP?
5. What is the net impact of DoxyPEP on antibiotic exposure, including potentially avoided therapeutic antibiotic use?
6. Are findings consistent across different molecular normalisation and compositional analysis methods?
7. Do registry records, interim publications, final publications and supplementary datasets contain materially different results?
8. What evidence does ClinicalTrials.gov add to PubMed within this two-source search?
9. Can human-verified AI-assisted evidence synthesis reduce researcher workload while maintaining methodological quality?

## 3. Eligibility criteria

| Component | Inclusion criteria |
|---|---|
| Population | Individuals at risk of bacterial STIs, irrespective of geographical location, sex, gender or HIV status |
| Intervention | Doxycycline administered after sexual exposure for prevention of STIs |
| Comparator | No DoxyPEP, placebo or standard care |
| Study design | Randomised controlled trials, including open-label and factorial designs |
| Secondary publications | Clinical, microbiological, molecular, adherence and safety analyses derived from eligible RCTs |
| Publication status | Published studies, preprints, conference abstracts, unpublished registry results and other accessible trial documentation |
| Language | No restrictions |
| Search period | Database inception to the final search date |

Exclude non-randomised studies from the principal causal treatment-effect synthesis.

Observational studies may contribute to separately labelled antibiotic utilisation, external validity and contextual scenario analyses.

Daily doxycycline pre-exposure prophylaxis studies will be excluded unless separately identifiable post-exposure prophylaxis comparisons are available.

Ongoing trials without results will be recorded but not included in quantitative estimates.

## 4. Information sources

### 4.1 Prespecified discovery sources

Search PubMed (including MEDLINE-indexed and other PubMed records) and ClinicalTrials.gov from inception to the final search date, without language or publication-type restrictions. This is a deliberately limited two-source review, not a comprehensive multi-database review. Embase, CENTRAL, Web of Science, Scopus, other registries, preprint servers and conference databases are not separately searched under versions 2.1 and 2.2.

Use Synthesis Search's PubMed and ClinicalTrials.gov clients with complete pagination, preserved raw replies and exact queries. AACT may be used as a dated structured snapshot of ClinicalTrials.gov if available; it is not an independent source and does not count as another searched registry. Record whether direct API or AACT access was actually used. For AACT, inspect available tables/columns and intervention values, query the drug name doxycycline, use lowercase intervention types where required by the schema, and document the snapshot date. Do not imply AACT was searched when only the API was used.

### 4.2 Linked documents and datasets

Retrieve open-access full texts, supplements, protocols, analysis plans and public repositories linked from discovered records or explicitly specified in this protocol. These are source documents for extraction and reconciliation, not additional systematically searched databases. Record any publications found incidentally during feasibility browsing separately. Do not exclude a potentially eligible record merely because its full text is unavailable; mark it awaiting retrieval/information.

The molecular study, its supplied public repository, the BioProject accession and the published threshold reanalysis remain prespecified data sources. Contacting authors, purchasing access or using restricted data requires a separate decision; no such activity is presumed completed.

### 4.3 Coverage limitations

PubMed and ClinicalTrials.gov may miss eligible trials, secondary reports, abstracts or unpublished findings held elsewhere. This review cannot estimate the sensitivity of these two sources against a comprehensive search. Report this limitation explicitly in the manuscript and novelty assessment.

## 5. Search strategies

### 5.1 PubMed
```
("Doxycycline"[Mesh]
OR doxycyclin*[tiab]
OR doxypep[tiab]
OR "doxy-PEP"[tiab]
OR "doxy PEP"[tiab]
OR doxyvac[tiab])
AND
("Sexually Transmitted Diseases"[Mesh]
OR "Post-Exposure Prophylaxis"[Mesh]
OR "sexually transmitted"[tiab]
OR STI[tiab]
OR STIs[tiab]
OR gonorrh*[tiab]
OR chlamyd*[tiab]
OR syphili*[tiab]
OR "Mycoplasma genitalium"[tiab]
OR postexposure[tiab]
OR "post-exposure"[tiab]
OR "post exposure"[tiab])
```

### 5.2 ClinicalTrials.gov / AACT

Run a high-sensitivity intervention-name search for `doxycycline`, without a design or condition filter, and additional free-text searches for `DoxyPEP`, `doxy-PEP`, `DOXYVAC` and `IPERGAY`. Query the four benchmark registration identifiers directly as recovery checks. Preserve all pages, the registry data timestamp, search counts, exact fields and the complete returned records. Screen trial purpose and post-exposure use rather than assuming all doxycycline trials are eligible.

Retrieve PubMed records linked by registry references that are absent from the PubMed search and label their discovery provenance as ClinicalTrials.gov. Reference type (background, result, derived) is retained; a registry citation is not automatic proof of an eligible report or correct trial linkage.

### 5.3 Supplementary PubMed searches

Search identified trial names, registration identifiers, relevant investigator groups and molecular dataset accessions in PubMed. Preserve query-specific membership even after record deduplication. Do not apply an RCT filter because eligible secondary molecular/resistance reports may not be indexed as trials.

### 5.4 Novelty assessment

Within PubMed, combine DoxyPEP terminology with partial identification, selection/collider bias, missing not at random, tipping point, absolute resistance burden, restricted mean survival time, non-proportional hazards, change point/breakpoint, compositional analysis, spike-in normalisation, antibiotic consumption and evidence reconciliation. Inspect relevant retrieved review and methods reports. A limited novelty matrix will state source coverage and distinguish full-text assessment from title/abstract-only assessment. Do not claim an analysis is unprecedented on the basis of this search.

The former Embase and CENTRAL strategies are retained only in the historical v2.0 protocol; they are not executed requirements of v2.1.

## 6. Benchmark trials

| Trial | Registration identifier |
|---|---|
| IPERGAY DoxyPEP substudy | NCT01473472 |
| US DoxyPEP | NCT03980223 |
| ANRS DOXYVAC | NCT04597424 |
| Kenya dPEP | NCT04050540 |

These trials serve as search sensitivity benchmarks rather than a predetermined complete set of eligible studies.

Verify trial registration identifiers, analysis populations and links between primary and secondary reports.

## 7. Human-plus-AI screening methodology

Version 2.2 replaces full human title/abstract screening of every retrieved record with the explicitly evaluated Synthesis fast-screening workflow. It does not establish Cochrane compliance or validated screening sensitivity.

1. Preserve original exports and a deduplicated, source-backed record ledger. PubMed and ClinicalTrials.gov remain distinct record types. Trial grouping aids navigation; it does not remove secondary reports or treat a registry record as interchangeable with a publication.
2. Before screening, freeze and hash prompt A (adapted from Synthesis Screener v1) and prompt B (recall-oriented v3). Both are adapted to this protocol's eligibility, including trial-derived molecular reports and relevant contextual data. Do not use a main-report-only adjudicator. Score every complete supplied record in two fresh, separate model passes, with no access to each other's outputs or human decisions. Log actual model identifiers, input and output hashes, call times and failures. The same underlying model may be used; separate prompts do not imply statistically independent errors.
3. Each pass gives an uncalibrated 0-100 retention score, record-specific reason and report role. Missing eligibility information requires uncertainty (score at least 30). Only records with valid scores below 25 from BOTH passes can be removed from the main human queue. Missing, malformed or failed model outputs always retain the affected records. Never increase the threshold or truncate text to meet a workload target.
4. Both human reviewers independently screen the union of retained/uncertain records, mixed with a simple random audit sample of 50 dual-excluded records (or all if fewer). Reviewer codes are separate; initial entries are locked before adjudication. Neither initial queue nor source display reveals AI decisions, score, reason, retention stratum or audit membership. The audit is sampled across the complete dual-excluded pool, not selected for apparent difficulty. Use a recorded seed and deterministic SHA256 ranking of seed plus record ID; use a separate seeded order for mixing. Preserve the private sampling manifest.
5. Before releasing the queue, check the source-verified starting trial registries and known primary/secondary benchmark reports against dual exclusion. These benchmark identifiers are not included in scoring prompts. If any benchmark is dual-excluded, both humans screen the full record set. This is a known-item safeguard, not an independent sensitivity estimate.
6. Audit decisions marked INCLUDE or UNCERTAIN receive full-source human adjudication. If an audited record is confirmed as an eligible analytical report, a relevant trial-derived source, or an eligible ongoing trial, both humans screen ALL remaining dual-excluded records. Keep all original scores and decisions. Do not quietly revise prompts or remove the missed record from the audit. Relevant contextual-only reports are documented separately; their loss prompts a documented coverage review.
7. Both humans independently assess full-source eligibility and all final exclusions from potentially eligible reports. Resolve disagreements through documented human adjudication. Link every secondary publication to its parent trial using source evidence. Retain ongoing studies separately.
8. A reviewer may use concise reason codes for obvious title/abstract exclusions, with optional free text. Full-source exclusions require an explicit source-grounded reason. AI-only exclusions are reported separately in the flow diagram and are never described as human exclusions.

The second human reviewer is additional to the lead reviewer, not a replacement for both roles. The number of queued tasks is an observed output, not a prespecified cap. If the reduced workflow is inadequate, expansion takes priority over the planned checking time.

Independent extraction remains distinct from checking a displayed AI answer: show the genuine source and blank numeric fields, lock the human's initial entry, and only then reveal the AI comparison. Highlighting the source is disclosed as attention guidance. Agreement from such guided extraction is not claimed to validate unaided literature extraction. Critical primary analytical inputs still require independent duplicate human verification. RoB 2 requires outcome-specific source assessment and signalling questions; a quick approval card does not replace it.

## 8. Multi-source data extraction

### 8.1 Trial characteristics
Extract:
- Numbers enrolled, randomised, treated and analysed.
- Intervention dose and dosing instructions.
- Follow-up duration.
- Population characteristics.
- HIV status and HIV PrEP use.
- Baseline STI risk.
- Adherence and cumulative antibiotic exposure.
- Frequency and anatomical sites of STI testing.
- Outcome definitions.
- Missing follow-up.
- Protocol amendments.
- Factorial co-interventions.

### 8.2 Clinical and microbiological outcomes
Extract:
- Participants experiencing gonorrhoea, chlamydia and syphilis.
- Total infection episodes.
- Recurrent infections.
- Person-time.
- Numbers of specimens obtained.
- Numbers of NAAT-positive specimens.
- Numbers successfully cultured.
- Numbers tested for antimicrobial susceptibility.
- Numbers with molecular resistance testing.
- Resistant and susceptible isolates.
- Resistance-associated mutations.
- Anatomical sites of testing.
- Resistance thresholds and definitions.
- Adverse events.
- Serious adverse events.
- Treatment discontinuation.

Preserve distinctions between participants, infection episodes, specimens, isolates and microbiological measurements.

### 8.3 Source evidence and human verification
Every numerical input must have:
- A unique extraction identifier.
- Trial and publication identifiers.
- Source URL or DOI.
- Page, table, figure or registry location.
- Original numerator and denominator.
- Units and follow-up period.
- Analysis population.
- A permitted screenshot or numerical evidence ribbon, where available.
- Human verification status.
- Reviewer identity and date.

All primary analytical inputs require human verification against the original source.

Where copyright or licensing restrictions prohibit screenshots, preserve precise source locations and independently verified numerical transcriptions.

Independent duplicate verification of critical inputs is required before final manuscript submission.

## 9. Multi-source forensic reconciliation
Compare data across:
- Interim publications.
- Final randomised-phase publications.
- Open-label extension reports.
- ClinicalTrials.gov results.
- Protocols.
- Statistical analysis plans.
- Supplementary material.
- Secondary molecular publications.
- Regulatory documentation, where available.

Particular attention will be given to the US DoxyPEP interim and final publications and the DOXYVAC phenotypic and molecular resistance analyses.

Classify every discrepancy as:
1. Different analysis populations.
2. Different follow-up periods.
3. Different treatment exposure definitions.
4. Different denominators.
5. Different endpoint definitions.
6. Different statistical estimands.
7. Changes in microbiological ascertainment.
8. Protocol or analysis amendments.
9. Apparent numerical or reporting errors.
10. Unresolved discrepancies.

Do not classify legitimate differences between interim and final reports as errors.

Use the final randomised-phase dataset preferentially for the principal analysis when it corresponds to the prespecified estimand.

Open-label extension results must not be combined with randomised comparisons without explicit justification.

# PART B — ABSOLUTE ANTIMICROBIAL RESISTANCE BURDEN

## 10. Primary clinical estimand
The primary estimand is the intention-to-treat difference in the cumulative risk of at least one tetracycline-resistant gonococcal infection over a common follow-up period.

Report absolute differences per 1,000 randomised participants.

Where participant-level information is unavailable, separately estimate the number of resistant infection episodes per 1,000 randomised participants or per 1,000 person-years.

Episode burden must not be described as participant-level risk.

The principal comparison concerns the effect of assignment to DoxyPEP on resistant infection burden, not the causal generation of new resistance mutations.

## 11. Partial identification analysis
For each randomised treatment arm define:
- N: number randomised.
- G: number of detected gonococcal infections.
- R: number confirmed resistant.
- S: number confirmed susceptible.
- U: number with unresolved resistance status.

Where classifications are mutually exclusive and complete among detected infections:

U = G − R − S.

Let p represent the unknown proportion resistant among infections with unresolved resistance status.

Estimated resistant infection burden per 1,000 randomised participants:

B(p) = 1,000 × (R + pU) / N.

The lower identification bound assumes p = 0.

The upper identification bound assumes p = 1.

Therefore:

Lower bound = 1,000 × R / N.

Upper bound = 1,000 × (R + U) / N.

Calculate these quantities separately for DoxyPEP and control arms.

The identification interval for the difference between treatment and control is:

Lower difference = lower treatment bound − upper control bound.

Upper difference = upper treatment bound − lower control bound.

If the entire identification interval is above zero, the available evidence supports increased resistant infection burden under the stated ascertainment assumptions.

If entirely below zero, it supports reduced burden.

If the interval includes zero, the direction of effect is not fully identified.

These bounds address unresolved resistance classification among detected infections. Additional uncertainty from missed infections or incomplete participant follow-up will be assessed separately.

## 12. MNAR tipping-point analysis
Allow the probability of resistance among unclassified infections to differ between treatment arms.

Define:
- p₁: resistance probability among unclassified DoxyPEP infections.
- p₀: resistance probability among unclassified control infections.

Evaluate both probabilities across their complete feasible range from zero to one.

Calculate:

Δ(p₁,p₀) = 1,000 × [(R₁ + p₁U₁)/N₁ − (R₀ + p₀U₀)/N₀].

Produce:
1. Two-dimensional tipping-point surfaces.
2. Zero-effect contours.
3. Clinically interpretable harm thresholds.
4. Absolute excess resistant infection estimates.
5. Regions supporting increased or decreased resistance burden.

Where U₁ is greater than zero, calculate the treatment-arm tipping point corresponding to each assumed control-arm resistance probability.

Distinguish mathematically possible assumptions from empirically plausible assumptions.

## 13. Pattern-mixture sensitivity modelling
For each arm, parameterise the difference between resistance among classified and unclassified infections using a log-odds sensitivity parameter.

Evaluate sensitivity across odds ratios of:

0.25, 0.5, 1, 2, 4 and 8.

Use wider ranges when justified.

Investigate differential missingness associated with:
- Treatment assignment.
- Anatomical site.
- Culture success.
- Symptoms.
- Study population.
- Follow-up period.
- Antibiotic exposure.

Use empirical molecular data to inform sensitivity parameter ranges where appropriate.

Do not assume resistance ascertainment is missing at random.

## 14. Phenotypic and molecular resistance integration
Analyse phenotypic resistance and molecular resistance markers separately.

Where overlapping measurements are available:
- Assess concordance.
- Estimate classification sensitivity and specificity with uncertainty.
- Investigate discordant results.
- Assess whether molecular testing meaningfully narrows identification regions.

Do not classify a molecular resistance marker as equivalent to phenotypic resistance without appropriate validation.

Avoid double counting specimens undergoing both testing methods.

Consider probabilistic classification or Bayesian latent-class models only when sufficient paired measurements and defensible assumptions exist.

## 15. Statistical uncertainty
Distinguish:
- Identification uncertainty caused by missing information.
- Sampling uncertainty caused by finite trial sizes.

For participant-level outcomes, use appropriate multinomial or binomial likelihoods for observed categories.

For recurrent infection episodes, account for within-participant dependence where information permits.

Use participant-level bootstrap methods when individual data are available.

Do not apply naive independent-isolate confidence intervals to clustered observations.

If aggregate reports do not permit valid uncertainty estimation, report identification bounds descriptively and explicitly state the limitation.

For synthesis across trials, combine compatible outcomes using prespecified weights or hierarchical models.

Compare alternative weighting and target-population definitions.

# PART C — ESTIMAND-STRATIFIED CLINICAL EFFICACY

## 16. Outcome harmonisation
Analyse separately:
1. Participant-level cumulative risk.
2. Quarterly participant-level risk.
3. Recurrent-event incidence rates.
4. Time to first infection.
5. Absolute infection-free survival.

Do not pool hazard ratios, risk ratios and incidence rate ratios merely because they are reported on a ratio scale.

Analyse composite outcomes separately when pathogen definitions differ.

Target approximately six-month and twelve-month follow-up where comparable data permit.

## 17. Bayesian evidence synthesis
Use outcome-specific Bayesian hierarchical models.

Initial candidate priors for log ratio treatment effects:
- Treatment effect: Normal(0, 1).
- Between-study standard deviation: Half-Normal(0, 0.5).

Assess narrower and wider heterogeneity priors.

Investigate empirical heterogeneity priors derived from relevant external meta-analytical evidence, if suitable.

Report:
- Posterior median effects.
- 95% credible intervals.
- Clinically interpretable posterior probabilities.
- Prior sensitivity.
- Posterior predictive diagnostics.
- Between-study uncertainty.

Use common-effect and REML-based random-effects analyses as transparent sensitivity comparisons.

Do not assume Bayesian models resolve heterogeneity or identification problems arising from very small numbers of studies.

Where fewer than two compatible independent trial estimates exist, do not produce a pooled meta-analysis.

Conventional efficacy synthesis will be a supporting analysis rather than the principal novelty claim.

# PART D — RECONSTRUCTED SURVIVAL AND TIME-VARYING EFFICACY

## 18. Kaplan–Meier reconstruction
Identify eligible published survival curves and accompanying numbers-at-risk tables.

Prioritise IPERGAY and ANRS DOXYVAC.

Extract:
- Survival probabilities.
- Event times represented by the curves.
- Numbers at risk.
- Reported event totals.
- Follow-up duration.
- Published hazard ratios.

Use `IPDfromKM` or another validated reconstruction approach.

Validate reconstructed data against the original curves and published estimates.

Repeat digitisation independently or perturb digitised points to assess reconstruction uncertainty.

Label reconstructed observations as pseudo-individual participant data.

Do not represent them as genuine individual participant data.

## 19. Restricted mean survival time
Estimate restricted mean infection-free survival time at common clinically relevant horizons supported by the data.

Report:
- Restricted mean survival time by arm.
- Absolute difference in infection-free days.
- Confidence or credible intervals.
- Sensitivity to the selected restriction horizon.
- Sensitivity to reconstruction uncertainty.

Do not extrapolate survival curves beyond adequately supported follow-up.

## 20. Non-proportional hazards
Where event counts permit, investigate:
- Schoenfeld residuals.
- Flexible parametric survival models.
- Piecewise proportional hazards models.
- Time-varying treatment coefficients.

Candidate periods include months 0–3, 3–6 and 6–12, conditional on adequate events and numbers at risk.

Avoid excessive model complexity or arbitrary data-driven change points.

Pathogen-specific analyses require pathogen-specific survival information.

Waning efficacy will not be interpreted as proof of resistance accumulation. Changes in adherence, sexual exposure, infection pressure, censoring and depletion of susceptible individuals will be considered alternative explanations.

# PART E — INDEPENDENT MOLECULAR AND RESISTOME REANALYSIS

## 21. Data sources
Retrieve and preserve:

**Public data and analytical code**
https://github.com/infectiousdisease-langelier-lab/doxy-PEP

**Sequencing repository**
https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1099775

**Original molecular study**
https://pmc.ncbi.nlm.nih.gov/articles/PMC11750720/

**Published antibiotic exposure threshold analysis**
https://pubmed.ncbi.nlm.nih.gov/41422940/

Identify additional related datasets through the two-source search and linked documents.

Record repository commit identifiers, accession numbers, file checksums, package versions and download dates.

Check licensing, access restrictions and ethical requirements before processing.

## 22. Data availability and feasibility audit
Before fitting new models, determine:
- Unique participants.
- Randomised treatment assignments.
- Baseline and follow-up samples.
- Paired DNA samples.
- Paired RNA samples.
- Sample-quality exclusions.
- Participant selection criteria.
- Antibiotic exposure variables.
- Other antibiotic use.
- Baseline clinical and behavioural characteristics.
- Resistance gene count matrices.
- Taxonomic count matrices.
- Spike-in measurements.
- Available normalisation factors.
- Missing covariates.
- Whether molecular datasets can be linked to relevant clinical outcomes.

Compare actual data availability with published descriptions.

Do not assume every reported variable is publicly accessible.

Stop analyses requiring unavailable variables.

## 23. Independent reproduction of original findings
Before undertaking new analyses:
1. Run the original published code.
2. Reproduce sample inclusion and exclusion criteria.
3. Reproduce the original tables and figures.
4. Reproduce reported antimicrobial resistance gene estimates.
5. Reproduce reported confidence intervals.
6. Document computational and numerical discrepancies.
7. Determine whether the published threshold is independently reproducible from available data.

Use the original software environment where possible.

Distinguish computational reproducibility from independent external validation.

## 24. Compositional invariance investigation
Investigate whether reported changes in tetracycline resistance gene expression are robust to different representations of molecular abundance.

Compare:
1. Original published relative abundance measures.
2. Centred log-ratio transformations.
3. Isometric log-ratio transformations.
4. Prespecified tetracycline-to-reference-gene balances.
5. Spike-in-normalised resistance gene mass or expression.
6. Paired within-participant changes.

Investigate alternative zero-handling approaches.

Use Aitchison distances for compositional beta-diversity analyses.

Apply permutation methods that respect the participant-level sampling and repeated-measures design.

Assess differences in dispersion before interpreting PERMANOVA results.

Where supported by the available count matrices, undertake:
- ANCOM-BC2.
- ALDEx2.
- Appropriate longitudinal mixed-effects models.
- Sensitivity analyses using alternative compositional methods.

Do not apply count-based methods to incompatible processed relative-abundance datasets.

Control false discovery rates within prespecified outcome families.

## 25. Spike-in-normalised analysis
Where ERCC or other spike-in normalisation information is available:

Compare relative tetracycline resistance gene abundance with spike-in-normalised abundance or expression.

Investigate whether observed changes remain detectable independently of compositional closure.

Assess:
- DNA resistance gene abundance.
- RNA resistance gene expression.
- RNA-to-DNA relationships, where appropriately matched.
- Changes within participants.
- Dependence on total microbial mass.
- Sensitivity to sample-quality criteria.

Do not describe spike-in-normalised measurements as absolute biological concentration per gram of stool unless supported by the calibration and sample-processing information.

## 26. Selection bias and confounding
Explicitly investigate preferential selection of participants with higher doxycycline exposure and exclusions resulting from sequencing quality.

Compare available baseline characteristics of selected and non-selected participants, where possible.

Evaluate:
- Complete-case analysis.
- Paired-sample analysis.
- Covariate-adjusted regression.
- Inverse probability weighting, where selection probabilities can be estimated.
- Sensitivity analyses for unmeasured selection bias.

Do not assume that molecular substudy inclusion preserves the balance achieved by randomisation.

Distinguish:
- Effects of randomised DoxyPEP assignment.
- Associations with actual cumulative doxycycline exposure.
- Changes within selected participants.

Cumulative dose is not itself randomised.

Dose–response estimates will therefore be interpreted primarily as associational.

# PART F — ANTIBIOTIC EXPOSURE THRESHOLD INVESTIGATION

## 27. Primary molecular estimand
The principal molecular estimand is the relationship between cumulative doxycycline exposure over the defined follow-up interval and a prespecified tetracycline resistance gene expression outcome.

The exact outcome scale and normalisation method will be fixed after inspecting the data dictionary and original analysis specification, but before fitting alternative models.

Spike-in-normalised expression will be prioritised if sufficiently complete and analytically suitable.

The original published proportional expression outcome will be retained for direct reproducibility assessment.

## 28. Reproduction of published breakpoint
Attempt to reproduce the previously reported threshold of approximately 64.68 cumulative doses.

Document:
- Original statistical model.
- Outcome definition.
- Exposure definition.
- Sample size.
- Participant selection.
- Covariate adjustment.
- Handling of repeated observations.
- Method used to estimate breakpoint uncertainty.

Assess whether the reported confidence interval is reproducible.

A narrow confidence interval is not itself evidence of methodological error.

## 29. Competing statistical models
Fit the following candidate models to compatible data:

### Model 0: No exposure association
Intercept-only or covariate-adjusted model without cumulative doxycycline exposure.

### Model 1: Linear exposure association
A continuous linear dose–response relationship on the appropriate outcome scale.

### Model 2: Published fixed breakpoint
A segmented model using the previously reported 64.68-dose breakpoint.

This is a retrospective reproducibility benchmark, not independent validation.

### Model 3: Estimated segmented regression
A continuous segmented model with an estimated breakpoint.

### Model 4: Restricted cubic spline
A flexible continuous dose–response model with a small prespecified number of knots.

### Model 5: Penalised generalised additive model
A smooth nonlinear exposure–response model with complexity controlled by penalisation.

### Model 6: Bayesian change-point model
A hierarchical model incorporating uncertainty in breakpoint location and slope changes.

### Model 7: Gaussian process regression
An exploratory smooth nonlinear model, conditional on sufficient data and acceptable predictive diagnostics.

Avoid extrapolation beyond observed cumulative antibiotic exposure.

Restrict candidate breakpoint locations to regions with adequate participant support on either side.

Prespecify model families and complexity limits before examining comparative results.

## 30. Participant-grouped predictive validation
Use repeated participant-grouped cross-validation.

All observations from the same participant must remain within the same fold.

Where sample size permits:
- Five-fold outer cross-validation.
- Repeated splits.
- Inner cross-validation for tuning and model selection.

Estimate breakpoints, spline parameters, transformations, feature selection and other data-dependent quantities exclusively within training folds.

Evaluate predictions in held-out participants.

The previously published fixed breakpoint was derived from the same underlying dataset; its apparent performance cannot be considered unbiased external validation.

Compare models using suitable predictive metrics, including:
- Held-out predictive log-likelihood.
- Root mean squared error.
- Mean absolute error.
- Calibration.
- Prediction interval coverage.

Use simpler models when predictive performance is comparable.

## 31. Breakpoint uncertainty
Estimate breakpoint uncertainty using:
- Participant-level bootstrap.
- Profile likelihood.
- Bayesian posterior distributions.
- Sensitivity to influential observations.
- Leave-one-participant-out analyses.

Use at least 2,000 bootstrap replications initially, increasing as necessary for stable uncertainty estimates.

Record failed or non-convergent fits.

Do not rely exclusively on conventional Wald confidence intervals for estimated change points.

If no stable breakpoint is identified, report the absence of reliable threshold identification.

## 32. Simulation-based validation
Develop simulations reflecting the actual dataset's approximate:
- Participant count.
- Exposure distribution.
- Repeated observations.
- Outcome distribution.
- Missingness.
- Compositional constraints.
- Measurement error.

Simulate:
1. No exposure association.
2. Linear dose–response.
3. Smooth nonlinear dose–response without a threshold.
4. Genuine continuous segmented relationships.
5. Abrupt discontinuities.
6. Influential observations.
7. Exposure measurement error.
8. Differential participant selection.

Evaluate:
- False threshold detection.
- Breakpoint bias.
- Confidence interval coverage.
- Prediction accuracy.
- Model selection stability.

Use at least 1,000 simulation replicates per principal scenario where computationally feasible.

Report Monte Carlo uncertainty.

A threshold will be considered credible only if supported by reproducibility, predictive comparison, stability analyses and simulation-calibrated uncertainty.

Independent biological validation will require an external dataset.

# PART G — NET ANTIBIOTIC EXPOSURE AND BENEFIT–HARM MODELLING

## 33. Antibiotic exposure accounting
Estimate, where available:
- Doxycycline prophylactic doses.
- Therapeutic doxycycline doses.
- Ceftriaxone administrations.
- Other therapeutic antibiotic use.
- Antibiotic treatment courses avoided.
- Antibiotic days.
- Defined daily doses.

Avoid treating prescriptions, administrations, treatment courses and doses as interchangeable.

## 34. Randomised and observational evidence
Use randomised treatment-effect evidence preferentially for causal estimates.

Relevant observational antibiotic utilisation studies may inform separately labelled scenarios.

Do not directly combine observational antibiotic prescription ratios with randomised clinical effects as though they share the same estimand and causal interpretation.

Investigate confounding and population differences affecting transportability.

## 35. Bayesian scenario modelling
Where data permit, estimate per 1,000 individuals over a common follow-up period:
- STIs prevented.
- Additional or avoided resistant infections.
- Additional doxycycline exposure.
- Potentially avoided ceftriaxone exposure.
- Other antibiotic exposure.
- Adverse events.

Propagate uncertainty through Monte Carlo or posterior simulation.

Evaluate alternative:
- Baseline STI risks.
- Resistance prevalence.
- Adherence levels.
- Antibiotic treatment practices.
- Missing resistance assumptions.

Present antibiotic classes and clinical outcomes separately.

Do not assign a universal common value to tetracycline and ceftriaxone exposure without explicitly justified preference or stewardship weights.

Consider preference-sensitive decision frontiers rather than a single unsupported net benefit score.

# PART H — QUALITY ASSURANCE AND REPRODUCIBILITY

## 36. Risk of bias
Use Cochrane RoB 2 for relevant randomised clinical outcomes.

Specifically assess:
- Randomisation integrity.
- Deviations from intended interventions.
- Missing outcome data.
- Outcome measurement.
- Selective reporting.

Conduct additional assessments for:
- Post-randomisation selection.
- Incomplete resistance ascertainment.
- Culture-related selection.
- Molecular substudy selection.
- Dose–response confounding.
- Missing sequencing data.
- Selective analytical reporting.

Use GRADE for principal clinical outcomes where appropriate.

## 37. Multiplicity and analytical prioritisation
The two principal research questions are:
1. Absolute resistant gonococcal infection burden.
2. Reproducibility of the reported antibiotic exposure threshold.

All other analyses are secondary or exploratory.

Prespecify molecular outcome families and false discovery rate procedures.

Report unsuccessful, non-significant and unstable results.

Do not select analytical methods according to whether they produce statistically significant findings.

Persistent homology, high-dimensional microbial networks and complex latent factor models are excluded from this protocol because their expected scientific contribution does not justify the additional modelling uncertainty in the available small molecular dataset.

## 38. Search contribution analysis

Compare PubMed-only discovery, ClinicalTrials.gov-only discovery, and their union. Track unique candidate and eligible trials, distinct secondary reports, numerical outcomes, resistance/molecular data and human time contributed by each source. Count AACT-derived records as ClinicalTrials.gov records. Preserve separate discovery routes for duplicates, and separate trial-level from report-level counts.

Only after human adjudication may eligible yields and changes to principal conclusions be calculated. The adjudicated union is an operational reference for this review, not a comprehensive external gold standard. Comparisons with CENTRAL, Embase or a full multi-source strategy are removed. No general conclusion about abbreviated-search sensitivity will be drawn.

## 39. Human-plus-AI methodological evaluation

Preserve the two initial AI passes and both initial human decisions before adjudication. Record screening agreement, adjudicated disagreements, audit yield, false-negative findings in the audit, numerical transcription/denominator/unit errors, incorrect source attribution and linkage, corrections, and actual active checking time. Report human work separately from model latency and elapsed project time.

The adjudicated retained queue is an enriched subset. It cannot estimate whole-search sensitivity or specificity. The random excluded-record audit may estimate the prevalence of missed eligible records in that stratum with appropriate finite-population/binomial uncertainty and explicit small-sample limitations. An audit of 50 with no observed misses does not prove zero misses or 99% sensitivity. Use whole-search sensitivity/specificity only if an independently adjudicated human reference is obtained for the entire set; otherwise report conditional agreement and audit results with their denominators. ClinicalTrials.gov performance is reported separately from publication screening.

Report agreement for screening, independently entered source values and outcome-specific RoB judgements before showing AI answers. After-reveal corrections are verification actions, not independent agreement observations. Report paired comparison counts, missing/abstaining responses and clustered uncertainty where supportable. Guided screenshot extraction measures performance within this workflow, not external validation.

Use an initial working pilot of 30 human screening tasks and 10 available data cards to measure active time; these are real tasks, not duplicated work. If fewer data cards exist, report the available count. Include adjudication, full-text reading and source preparation separately. Do not promise a fixed human time saving from previous GLP-1 performance or from interface minimum timers.

## 40. Statistical software
Use R packages appropriate to the available data, potentially including:

| Purpose | Packages |
|---|---|
| Meta-analysis | `metafor`, `meta` |
| Bayesian synthesis | `bayesmeta`, `brms` |
| Survival reconstruction | `IPDfromKM` |
| Survival analysis | `survival`, `flexsurv`, `survRM2` |
| Dose–response modelling | `segmented`, `mgcv`, `splines` |
| Compositional analysis | `compositions`, `ALDEx2`, `ANCOMBC` |
| Microbiome analysis | `vegan`, `phyloseq` |
| Cross-validation | `rsample`, `loo` |
| Reproducibility | `renv`, `targets`, `testthat` |

Verify package availability, versions and appropriateness before implementation.

## 41. Repository structure
```
synthesis-doxypep/
  protocol/
  search/
    strategies/
    original_exports/
    deduplication/
  screening/
    ai_decisions/
    human_decisions/
    adjudication/
  sources/
    manifest/
    registry/
    publications/
    supplementary/
  extraction/
    raw/
    reconciled/
    verified/
    screenshot_manifest/
  data/
    clinical/
    microbiome/
    resistome/
  R/
    01_import.R
    02_screening.R
    03_reconciliation.R
    04_data_validation.R
    05_amr_bounds.R
    06_mnar_tipping_points.R
    07_bayesian_synthesis.R
    08_survival_reconstruction.R
    09_rmst.R
    10_microbiome_reproduction.R
    11_compositional_analysis.R
    12_spikein_analysis.R
    13_threshold_reproduction.R
    14_model_comparison.R
    15_cross_validation.R
    16_simulations.R
    17_antibiotic_exposure.R
    18_workflow_evaluation.R
  tests/
  results/
  figures/
  tables/
  manuscripts/
  renv.lock
  README.md
```

Maintain immutable copies of original data.

Use fixed random seeds, documented environments and automated tests.

Validate denominators, treatment direction, effect transformations, confidence intervals and trial-report linkage.

Do not release restricted source documents or identifiable participant information.

## 42. Timestamped protocol and reporting

Publish this protocol and amendment history in a dedicated public GitHub repository. Record the exact commit SHA, its UTC timestamp and a version tag; cite the commit permalink in manuscripts. Later amendments receive new commits and dated reasons; do not rewrite published protocol history. A GitHub timestamp is public versioned protocol documentation, not PROSPERO registration, an OSF registration or an independently immutable registry record.

The user selected GitHub instead of PROSPERO/OSF on 8 December 2026. Version 2.0 is retained as historical text. Version 2.2 controls screening and human verification; the two-source discovery scope introduced in version 2.1 remains in force. Protocol publishing alone is authorised; source datasets, reviewer responses and unpublished analyses remain local.

### Prior knowledge and work before the GitHub timestamp

The authors/assistant knew the published DoxyPEP efficacy and resistance concerns, the supplied molecular study, and the reported 64.68-dose threshold before this protocol. Before publication of v2.1, the assistant had located the Synthesis Search/Screening and GLP-1 workflows; run the protocol PubMed search and supplementary queries and the ClinicalTrials.gov drug/name searches; downloaded four benchmark registry records and a pinned public molecular repository; inspected the molecular schema, sample counts, original code and Figure 4 source workbook; and browsed selected publications and methods guidance. An Ovid access check occurred, but no Ovid search was submitted. No human screening, extraction or RoB judgements had been recorded. No new breakpoint, treatment-effect model or AMR burden estimate had been fitted at preparation of v2.1.

These activities are disclosed feasibility work. The investigation of a known published threshold is targeted computational reproduction and secondary reanalysis, not a hypothesis-naive discovery or external validation. If further work occurs before the actual GitHub commit, update this disclosure before publication.

Prespecify the primary molecular outcome scale, analytic population, exposure definition, zero handling and candidate-model complexity in a dated amendment after data-dictionary/methods inspection but before alternative fitting. Until those choices are fixed and source definitions checked, alternative threshold models remain conditional. Analyses lacking adequate data, dependence information or human verification are withheld or labelled pending.

Report according to PRISMA 2020 and PRISMA-S as applicable, describing the deliberate two-source search and deviations. Reporting-guideline use is not certification of comprehensive searching or Cochrane Review status.

# PART I — DELIVERABLES AND PUBLICATION STRATEGY

### Version 2.2 timing disclosure — 8 December 2026

This fast-screening amendment was chosen after examining Synthesis Search, Synthesis Screener and the GLP-1 fast-screening amendment and interface. The archived discovery set contains 2,407 PubMed records and 497 ClinicalTrials.gov records (2,904 total). These are retrieval counts, not eligible-study counts. Before this amendment, no full AI screening pass or human response had been recorded. The four original molecular Figure 4 correlations had been computationally checked against the displayed source; no later exposure-threshold model had been reproduced. The earlier workload projection was planning only; the actual reduced queue and measured human time were unknown. Prompt hashes and versioned publication precede model screening. This amendment does not retrospectively make earlier feasibility work prospective.

## 43. Planned figures, conditional on feasible analyses
1. PRISMA flow diagram.
2. Trial-to-publication evidence network.
3. Multi-source data availability matrix.
4. Absolute resistant infection identification bounds.
5. MNAR tipping-point heatmaps for each eligible trial.
6. Phenotypic versus molecular resistance ascertainment.
7. Estimand-stratified forest plots.
8. Reconstructed survival curves.
9. Restricted mean infection-free survival differences.
10. Time-varying treatment effects.
11. Relative versus spike-in-normalised resistance gene expression.
12. Competing exposure–response curves.
13. Bootstrap breakpoint distributions.
14. Cross-validated model performance.
15. Simulation-based threshold false-positive rates.
16. Antibiotic exposure trade-off plots.
17. Multi-source discrepancy visualisations.
18. Human-plus-AI verification performance.

## 44. Proposed manuscript 1
**Does Doxycycline Post-exposure Prophylaxis Increase the Absolute Burden of Antimicrobial-Resistant Gonorrhoea? A Multi-source Systematic Review and Partial Identification Analysis**

Principal contribution:

Unconditional resistance burden, missing-data identification bounds and MNAR tipping-point analysis.

Supporting contributions:

Bayesian estimand-stratified synthesis, reconstructed survival, antibiotic utilisation scenarios and multi-source forensic reconciliation.

## 45. Proposed manuscript 2
**Is There a Reproducible Doxycycline Exposure Threshold for Gut Antimicrobial Resistance? A Compositional and Predictive Reanalysis of Randomised Trial Molecular Data**

Principal contribution:

Independent reproduction and statistical stress-testing of the published antibiotic exposure threshold.

Supporting contributions:

Compositional invariance, spike-in-normalised expression, paired analyses, selection-bias assessment, predictive model comparison and simulation-based uncertainty calibration.

The final publication structure will depend on whether each investigation establishes a sufficiently distinct scientific contribution.

## 46. Mandatory execution safeguards
For every analysis assign one of the following statuses:
- COMPLETED AND VERIFIED.
- COMPLETED — HUMAN VERIFICATION PENDING.
- CONDITIONAL ON ADDITIONAL DATA.
- INSUFFICIENT INFORMATION.
- FAILED STATISTICAL VALIDATION.
- NOT SCIENTIFICALLY JUSTIFIED.

Do not fabricate data, source screenshots, verification decisions, missing variables or statistical results.

Do not produce pooled estimates from incompatible endpoints.

Do not conceal failed analyses.

Do not claim that increased resistance proportions establish increased absolute resistance burden.

Do not claim that an internally reproduced breakpoint has been externally validated.

Scientific validity takes precedence over statistical sophistication, computational speed and publication ambitions.

## Recommended execution sequence

| Stage | Planning estimate |
|---|---|
| Two-source search and limited novelty assessment | 1–2h |
| Multi-source extraction and human screenshot checks | 3–5h |
| AMR bounds and tipping-point surfaces | 2–3h |
| Reproduction of molecular and threshold analyses | 2–4h |
| Advanced compositional and threshold stress-testing | 3–6h |
| Bayesian synthesis, RMST and antibiotic modelling | 3–5h |
| Simulations, manuscript and quality assurance | 3–6h |
| Initial research version | 17–31 hours |

Optimistic AI-assisted planning estimate, not measured performance. Data availability, statistical debugging and independent verification could substantially increase the workload.

## Instructions to give your coding agent
Execute SYNTHESIS–DOXYPEP protocol version 2.2 using R and a fully reproducible repository.

Start with PubMed and ClinicalTrials.gov/AACT retrieval, a coverage-limited novelty assessment and an actual data availability audit. Prioritise the absolute antimicrobial resistance burden analysis and the independent molecular threshold investigation.

Use PubMed and ClinicalTrials.gov/AACT discovery, then the linked open-access publications, supplements, protocols and prespecified molecular repositories. Link every extracted numerical data point to its original evidence.

Generate an interactive HTML human verification interface with genuine source screenshots, highlighted numerical values, connecting lines between source and extracted data, and approval or correction controls.

Automate routine coding, extraction, calculations, simulations, figures and documentation. Reserve human involvement for eligibility adjudication, source verification, methodological decisions and scientific interpretation.

Prepare all feasible analyses, including negative findings. Do not invent missing data or force statistical models onto unsuitable datasets.

Make the entire workflow reproducible through R scripts, automated tests, version-controlled datasets and a documented source manifest.

The intended standard is submission to a leading infectious disease or research methodology journal, not merely completion of a conventional meta-analysis.

For the meeting with Nigel, prioritise the actual AMR tipping-point figures and the independent threshold reproduction.

The main outstanding uncertainties are the precise availability of resistance denominators, molecular exposure variables and suitable survival curves. The protocol deliberately requires those to be established before committing to the corresponding analyses.
