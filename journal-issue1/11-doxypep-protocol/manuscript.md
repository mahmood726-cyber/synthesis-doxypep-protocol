# Resistant gonorrhoea and doxycycline exposure thresholds under post-exposure prophylaxis: a late-reported protocol for a systematic review and reanalysis

**Article type:** Study protocol (late-reported; see section 1)

**Authors:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order. The public protocol names no authors. A second human reviewer is required by the methods and is not yet named. Because the author is also an editor of the target journal, see Competing interests for the recommended authorship position.]

**Affiliations:** [OWNER TO CONFIRM: affiliations. Other drafts by this author list Royal Free Hospital, London, United Kingdom, and Tahir Heart Institute, Rabwah, Pakistan.]

**ORCID:** [OWNER TO CONFIRM: 0000-0001-9107-3704 or 0009-0003-7781-4478]

**Correspondence:** [OWNER TO CONFIRM: corresponding author and e-mail address]

**Keywords:** Doxycycline; Post-Exposure Prophylaxis; Sexually Transmitted Diseases, Bacterial; Gonorrhea; Drug Resistance, Bacterial; Gastrointestinal Microbiome; Systematic Reviews as Topic

**Protocol version:** public version 2.2 with amendment 2.3, both dated 8 December 2026 (a further dated amendment, proposed in section 4.5 and Table 3, has not been made). **Registration:** not registered in PROSPERO or OSF. **Status checked against project records:** 10 December 2026 [OWNER TO CONFIRM: re-check on the day of submission].

## Abstract

**Plain-language summary:** People may take the antibiotic doxycycline after sex to prevent bacterial sexually transmitted infections. This protocol asks whether that changes the number of antibiotic-resistant gonorrhoea infections, and whether gut resistance genes rise sharply above a certain dose. Most of the planned work is not yet done.

**Background:** Doxycycline post-exposure prophylaxis (DoxyPEP) lowered bacterial sexually transmitted infections in trials in men who have sex with men and transgender women, but not in a trial in cisgender women in Kenya. Resistance is usually reported as a proportion among testable isolates, which cannot show whether resistant infections per person assigned to DoxyPEP rise or fall. A cumulative-dose threshold for gut resistance genes has also been reported.

**Objectives:** (1) To bound the difference in tetracycline-resistant gonococcal infection burden between people randomised to DoxyPEP and to no DoxyPEP. (2) To test whether available molecular data support a reproducible dose threshold.

**Methods:** Systematic review of randomised trials found in PubMed and ClinicalTrials.gov only. Two AI scoring passes screen each record; two human reviewers screen all records either pass retains, plus 50 random AI exclusions. Critical numbers are extracted in duplicate. Resistant-infection burden is bounded by assigning none or all unclassified infections as resistant, with tipping-point analysis. The molecular question starts from reproducing the published target, then compares dose-response models by cross-validation and simulation.

**Status (10 December 2026):** This is not a prospective protocol. Searches (2,904 records) preceded the first public version, AI screening is complete (315 records queued), and exploratory molecular and episode-level results are known to the investigator, so planned analyses are not blind to them. No human has screened, extracted or verified anything. Under any-resistance definitions, in which all isolates in two trials were resistant, "direction not identified" is an expected outcome for the primary estimand, not only a possibility.

**Limitations:** Two sources; 2,639 records excluded by AI without human review; one model for both passes; several analysis choices still open; the threshold analysis reanalyses one trial's data.

**Registration, funding, competing interests:** not registered; funding [OWNER TO CONFIRM]; the author is an editor of the journal (Declarations).

## 1. Status of the work and what was already known

Readers should weigh every "prespecified" statement below against the timing in Table 2, Figure 1 and Figure 2. Times are from the public repository history and from the author's local working log, checked on 10 December 2026.

- **Before the first public protocol.** The investigator and the AI assistant already knew the published efficacy and resistance results of the main trials, the published molecular study [1] and the reported threshold of 64.68 doses [2]. The molecular data had been downloaded and both searches had been run (Table 2).
- **Version 2.2** introduced AI-assisted fast screening and was published before AI screening began. By then the four exposure correlations in the original study's Figure 4 had been recomputed and matched the printed values [1].
- **Amendment 2.3** was made while AI screening was running. It added retention of records linked to a retained record by a registry's own results or derived-publication reference. The human queue was frozen the same evening.
- **Exploratory analyses after amendment 2.3** were specified and run in unpublished local work the same night, to support an internal discussion. No human has verified them, and they are not results of this review. They are summarised only so that readers know what the investigator has seen.

  - Molecular: in 60 participants with month-6 RNA data (10 above 64.68 doses), cumulative dose correlated with tetracycline resistance gene expression (Spearman rho 0.35 for the spike-in normalised measure and 0.52 for the percentage measure). On the normalised scale chosen for that exercise, a straight line had a lower cross-validated error than a hinge fixed at 64.68 doses (root mean squared error 0.87 and 0.93); on the percentage scale an estimated hinge had the lowest error. On the normalised scale an intercept-only model (no association) also had a lower error than the fixed hinge (0.89 against 0.93) and was close to the straight line (0.87), so the cross-validated difference between a linear and a null model is small. Each figure is the mean over 20 repeats of participant-grouped cross-validation; the range across repeats was 0.85 to 0.91 for the line, 0.88 to 0.93 for the intercept-only model and 0.86 to 0.98 for the fixed hinge, so the repeats overlap. These are exploratory, post hoc comparisons. The outcome scale was chosen after descriptive inspection of the data. This was not a reproduction of the published threshold analysis (see below).
  - Clinical: using published episode counts from the DOXYVAC modified intention-to-treat population (28 culture-positive and 175 total gonorrhoea episodes among 362 participants on DoxyPEP; 38 and 137 among 183 on no PEP), and assuming without verification that every culture-positive episode was tetracycline resistant, the difference (DoxyPEP minus no PEP) was bounded between -671 and +276 resistant episodes per 1,000 participants over unequal, variable observed follow-up. With no episode assumed resistant the bounds were -749 to +483. The direction was not identified. This is an episode count, not the primary estimand, and the assumption is partly unreconciled: the primary report states that 78 gonorrhoea cultures were assessed for tetracycline resistance, whereas the table counts 66 culture-positive episodes in these two arms (28 plus 38).
- **Threshold paper full text (9 December 2026).** The full text and two supplementary tables of the threshold paper [2] show that the 64.68-dose estimate is a segmented-model result for deoxyribonucleic acid (DNA) abundance of all antimicrobial resistance gene classes, log(1+dpm) scale, with day 0 and month 6 samples combined from 89 participants; the tetracycline-class segmented estimate is 47.65 doses, and the Bayesian estimates are 121.72 (all classes) and 122.23 (tetracycline class). The reported intervals are labelled as bootstrap-replicate means in that paper's Table 1; analysis code and individual bootstrap draws were not supplied. The exploratory month-6 RNA analysis above therefore addresses a different target (RNA, one visit, 60 participants) and cannot confirm or refute the published DNA estimate. This protocol accordingly makes reproduction of the published DNA target the first molecular step (section 4.7).
- **Re-running.** The exploratory molecular scripts were re-run on a copy of the inputs under R 4.6.0 and reproduced every reported element (sample sizes, arm counts, correlations, cross-validation errors, simulation results). The episode bounds were recomputed independently in Python. The committed result files and a check script that recomputes the numbers of this section from them (28 checks, 0 mismatches on 22 December 2026) are supplied with the submission. None of this is human verification of the source numbers. No human screening, extraction or risk-of-bias response had been recorded at the last check; the review's integrity record shows zero human responses [OWNER TO CONFIRM: state again at the date of submission].

![Workflow diagram. Completed steps: 2,407 PubMed and 497 ClinicalTrials.gov records, dual AI scoring of 2,904 records, 265 retained and 2,639 excluded, and a frozen human queue of 315. Not completed: human screening, extraction, risk of bias, the clinical analysis and the threshold analysis; exploratory runs are noted.](figures/figure1_workflow_status.png)

**Figure 1.** Review workflow and how far it had progressed when this article was written. Solid shaded boxes are completed steps; in dashed white boxes the planned step has not been completed. Counts are records, not studies; no study has been judged eligible. RoB 2: revised Cochrane risk-of-bias tool for randomised trials.

![Timeline for 8 and 9 December 2026 in UTC: data download 14:00, searches 14:14 and 14:18, protocol first public 14:19, version 2.2 at 16:50, AI screening 16:52 to 17:20, amendment 2.3 at 17:15, queue frozen 17:21, exploratory specification 23:19, exploratory analyses 23:25, threshold paper full text imported on 9 December at 15:27.](figures/figure2_timeline.png)

**Figure 2.** Order of research activities and public protocol versions (UTC). Squares are public protocol versions; circles are research activities. The searches preceded the first public protocol.

## 2. Background

Randomised trials have compared DoxyPEP with no prophylaxis in the ANRS IPERGAY substudy [3], the US DoxyPEP trial [4, 5], the dPEP Kenya trial [6] and the ANRS 174 DOXYVAC trial [7]. In IPERGAY, DOXYVAC and DoxyPEP the incidence of the trials' bacterial infection outcomes was lower with DoxyPEP; in dPEP Kenya it was not significantly lower (relative risk 0.88, 95% CI 0.60 to 1.29), and hair testing in a sample showed doxycycline in 29.0% of samples [3-7]. US guidance recommends offering DoxyPEP to men who have sex with men and transgender women with a recent bacterial STI [8], and a WHO guideline published in 2026 recommends that it may be offered as part of a sexual health package while emphasising resistance monitoring [9].

Antimicrobial resistance (AMR) is the main concern. Published comparisons include tetracycline resistance among culture-available participants in the US trial [4, 5] and high-level tetracycline resistance among gonococcal isolates in DOXYVAC [10]. A proportion among tested isolates is conditional on infection and successful testing, both of which happen after randomisation. A rise in that proportion does not by itself show a rise in the number of resistant infections. The definition of resistance matters greatly here: all 78 gonococcal isolates tested in the DOXYVAC substudy were tetracycline resistant, with the difference between arms in high-level (tetM-mediated) resistance (35.5% versus 12.5%, P = 0.043) [10], and all gonococcal isolates in dPEP Kenya were doxycycline resistant [6]. The same DOXYVAC substudy reported that all isolates were susceptible to ceftriaxone and cefixime, but that isolates with decreased susceptibility to cefixime linked to the mosaic penA34.007 allele were more frequent with DoxyPEP than without (32.3% versus 10.0%, P = 0.033) [10] (the abstract-level wording does not say how "susceptible" and "decreased susceptibility" are reconciled, for example a minimum inhibitory concentration category versus a raised value within the susceptible range; this has not been checked against the full text [OWNER TO CONFIRM]). Cephalosporin susceptibility is therefore a second resistance concern and is planned as a secondary outcome (section 3).

Earlier systematic reviews have pooled efficacy, one also using trial sequential analysis, and one updated review combined randomised and non-randomised studies of doxycycline pre- and post-exposure prophylaxis [11-14]. Reviews of resistance have also appeared: a meta-analysis of tetracycline prophylaxis trials found a non-significant increase in tetracycline-resistant gonorrhoea [15], a review of studies to 2023 judged the evidence on doxycycline prophylaxis and resistance low to very low in quality [16], a systematic review estimated country-level proportions of tetracycline-resistant gonococcal isolates from surveillance studies [17], and a narrative review has summarised resistance and microbiome effects [18]. A transmission model has examined gonorrhoea burden and resistance together [19], so this project does not claim to be the first to consider absolute burden. Its intended distinction is partial identification from randomised trial counts. A change-point analysis of the US trial's molecular data reported a resistome threshold of 64.68 doses over six months (95% confidence interval [CI] 64.06 to 65.30) [2]; the target of that analysis is described in section 1.

The novelty search was a PubMed-only check repeated on 10 December 2026 (query listed in CHECKS.md, supplied with the submission) and read at the level of titles and abstracts. It identified no review that synthesises randomised-arm absolute burden of resistant gonococcal infection, but it is not exhaustive.

## 3. Objectives

**Primary clinical question.** Does assignment to DoxyPEP increase the absolute burden of tetracycline-resistant gonococcal infection among randomised participants?

**Primary molecular question.** Does the available molecular evidence support a reproducible nonlinear or abrupt threshold in the relation between cumulative doxycycline exposure and tetracycline resistance gene abundance or expression?

**Secondary questions** concern cephalosporin (ceftriaxone and cefixime) susceptibility among gonococcal isolates, including mosaic penA alleles, reported by randomised arm where trials give it; sensitivity to missing microbiological testing; whether molecular testing of nucleic acid amplification test (NAAT) positive samples narrows uncertainty; change in efficacy over time; restricted mean infection-free survival; net antibiotic exposure; consistency across molecular normalisation methods; discrepancies between registry records and publications; what ClinicalTrials.gov adds to PubMed; and the workload and accuracy of human-verified AI-assisted review.

## 4. Methods

Reporting follows PRISMA-P 2015 for this protocol [20, 21]; the completed checklist is supplied with this submission. The completed review will follow PRISMA 2020 and PRISMA-S [22, 23].

### 4.1 Eligibility criteria

| Component | Criterion |
|---|---|
| Population | People at risk of bacterial STIs, any location, sex, gender or HIV status |
| Intervention | Doxycycline taken after sexual exposure to prevent STIs |
| Comparator | No DoxyPEP, placebo or standard care |
| Design | Randomised controlled trials, including open-label and factorial designs; secondary clinical, microbiological, molecular, adherence and safety reports from them |
| Publication status | Any, including preprints, conference abstracts and registry results |
| Language and dates | No restriction |
| Excluded | Non-randomised studies from causal effect estimates (they may inform labelled contextual scenarios); daily pre-exposure doxycycline unless a post-exposure comparison is separable |

**Table 1.** Eligibility criteria. Ongoing trials without results are recorded but do not contribute estimates. STI: sexually transmitted infection; HIV: human immunodeficiency virus.

### 4.2 Information sources and search

PubMed and ClinicalTrials.gov were searched from inception without language or publication-type limits. Embase, CENTRAL, Web of Science, Scopus, other registries, preprint servers and conference databases are not searched. The review therefore cannot estimate how many eligible reports these two sources miss. Aggregate Analysis of ClinicalTrials.gov (AACT) is allowed by the protocol as another route to the same registry; it was not used.

The PubMed query run on 8 December 2026 was:

```
("Doxycycline"[Mesh] OR doxycyclin*[tiab] OR doxypep[tiab] OR "doxy-PEP"[tiab]
 OR "doxy PEP"[tiab] OR doxyvac[tiab])
AND ("Sexually Transmitted Diseases"[Mesh] OR "Post-Exposure Prophylaxis"[Mesh]
 OR "sexually transmitted"[tiab] OR STI[tiab] OR STIs[tiab] OR gonorrh*[tiab]
 OR chlamyd*[tiab] OR syphili*[tiab] OR "Mycoplasma genitalium"[tiab]
 OR postexposure[tiab] OR "post-exposure"[tiab] OR "post exposure"[tiab])
```

It returned 2,393 records (a PubMed re-run on 8 December returned the same 2,393 identifiers); with supplementary queries on trial names, registration numbers, investigators and data accessions, PubMed contributed 2,407. ClinicalTrials.gov was searched with the intervention term `doxycycline` (489 records, with no design or condition filter) and the free-text terms `DoxyPEP`, `doxy-PEP`, `DOXYVAC` and `IPERGAY`, giving 497 records. A final update search will be run before analysis [OWNER TO CONFIRM: the public protocol says "to the final search date" but sets no date; propose a date before extraction starts]. Records published after 8 December 2026 and trials registered later are not in the screened set.

Four registrations serve as known-item checks, not as a closed list of eligible trials: NCT01473472 (the parent IPERGAY registration, titled as an on-demand HIV pre-exposure prophylaxis trial; its enrolment is not the denominator of the doxycycline substudy), NCT03980223 (US DoxyPEP), NCT04597424 (DOXYVAC) and NCT04050540 (dPEP Kenya). On 10 December 2026 all four identifiers resolved on ClinicalTrials.gov with status completed, and the three later registrations show actual start dates of 26 November 2019, 19 January 2021 and 5 February 2020 respectively.

Open-access full texts, supplements, protocols, analysis plans and public repositories linked from found records are used as source documents. Contacting authors or buying access needs a separate decision. Publisher full texts of the clinical trial reports could not be retrieved automatically for some records (an access error was recorded); extraction will use legally accessible copies [OWNER TO CONFIRM: access route].

### 4.3 Study selection

Prompts A and B were frozen and hashed before screening. Each record was scored from 0 to 100 in two separate sessions of the same model (reported as `claude-sonnet-5-5`), so the two passes cannot be assumed to make independent errors. A record left the main human queue only if both valid scores were below 25 and, under amendment 2.3, no registry results or derived-publication link connected it to a retained record. Missing or malformed outputs retained the record.

Both human reviewers screen the retained records mixed with a random sample of 50 excluded records, without seeing scores, reasons or which records are the audit sample. Both reviewers screen every excluded record if any audited record is confirmed eligible. A second trigger, exclusion of a known benchmark report, was resolved before human screening: all 12 benchmark records were retained and no model-only benchmark miss occurred. Full-text eligibility and all full-text exclusions are assessed by both reviewers, with documented adjudication. AI-only exclusions are reported separately in the flow diagram.

Result of the AI stage: 261 records retained by score or missing score, 4 more by linkage, 2,639 excluded, 315 queued (276 PubMed, 39 ClinicalTrials.gov). Because the benchmark records are well-known publications that a language model may have seen in training, their recovery says little about sensitivity.

The audit has limited power. If none of the 50 sampled exclusions proves eligible, the one-sided 95% upper bound is still about 5.8% of the excluded pool, or roughly 150 records. The audit cannot demonstrate high sensitivity.

### 4.4 Data extraction and source reconciliation

For each trial: numbers enrolled, randomised, treated and analysed; dose and instructions; follow-up; population and HIV status; baseline STI risk; adherence and cumulative exposure; testing frequency and anatomical sites; outcome definitions; missing follow-up; amendments; and factorial co-interventions. For outcomes: participants with gonorrhoea, chlamydia and syphilis; episodes and recurrences; person-time; specimens collected, NAAT-positive, cultured and susceptibility-tested; molecular tests; resistant and susceptible isolates; resistance definitions; adverse events and discontinuations. Participants, episodes, specimens, isolates and measurements are kept distinct. In published efficacy tables the denominator may be person-years rather than participants (in the DOXYVAC cumulative-incidence rows the printed 421 and 207 are person-years, not participants); the unit is recorded for every number.

Every number carries an identifier, source location, original numerator and denominator, unit, follow-up period, analysis population and verification status. Human reviewers enter critical values into blank fields before any AI value is shown; the source passage may be highlighted, which is disclosed as guidance. Critical inputs require independent duplicate verification. Because the investigator has already seen the exploratory DOXYVAC numbers, the investigator cannot supply a blinded initial extraction for them; the two human reviewers must be people who have not seen them.

Differences between interim, final, extension, registry, protocol and supplementary values are classified as differences in population, follow-up, exposure definition, denominator, endpoint, estimand, microbiological ascertainment or amendment, as apparent errors, or as unresolved. Final randomised-phase data are preferred. Open-label extension data are not combined with randomised comparisons without explicit justification.

### 4.5 Primary clinical estimand and partial identification

The primary estimand is the intention-to-treat difference in cumulative risk of at least one tetracycline-resistant gonococcal infection over a common follow-up, per 1,000 randomised participants. Where only episode data exist, resistant episodes per 1,000 participants or per 1,000 person-years are reported separately and not described as risk.

**Participant-level classification (proposed amendment; the public protocol words G as a number of infections).** For each arm let N be the number randomised and classify every randomised participant into exactly one group:

- R: at least one detected gonococcal infection confirmed resistant;
- S: at least one detected infection and every detected infection confirmed susceptible;
- U: at least one detected infection, none confirmed resistant and at least one unclassified;
- Z: no detected infection, with follow-up and testing meeting a prespecified adequacy rule taken from each trial's schedule;
- M: inadequate follow-up or testing, so that infection status is unknown (includes untested sites where the trial's schedule required them).

Then N = R + S + U + Z + M. A participant with a susceptible and an unclassified infection is in U; a participant with a resistant infection is in R whatever else was detected.

**Bounds.** If p is the unknown fraction of U who truly had a resistant infection and q the unknown fraction of M, the risk is B(p, q) = 1,000 × (R + pU + qM)/N. Two intervals are reported for each arm, and for the difference (lower treatment bound minus upper control bound, to upper treatment bound minus lower control bound):

1. a *conditional* interval with q = 0 and p from 0 to 1, which varies only the resistance status of detected infections and treats participants with unknown status as free of resistant infection; it is not a full intention-to-treat bound;
2. a *full intention-to-treat* interval with p and q each from 0 to 1. It is likely to be wide when M is large and is reported so that the dependence on missing follow-up is visible.

An interval wholly above zero supports a higher burden with DoxyPEP, wholly below zero a lower burden, and one containing zero leaves the direction unidentified. If the public protocol's infection-based definition has to be used because trials do not report participant-level classification, the unit is relabelled as episodes and the participant-level claims are dropped.

Tipping-point surfaces allow p (and, for the full interval, q) to differ by arm over its full range. Pattern-mixture analyses use odds ratios of 0.25, 0.5, 1, 2, 4 and 8 between resistance in unclassified and classified infections. Resistance is not assumed missing at random.

Phenotypic and molecular results are analysed separately. A molecular marker is not treated as phenotypic resistance without validation. Sampling uncertainty is reported separately from identification uncertainty, with allowance for repeated episodes where data permit; if aggregate reports do not support a valid interval, bounds are reported descriptively. Pooling across trials uses compatible outcomes only, with alternative weights and target populations compared.

**Choices not fixed in the public protocol.** The following were listed as open by the independent review and remain open. Table 3 gives a proposed default for each, to be adopted, changed or rejected in a dated public amendment before extraction of any resistance count. The proposals were drafted after the investigator had seen the exploratory results and the published trial results, and are not independent of them.

| Choice | Status in public protocol | Proposed default | Reason |
|---|---|---|---|
| Common follow-up horizon | Not set | Longest time at which every included trial still contributes a risk set, read from published numbers at risk before resistance counts are extracted | Avoids choosing a horizon by its result |
| Resistance definition | Not set | Primary: any phenotypic tetracycline resistance by the trial laboratory's own breakpoint; secondary: high-level resistance and molecular markers | All isolates in two trials were resistant by the any-resistance definition, which then gives no contrast; high-level resistance differed between arms in DOXYVAC [10] |
| Effect measure | Not set | Risk difference per 1,000 randomised (the absolute-burden estimand); ratios secondary | Matches the objective |
| Pooling and interval with few trials | Not set | Trial-specific bounds always; a pooled interval only if at least 3 compatible trials, otherwise descriptive; sampling interval at each bound endpoint combined conservatively (lower limit of the lower bound to upper limit of the upper bound) | Variance estimation with 2 or 3 trials is unreliable |
| 2 x 2 factorial design (DOXYVAC) | Not set | Compare doxycycline with no doxycycline over both vaccine strata, as the trial's own primary analysis does; vaccine-stratified analysis as sensitivity | Keeps the doxycycline contrast randomised |
| Cisgender women (dPEP Kenya) | Not set | Analysed separately from men who have sex with men and transgender women; pooled only as sensitivity | Different efficacy result and population |
| Participant-level classes R, S, U, Z, M | G defined as infections | As above | Meets the intention-to-treat estimand |
| Heterogeneity | Not set | Between-trial standard deviation (posterior, and restricted maximum likelihood with a Q-profile interval) reported with I-squared but not interpreted as magnitude; prediction interval only with at least 3 trials, with the degrees-of-freedom convention stated | Avoids over-reading I-squared |

**Table 3.** Open analysis choices, proposed defaults and reasons. All rows are [OWNER TO CONFIRM] and none is binding until a dated public amendment exists.

### 4.6 Efficacy synthesis (supporting analysis)

Cumulative risk, quarterly risk, recurrent-event rates, time to first infection and infection-free survival are analysed separately; hazard, risk and rate ratios are not pooled together. Outcome-specific Bayesian random-effects models start from a Normal(0, 1) prior for the log ratio and a half-normal(0, 0.5) prior for the between-study standard deviation, with sensitivity analyses [24]. Common-effect and restricted maximum likelihood analyses are comparisons [25]. No pooled estimate is produced from fewer than two compatible independent trials. Target horizons are about 6 and 12 months.

Where published curves and numbers at risk allow, pseudo-individual participant data are reconstructed [26] and checked against reported counts and estimates; they are never presented as real participant data. Restricted mean infection-free survival time is reported with its horizon [27]. Non-proportional hazards are examined only where events permit.

### 4.7 Molecular reanalysis and threshold

Sources are the study's public repository (commit `f6adff7`), BioProject PRJNA1099775, the original study [1] and the threshold paper [2] with its two supplementary tables. The audited public files contain 127 DNA-sequencing samples from 89 participants and 86 RNA-sequencing samples from 70 participants, with exposure from 0 to 200 doses. The original unmodified code did not run in our environment (a missing package and different input paths), which is a local obstacle and not evidence about the published results.

The threshold paper's full text and supplements have been obtained (section 1); its analysis code and individual bootstrap draws have not. The published target is the segmented-model breakpoint for combined-visit DNA abundance of all resistance gene classes on the log(1+dpm) scale in 89 participants (64.68 doses; tetracycline class 47.65; Bayesian estimates 121.72 and 122.23). Several implementation details are unspecified in the text we hold: the row unit and aggregation across genes and classes, sample exclusions, the handling of repeated participants, the breakpoint search and starting values, the bootstrap resampling unit and the interval construction. Exact reproduction is therefore conditional, and a narrow published interval is not by itself evidence of error.

Planned steps, in order: (1) reproduce the published DNA target and state which specification choices were needed; (2) compare the published proportional outcome with log-ratio transformations, reference-gene balances and spike-in normalised values; (3) use Aitchison distance and, where count matrices allow, ANCOM-BC2 [28] and ALDEx2 [29]; (4) examine selection of participants into the molecular substudy; and (5) report the RNA month-6 analyses as a separately labelled sensitivity analysis. Cumulative dose is not randomised, so dose-response results are associational.

Candidate models are: no association; linear; segmented with the published fixed breakpoint (a benchmark, not validation); segmented with an estimated breakpoint [30]; restricted cubic spline; penalised additive model; Bayesian change-point; and an exploratory Gaussian process. All observations from a participant stay in one cross-validation fold. Breakpoint uncertainty uses at least 2,000 participant-level bootstrap samples, profile likelihood, posterior distributions and leave-one-participant-out. Simulations (at least 1,000 replicates per principal scenario where feasible) cover no association, linear, smooth, segmented and abrupt truths, influential points, exposure error and differential selection. A threshold is called credible only if reproduction, predictive comparison, stability and simulation all support it. In the exploratory simulations an AIC rule selected a hinge in 5.8% of null and 5.8% of linear replicates, but in 98.1% of smooth non-threshold replicates, so the selection rule alone cannot declare a threshold.

The primary molecular outcome scale, population, exposure definition, handling of zeros and model complexity are **not yet fixed in the public protocol**. The original intention was to set them before any alternative model was fitted. That is no longer possible: alternative models were fitted in the exploratory exercise described in section 1. The proposed default is the published DNA target for step 1 and the choices proposed in section 4.5 and Table 3 for the rest, set in a dated amendment that states what had been seen; analyses chosen differently from the exploratory ones will be justified [OWNER TO CONFIRM].

### 4.8 Antibiotic exposure and benefit-harm scenarios

Prophylactic and therapeutic doxycycline, ceftriaxone and other antibiotics are counted in their own units. Randomised evidence is preferred; observational use data inform labelled scenarios only. Antibiotic classes and clinical outcomes are shown separately, without a single weighted net-benefit score.

### 4.9 Risk of bias, certainty, meta-bias and multiplicity

The Cochrane RoB 2 tool is applied by outcome [31], with added assessment of post-randomisation selection, incomplete resistance ascertainment, molecular substudy selection, dose-response confounding and selective analysis. Certainty for principal clinical outcomes is rated with GRADE where appropriate [32]. The two primary questions have priority; all other analyses are secondary or exploratory, with false discovery rate control within molecular outcome families.

The public protocol does not specify a method for assessing missing trials or publication bias beyond selective reporting within trials. Proposed (not yet adopted): the ROB-ME tool for risk of bias due to missing evidence [33], which does not rely on a funnel plot; a registry-versus-publication comparison of prespecified outcomes for every included trial; and no funnel-plot or small-study test with fewer than 10 trials [OWNER TO CONFIRM: add as a dated amendment before analysis]. With only two sources searched, results are reported as conditional on retrieval.

### 4.10 Evaluation of the human and AI workflow

Initial AI and human decisions are preserved. Agreement, audit yield, extraction errors, corrections and active checking time are reported. Because humans screen an enriched subset, whole-search sensitivity and specificity cannot be estimated unless the entire set is screened.

### 4.11 Data management, software and amendments

Original exports, model inputs and outputs, and human entries are preserved with checksums; corrections are appended rather than overwritten. Analyses will use R (4.6.0 for work to date) with package versions locked; random seeds will be recorded. The seed string for the audit sample was `SYNTHESIS-DOXYPEP-v2.2-2026-12-08-exclusion-audit`. Amendments are published as new dated commits without rewriting history.

| Version or event | Time (UTC) and public commit | Change | Work already done at that time |
|---|---|---|---|
| Molecular data download | 8 Dec, about 14:00 | Not a protocol version | Public repository of the molecular study downloaded |
| PubMed and ClinicalTrials.gov searches | 8 Dec, 14:14 and 14:18 | Not a protocol version | 2,904 records retrieved |
| 2.0 | published with 2.1 as historical text | Earlier proposal with Embase and CENTRAL searches; superseded | Not applicable |
| 2.1 | 8 Dec, 14:19:46 (`aa16a86`) | Two-source search; GitHub timestamp instead of registry; checksum correction at 14:22 | Searches run; data downloaded and inspected |
| 2.2 | 8 Dec, 16:50:42 (`1b81090`) | Dual AI screening with 50-record audit | Correlations recomputed; no AI or human screening |
| AI screening | 8 Dec, 16:52 to 17:20 | Not a protocol version | Two scoring passes of all 2,904 records |
| 2.3 | 8 Dec, 17:15:37 (`bbd5035`) | Registry-link retention rule | AI screening in progress; no human responses |
| Human queue frozen | 8 Dec, 17:21 | Not a protocol version | 315 records queued |
| Exploratory specification and analyses | 8 Dec, 23:19 and 23:25 (local, unpublished) | Not a protocol version | Molecular and episode-level results seen |
| Threshold paper full text obtained | 9 Dec, 15:27 (local, unpublished) | Not a protocol version | Target of the 64.68 estimate identified as DNA abundance |
| 2.4 (proposed, not made) | not yet public | Participant-level estimand, Table 3 choices, meta-bias method, molecular target and search date | Exploratory analyses run and threshold paper obtained |

**Table 2.** Protocol versions and the research events around them, all on 8 December 2026 except where a date is given and the proposed amendment. A GitHub commit is a public, versioned record; it is not an independently immutable registration. The public repository had four commits at the time of checking, the last being amendment 2.3.

## 5. Dissemination

Two reports are planned: resistant-infection burden, and threshold reproducibility. Whether they are published separately depends on whether each yields a distinct result. Failed, unstable and infeasible analyses will be reported. If human screening or analysis proceeds before this protocol is accepted, section 1 will be updated again and the authors will consider reporting the completed review instead of a protocol [OWNER TO CONFIRM].

## 6. Limitations

Each limitation is tagged with how it can be closed: **H** needs a person to act; **X** is fundamental and cannot be fixed by drafting, only disclosed. Items an agent could fix (for example, the missing verification trail) have been fixed and are not listed here.

- Two sources only (PubMed and ClinicalTrials.gov), with no Embase or CENTRAL; the sensitivity of the search cannot be established [X].
- AI excluded 2,639 of 2,904 records, with a 50-record audit whose upper bound is about 150 missed records [X]. Both screening passes used the same model [H: a second, different model or more human audit].
- The first public protocol post-dates the searches, the investigator knew the main published results, and exploratory molecular and episode-level results were seen before several primary analysis choices were fixed. The proposed defaults in Table 3 were written after they were seen [X]. The article is a late-reported protocol and does not meet the usual expectation that a protocol precedes the work [X]. Whether such an article is in scope for a protocol article type is an editorial decision [H].
- A second human reviewer has not been named, and there is no timetable or final search date [H]. Registration in PROSPERO or OSF, and the dated public amendment 2.4 that would adopt Table 3 and the participant-level estimand, have not been done [H].
- Trial reports may not give resistance counts by randomised arm in compatible units, in which case the primary clinical estimate may not be computable; participants with unknown infection status may make the full intention-to-treat bounds uninformative; bounds that allow any resistance fraction among untested infections may be too wide to give a direction [X].
- Under the any-resistance definition, all gonococcal isolates in two trials were resistant, so that definition may give no contrast; the choice of primary resistance definition is still open [H].
- The molecular data come from one trial, a selected subset of participants, and non-randomised dose; reanalysis cannot validate a threshold externally [X].
- All computed numbers in section 1 are unverified by a human, so every scientific claim here is provisional [X]. A committed check script now recomputes them from result files, but that is not human verification.
- The novelty check read abstracts only [H: full-text read].
- Author list, affiliations, funding, ethics, independent handling and AI-tool disclosure are not yet supplied (see the placeholders marked for owner confirmation) [H].

## Declarations

**Author contributions (CRediT):** [OWNER TO CONFIRM: roles per author, from Conceptualization, Methodology, Software, Investigation, Data curation, Writing - original draft, Writing - review and editing, Supervision.]

**Funding:** [OWNER TO CONFIRM: funding source, or "none".]

**Competing interests:** Mahmood Ahmad is an editor of the journal to which this article is submitted [OWNER TO CONFIRM: journal name (Synthēsis) and exact editorial role]. The author has no role in editorial decisions on this manuscript, which must be handled by an independent editor of the journal [OWNER TO CONFIRM: that this handling was arranged]. Recommended structural safeguard: the author should hold a middle, not first or last, author position on submissions to this journal [OWNER TO CONFIRM]. [OWNER TO CONFIRM: any other interests, including those of co-authors.]

**Ethics approval and consent:** This review uses published reports, registry records and a public de-identified research repository, and recruits no participants. [OWNER TO CONFIRM: whether institutional ethics review or exemption is required for the molecular reanalysis; repository licence and data-use terms must be checked before processing further.]

**Data availability:** Protocol versions, screening prompts and file checksums are public at https://github.com/mahmood726-cyber/synthesis-doxypep-protocol (version 2.2: commit `1b81090d2c89861fa3d6859ae2c9f155a05472f2`; amendment 2.3: commit `bbd50353e73486c8c3fdd0f1276c1f8b232cc688`). Search exports, model outputs, screening records, the exploratory specification and its outputs, the threshold-paper import and the full code are held in a local, unpublished working repository (not resolvable by readers) and are not yet public [OWNER TO CONFIRM: what will be released and when]. The third-party molecular data are at https://github.com/infectiousdisease-langelier-lab/doxy-PEP and BioProject PRJNA1099775. The reference verification table produced for this article (every DOI resolved against Crossref and PubMed) is supplied as a supplementary file.

**Code availability:** Analysis and screening code is not yet public [OWNER TO CONFIRM]. Supplied with the submission: the scripts that regenerate the figures and the reference verification table; the small committed result files (`results/`, with SHA-256 of the local source files they were copied from); and `code/verify_numbers.py`, which recomputes the numbers in section 1 and the Appendix from those files.

**Use of artificial intelligence:** AI models are part of the review method: two passes of an Anthropic Claude model scored records for screening, as described above. An AI system also assisted with the searches, code, exploratory analyses and protocol preparation (the repository's working records indicate an AI coding agent) [OWNER TO CONFIRM: which tools]. An AI system (Claude) assisted with re-analysis checks, reference verification and revision of this article. The authors take responsibility for the content [OWNER TO CONFIRM].

## Abbreviations

AACT: Aggregate Analysis of ClinicalTrials.gov. AMR: antimicrobial resistance. CI: confidence interval. DNA: deoxyribonucleic acid. DoxyPEP: doxycycline post-exposure prophylaxis. GRADE: Grading of Recommendations Assessment, Development and Evaluation. HIV: human immunodeficiency virus. NAAT: nucleic acid amplification test. PRISMA: Preferred Reporting Items for Systematic Reviews and Meta-Analyses (-P: protocols; -S: searches). ROB-ME: risk of bias due to missing evidence. RoB 2: revised Cochrane risk-of-bias tool. STI: sexually transmitted infection.

## Appendix: traceability of reported numbers

| Number | Value | Committed file in `results/` | Check |
|---|---|---|---|
| PubMed main query | 2,393 | none (PubMed re-run, 8 Dec) | Source-document number; not recomputed by script |
| PubMed total; ClinicalTrials.gov; all records | 2,407; 497; 2,904 | `search_ledger_counts.json` | Recomputed by `verify_numbers.py` |
| ClinicalTrials.gov `doxycycline` term only | 489 | none (registry re-run, 8 Dec) | Source-document number; not recomputed by script |
| Valid AI scores | 2,888 and 2,889 | `screening_summary.json` | Recomputed by `verify_numbers.py` |
| Retained; excluded; audit; queue | 261 + 4 = 265; 2,639; 50; 315 (276 + 39) | `screening_summary.json`, `search_ledger_counts.json` | Recomputed by `verify_numbers.py` |
| Benchmark records retained; validated registry links | 12 of 12; 43 | `screening_summary.json` | Recomputed by `verify_numbers.py` |
| Audit upper bound | 5.8%; about 150 records | none (formula) | 1 - 0.05^(1/50) and hypergeometric maximum 152 of 2,639 recomputed by `verify_numbers.py` |
| Four Figure 4 correlations; DNA and RNA sample counts | 0.027, 0.23, 0.39, 0.55; 127/89 and 86/70 | `figure4_reproduction.csv`, `data_availability.json` | Recomputed by `verify_numbers.py` |
| Month-6 RNA sample | n = 60 (38 DoxyPEP, 22 standard care); 10 above 64.68 | `month6_rna_observed.csv` | Recomputed by `verify_numbers.py` |
| Spearman rho | 0.35 (0.348) and 0.52 | `month6_rna_observed.csv` | Recomputed by `verify_numbers.py` (rank correlation, ties averaged) |
| Cross-validated RMSE | intercept-only 0.89, linear 0.87, fixed hinge 0.93 | `cross_validation.csv` | Read and checked by `verify_numbers.py`; not re-fitted here |
| Cross-validation repeats and ranges of split RMSE | 20 repeats; ranges intercept-only 0.88 to 0.93, linear 0.85 to 0.91, fixed hinge 0.86 to 0.98 | `cross_validation.csv` | Read and checked by `verify_numbers.py`; not re-fitted here |
| DOXYVAC cefixime decreased susceptibility (mosaic penA) | 32.3% versus 10.0%; P = 0.033 | none | Source-document numbers from the PubMed abstract of [10] (checked 23 December 2026); not recomputable |
| Simulated hinge selection | 5.8%, 5.8%, 98.1% (null, linear, smooth); 77.5% for a true hinge | `molecular_summary.json` | Read and checked by `verify_numbers.py`; simulation not re-run here |
| Episode bounds | -671 to +276; unrestricted -749 to +483 per 1,000 | `amr_bounds.json` | Recomputed by `verify_numbers.py` from the counts |
| DOXYVAC episode counts | 175 and 28 of 362; 137 and 38 of 183 (person-years 421 and 207) | `amr_bounds.json` (counts only) | Counts checked against the file; person-years and the DOXYVAC Table 2 itself [7] are source-document numbers |
| Threshold estimates | 64.68 (64.06 to 65.30); tetracycline class 47.65; Bayesian 121.72 and 122.23; n = 89 | none | Source-document numbers from the threshold paper [2] (Table 1, PDF; 64.68 and interval also in the PubMed abstract); not recomputable |
| DOXYVAC isolates | 78 tested, all tetracycline resistant; high-level 35.5% versus 12.5%, P = 0.043 | none | Source-document numbers from the PubMed abstract of [10] |
| Registry identifiers and start dates | four NCT numbers | none | Source-document values, resolved on ClinicalTrials.gov on 10 December |

**Table 4.** Where each number comes from and how it was checked. `verify_numbers.py` recomputes the rows marked so from the files in `results/` (28 checks, 0 mismatches on 22 December 2026). Rows marked as source-document numbers are quoted from published documents. No row is a human verification of the source record.

## References

1. Chu VT, Glascock A, Donnell D, et al. Impact of doxycycline post-exposure prophylaxis for sexually transmitted infections on the gut microbiome and antimicrobial resistome. Nat Med. 2025;31(1):207-217. doi:10.1038/s41591-024-03274-2. PMID: 39363100.
2. Manoharan-Basil SS, Vanbaelen T, Kenyon C. Threshold effects of doxycycline postexposure prophylaxis (PEP) on the gut resistome and microbiome: evidence from change-point analyses. Int J Infect Dis. 2026;163:108322. doi:10.1016/j.ijid.2025.108322. PMID: 41422940.
3. Molina JM, Charreau I, Chidiac C, et al. Post-exposure prophylaxis with doxycycline to prevent sexually transmitted infections in men who have sex with men: an open-label randomised substudy of the ANRS IPERGAY trial. Lancet Infect Dis. 2018;18(3):308-317. doi:10.1016/S1473-3099(17)30725-9. PMID: 29229440.
4. Luetkemeyer AF, Donnell D, Dombrowski JC, et al. Postexposure doxycycline to prevent bacterial sexually transmitted infections. N Engl J Med. 2023;388(14):1296-1306. doi:10.1056/NEJMoa2211934. PMID: 37018493.
5. Luetkemeyer AF, Donnell D, Cohen SE, et al. Doxycycline to prevent bacterial sexually transmitted infections in the USA: final results from the DoxyPEP multicentre, open-label, randomised controlled trial and open-label extension. Lancet Infect Dis. 2025;25(8):873-883. doi:10.1016/S1473-3099(25)00085-4. PMID: 40147465.
6. Stewart J, Oware K, Donnell D, et al. Doxycycline prophylaxis to prevent sexually transmitted infections in women. N Engl J Med. 2023;389(25):2331-2340. doi:10.1056/NEJMoa2304007. PMID: 38118022.
7. Molina JM, Bercot B, Assoumou L, et al. Doxycycline prophylaxis and meningococcal group B vaccine to prevent bacterial sexually transmitted infections in France (ANRS 174 DOXYVAC): a multicentre, open-label, randomised trial with a 2 × 2 factorial design. Lancet Infect Dis. 2024;24(10):1093-1104. doi:10.1016/S1473-3099(24)00236-6. PMID: 38797183.
8. Bachmann LH, Barbee LA, Chan P, et al. CDC clinical guidelines on the use of doxycycline postexposure prophylaxis for bacterial sexually transmitted infection prevention, United States, 2024. MMWR Recomm Rep. 2024;73(2):1-8. doi:10.15585/mmwr.rr7302a1. PMID: 38833414.
9. World Health Organization. Guideline on doxycycline post-exposure prophylaxis for sexually transmitted infections among men who have sex with men and transgender women. Geneva: World Health Organization; 2026. ISBN 9789240124110. PMID: 42555904. Bookshelf NBK623946. (No DOI; identified by PMID and ISBN.)
10. Berçot B, Assoumou L, Caméléna F, et al. Antimicrobial-resistant Neisseria gonorrhoeae infections in men using doxycycline postexposure prophylaxis: a substudy of the ANRS 174 DOXYVAC trial. Clin Infect Dis. 2026;82(6):1065-1074. doi:10.1093/cid/ciaf591. PMID: 41208026.
11. Sokoll PR, Migliavaca CB, Döring S, et al. Efficacy of postexposure prophylaxis with doxycycline (Doxy-PEP) in reducing sexually transmitted infections: a systematic review and meta-analysis. Sex Transm Infect. 2025;101(1):59-67. doi:10.1136/sextrans-2024-056208. PMID: 39097410.
12. Szondy I, Meznerics FA, Lőrincz K, et al. Doxycycline prophylaxis for the prevention of sexually transmitted infections: a systematic review and meta-analysis of randomized controlled trials. Int J Infect Dis. 2024;147:107186. doi:10.1016/j.ijid.2024.107186. PMID: 39122208.
13. Yamamoto S, Onozuka D, Ishiuchi T, Konishi K, Kutsuna S. Doxycycline postexposure prophylaxis for sexually transmitted infections: a systematic review and meta-analysis with trial sequential analysis. Int J Infect Dis. 2026;172:109053. doi:10.1016/j.ijid.2026.109053. PMID: 42612786.
14. Zhao P, Zou Q, Tucker J, Fitzpatrick T, Tang W. Doxycycline prophylaxis is effective as pre-exposure and post-exposure regimens in the prevention of sexually transmitted infections: an updated systematic review and meta-analysis. Sex Health. 2026;23(2):SH25227. doi:10.1071/SH25227. PMID: 41800911.
15. Vanbaelen T, Manoharan-Basil SS, Kenyon C. 45 years of tetracycline post exposure prophylaxis for STIs and the risk of tetracycline resistance: a systematic review and meta-analysis. BMC Infect Dis. 2024;24(1):376. doi:10.1186/s12879-024-09275-3. PMID: 38575877.
16. Usuanlele MT, Kabali C, Mbuagbaw L, Loeb M, Mertz D. Antimicrobial resistance consequences of the use of doxycycline for prevention of bacterial sexually transmitted infections: a systematic review. Sex Transm Dis. 2026;53(11):838-845. doi:10.1097/OLQ.0000000000002309. PMID: 42048607.
17. Do K, Unemo M, Kenyon C, Hocking JS, Kong FYS. Tetracycline-resistant Neisseria gonorrhoeae global estimates-impacts on doxycycline post-exposure prophylaxis implementation and monitoring: a systematic review. JAC Antimicrob Resist. 2025;7(4):dlaf120. doi:10.1093/jacamr/dlaf120. PMID: 40636396.
18. Fernandez-Ibanez R, Moreno S, Fernandez M. A review of doxycycline post-exposure prophylaxis and its implications for antimicrobial resistance and the human microbiome. Infect Dis Ther. 2026;15(1):57-84. doi:10.1007/s40121-025-01270-8. PMID: 41366180.
19. Reichert E, Grad YH. Effects of doxycycline post-exposure prophylaxis for prevention of sexually transmitted infections on gonorrhoea prevalence and antimicrobial resistance among men who have sex with men in the USA: a modelling study. Lancet Microbe. 2024;5(11):100926. doi:10.1016/S2666-5247(24)00168-X. PMID: 39374606.
20. Moher D, Shamseer L, Clarke M, et al. Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015 statement. Syst Rev. 2015;4(1):1. doi:10.1186/2046-4053-4-1. PMID: 25554246.
21. Shamseer L, Moher D, Clarke M, et al. Preferred reporting items for systematic review and meta-analysis protocols (PRISMA-P) 2015: elaboration and explanation. BMJ. 2015;350:g7647. doi:10.1136/bmj.g7647. PMID: 25555855.
22. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ. 2021;372:n71. doi:10.1136/bmj.n71. PMID: 33782057.
23. Rethlefsen ML, Kirtley S, Waffenschmidt S, et al. PRISMA-S: an extension to the PRISMA statement for reporting literature searches in systematic reviews. Syst Rev. 2021;10(1):39. doi:10.1186/s13643-020-01542-z. PMID: 33499930.
24. Röver C. Bayesian random-effects meta-analysis using the bayesmeta R package. J Stat Softw. 2020;93(6). doi:10.18637/jss.v093.i06.
25. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3). doi:10.18637/jss.v036.i03.
26. Liu N, Zhou Y, Lee JJ. IPDfromKM: reconstruct individual patient data from published Kaplan-Meier survival curves. BMC Med Res Methodol. 2021;21(1):111. doi:10.1186/s12874-021-01308-8. PMID: 34074267.
27. Royston P, Parmar MK. Restricted mean survival time: an alternative to the hazard ratio for the design and analysis of randomized trials with a time-to-event outcome. BMC Med Res Methodol. 2013;13:152. doi:10.1186/1471-2288-13-152. PMID: 24314264.
28. Lin H, Peddada SD. Multigroup analysis of compositions of microbiomes with covariate adjustments and repeated measures. Nat Methods. 2024;21:83-91. doi:10.1038/s41592-023-02092-7. PMID: 38158428.
29. Fernandes AD, Reid JN, Macklaim JM, et al. Unifying the analysis of high-throughput sequencing datasets: characterizing RNA-seq, 16S rRNA gene sequencing and selective growth experiments by compositional data analysis. Microbiome. 2014;2:15. doi:10.1186/2049-2618-2-15. PMID: 24910773.
30. Muggeo VM. Estimating regression models with unknown break-points. Stat Med. 2003;22(19):3055-3071. doi:10.1002/sim.1545. PMID: 12973787.
31. Sterne JAC, Savović J, Page MJ, et al. RoB 2: a revised tool for assessing risk of bias in randomised trials. BMJ. 2019;366:l4898. doi:10.1136/bmj.l4898. PMID: 31462531.
32. Guyatt GH, Oxman AD, Vist GE, et al. GRADE: an emerging consensus on rating quality of evidence and strength of recommendations. BMJ. 2008;336(7650):924-926. doi:10.1136/bmj.39489.470347.AD. PMID: 18436948.
33. Page MJ, Sterne JAC, Boutron I, et al. ROB-ME: a tool for assessing risk of bias due to missing evidence in systematic reviews with meta-analysis. BMJ. 2023;383:e076754. doi:10.1136/bmj-2023-076754. PMID: 37984978.
