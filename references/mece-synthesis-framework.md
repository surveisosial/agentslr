# MECE Synthesis & In-Sentence Cross-Comparison Framework

## 1. What Distinguishes a Q1 Review from a Low-Tier Summary?

A weak literature review reads like an annotated bibliography:
> *"Smith et al. (2022) proposed Method A and achieved 85% accuracy. Next, Jones et al. (2023) introduced Method B and tested it on Dataset Y. Furthermore, Wang et al. (2024) explored Method C..."*

A **Q1-grade SLR** synthesizes literature into a conceptual taxonomy and executes **in-sentence cross-comparison**:
> *"While early parameter-efficient fine-tuning approaches (Smith et al., 2022) minimize GPU memory consumption by freezing lower layers, they suffer substantial degradation when evaluated on out-of-distribution reasoning tasks; in contrast, dynamic routing adapters (Jones et al., 2023; Wang et al., 2024) recover 94% of full-tuning accuracy under distribution shift, albeit at the expense of a 15–20% latency overhead during multi-batch inference."*

---

## 2. MECE Taxonomy Formulation
Organize primary studies into branches that are **Mutually Exclusive, Collectively Exhaustive (MECE)**:
- **Mutually Exclusive**: Every paper fits primarily into one clear paradigm, design choice, or level of the taxonomy (no overlapping, vague buckets).
- **Collectively Exhaustive**: Every included paper in the corpus finds a legitimate home within the taxonomy; no primary study is omitted.

### Common MECE Archetypes for Systems/AI/SE Reviews:
1. **By Architecture / Mechanism**: Rule-based vs. Statistical vs. Deep Learning vs. Neuro-symbolic / Agentic.
2. **By Optimization Objective**: Latency-centric vs. Memory-constrained vs. Accuracy/Quality-maximizing vs. Privacy-preserving.
3. **By Deployment Layer**: Hardware/Edge vs. Middleware/Orchestration vs. Cloud/Distributed vs. User-Interface.

---

## 3. The Comprehensive Data Extraction Matrix (Strict Anti-Template-Cloning Rule)

> **CRITICAL INTEGRITY RULE (`NO FAKE MATRIX SCRIPT`)**:
> 1. Agen **DILARANG KERAS** menulis skrip Python (seperti `build_matrix.py`) yang menggunakan percabangan `if/elif/else` berdasarkan kata kunci di judul (`title.lower()`) untuk menyalin-tempel (*copy-paste*) kalimat `methodology`, `mechanism`, `key_finding`, atau `boundary_condition` yang sama persis ke puluhan studi sekaligus!
> 2. Agen **DILARANG KERAS** mengisi matriks ekstraksi menggunakan memori internal LLM (*"Parametric Scientific Knowledge Base"*) untuk paper yang belum diunduh berkas PDF-nya!
> 3. Setiap baris studi `[S01]` hingga `[Sxx]` di dalam `data_extraction_matrix.json` dan `04_data_extraction_matrix.md` **WAJIB** diekstrak secara individual dari pembacaan teks berkas PDF fisik (`pymupdf` / `pypdf`) di folder `papers/`, dengan mencatat:
>    - Desain metode & ukuran sampel spesifik ($N = \dots$) dari paper tersebut.
>    - Negara / populasi / dataset spesifik yang diuji.
>    - Metrik statistik / temuan empiris spesifik paper tersebut.
>    - Keterbatasan / *boundary condition* spesifik paper tersebut.
> 4. **Audit Keunikan Otomatis**: Sebelum lanjut ke penulisan bab (Stage 6), sistem wajib memverifikasi bahwa **0% baris di dalam `data_extraction_matrix.json` memiliki teks `key_finding` atau `methodology` yang identik satu sama lain**.

Extract every included study into a structured comparison table (include the `Anchor Alignment` column whenever `epistemological_mode` is `enrichment` or `falsification`):

| Study [ID/Ref] | Year | Paradigm / Category | Specific Method & Sample ($N$) | Dataset / Context | Primary Evaluation Metric(s) | Specific Empirical Finding | Anchor Alignment (`CORROBORATES` / `EXTENDS` / `QUALIFIES` / `FALSIFIES` / `NULL_EFFECT`) | Unresolved Limitation / Boundary Condition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `[S01]` | 2024 | ... | ... | ... | ... | ... | ... | ... |

---

## 4. Tension, Contradiction, and Research Gap Analysis

A high-impact SLR does not gloss over contradictions between papers; it illuminates them:

1. **Identify Opposing Findings**: When Paper A says "Technique X improves performance" while Paper B says "Technique X degrades performance":
   - Inspect their differences in:
     * Dataset scale & distribution (e.g., synthetic vs. noisy real-world data).
     * Hardware & latency budget.
     * Evaluation metrics (e.g., micro-F1 vs. macro-F1, peak memory vs. average throughput).
2. **Condition-Based Resolution**: Explain *under what boundary conditions* each claim holds true.
3. **The Evidence-Driven Future Research Agenda (No Generic Boilerplate)**:
   Every priority item inside **Future Research Agenda** MUST trace directly to concrete empirical signals found in the corpus — never generic closing remarks like *"more research is needed"*. Trace each recommendation to at least one of these **4 Corpus Signals**:
   - **Signal 1 — Coverage Funnel Deficits (Tier C / Tier D)**: Explicitly specify whether the gap is caused by an *Access Barrier* (recommend obtaining institutional full-text access / replication extraction) or *True Literature Scarcity* (recommend new primary fieldwork/experiments).
   - **Signal 2 — Unresolved Contradictions & High Heterogeneity ($I^2 > 50\%$)**: Identify conflicting findings across branches and propose moderator tests or harmonized benchmarks to resolve them.
   - **Signal 3 — Enrichment / Falsification Residual Anomalies**: Highlight boundary conditions where the anchor theory/paper breaks down (`QUALIFIES` / `FALSIFIES` / `NULL_EFFECT`) and specify follow-up falsification or extension studies.
   - **Signal 4 — Methodological & Geographic Skew**: Pinpoint over-represented WEIRD samples, cross-sectional designs, or missing longitudinal/causal evaluations.

   Also articulate across the 3 classic dimensions for each major branch in the taxonomy:
   1. *Theoretical / Algorithmic Open Problem* (what conceptual or mathematical modeling is missing).
   2. *Empirical / Benchmark Open Problem* (what testbeds, datasets, or longitudinal cohorts are lacking).
   3. *Deployment / Policy Open Problem* (scalability, equity, privacy, ethics, cost).
