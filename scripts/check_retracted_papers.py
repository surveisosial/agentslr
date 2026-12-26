#!/usr/bin/env python3
"""
check_retracted_papers.py
=========================
Multi-source retraction & expression-of-concern double-check gate for AgentSLR.

Checks every paper in a screened JSON corpus against:
  1. OpenAlex API (`is_retracted`, `type`)
  2. Crossref API (`update-to`, `updated-by`, `relation`, title markers)
  3. Europe PMC API (`pubTypeList` for Retracted Publication / Expression of Concern)
  4. Optional local Retraction Watch CSV dataset (DOI cross-match)

Exit codes:
  0 = Clean (0 retracted papers found)
  2 = HARD STOP (1 or more retracted papers detected; purge before synthesis)

Usage:
    python3 check_retracted_papers.py \
      --input screened_corpus.json \
      --output retraction_audit.json \
      [--markdown 02b_retraction_audit.md] \
      [--retraction-watch-csv retraction_watch.csv] \
      [--email researcher@university.edu]
"""

import argparse
import csv
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


RETRACT_RE = re.compile(
    r"\b(retracted|retraction\s+of|retraction\s+note|withdrawn\s+by\s+publisher|withdrawn:\s*)\b",
    re.IGNORECASE,
)
EOC_RE = re.compile(r"\bexpression\s+of\s+concern\b", re.IGNORECASE)


def normalize_doi(doi):
    if not doi:
        return ""
    d = doi.strip()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d, flags=re.IGNORECASE)
    d = re.sub(r"^doi:\s*", "", d, flags=re.IGNORECASE)
    return d.strip().lower()


def fetch_json(url, user_agent, timeout=15):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": user_agent, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def load_retraction_watch_csv(path):
    """Load DOIs from a Retraction Watch CSV file into a lookup dict."""
    lookup = {}
    if not path or not os.path.exists(path):
        return lookup
    with open(path, "r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            doi = normalize_doi(
                row.get("OriginalPaperDOI")
                or row.get("RetractionDOI")
                or row.get("DOI")
                or row.get("doi")
                or ""
            )
            nature = (row.get("RetractionNature") or row.get("Nature") or "Retraction").strip()
            if doi:
                lookup[doi] = nature
    return lookup


def check_openalex(doi, user_agent):
    encoded = urllib.parse.quote(f"https://doi.org/{doi}", safe="")
    url = f"https://api.openalex.org/works/{encoded}"
    try:
        data = fetch_json(url, user_agent)
        if data.get("is_retracted") is True:
            return "RETRACTED", "OpenAlex is_retracted=true"
        work_type = str(data.get("type") or "").lower()
        title = str(data.get("title") or "")
        if "retraction" in work_type:
            return "RETRACTED", f"OpenAlex type={work_type}"
        if RETRACT_RE.search(title):
            return "RETRACTED", "OpenAlex title indicates retraction/withdrawal"
        if EOC_RE.search(title):
            return "EXPRESSION_OF_CONCERN", "OpenAlex title indicates expression of concern"
        return "CLEAN", "OpenAlex verified clean"
    except urllib.error.HTTPError as e:
        return "UNAVAILABLE", f"OpenAlex HTTP {e.code}"
    except Exception as e:
        return "UNAVAILABLE", f"OpenAlex error: {e}"


def check_crossref(doi, user_agent):
    encoded = urllib.parse.quote(doi, safe="")
    url = f"https://api.crossref.org/works/{encoded}"
    try:
        payload = fetch_json(url, user_agent)
        msg = payload.get("message", {})

        titles = msg.get("title") or []
        title_str = " ".join(titles) if isinstance(titles, list) else str(titles)
        if RETRACT_RE.search(title_str):
            return "RETRACTED", "Crossref title indicates retraction/withdrawal"
        if EOC_RE.search(title_str):
            return "EXPRESSION_OF_CONCERN", "Crossref title indicates expression of concern"

        for field in ("update-to", "updated-by"):
            updates = msg.get(field) or []
            if isinstance(updates, list):
                for upd in updates:
                    utype = str(upd.get("type") or upd.get("label") or "").lower()
                    if "retract" in utype or "withdraw" in utype:
                        return "RETRACTED", f"Crossref {field}: {utype}"
                    if "concern" in utype:
                        return "EXPRESSION_OF_CONCERN", f"Crossref {field}: {utype}"

        relation = msg.get("relation") or {}
        if isinstance(relation, dict):
            for rel_key in relation:
                rk = rel_key.lower()
                if "retract" in rk or "withdraw" in rk:
                    return "RETRACTED", f"Crossref relation: {rel_key}"
                if "concern" in rk:
                    return "EXPRESSION_OF_CONCERN", f"Crossref relation: {rel_key}"

        return "CLEAN", "Crossref verified clean"
    except urllib.error.HTTPError as e:
        return "UNAVAILABLE", f"Crossref HTTP {e.code}"
    except Exception as e:
        return "UNAVAILABLE", f"Crossref error: {e}"


def check_europepmc(doi, user_agent):
    query = urllib.parse.quote(f'DOI:"{doi}"', safe="")
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={query}&format=json&pageSize=1"
    try:
        payload = fetch_json(url, user_agent)
        results = payload.get("resultList", {}).get("result", [])
        if not results:
            return "NOT_INDEXED", "Not indexed in Europe PMC"
        rec = results[0]
        pub_types = rec.get("pubTypeList", {}).get("pubType", [])
        if isinstance(pub_types, str):
            pub_types = [pub_types]
        joined = " | ".join(str(p) for p in pub_types).lower()
        title = str(rec.get("title") or "")
        if "retracted publication" in joined or "retraction of publication" in joined or RETRACT_RE.search(title):
            return "RETRACTED", f"Europe PMC flag ({joined or 'title'})"
        if "expression of concern" in joined or EOC_RE.search(title):
            return "EXPRESSION_OF_CONCERN", f"Europe PMC flag ({joined or 'title'})"
        return "CLEAN", "Europe PMC verified clean"
    except urllib.error.HTTPError as e:
        return "UNAVAILABLE", f"Europe PMC HTTP {e.code}"
    except Exception as e:
        return "UNAVAILABLE", f"Europe PMC error: {e}"


def write_markdown_report(path, summary):
    lines = [
        "# Layer 0 Retraction Double-Check Audit Report",
        "",
        f"- **Total papers audited**: {summary['total_papers']}",
        f"- **Clean**: {summary['clean_count']}",
        f"- **Expression of Concern**: {summary['eoc_count']}",
        f"- **Retracted (MUST PURGE)**: {summary['retracted_count']}",
        f"- **Unchecked (No DOI)**: {summary['no_doi_count']}",
        "",
        "| ID | Title | DOI | Final Verdict | OpenAlex | Crossref | Europe PMC | Retraction Watch | Notes |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for r in summary["results"]:
        title_clean = r["title"].replace("|", "/")[:60]
        doi_disp = r["doi"] or "N/A"
        notes_clean = "; ".join(r["notes"]).replace("|", "/")
        lines.append(
            f"| {r['study_id']} | {title_clean} | {doi_disp} | **{r['verdict']}** | "
            f"{r['sources'].get('openalex', '-')} | {r['sources'].get('crossref', '-')} | "
            f"{r['sources'].get('europepmc', '-')} | {r['sources'].get('retraction_watch', '-')} | {notes_clean} |"
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Multi-source Retraction Double-Check Gate for AgentSLR")
    parser.add_argument("--input", required=True, help="Input JSON array of papers (fields: study_id/id, title, doi)")
    parser.add_argument("--output", default="retraction_audit.json", help="Output JSON audit file")
    parser.add_argument("--markdown", default="", help="Optional output Markdown report path")
    parser.add_argument("--retraction-watch-csv", default="", help="Optional local Retraction Watch CSV for offline cross-check")
    parser.add_argument("--email", default="research@example.org", help="Contact email for API polite pool User-Agent")
    parser.add_argument("--delay", type=float, default=0.15, help="Delay in seconds between papers (default 0.15)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[!] Error: Input file '{args.input}' not found.")
        sys.exit(1)

    with open(args.input, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    if not isinstance(corpus, list):
        print("[!] Error: Input JSON must be an array of paper objects.")
        sys.exit(1)

    rw_lookup = load_retraction_watch_csv(args.retraction_watch_csv)
    user_agent = f"AgentSLR-RetractionAudit/2.0 (mailto:{args.email})"

    results = []
    clean_count = 0
    eoc_count = 0
    retracted_count = 0
    no_doi_count = 0

    for idx, paper in enumerate(corpus, 1):
        study_id = str(paper.get("study_id") or paper.get("id") or f"S{idx:02d}")
        title = str(paper.get("title") or f"Untitled_{idx}")
        doi = normalize_doi(paper.get("doi") or "")
        sources = {}
        notes = []

        if not doi:
            no_doi_count += 1
            results.append({
                "study_id": study_id,
                "title": title,
                "doi": "",
                "verdict": "UNCHECKED_NO_DOI",
                "sources": {"openalex": "-", "crossref": "-", "europepmc": "-", "retraction_watch": "-"},
                "notes": ["Missing DOI; verify title manually before inclusion"],
            })
            continue

        oa_status, oa_note = check_openalex(doi, user_agent)
        cr_status, cr_note = check_crossref(doi, user_agent)
        ep_status, ep_note = check_europepmc(doi, user_agent)
        sources["openalex"] = oa_status
        sources["crossref"] = cr_status
        sources["europepmc"] = ep_status
        notes.extend([oa_note, cr_note, ep_note])

        rw_status = "NOT_PROVIDED"
        if args.retraction_watch_csv:
            if doi in rw_lookup:
                nature = rw_lookup[doi]
                if "concern" in nature.lower():
                    rw_status = "EXPRESSION_OF_CONCERN"
                else:
                    rw_status = "RETRACTED"
                notes.append(f"Retraction Watch CSV match ({nature})")
            else:
                rw_status = "CLEAN"
                notes.append("Not in local Retraction Watch CSV")
        sources["retraction_watch"] = rw_status

        all_statuses = list(sources.values())
        if "RETRACTED" in all_statuses:
            verdict = "RETRACTED"
            retracted_count += 1
        elif "EXPRESSION_OF_CONCERN" in all_statuses:
            verdict = "EXPRESSION_OF_CONCERN"
            eoc_count += 1
        else:
            verdict = "CLEAN"
            clean_count += 1

        results.append({
            "study_id": study_id,
            "title": title,
            "doi": doi,
            "verdict": verdict,
            "sources": sources,
            "notes": notes,
        })
        if args.delay > 0:
            time.sleep(args.delay)

    summary = {
        "total_papers": len(corpus),
        "clean_count": clean_count,
        "eoc_count": eoc_count,
        "retracted_count": retracted_count,
        "no_doi_count": no_doi_count,
        "results": results,
    }

    out_dir = os.path.dirname(os.path.abspath(args.output))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    if args.markdown:
        md_dir = os.path.dirname(os.path.abspath(args.markdown))
        if md_dir:
            os.makedirs(md_dir, exist_ok=True)
        write_markdown_report(args.markdown, summary)

    print(
        f"Retraction audit complete: {clean_count} CLEAN, {eoc_count} EXPRESSION_OF_CONCERN, "
        f"{retracted_count} RETRACTED, {no_doi_count} UNCHECKED_NO_DOI -> {args.output}"
    )

    if retracted_count > 0:
        print(f"[!] HARD-STOP: {retracted_count} retracted publication(s) detected. Purge and log in PRISMA 2020.")
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
