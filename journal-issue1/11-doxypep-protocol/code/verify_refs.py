"""Resolve every reference in ../manuscript.md against Crossref (DOI) and PubMed (PMID).
Writes ../references_verification.csv. Usage: python verify_refs.py  (UTF-8, network needed)."""
import csv, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
md = (HERE / "manuscript.md").read_text(encoding="utf-8")
refs = re.findall(r"^(\d+)\. (.+)$", md.split("## References")[1], re.M)
UA = {"User-Agent": "reference-check/1.0 (mailto:none@example.org)"}
def get(url, tries=3):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception as e:
            err = e; time.sleep(2 * (i + 1))
    return {"_error": str(err)}
def norm(s): return re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", s).lower())
def get_text(url, tries=3):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read().decode("utf-8", "replace")
        except Exception as e:
            time.sleep(2 * (i + 1))
    return ""
rows = []
for n, text in refs:
    doi = re.search(r"doi:(\S+?)\.?(?:\s|$)", text); doi = doi.group(1).rstrip(".") if doi else ""
    pm = re.search(r"PMID: (\d+)", text); pm = pm.group(1) if pm else ""
    cr = get("https://api.crossref.org/works/" + urllib.parse.quote(doi)) if doi else {}
    m = cr.get("message", {})
    cr_title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (m.get("title") or [""])[0])).strip()
    cr_year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    cr_first = (m.get("author") or [{}])[0].get("family", "")
    pub = {}
    if pm:
        s = get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pm}&retmode=json")
        pub = s.get("result", {}).get(pm, {})
    isbn = ""
    if pm and pub and not pub.get("title"):
        # PubMed book records (e.g. the WHO guideline) have an empty esummary title: use efetch BookTitle and ISBN.
        xml = get_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pm}&retmode=xml")
        bt = re.search(r"<BookTitle[^>]*>([^<]+)</BookTitle>", xml)
        pub["title"] = bt.group(1) if bt else ""
        isbn = ",".join(re.findall(r"<Isbn>(\d+)</Isbn>", xml))
        pub["source"] = "PubMed book record"
    pm_title = pub.get("title", ""); pm_doi = next((a["value"] for a in pub.get("articleids", []) if a["idtype"] == "doi"), "")
    ms_title = text.split(". ", 2)[1] if text.count(". ") >= 2 else ""
    rows.append(dict(ref=n, doi=doi, pmid=pm, crossref_ok=bool(cr_title), crossref_year=cr_year, crossref_first_author=cr_first,
        title_match_crossref=norm(ms_title)[:40] == norm(cr_title)[:40] if cr_title else "",
        pubmed_ok=bool(pm_title), pubmed_doi=pm_doi, pubmed_doi_match=((pm_doi.lower() == doi.lower()) if doi else (pm_doi == "")) if pm else "",
        title_match_pubmed=norm(ms_title)[:40] == norm(pm_title)[:40] if pm_title else "",
        crossref_title=cr_title[:120], pubmed_title=pm_title[:120], pubmed_pubdate=pub.get("pubdate", ""),
        pubmed_source=pub.get("source", ""), pubmed_vol_pages=f'{pub.get("volume","")}:{pub.get("pages","")}', pubmed_isbn=isbn,
        isbn_in_manuscript=(any(i in re.sub(r"[-\s]", "", text) for i in isbn.split(",") if i) if isbn else "")))
    time.sleep(0.4)
out = HERE / "references_verification.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
bad = [r["ref"] for r in rows if not ((r["crossref_ok"] or not r["doi"]) and (r["pubmed_ok"] or not r["pmid"]) and r["title_match_crossref"] is not False and r["pubmed_doi_match"] is not False and r["title_match_pubmed"] is not False and r["isbn_in_manuscript"] is not False)]
print(len(rows), "refs; problems:", bad)
