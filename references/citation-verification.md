# Two-Step Citation & Claim Verification Protocol (HKUST + ARIS Integrated)

## 1. The Core Golden Rule
> **"One fewer reference always beats one invented or misattributed reference."**

In a Q1 submission, a single hallucinated paper, incorrect author list, or misquoted empirical result can cause an immediate Desk Reject or severe loss of credibility with reviewers.

---

## 2. Three-Layer Verification Protocol

Every primary paper and cited literature must pass three distinct verification layers:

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

## 3. Five-Grade Verdict Matrix

| Grade | Meaning | Action in SLR |
| :--- | :--- | :--- |
| **VERIFIED** | DOI exists, metadata exact, context perfectly matches paper's findings. | Included in primary synthesis and tables. |
| **MINOR_DRIFT** | Paper exists, minor discrepancy in year (e.g. arXiv 2023 vs Journal 2024) or spelling. | Correct metadata; retain in review. |
| **CONTEXT_MISMATCH** | Paper exists, but does not support the argument or is cited out of context. | Rewrite context to reflect actual findings, or replace citation. |
| **PAYWALL_METADATA_ONLY** | Paper confirmed in Crossref/OpenAlex, but full text unobtainable legally. | Restrict claims to validated abstract level only. |
| **UNVERIFIABLE** | Zero hits in OpenAlex, DBLP, Crossref, Semantic Scholar, or Google Scholar. | **PURGE IMMEDIATELY**. Zero tolerance. |
