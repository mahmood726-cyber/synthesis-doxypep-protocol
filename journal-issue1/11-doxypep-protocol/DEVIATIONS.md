# Deviations (pick 11, SYNTHESIS-DOXYPEP protocol)

Real deviations only, as of 22 December 2026. This is a protocol article, so "deviation" means departure from the normal
order or from the earlier public protocol text. Each entry is disclosed in the manuscript (section named). Evidence is in
`CHECKS.md` and `results/`.

| # | Deviation | Class | Manuscript | Evidence |
|---|---|---|---|---|
| D1 | The protocol was made public after both searches and the molecular data download (first public version 8 Dec 2026, 14:19:46 UTC; searches 14:14 and 14:18; data about 14:00). Not a prospective protocol | X | Abstract status, section 1, Table 2, section 6 | Public commit history; CHECKS.md "Status claims" |
| D2 | Version 2.0 proposed Embase and CENTRAL searches; version 2.1 restricted the review to PubMed and ClinicalTrials.gov | X | Section 4.2, section 6, Table 2 | Table 2 row 2.0 and 2.1 |
| D3 | Amendment 2.3 (registry-link retention rule) was made while AI screening was running; it added 4 records to the queue (261 + 4 = 265) | disclosed | Section 1, Table 2 | `results/screening_summary.json` (`linkage_added` 4), verify_numbers |
| D4 | Not every record received a valid AI score: 2,888 (pass A) and 2,889 (pass B) of 2,904. Records without a valid score are retained for human screening by rule, never excluded | disclosed | Appendix Table 4 | `results/screening_summary.json`, `results/screening_integrity.json` (non-standard batches in both passes are listed and preserved) |
| D5 | Exploratory molecular and episode-level analyses were run after amendment 2.3 and before the primary analysis choices were fixed; their results are known to the investigator. The Table 3 defaults were written after they were seen | X | Section 1, section 4.5, Table 3, section 6 | `results/month6_rna_observed.csv`, `results/amr_bounds.json`, `results/cross_validation.csv` |
| D6 | The exploratory RNA month-6 analysis (n = 60) addresses a different target from the published DNA-abundance threshold (n = 89), so it does not reproduce it | disclosed | Section 1 | Threshold paper Table 1 as read on 9 Dec (source-document numbers) |
| D7 | DOXYVAC: 78 isolates tested in the substudy report, but the Table 2 counts give 66 culture-positive episodes in the two arms (28 + 38); not reconciled | disclosed | Section 1 | `results/amr_bounds.json`; reference [10] abstract |
| D8 | The primary estimand is proposed at participant level (4.5), but the only computed illustration is an episode count; adopting the participant-level estimand needs a dated public amendment 2.4 that has not been made | H | Section 4.5, Table 2 | CHECKS.md round 2 |

Update 23 December 2026: no new deviation. The cross-validation comparison added to section 1 (intercept-only model, 20 repeats) is part of the exploratory work already recorded as D5 and is labelled post hoc in the text.

Not deviations: the 22 December 2026 edits changed the title, the abstract lead, the wording of section 1, Table 2, Table 4, section 6
and the availability statements. No method, analysis choice, eligibility rule or estimand was changed.

## 24 December 2026
Editorial clarification only (cefixime wording in Background, review point N-1). No change to methods, estimands or numbers; not a protocol deviation.

## 25 December 2026
Editorial and wording fixes only (review points F-1 to F-3: check count and date, removal of process narration, cefixime hedge). No change to methods, estimands or numbers; not a protocol deviation.
