# SYNTHESIS–DOXYPEP amendment 2.3

Date: 8 December 2026. Applies with the complete protocol v2.2; this amendment controls the retention and benchmark steps below. All scientific estimands, analysis priorities, two-source discovery scope and human verification requirements remain as specified in v2.2.

## Reason and timing

During implementation, after some AI batches had completed but before any human screening or extraction response, inspection of the preserved ClinicalTrials.gov source revealed an input limitation. The IPERGAY parent registry (NCT01473472) describes HIV pre-exposure prophylaxis in the summary and interventions supplied to the models. Its DERIVED reference to PMID 29229440 identifies the randomised doxycycline post-exposure substudy. The registry references were archived but were absent from the model input text. The four starting registry records and benchmark publications were already known before this amendment. No claim of hypothesis-naive development or external validation is made.

Synthesis Search's source-backed trial–publication linkage is therefore incorporated explicitly as an additional retention step. This is a conservative implementation correction that can increase the human queue; it does not turn an AI exclusion into an AI inclusion or erase a screening error. The original prompts, calls, scores, reasons and input omission remain documented. The two frozen v2.2 prompts are not changed or rerun to improve their apparent accuracy.

## Additional retention rule

1. Start with every record retained by either valid AI pass and every record with a missing or invalid score, as in v2.2.
2. Build edges only between actual retrieved records using the archived registry's explicit RESULT or DERIVED publication references. Match the exact PMID to the retrieved PubMed record and the exact NCT ID to the source registry object. Exclude BACKGROUND references. Do not infer links from author names, titles, a known-included list or a model's proposed linkage.
3. Retain all retrieved records connected to this initial set by those validated edges, iterating to closure. Preserve every report as a separate screening task. A link is a reason to inspect the source, not proof of study eligibility or interchangeable analysis populations. Humans verify final trial/report relationships.
4. Define the final candidate exclusion pool as records scored below 25 by both models AND not retained by the validated linkage step. Sample 50 records from this final pool (all if fewer), using the previously specified seed, and mix them unmarked with the retained queue for both humans.
5. Apply the known-item safeguard to final workflow exclusion, rather than to the raw dual-model exclusion alone. Any source-verified benchmark absent after the linkage safeguard triggers full-set human screening. Separately report all raw AI benchmark misses and any recovery attributable to linkage. This explicitly supersedes v2.2 section 7 steps 4–5; it must not be described as an unmodified v2.2 result.
6. A human-adjudicated eligible audit miss still triggers screening of the whole remaining excluded pool by both humans. Invalid model rows are never assigned invented scores. No threshold is increased to achieve a workload target.

## Reporting and human packet

Report the original dual-model decisions, the extra linkage-retained records, the final exclusion pool and the random audit as distinct workflow stages. Model-only agreement and end-to-end workflow retention are different quantities. Do not credit the models with recovering a registry that was rescued by the linkage rule. This is a transparently amended development case study; the exclusion audit does not establish 99% sensitivity.

Include source-backed registry publication citations in the human source packet. Do not label individual records as linkage-rescued or audited, and do not show AI scores or reasons before independent entry. Human decisions remain blank. Critical analytical extraction still requires independent duplicate human checks.

| Static specification | Dynamic evidence |
|---|---|
| Retain the source-validated connected component; never delete a retained record | Actual RESULT/DERIVED registry citations and matching retrieved PMIDs |
| Audit 50 final exclusions; expand on confirmed eligible miss | Preserved model outputs, linkage manifest and subsequent human adjudication |
| Original prompts unchanged | Prompt hashes and actual model call receipts |
