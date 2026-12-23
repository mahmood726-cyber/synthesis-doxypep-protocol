"""Copy the small, public result files that the manuscript numbers rest on from the external local
working folder into ./results, with SHA-256 of every source file. Read-only on the source.
Usage: python extract_results.py <path-to-working-folder>   (UTF-8 output)
The blinded human-queue manifest and the review packet answers are never opened."""
import csv, hashlib, json, shutil, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
if len(sys.argv) != 2:
    sys.exit("usage: python extract_results.py <working-folder>")
SRC = Path(sys.argv[1])
if not SRC.is_dir():
    sys.exit("source folder not found: " + str(SRC))

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def jload(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def jdump(obj, name):
    (OUT / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

hashes = {}
def used(rel):
    p = SRC / rel
    if not p.is_file():
        sys.exit("missing required source file: " + rel)
    hashes[rel] = sha(p)
    return p

# 1 verbatim copies of small result files
for rel, name in [("results/actual-screening-workload.json", "screening_summary.json"),
                  ("results/screening-integrity.json", "screening_integrity.json"),
                  ("results/data_availability.json", "data_availability.json"),
                  ("results/figure4_reproduction.csv", "figure4_reproduction.csv"),
                  ("results/meeting/cross_validation.csv", "cross_validation.csv")]:
    shutil.copyfile(used(rel), OUT / name)

# 2 search / screening ledger counts derived from the preserved ledgers
ledger = jload(used("screening/ai_decisions/v2.2/input-ledger.json"))
pubmed = jload(used("search/deduplication/pubmed_records.json"))
ctgov = jload(used("search/deduplication/ctgov_trials.json"))
packet = jload(used("verification/packet.json"))  # blinded packet; ids and counts only are read
tasks = Counter(t["id"].split(":")[0] for t in packet["tasks"])
jdump({"input_ledger_records": len(ledger),
       "input_ledger_by_prefix": dict(Counter(r["id"].split(":")[0] for r in ledger)),
       "input_ledger_unique_ids": len({r["id"] for r in ledger}),
       "pubmed_records_file": len(pubmed), "ctgov_records_file": len(ctgov),
       "packet_screening_tasks_by_prefix": {k: tasks[k] for k in ("PMID", "CTGOV")},
       "note": "ctgov_records_file counts records after the working folder's deduplication; the 489 for the term 'doxycycline' alone is a registry re-run count and is not in this ledger."},
      "search_ledger_counts.json")

# 3 month-6 RNA observations and exploratory outputs
mol = jload(used("results/meeting/molecular.json"))
prim, rel = mol["primary"], mol["relative"]
if len(prim["observed"]) != len(rel["observed"]):
    sys.exit("observed arrays differ in length")
with (OUT / "month6_rna_observed.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["doses", "arm", "outcome_ercc_normalised_asinh", "outcome_tetracycline_percentage"])
    for a, b in zip(prim["observed"], rel["observed"]):
        if a["doses"] != b["doses"] or a["arm"] != b["arm"]:
            sys.exit("observed rows are not aligned between the two outcome scales")
        w.writerow([a["doses"], a["arm"], a["outcome"], b["outcome"]])
jdump({"n": prim["n"], "arm_counts": prim["arm_counts"], "above_published_breakpoint": prim["above_published_breakpoint"],
       "exposure_range": prim["exposure_range"], "dna_month6": mol["dna_month6"], "simulation": mol["simulation"]},
      "molecular_summary.json")

# 4 episode bounds (without the 101 x 101 surface)
amr = jload(used("results/meeting/amr_conditional.json"))
jdump({k: amr[k] for k in ("status", "analysis", "population", "unit", "assumption", "arms",
                           "conditional_difference_bounds", "unrestricted_difference_bounds")}, "amr_bounds.json")

(OUT / "SOURCE_SHA256.json").write_text(json.dumps(
    {"note": "SHA-256 of the external source files the files in this folder were taken from (path relative to the local working folder, which is not public).",
     "sources": dict(sorted(hashes.items()))}, indent=2) + "\n", encoding="utf-8")
print("wrote", len(list(OUT.iterdir())), "files to", OUT)
