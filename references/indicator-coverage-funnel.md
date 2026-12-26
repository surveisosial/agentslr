# Graduated Indicator Coverage Funnel (Corong Kelengkapan per Indikator)

## 1. Purpose & Relationship to the Hard-Stop Gate
The **100% Full-Text Hard-Stop Gate** remains the strict default standard of **AgentSLR**. Whenever eligible papers can be retrieved through open access, campus SSO/VPN, or manual researcher download, the pipeline waits until 100% of full texts are physically verified inside `./papers/`.

However, field trials with lecturers and students highlight a common real-world scenario: across 5 research indicators, 4 indicators may achieve strong coverage while the 5th indicator reaches only 40% verified full texts (due to stubborn paywalls or genuine scarcity of published studies). Rather than forcing an all-or-nothing halt or fabricating claims from abstracts, AgentSLR provides **Graduated Indicator Coverage Funnel Mode** as a transparent, peer-review-safe companion to the Hard-Stop Gate.

---

## 2. The 4-Tier Coverage Decision Matrix

| Tier & Coverage | Eligibility Status | Impact on Statistical Meta-Analysis | Allowed Claim Strength in Prose | Automatic Pipeline Action |
| :--- | :--- | :--- | :--- | :--- |
| **Tier A (100%)** | **Full Synthesis Ready** *(Hard-Stop Default)* | Eligible for primary *pooled effect size*, heterogeneity ($I^2$), and subgroup tests. | **High Confidence** — Assertive language supporting main conclusions. | Proceed with zero coverage caveats. |
| **Tier B (80–99%)** | **Robust with Attrition Disclosure** | Eligible for primary *pooled effect size*, **mandatory leave-one-out sensitivity check**. | **Moderate–High** — Valid with explicit attrition note. | List unretrieved studies in Online Appendix & *Limitations*. |
| **Tier C (50–79%)** | **Tentative / Downgraded** | **Excluded** from primary pooled estimate; exploratory subgroup/descriptive summary only. | **Low–Moderate** — Mandatory *hedged language* ("preliminary indication", "limited to"). | Flag availability bias in *Limitations*. |
| **Tier D (<50%, e.g., 40%)** | **Critical Deficit** | **Strictly excluded** from pooled conclusion / meta-analysis main model. | **Insufficient Evidence** — Isolated descriptive observation only; no generalization. | Automatically **rerouted to Future Research Agenda** as a top priority. |

---

## 3. Root Cause Classification (Required When Coverage < 100%)
Every indicator below 100% MUST record its primary deficit root cause in `indicator_coverage.json`:
* **`access` (Access Barrier)**: Relevant papers are known to exist (identified during screening), but full texts are blocked by publisher paywalls, Cloudflare/bot checks, or unavailable institutional licenses.
* **`scarcity` (True Literature Scarcity)**: Very few primary studies actually measure this indicator or report usable full-text data in the scholarly record.

This distinction changes the **Future Research Agenda**:
* *Access Barrier* → Recommend obtaining institutional access / interlibrary loan / replication extraction of the missing DOIs.
* *True Literature Scarcity* → Recommend commissioning new primary empirical fieldwork / experiments to fill the genuine knowledge void.

---

## 4. Generating the Visual Funnel & Gate Output
Run the pure-Python standard-library generator:

```bash
python3 <skill_dir>/scripts/generate_coverage_funnel.py \
  --input <project_dir>/indicator_coverage.json \
  --outdir <project_dir>/figures
```

### Input JSON Schema (`indicator_coverage.json`)
```json
{
  "project": "Example SLR",
  "indicators": [
    {
      "code": "I1",
      "name": "Writing Efficiency & Productivity",
      "eligible": 20,
      "verified": 20,
      "root_cause": "ok"
    },
    {
      "code": "I5",
      "name": "Access Equity & Social Justice",
      "eligible": 10,
      "verified": 4,
      "root_cause": "access"
    }
  ]
}
```

### Outputs Produced
1. `indicator_coverage_funnel.svg` — Fluid-responsive vector SVG (`viewBox`) ready for inline embedding into PDF/DOCX/HTML.
2. `coverage_funnel_report.md` — Markdown 4-tier matrix table plus mandatory writing rules for *Results*, *Limitations*, *Conclusion*, and *Future Research Agenda*.
3. `coverage_funnel_summary.json` — Machine-readable tier gates automatically consumed by `scripts/run_meta_analysis.py`.
