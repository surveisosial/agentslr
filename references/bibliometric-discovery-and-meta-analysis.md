# Bibliometric Discovery (Upstream) & Statistical Meta-Analysis (Downstream)

## 1. Clear Separation of Roles
Bibliometric mapping and statistical meta-analysis solve **two different problems** and must NOT be conflated:

| Dimension | Upstream Bibliometric Mapping (Stage 1) | Downstream Statistical Meta-Analysis (Stage 5B) |
| :--- | :--- | :--- |
| **Core Goal** | Find missing papers, map research clusters, and visualize thematic landscapes. | Quantitatively pool empirical effect sizes across comparable primary studies. |
| **Typical Outputs** | Citation snowballing lists, keyword co-occurrence clusters, thematic overlap maps. | Pooled effect size, 95% CI, Cochran's $Q$, Higgins' $I^2$, $\tau^2$, Forest Plot, Funnel Plot, Egger's test. |
| **Data Required** | Titles, abstracts, keywords, authors, citations, DOIs. | Quantitative statistics from verified full-text PDFs ($N$, mean/SD, $r$, OR, $t$, $F$, SE). |
| **Position in Pipeline** | **Stage 1** (Retrieval & Mapping) | **Stage 5B** (After Full-Text Verification & Coverage Funnel Gate) |

---

## 2. Stage 1: Upstream Bibliometric Discovery & Paper Mapping
Inspired by systematic bibliometric-SLR workflows (such as B-SLR / PRISMA 2020 integrations), AgentSLR can run an upstream discovery pass to strengthen corpus completeness before final screening:

1. **Seed-Paper Snowballing (1 Round Backward & Forward)**:
   - Take seed/anchor papers placed in `<project_dir>/paradigma/`.
   - Use OpenAlex API (`referenced_works` for backward chaining; `cited_by_api_url` for forward chaining) to catch foundational or recent studies missed by pure Boolean keyword queries.
2. **Keyword Co-Occurrence & Thematic Clustering**:
   - Inspect dominant keyword clusters and co-occurring terms across retrieved records to surface synonymous terminology and refine Boolean queries.
3. **Thematic Overlap Inspection**:
   - Check intersections between analytical pillars/indicators to expose isolated sub-literatures or unbridged silos before locking the screening corpus.
4. **Optional External Mapping**:
   - Export clean RIS/CSV/BibTeX tables so researchers who want network visualizations (e.g., VOSviewer Online or R `bibliometrix`/`biblioshiny`) can plot document coupling, co-citation, and country collaboration networks locally.

---

## 3. Stage 5B: Downstream Quantitative Statistical Meta-Analysis
When the Stage 0 brief enables meta-analysis (`meta_analysis_enabled: true`) and included full-text studies report comparable quantitative outcomes:

### Supported Effect-Size Metrics (Standardize Before Pooling)
* **Standardized Mean Difference**: Hedges' $g$ (preferred for small samples) or Cohen's $d$.
* **Correlation**: Pearson's $r$ transformed to Fisher's $z$ for variance stability, then back-transformed for reporting.
* **Binary / Odds**: Log Odds Ratio ($\log\text{OR}$) or Log Risk Ratio ($\log\text{RR}$).

### Mandatory Statistical Outputs
1. **Fixed-Effect & Random-Effects (DerSimonian–Laird) Models**: Pooled estimate, 95% confidence interval, $z$-statistic, two-tailed $p$-value.
2. **Heterogeneity Diagnostics**: Cochran's $Q$, $df$, $p_Q$, Higgins' $I^2$ (low ~25%, moderate ~50%, high ~75%), and between-study variance $\tau^2$.
3. **Sensitivity Check**: Leave-one-out pooled range to verify no single study dominates the conclusion.
4. **Publication Bias Screening**: Egger's regression intercept test (when $k \ge 5$) and visual **Funnel Plot** symmetry inspection.
5. **Visual Figures**: Fluid-responsive vector SVGs (`forest_plot.svg` and `funnel_plot.svg`) embedded inline into PDF/DOCX/HTML.

### Mandatory Coverage Funnel Gate Integration
Before pooling any indicator, pass `--coverage-summary <coverage_funnel_summary.json>` to `run_meta_analysis.py`:
* **Tier A (100%)** → Pooled in primary meta-analysis.
* **Tier B (80–99%)** → Pooled in primary meta-analysis **with mandatory leave-one-out sensitivity flag**.
* **Tier C (50–79%)** → Flagged as **exploratory only** (excluded from primary pooled claim).
* **Tier D (<50%)** → **Strictly excluded** from pooled estimate; rerouted to *Future Research Agenda*.

---

## 4. Running the Meta-Analysis Script
Zero external packages required (Python 3 standard library only):

```bash
python3 <skill_dir>/scripts/run_meta_analysis.py \
  --input <project_dir>/meta_analysis_data.json \
  --outdir <project_dir>/figures \
  --coverage-summary <project_dir>/figures/coverage_funnel_summary.json
```

### Input JSON Schema (`meta_analysis_data.json`)
```json
{
  "project": "Example SLR",
  "metric_label": "Hedges' g",
  "null_value": 0.0,
  "indicators": [
    {
      "code": "I1",
      "name": "Writing Efficiency",
      "studies": [
        { "study_id": "S01", "label": "Smith et al. (2023)", "effect_size": 0.52, "se": 0.14 },
        { "study_id": "S02", "label": "Lee & Kim (2024)", "effect_size": 0.41, "variance": 0.018 }
      ]
    }
  ]
}
```
