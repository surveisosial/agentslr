# Two-Step Citation & Claim Verification Protocol (HKUST + ARIS Integrated)

## 1. The Core Golden Rule
> **"One fewer reference always beats one invented or misattributed reference."**

In a Q1 submission, a single hallucinated paper, incorrect author list, or misquoted empirical result can cause an immediate Desk Reject or severe loss of credibility with reviewers.

---

## 2. Four-Layer Verification Protocol (Retraction Gate + 3-Layer Audit)

Every primary paper and cited literature must pass the pre-synthesis Retraction Double-Check Gate plus three distinct verification layers:

### Layer 0: Multi-Source Retraction Double-Check Gate (Mandatory Before Synthesis)
No retracted publication may enter the included corpus, meta-analysis, or final `References` list. Run `scripts/check_retracted_papers.py` to perform automated cross-checking across multiple independent sources:
1. **OpenAlex API**: Inspects `is_retracted` boolean flag and publication `type`.
2. **Crossref API**: Inspects `update-to`, `updated-by`, `relation` retraction/withdrawal notices, and title markers (`RETRACTED:`, `Retraction of`, `Withdrawn:`).
3. **Europe PMC API**: Checks `pubTypeList` for `Retracted Publication` or `Retraction of Publication` (and `Expression of Concern`).
4. **Optional Local Retraction Watch CSV**: Cross-matches canonical DOIs if the researcher supplies a downloaded Retraction Watch dataset (`--retraction-watch-csv`).

```bash
python3 <skill_dir>/scripts/check_retracted_papers.py \
  --input <project_dir>/screened_corpus.json \
  --output <project_dir>/retraction_audit.json \
  --markdown <project_dir>/02b_retraction_audit.md
```
* **Policy**: Papers flagged `RETRACTED` are **immediately purged** (zero tolerance) and recorded transparently in the PRISMA 2020 flow diagram as *"Excluded: Retracted publication (n = X)"*. Papers flagged `EXPRESSION_OF_CONCERN` require explicit researcher review and cautionary disclosure if retained.

### Layer 1: Existence & Metadata Verification (External Index Match)
- Query DOI or exact canonical title + first author surname in OpenAlex, Crossref, Semantic Scholar, or DBLP.
- Verify:
  - Exact Paper Title
  - Canonical Authors & Author Order
  - Publication Year
  - Venue / Journal / Conference (e.g., IEEE S&P vs IEEE Access; CVPR vs workshop)
  - DOI / Canonical URL
- **Rule**: If not found in external databases, the paper receives `UNVERIFIABLE` and is immediately purged from the SLR corpus. Never retain an unconfirmed paper.

### Layer 2: Full-Text Quotation & Claim Accuracy
- Ensure that the specific capability, parameter, metric, or finding quoted in the SLR matches the actual text of the primary paper.
- With metadata / abstract only: do not speculate on specific unverified numerical performance or internal architectural details.
- Avoid inflating claims: If the primary paper reports "improves F1-score in 3 out of 5 small benchmarks", do not summarize it as "dramatically outperforms all baselines across all benchmarks".

### Layer 3: Context Appropriateness (The ARIS Standard)
- **Problem**: Real paper, real authors, but cited in an inappropriate or contradictory context.
- Examples of Wrong-Context Violations to Detect:
  - Citing a paper as supporting a technique when that paper was actually demonstrating its vulnerabilities or failure modes.
  - Citing a preliminary proof-of-concept as evidence of large-scale industrial viability.
  - Citing a survey paper as the primary inventor of an algorithm created by an earlier foundational paper.

---

## 3. Seven-Grade Verdict Matrix

| Grade | Meaning | Action in SLR |
| :--- | :--- | :--- |
| **VERIFIED** | Not retracted; DOI exists, metadata exact, context perfectly matches paper's findings. | Included in primary synthesis and tables. |
| **MINOR_DRIFT** | Paper exists, minor discrepancy in year (e.g. arXiv 2023 vs Journal 2024) or spelling. | Correct metadata; retain in review. |
| **EXPRESSION_OF_CONCERN** | Publisher issued an editorial expression of concern (not yet retracted). | Flag prominently; require researcher sign-off and caveat if cited. |
| **CONTEXT_MISMATCH** | Paper exists, but does not support the argument or is cited out of context. | Rewrite context to reflect actual findings, or replace citation. |
| **PAYWALL_METADATA_ONLY** | Paper confirmed in Crossref/OpenAlex, but full text unobtainable legally. | Restrict claims to validated abstract level only / route via Coverage Funnel. |
| **RETRACTED** | Flagged as retracted/withdrawn in OpenAlex, Crossref, Europe PMC, or Retraction Watch. | **PURGE IMMEDIATELY**. Zero tolerance. Log in PRISMA 2020 exclusion counts. |
| **UNVERIFIABLE** | Zero hits in OpenAlex, DBLP, Crossref, Semantic Scholar, or Google Scholar. | **PURGE IMMEDIATELY**. Zero tolerance. |
