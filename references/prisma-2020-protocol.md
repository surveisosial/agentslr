# PRISMA 2020 Protocol & Quality Gate for Q1 SLR Papers

## 1. Overview
Every Q1-grade Systematic Literature Review (SLR) must follow the **PRISMA 2020 statement** (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) or Kitchenham Guidelines (for Software Engineering & Applied Computer Science).

A Q1 SLR is judged by five non-negotiable criteria:
1. **Reproducibility**: Explicit database queries, timestamps, and exact hit counts.
2. **Exhaustiveness & Triangulation**: Multi-database coverage (not relying on a single engine).
3. **Traceability**: Transparent screening logs with concrete exclusion rationales.
4. **Critical Synthesis**: Thematic MECE taxonomy, comparing methods under boundary conditions rather than summarizing paper-by-paper.
5. **Scholarly Integrity**: Zero hallucinated citations, verified context attribution.

---

## 2. Phase 0: Scoping & Research Question Formulation

Before searching, define the scope using a formal structural framework:

### Framework Selection:
* **PICO / PICOS** (Quantitative / Technology / Interventions):
  * **P**opulation / Problem (e.g., Enterprise LLM applications, IoT sensor networks)
  * **I**ntervention / Methodology (e.g., Retrieval-Augmented Generation, Quantization)
  * **C**omparison / Baseline (e.g., Standard fine-tuning, Dense models)
  * **O**utcome / Metrics (e.g., Hallucination rate, Inference latency, Energy consumption)
  * **S**tudy Design (e.g., Empirical benchmark, Case study)
* **CIMO** (Management / Information Systems / Organizational Context):
  * **C**ontext, **I**ntervention, **M**echanisms, **O**utcomes
* **SPIDER** (Qualitative / Mixed Methods / Governance):
  * **S**ample, **P**henomenon of **I**nterest, **D**esign, **E**valuation, **R**esearch type

### Freezing Research Questions (Flexible 1–5 RQs):
Research Questions must be frozen during Stage 1. While a 3-RQ structure is a standard template for comprehensive SLRs, the number of RQs is flexible (1, 2, or more) based on the researcher's specific scope:
* **Canonical RQ1 (Landscape & Taxonomy)**: What are the prevailing paradigms, architectures, or taxonomy classifications in [Topic]?
* **Canonical RQ2 (Comparative Efficacy & Trade-offs)**: How do these approaches compare under differing operational contexts, constraints, and metrics?
* **Canonical RQ3 (Gaps & Future Agenda)**: What are the unresolved tensions, failure modes, and open research directions?
*(Note: Focused reviews may formulate 1–2 targeted RQs, whereas multi-method reviews may have 4–5 specific sub-questions).*

---

## 3. Inclusion & Exclusion (I/E) Criteria Matrix

Must be established *a priori*:

| Criterion | Inclusion Criteria (IC) | Exclusion Criteria (EC) |
| :--- | :--- | :--- |
| **Topic Relevance** | Papers directly addressing [Problem] and [Intervention]. | Papers merely mentioning [Topic] as passing keyword without evaluation. |
| **Publication Type** | Peer-reviewed journal articles, top conference proceedings, seminal preprints (if high-impact). | Editorials, keynotes, tutorial summaries, extended abstracts (<4 pages), patents. |
| **Timeframe** | Defined range (e.g., 2019–2026 for LLMs). | Out of specified temporal window unless seminal baseline. |
| **Language** | English. | Non-English without authoritative peer-reviewed translation. |
| **Empirical Rigor** | Contains reproducible experiments, formal proofs, or validated empirical data. | Pure opinion pieces, unverified marketing whitepapers without code/data. |

---

## 4. PRISMA 2020 Flow Tracking Template

The review must log numbers across all 4 stages of the PRISMA 2020 diagram:

```
[ IDENTIFICATION ]
- Records identified from Databases:
    * OpenAlex: n = ___
    * arXiv: n = ___
    * PubMed / Europe PMC: n = ___
    * Semantic Scholar / Other: n = ___
- Records removed before screening:
    * Duplicate records removed: n = ___
    * Ineligible by automation tools: n = ___

[ SCREENING ]
- Records screened (Title & Abstract): n = ___
- Records excluded at Title/Abstract stage: n = ___

[ ELIGIBILITY ]
- Full-text reports sought for retrieval: n = ___
- Full-text reports not retrieved (paywalled & unobtainable): n = ___
- Full-text reports assessed for eligibility: n = ___
- Full-text reports excluded, by explicit reason:
    * Reason 1 (Wrong scope/intervention): n = ___
    * Reason 2 (Lack of empirical evaluation): n = ___
    * Reason 3 (Short paper / non-peer-reviewed summary): n = ___

[ INCLUDED ]
- Final primary studies included in review: n = ___
```
