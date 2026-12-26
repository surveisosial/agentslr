# SOP: The Mandatory "Grill-Me" Interactive Scoping Interview

## 1. Purpose & Philosophy
A weak SLR starts with an unrefined topic (e.g., *"a survey on social media and politics"*), which inevitably leads to generic search queries, bloated corpus size, and eventual desk rejection at Q1 journals.

**The "Grill-Me" SOP is mandatory before Stage 1 (Search & Retrieval).**  
It forces a structured interview using the interactive `ask_question` tool to drill into the user's research intent, surface hidden assumptions, resolve trade-offs, and produce a **Frozen Research Brief** with crystal-clear, non-negotiable Research Questions (RQs) — flexible in count (1, 2, 3, or 4–5 RQs) tailored to the scope of the review.

---

## 2. Interactive Tool Enforcement (`ask_question`)

The agent **MUST NOT** merely ask open-ended questions in plain text prose.  
The agent **MUST** call the native interactive tool `ask_question` to render an actionable modal interface with curated options that the user can directly select or write in.

### Protocol for Designing Questions:
1. **Options as Direct User Responses**: Format every option as the user's personal statement (e.g., *"Kembalinya figur politik masa lalu..."*, not *"The agent will analyze..."*).
2. **Substantive Choices**: Provide 3–4 realistic, domain-grounded alternatives representing real academic debates.
3. **Recommended Option**: Always mark the most analytically sound or publication-viable option with the `(Recommended)` prefix.
4. **No Artificial Numbering**: Do not prefix options with numbers or letters (e.g. `1.`, `A.`) as the UI formats them automatically.
5. **No "Other" Option**: Do not manually add an "Lainnya / Other" option; the interactive tool renders a write-in input box by default.

---

## 3. The 4-Round Grilling & Setup Cadence

### Round 0: Institutional Access & Library License Audit (MANDATORY MODAL)
> **Strict Rule**: By default, the agent MUST ALWAYS prompt the researcher at the very beginning regarding their institutional library access, subscriptions, and API keys. This ensures the scraping and retrieval pipeline maximizes access to paywalled literature from the outset.

* **Modal Question Prompt**: *"Koneksi & Lisensi Perpustakaan Akademik: Akses kelembagaan apa yang Anda miliki untuk penelusuran paper non-open access?"*
* **Modal Options**:
  1. `(Recommended)` Memiliki Akun Kampus / SSO Universitas (Akses VPN, EZProxy, atau web perpustakaan kampus) + Zotero lokal.
  2. Memiliki Akun Kampus & Institutional API Key resmi (Elsevier Scopus / ScienceDirect / Springer / IEEE Xplore).
  3. Mengandalkan Open Access Murni (OpenAlex, PubMed, arXiv, Unpaywall Green OA) tanpa login kampus.
  4. Memiliki koleksi PDF pribadi yang akan ditaruh di folder lokal `papers/`.
* **System Action**: If the user has university access, configure the retrieval pipeline to log institutional download links, enable Scopus/Elsevier integration where API keys exist, and prepare the project `papers/` directory for local ingestion.

### Round 1: Strategic Scoping & Seed Paradigm Papers (MANDATORY MODAL)
* **Question 1 (Domain & Phenomenon)**: Where does this SLR reside? What is the empirical puzzle?
* **Question 2 (Target Venue / Benchmark)**: What specific Q1 journal or tier (e.g., *Political Psychology*, *ACM CSUR*, *IEEE Trans*, *MISQ*) is the standard benchmark?
* **Question 3 (Initial Motivation / Research Urgency)**: Why write this review now? (Fragmented literature, outdated prior surveys, conflicting empirical results, or emergence of a new socio-technical phenomenon).
* **Question 4 (MANDATORY CHECK: Seed / Paradigm Papers)**: *"Apakah Anda sudah memiliki paper acuan awal (seed/anchor papers), kerangka teori kunci, atau paradigma dasar yang ingin dijadikan landasan pencarian paper baru?"*
  * **Modal Options**:
    1. `(Recommended)` Ya, saya memiliki beberapa paper acuan/paradigma (saya akan memasukkannya ke folder 'paradigma/').
    2. Belum ada, biarkan agen mencari secara eksploratif dari nol berdasarkan topik umum.
    3. Saya memiliki judul/konsep paradigma (tanpa file PDF fisik).
* **Question 5 (MANDATORY CHECK: Target Language of Manuscript)**: *"Bahasa apa yang ingin Anda gunakan untuk penulisan naskah lengkap artikel jurnal?"*
  * **Modal Options**:
    1. `(Recommended)` Bahasa Inggris Akademik Baku (Standar Publikasi Jurnal Q1 Internasional seperti Wiley, Elsevier, Springer, Nature).
    2. Bahasa Indonesia Akademik (Standar Jurnal Nasional SINTA / Tesis).
  * **System Action**: Lock this parameter in `00_research_brief.md`. If Option 1 is selected, the agent **MUST WRITE 100% OF THE MANUSCRIPT IN ACADEMIC ENGLISH**, regardless of the language used in the chat prompts!
* **System Action (MANDATORY FOLDER CREATION)**:
  - The agent **MUST IMMEDIATELY CREATE** the dedicated folder: `<Project_Dir>/paradigma/` (e.g. `Riset 2/paradigma/`).
  - If the researcher places files or notes in `paradigma/`, the agent digests them first: extracting author citation networks, foundational paradigms, and domain keywords to execute high-precision seed-guided search and citation chaining in Stage 1.

### Round 2: Theoretical Lenses & Core Debates
* **Question 1 (Empirical Specificity)**: What real-world manifestation or case archetype anchors the review?
* **Question 2 (Theoretical Paradigm)**: Which theoretical frameworks will be critically mobilized (e.g., System Justification, Cognitive Heuristics, Indigenous Cultural Psychology, Affective Politics)?
* **Question 3 (Primary Academic Contribution)**: Is the goal to resolve a debate (e.g., Top-down narrative manipulation vs. Bottom-up psychological demand), build an integrative conceptual model, or challenge Western-centric (WEIRD) biases?
* **Question 4 (MANDATORY CHECK: Epistemological Orientation — Enrichment vs. Falsification)**: *"Arah epistemologis tinjauan literatur ini ingin diarahkan ke mana?"*
  * **Modal Options**:
    1. `(Recommended)` Eksploratif / Pemetaan Lanskap (Standard PRISMA Taxonomy & Synthesis).
    2. **Enrichment** (Memperkaya, memperluas, atau memodifikasi teori/paper acuan tertentu dengan bukti empiris baru).
    3. **Falsifikasi** (Menguji, menantang, atau memfalsifikasi klaim/asumsi teori/paper acuan tertentu dengan bukti tandingan).
  * **System Action**: Lock `epistemological_mode` (`standard` | `enrichment` | `falsification`) and `anchor_theory_or_paper` in `00_research_brief.md`. In `enrichment` or `falsification` mode, Stage 1 search queries MUST explicitly include counter-evidence/replication keywords and Stage 5 extraction MUST classify each study's alignment with the anchor theory/paper.
* **Question 5 (Analytical Depth: Qualitative MECE vs. Statistical Meta-Analysis)**: *"Sejauh mana kedalaman analisis output yang dibutuhkan untuk review ini?"*
  * **Modal Options**:
    1. `(Recommended)` Sintesis Kualitatif MECE + Pemetaan Bibliometrik di Hulu (Pencarian & *snowballing* paper).
    2. Sintesis MECE + Pemetaan Bibliometrik + **Meta-Analisis Statistik Kuantitatif** (*effect size*, $I^2$, *forest plot*, *funnel plot* — khusus jika studi primer melaporkan metrik kuantitatif yang sebanding).
  * **System Action**: Lock `meta_analysis_enabled` (`true` | `false`) in `00_research_brief.md`.

### Round 3: Mandatory Modal Popup for RQ Confirmation & Finalization (Flexible 1–5 RQs)
> **CRITICAL RULE**: The agent MUST NOT merely print proposed RQs in plain chat text and assume approval. The agent **MUST trigger a dedicated interactive modal popup (`ask_question`)** specifically prompting the researcher to formally vote on, refine, or approve the Research Questions.
> **FLEXIBLE RQ COUNT**: The number of RQs is **NOT rigidly locked to 3**. Depending on the complexity of the research scope and the researcher's input, the agent can propose 1 overarching RQ (with sub-questions), 2 focused RQs, 3 classic triad RQs (default recommendation), or 4–5 multi-stage RQs.

* **Modal Question Prompt**: *"Konfirmasi & Finalisasi Research Questions (RQs) untuk Paper [Project Name]: Berapa jumlah dan manakah formulasi RQs yang ingin Anda sahkan sebagai pedoman utama paper?"*
* **Modal Options**:
  1. `(Recommended)` Paket 3 RQs Standar Q1 (RQ1: Taxonomy/Decomposition, RQ2: Causal Interaction/Mechanism, RQ3: Boundary Conditions & Future Gaps).
  2. Paket 2 RQs Terfokus (RQ1: Main Mechanism & Empirical Effect, RQ2: Moderators & Contextual Boundary Conditions).
  3. Paket 4–5 RQs Komprehensif (Memisahkan Antecedents, Mediating Mechanisms, Behavioral Outcomes, Methodological Biases, dan Policy Implications).
  4. Paket 1 Overarching RQ (Satu pertanyaan payung utama dengan sub-dimensi analitis).
* **Exit Gate**: The search execution (Stage 1) and drafting (Stage 6) are strictly blocked until the researcher explicitly submits their selection in this modal popup.

---

## 4. Canonical 5-Section Journal Architecture (Anti-Thesis Bloat Rule)

A high-impact SLR targeting Q1 journals (*Political Psychology*, *AJPS*, *ACM CSUR*, *IEEE Trans*) must **NEVER** be structured like a 8-chapter university thesis or textbook monograph (`BAB 1 Pendahuluan`, `BAB 2 Landasan Teori`, `BAB 3 Metodologi`, `BAB 4 Karakteristik Korpus`, dll.).

The manuscript **MUST ALWAYS FOLLOW THE CANONICAL 5-SECTION JOURNAL ARCHITECTURE**:
1. **Section 1: Introduction**: Integrated background, empirical puzzle, theoretical tension, analytical conceptual demarcation, and frozen RQs.
2. **Section 2: Review Methodology**: PRISMA 2020 protocol, search strategy, deduplication, eligibility criteria, ARIS 3-tier audit, and **Table 1: Category-Aggregated MMAT 2018 Quality Appraisal Matrix**.
3. **Section 3: Systematic Results and Thematic Synthesis**: Structured around the RQs and theoretical pillars, **Table 2: Taxonomy of Mechanisms Matrix**, in-sentence cross-comparison (3–5 dense paragraphs per subsection), conceptual model figure, and **Table 3: Comparative Dimensions Matrix**.
4. **Section 4: Testable Theoretical Propositions and Future Agenda**: Theoretical critique of conventional/WEIRD assumptions, **Section 4.1: Mandatory Formal Testable Propositions ($P_1$–$P_4$)**, and **Table 4: 4-Pillar Future Empirical Research Agenda Matrix**.
5. **Section 5: Conclusion & Policy Implications**: High-level synthesis, democratic governance or practical takeaways.
6. **References**: 100% complete APA 7th format sorted alphabetically.

---

## 5. Exit Criteria for Stage 0
Stage 0 is strictly complete only when the user explicitly signs off on:
1. Working Title & Target Journal Tier.
2. The Central Research Tension / Debate, **Epistemological Mode** (`standard` | `enrichment` | `falsification`), and `anchor_theory_or_paper` (if applicable).
3. Analytical Depth (`meta_analysis_enabled`: `true` | `false`).
4. The Frozen Research Questions (RQs — flexible: 1, 2, 3, or 4–5 RQs as approved by the researcher).
5. The Inclusion/Exclusion (I/E) boundary limits.
