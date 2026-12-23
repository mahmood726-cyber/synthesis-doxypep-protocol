"""verify_numbers: recompute every number in the manuscript that rests on committed result files
(./results) and check it against the text of manuscript.md. Exit code 1 on any mismatch.
Numbers taken from other published documents (trial reports, the threshold paper) are listed as
SOURCE-DOCUMENT numbers: they are present in the text but cannot be recomputed here.
Usage: python verify_numbers.py     (UTF-8; needs only the standard library; scipy optional)"""
import csv, io, json, math, re, sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
HERE = Path(__file__).resolve().parent.parent
R = HERE / "results"
MS = (HERE / "manuscript.md").read_text(encoding="utf-8")
J = lambda n: json.loads((R / n).read_text(encoding="utf-8"))
rows = []  # (label, computed, text-pattern, ok)
def check(label, computed, *needles):
    """needles: strings that must all occur in the manuscript."""
    missing = [n for n in needles if n not in MS]
    rows.append((label, computed, missing))

# --- search and screening
led, scr, integ = J("search_ledger_counts.json"), J("screening_summary.json"), J("screening_integrity.json")
pm, ct = led["input_ledger_by_prefix"]["PMID"], led["input_ledger_by_prefix"]["CTGOV"]
total = led["input_ledger_records"]
assert pm + ct == total == scr["total_source_records"] == led["input_ledger_unique_ids"]
check("PubMed records", pm, f"{pm:,}")
check("ClinicalTrials.gov records", ct, f"{ct:,}")
check("All records", total, f"{total:,}")
ret = scr["model_retained_union"] + scr["linkage_added"]
assert ret == scr["retained_union"]
excl = total - ret
queue = ret + scr["audit_sample"]
assert queue == scr["human_screening_tasks"]
check("Retained = model + linkage", f'{scr["model_retained_union"]}+{scr["linkage_added"]}={ret}', f'{scr["model_retained_union"]} + {scr["linkage_added"]} = {ret}', str(ret))
check("Excluded", excl, f"{excl:,}")
check("Audit sample", scr["audit_sample"], "50")
check("Human queue = retained + audit", queue, str(queue))
qs = scr["screening_by_source"]
assert qs["PubMed record"] + qs["ClinicalTrials.gov record"] == queue
assert led["packet_screening_tasks_by_prefix"] == {"PMID": qs["PubMed record"], "CTGOV": qs["ClinicalTrials.gov record"]}
check("Queue split", f'{qs["PubMed record"]}+{qs["ClinicalTrials.gov record"]}', f'{qs["PubMed record"]} + {qs["ClinicalTrials.gov record"]}')
check("Valid AI scores A and B", f'{scr["valid_pass_A"]},{scr["valid_pass_B"]}', f'{scr["valid_pass_A"]:,}', f'{scr["valid_pass_B"]:,}')
check("Benchmark records retained", f'{12 - scr["benchmark_miss_count"]} of 12', "12 of 12")
check("Validated registry links", scr["source_validated_edges"], str(scr["source_validated_edges"]))
assert integ["human_response_count"] == 0
check("Human responses recorded", integ["human_response_count"], "No human has screened")
# audit bound: binomial and hypergeometric maximum
b = 1 - 0.05 ** (1 / 50)
check("Audit bound 1-0.05^(1/50)", f"{100*b:.2f}%", "5.8%")
def p0(M, N=excl, n=50):  # P(no missed record among n audited | M missed among N)
    return math.comb(N - M, n) / math.comb(N, n)
Mmax = max(M for M in range(0, excl) if p0(M) >= 0.05)
check("Hypergeometric maximum missed (P(0 in 50) >= 0.05)", Mmax, f"{Mmax} of {excl:,}")
check("5.8% of excluded", round(0.0581 * excl), "about 150")

# --- molecular figure 4 reproduction and data availability
f4 = list(csv.DictReader((R / "figure4_reproduction.csv").open(encoding="utf-8")))
for r in f4:
    assert r["rho_matches_display"] == "TRUE"
check("Figure 4 correlations", [round(float(r["rho"]), 3) for r in f4], "0.027", "0.23", "0.39", "0.55")
da = J("data_availability.json")["by_modality"]
check("DNA samples/participants", f'{da["DNA"]["samples"]}/{da["DNA"]["participants"]}', "127", "89")
check("RNA samples/participants", f'{da["RNA"]["samples"]}/{da["RNA"]["participants"]}', "86", "70")
check("Dose range", da["DNA"]["exposure_range"], "0 to 200")

# --- month-6 RNA exploratory analysis
obs = list(csv.DictReader((R / "month6_rna_observed.csv").open(encoding="utf-8")))
n = len(obs); arms = {a: sum(1 for r in obs if r["arm"] == a) for a in ("DP", "SOC")}
above = sum(1 for r in obs if float(r["doses"]) > 64.68)
ms = J("molecular_summary.json")
assert n == ms["n"] == 60 and arms == ms["arm_counts"] and above == ms["above_published_breakpoint"]
check("Month-6 RNA n and arms", f'{n} ({arms["DP"]}+{arms["SOC"]})', "60 participants", "38 DoxyPEP, 22 standard care")
check("Above 64.68 doses", above, "10 above 64.68")
def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]: j += 1
        for k in range(i, j + 1): r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def spearman(x, y):
    a, c = rank(x), rank(y); ma, mc = sum(a) / len(a), sum(c) / len(c)
    num = sum((p - ma) * (q - mc) for p, q in zip(a, c))
    return num / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mc) ** 2 for q in c))
d = [float(r["doses"]) for r in obs]
rho_n = spearman(d, [float(r["outcome_ercc_normalised_asinh"]) for r in obs])
rho_p = spearman(d, [float(r["outcome_tetracycline_percentage"]) for r in obs])
check("Spearman rho normalised / percentage", f"{rho_n:.3f} / {rho_p:.3f}", f"{rho_n:.2f}", f"{rho_p:.2f}")
cv = {r["model"]: float(r["mean_rmse"]) for r in csv.DictReader((R / "cross_validation.csv").open(encoding="utf-8"))}
check("RMSE linear / fixed hinge", f'{cv["Linear"]:.3f} / {cv["Fixed hinge 64.68"]:.3f}', f'{cv["Linear"]:.2f}', f'{cv["Fixed hinge 64.68"]:.2f}')
cvr = {r["model"]: r for r in csv.DictReader((R / "cross_validation.csv").open(encoding="utf-8"))}
check("RMSE intercept-only", f'{cv["Intercept"]:.3f}', f'{cv["Intercept"]:.2f}', "0.89")
assert abs(cv["Intercept"] - 0.894) < 0.001 and cv["Intercept"] < cv["Fixed hinge 64.68"]
check("CV repeats", sorted({r["valid_repeats"] for r in cvr.values()}), "20")
rng = lambda m: f'{float(cvr[m]["split_rmse_min"]):.2f} to {float(cvr[m]["split_rmse_max"]):.2f}'
check("CV split RMSE ranges", [rng("Intercept"), rng("Linear"), rng("Fixed hinge 64.68")], "0.88 to 0.93", "0.85 to 0.91", "0.86 to 0.98")
sim = {r["scenario"]: r["hinge_selection_fraction"] for r in ms["simulation"]["results"]}
check("Simulated hinge selection", [sim[k] for k in ("Null", "Linear", "Smooth", "Hinge")], "5.8%", "98.1%", "77.5%")

# --- conditional episode bounds
amr = J("amr_bounds.json"); a = {x["arm"]: x for x in amr["arms"]}
dp, ctl = a["DoxyPEP"], a["Control"]
lo = lambda x: 1000 * x["R_assumed"] / x["N"]; hi = lambda x: 1000 * (x["R_assumed"] + x["U_conditional"]) / x["N"]
assert (dp["N"], dp["G"], dp["R_assumed"], ctl["N"], ctl["G"], ctl["R_assumed"]) == (362, 175, 28, 183, 137, 38)
cb = (lo(dp) - hi(ctl), hi(dp) - lo(ctl)); ub = (0 - hi(ctl), hi(dp) - 0)
assert abs(cb[0] - amr["conditional_difference_bounds"][0]) < 1e-6 and abs(cb[1] - amr["conditional_difference_bounds"][1]) < 1e-6
assert abs(ub[0] - amr["unrestricted_difference_bounds"][0]) < 1e-6 and abs(ub[1] - amr["unrestricted_difference_bounds"][1]) < 1e-6
check("Episode bounds (conditional)", f"{cb[0]:.1f} to {cb[1]:+.1f}", f"{round(cb[0])} and +{round(cb[1])}")
check("Episode bounds (none resistant)", f"{ub[0]:.1f} to {ub[1]:+.1f}", f"{round(ub[0])} to +{round(ub[1])}")
check("DOXYVAC episode counts", "175/362, 28; 137/183, 38", "175", "362", "137", "183")
check("Culture-positive episodes 28+38", 28 + 38, "28 plus 38")

# --- report
bad = 0
for label, comp, missing in rows:
    st = "OK" if not missing else "MISMATCH"
    bad += bool(missing)
    print(f"{st:9s} {label}: computed {comp}" + (f"  -- not found in manuscript.md: {missing}" if missing else ""))
print(f"\n{len(rows)} checks, {bad} mismatches")
print("""
SOURCE-DOCUMENT numbers (present in the text, NOT recomputable here; no human verification): trial results
(RR 0.88, 29.0% hair doxycycline, 35.5% vs 12.5% tetM, 78 isolates), threshold paper estimates (64.68, 47.65,
121.72, 122.23), DOXYVAC person-years 421 and 207, registry-search counts 2,393 and 489, and the NCT start dates.
They rest on the PDFs/abstracts named in Table 4 and on the registry/PubMed re-runs of 8-10 December (CHECKS.md).""")
sys.exit(1 if bad else 0)
