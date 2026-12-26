---
name: agentslr
description: "Indonesian Social Survey (ISS) Q1-grade Systematic Literature Review engine compliant with PRISMA 2020. Features mandatory interactive 'Grill-Me' modal scoping (including Enrichment vs. Falsification mode), upstream bibliometric discovery & paper mapping, multi-source Retraction Double-Check Gate, 100% Full-Text Hard-Stop Gate with optional 4-Tier Indicator Coverage Funnel, MECE synthesis & optional Statistical Meta-Analysis (forest/funnel plots, I2), Evidence-Driven Future Research Agenda, legal Unpaywall OA resolution, and strict De-AI academic tone calibration."
license: MIT
---

# SLRbyISS: Q1 Systematic Literature Review Architecture

## Overview
**SLRbyISS** is the official Indonesian Social Survey (ISS) framework for the end-to-end lifecycle of a top-tier Systematic Literature Review (SLR) designed to pass rigorous peer-review at Scopus / WoS Q1 journals (e.g., *Political Psychology*, *ACM Computing Surveys*, *IEEE Transactions*, *Elsevier*, *Wiley*, *Taylor & Francis*).

It synthesizes three proven methodologies:
1. **The PRISMA 2020 Protocol**: Methodological reproducibility, Boolean search transparency, explicit inclusion/exclusion filtering, and formal PRISMA tracking.
2. **HKUST Supervisor-Skills Framework**: Freezing Research Questions (flexible: 1, 2, 3, or 4–5 RQs tailored to the study scope), adversarial search perspectives, MECE taxonomy formulation, and in-sentence cross-comparison.
3. **ARIS Engine (wanshuiyin/auto-claude-code-research-in-sleep)**: Local paper library/Zotero ingestion, 3-layer citation verification (*existence, metadata, context appropriateness*), and automated claim integrity auditing.

---

## The 7-Stage SLR Execution Pipeline

```mermaid
flowchart TD
    P0["Stage 0: Mandatory 'Grill-Me' Scoping SOP<br/>(Interactive ask_question Interview + RQs Freezing)"] --> P1["Stage 1: Multi-Database Retrieval<br/>(OpenAlex, arXiv, PubMed, Local PDFs)"]
    P1 --> P2["Stage 2: Deduplication & Screening<br/>(Title/Abstract Screening & PRISMA Counts)"]
    P2 --> P3["Stage 3: Full-Text Retrieval & Paywall Resolution<br/>(OpenAlex OA, Unpaywall API, Local 'papers/')"]
    P3 --> P4["Stage 4: Citation & Context Appropriateness Audit<br/>(ARIS 3-Layer Verification)"]
    P4 --> P5["Stage 5: MECE Extraction & Thematic Clustering<br/>(Structured Matrix & In-Sentence Comparison)"]
    P5 --> P6["Stage 6: Evidence-Gated Drafting & De-AI Polish<br/>(Academic Tone Enforcement & Pre-Submission Review)"]
```

---

## Step-by-Step Operating Instructions

### Stage 0: Mandatory "Grill-Me" Interactive Scoping SOP
> **Strict Rule**: The agent MUST NOT proceed to Stage 1 search without first completing the interactive Grill-Me interview using the native `ask_question` tool. Open-ended text questioning is prohibited. Follow `references/grill-me-sop.md`.

1. **Trigger Interactive Modal via `ask_question`**:
   - Present sharp multiple-choice questions covering Institutional Access / Library Credentials, Domain & Phenomenon, Target Venue (Q1 benchmark), and the Core Research Tension.
   - Design options as the user's direct responses, mark the most publication-viable option with `(Recommended)`.
2. **Execute Multi-Round Alignment**:
   - **Round 0 (MANDATORY MODAL: Institutional Access & License Audit)**: Inquire upfront about university library login, campus VPN/EZProxy, institutional API keys (Scopus/ScienceDirect/IEEE), or local Zotero/PDF library to maximize paywalled literature retrieval from the outset.
   - **Round 1 (MANDATORY MODAL: Strategic Scoping, Language Target, & Seed Paradigm Papers)**:
     - Inquire about domain, target Q1 journal, research urgency, and **whether the researcher already has foundational paradigm/seed reference papers**.
     - **Mandatory Target Language Check (`ask_question`)**: Inquire whether the manuscript must be written in **100% Academic English (Standard for Q1 International Journals like Wiley/Elsevier)** or **Bahasa Indonesia (Standard for SINTA/Thesis)**. Lock this parameter in `00_research_brief.md`. If English is chosen, 100% of the manuscript text must be written in academic English, regardless of the chat prompt language.
     - **Auto-Provisioning**: Agent automatically creates the folder `<Project_Dir>/paradigma/` (e.g. `Riset 2/paradigma/`) as a dedicated intake folder where the researcher can drop their anchor PDFs, theoretical frameworks, or notes to serve as the baseline foundation for retrieving new literature.
   - **Round 2 (Modal)**:
     - Theoretical lens (Social/cognitive/cultural paradigms) and core academic debates synthesized from the seed papers.
     - **Epistemological Orientation**: Select `standard` (landscape mapping), **`enrichment`** (extending/enriching a specific anchor theory/paper), or **`falsification`** (testing/falsifying claims of an anchor theory/paper with counter-evidence).
     - **Analytical Depth**: Select `Qualitative MECE + Upstream Bibliometric Mapping` or `MECE + Bibliometric Mapping + Quantitative Statistical Meta-Analysis`.
     - Lock `epistemological_mode`, `anchor_theory_or_paper`, and `meta_analysis_enabled` in `00_research_brief.md`.
   - **Round 3 (MANDATORY MODAL POPUP: Konfirmasi Jumlah & Formulasi Research Questions / RQs)**:
     - Dedicated `ask_question` modal popup specifically titled *"Konfirmasi & Finalisasi Research Questions (RQs)"* to ensure the researcher actively approves or refines the RQs before search retrieval. Never assume RQ approval via plain chat text.
     - **Flexible RQ Count (1 to 5 RQs)**: The number of RQs is **NOT rigidly locked to 3**. It adapts to the study's scope and researcher preference:
       * **1 Overarching RQ** (with sub-dimensions) or **2 Focused RQs** (e.g., *RQ1: Primary Causal Effect/Mechanism*, *RQ2: Moderators & Boundary Conditions*).
       * **3 RQs (Classic Triad - Recommended Default)**: `RQ1 (Taxonomy & Paradigms)`, `RQ2 (Comparative Analysis & Causal Tension)`, `RQ3 (Boundary Conditions & Future Agenda)`.
       * **4–5 RQs (Comprehensive Multi-Stage Process)**: e.g., separating Antecedents, Mediating Mechanisms, Downstream Outcomes, Methodological Biases, and Policy/Intervention Efficacy.
4. **Establish a priori I/E Criteria**: Follow `references/prisma-2020-protocol.md`. Obtain user confirmation before proceeding.

### Stage 1: Exhaustive Retrieval, Upstream Bibliometric Discovery & Triangulation
Construct explicit Boolean search strings for primary scholarly databases:
* **OpenAlex API** (`literature-search-openalex`): Primary multidisciplinary index.
* **arXiv API** (`literature-search-arxiv`): State-of-the-art preprints.
* **Europe PMC & PubMed** (`literature-search-europepmc`, `pubmed-database`): Life sciences / medical domain.
* **Local Paper Library**: Check `./papers/` or `./literature/` using ARIS `research-lit` protocol.
* **Optional Upstream Bibliometric Discovery** (`references/bibliometric-discovery-and-meta-analysis.md`): Run 1-round backward/forward citation snowballing from `paradigma/` seed papers via OpenAlex, inspect keyword co-occurrence clusters, and optionally export RIS/BibTeX for VOSviewer/bibliometrix mapping so key papers are not missed.
* Log: Query string, date of search, total hits per database.

### Stage 2: Deduplication, Full-Corpus Screening, & EndNote Library
> **Strict Rule**: The agent MUST NOT hide excluded or duplicate records. 100% of identified records must be presented in an EndNote-style transparent library with status badges (`INCLUDED`, `EXCLUDED`, `DUPLICATE`) before synthesis. Follow `references/screening-transparency-sop.md`.

1. **Execute Two-Tier Deduplication**:
   - Merge search perspectives and identify duplicate works via canonical DOI and OpenAlex Work ID.
   - Tag duplicates with `DUPLICATE` and link the matched original record.
2. **Execute Title & Abstract Screening**:
   - Screen every unique record against a priori I/E criteria.
   - Tag retained studies with `INCLUDED` and assign them to an analytical pillar.
   - Tag rejected studies with `EXCLUDED` and provide a concrete, defensible exclusion rationale.
3. **Deliverables: Markdown Catalog & Optional Interactive Web Viewer**:
   - **Markdown Catalog** (`03_screened_papers_library.md`): Full reference table with status badges and screening notes (selalu dibuat).
   - **Optional Interactive Web Viewer** (`endnote_library_viewer.html`): Pembuatan dashboard ini dibuat **opsional**. Agen **WAJIB** menanyakan preferensi pengguna via `ask_question`:
     - *Prompt*: *"Hasil Skrining Transparan (PRISMA 2020) selesai: Apakah Anda ingin dibuatkan Dashboard Interaktif EndNote-like (HTML Web App dengan filter status & tombol unduh batch), atau cukup tabulasi dalam chat dan file Markdown?"*
     - *Pilihan*:
       1. `(Recommended) Buatkan Dashboard Interaktif EndNote-like (HTML Viewer lengkap dengan fitur filter & pencarian)`
       2. `Cukup tabulasi ringkas dalam chat & katalog Markdown saja (lebih simpel dan cepat)`
4. **Log PRISMA Flow Report** (`02_prisma_screening_report.md`): Record exact quantitative counts across Identification, Screening, Eligibility, and Inclusion stages.
5. **Mandatory Batch PDF Download Prompt & Dashboard Action**:
   - Right after screening is complete, the agent **MUST** prompt the researcher via `ask_question`: *"Apakah Anda ingin agen mengunduh secara otomatis seluruh dokumen PDF paper yang lolos skrining (n = X) ke dalam direktori lokal papers/ agar Anda memiliki berkas asli untuk dibaca offline?"*
   - Jika dashboard interaktif dipilih, dashboard **MUST** feature a dedicated **"📥 Unduh Semua Paper (Batch PDF Download)"** toolbar button dengan filter untuk PDF lokal dan tautan 1-klik untuk membuka berkas yang sudah terunduh.
6. **Strict Full-Text Retrieval Hard-Stop Gate (`ask_question`)**:
   - Jika proses unduh batch PDF mengalami kegagalan pada sebagian artikel (misal hanya 4 atau 21 dari 63 paper yang berhasil terunduh akibat `HTTP 403 Forbidden`, Cloudflare bot-block, atau paywall penerbit komersial):
   - Agen **WAJIB MENGHENTIKAN PIPELINE SEkETIKA (HARD STOP)**! Agen **DILARANG KERAS** mengeksekusi Stage 4, Stage 5, atau Stage 6 sampai tuntas menggunakan "Parametric Scientific Knowledge Base" (memori internal LLM) atau sekadar menebak isi paper dari judul/abstrak!
   - Agen **DILARANG KERAS** memalsukan angka `Reports not retrieved: n = 0` pada diagram PRISMA 2020 jika berkas PDF fisik belum berada di dalam folder `papers/`.
   - Saat terjadi kegagalan unduh (`unretrieved > 0`), pembuatan **Interactive Paper Repository Hub / Dashboard (`endnote_library_viewer.html` / `paper_repository_hub.html`) otomatis menjadi WAJIB** agar peneliti memiliki daftar tautan 1-klik (DOI / Unpaywall / Google Scholar / Proxy Kampus) beserta nama file kanonikal (`[Sxx]_Author_Year.pdf`) untuk diunduh satu per satu ke dalam folder `papers/`.
   - Agen **WAJIB** memunculkan modal `ask_question`:
     *Prompt*: *"HARD STOP — Integritas Data Full-Text: Baru [X] dari [Y] paper yang berhasil diunduh sebagai PDF fisik ke `papers/`. Sebanyak [Z] paper terhalang paywall/bot-block penerbit. Sesuai standar Q1 PRISMA 2020, pipeline dijeda agar kualitas data tidak dikompromikan. Bagaimana Anda ingin melanjutkan?"*
     *Pilihan*:
     1. `(Recommended) Jeda Pipeline & Buka Dashboard: Saya akan mengunduh [Z] paper yang terkunci satu per satu via Dashboard/akses kampus ke folder papers/. Tunggu sampai saya konfirmasi file sudah lengkap.`
     2. `Coba cari & unduh ulang otomatis via repositori preprint alternatif (Unpaywall / OSF / arXiv / PMC / Institutional Repository) terlebih dahulu`
     3. `Keluarkan [Z] paper yang tidak dapat diakses dari sintesis (catat secara jujur di PRISMA 2020 sebagai 'Reports not retrieved: n = [Z]'), dan hanya proses [X] paper yang memiliki Full-Text PDF terverifikasi di folder papers/.`
     4. `Aktifkan Mode Corong Kelengkapan per Indikator (4-Tier Graduated Coverage Funnel): petakan persentase full-text per indikator, tandai akar masalah ('access' vs 'scarcity'), kecualikan indikator Tier D (<50%) dari kesimpulan/meta-analisis utama, dan alihkan otomatis ke Future Research Agenda.`
7. **Mandatory Layer 0 Retraction Double-Check Gate**:
   - Before proceeding to full-text synthesis, run `scripts/check_retracted_papers.py` to double-check every included DOI across **OpenAlex**, **Crossref**, **Europe PMC**, and optional local **Retraction Watch CSV**.
   - Any `RETRACTED` publication MUST be purged immediately and logged in PRISMA 2020 as *"Excluded: Retracted publication (n = X)"*. Any `EXPRESSION_OF_CONCERN` must be flagged for explicit researcher review.

### Stage 3: Full-Text Access, Verification & Resumption Protocol
Setelah peneliti mengonfirmasi telah mengunduh berkas PDF secara manual ke `./papers/` (atau memilih opsi eksklusi PRISMA yang jujur):
1. Jalankan skrip verifikasi fisik pada direktori `./papers/` (pastikan setiap file berukuran wajar dan memiliki header `%PDF` asli, bukan halaman HTML error/login).
2. Perbarui status di Dashboard dan `00_DOWNLOAD_MANIFEST.md`. Jika masih ada yang terlewat, beri tahu peneliti daftar spesifik yang belum masuk.

### Stage 4: Four-Layer Citation, Retraction & Context Verification
Apply the ARIS + HKUST verification rules (`references/citation-verification.md`):
* **Layer 0 (Multi-Source Retraction Double-Check)**: Run `scripts/check_retracted_papers.py` (OpenAlex + Crossref + Europe PMC + optional Retraction Watch CSV). Zero tolerance for retracted papers.
* **Layer 1 (Existence & Metadata)**: Match DOI, exact author list, year, and venue against canonical indexes.
* **Layer 2 (Full-Text PDF Extraction & Metric Accuracy)**: Extract text directly from each local PDF in `./papers/` using `pymupdf` (`fitz`) or `pypdf` so that sample sizes ($N$), statistical metrics, and experimental designs match the primary paper 100%.
* **Layer 3 (Context Appropriateness)**: Ensure the cited paper actually supports the claimed point in context. Any hallucinated or unconfirmable paper is immediately purged.

### Stage 5: MECE Synthesis & Individual Full-Text Data Extraction (Anti-Template-Cloning Rule)
1. **Strict Prohibition of Template-Cloning (`No Fake build_matrix.py`)**:
   - Agen **DILARANG KERAS** membuat skrip Python dengan percabangan `if/elif/else` berdasarkan kata kunci judul (`title.lower()`) yang menyalin-tempel (*copy-paste*) kalimat `methodology`, `mechanism`, `key_finding`, atau `boundary_condition` yang sama persis ke puluhan paper sekaligus!
   - Setiap baris studi `[S01]` hingga `[Sxx]` di dalam `data_extraction_matrix.json` dan `04_data_extraction_matrix.md` **WAJIB** diekstrak secara individual dari pembacaan teks PDF full-text studi tersebut (mencantumkan ukuran sampel $N$ spesifik, desain instrumen unik, konteks negara/populasi, dan temuan empiris spesifik masing-masing paper).
   - **Audit Keunikan Matriks**: Sebelum lanjut ke Stage 6, jalankan pemeriksaan otomatis untuk memastikan **tidak boleh ada dua studi yang memiliki string `key_finding` atau `methodology` yang identik (duplikat template)**.
2. Extract data into the structured **Data Extraction Matrix** (`references/mece-synthesis-framework.md`):
   - `[Study ID] | [Year] | [Paradigm] | [Architecture/Method & Sample N] | [Dataset/Context] | [Specific Empirical Findings] | [Anchor Alignment: CORROBORATES/EXTENDS/QUALIFIES/FALSIFIES/NULL_EFFECT if Enrichment/Falsification] | [Strengths] | [Boundary Conditions/Limitations]`
3. Cluster studies into a **MECE Taxonomy** (Mutually Exclusive, Collectively Exhaustive).
4. Draft comparative narrative using **in-sentence cross-comparison** (no sequential paper-by-paper summaries). Highlight contradictions and resolve them through boundary condition analysis.
5. **Stage 5B — Optional Statistical Meta-Analysis** (`references/bibliometric-discovery-and-meta-analysis.md`): If `meta_analysis_enabled: true` and quantitative effect sizes are extracted from verified full texts, run `scripts/run_meta_analysis.py` gated by `--coverage-summary` (`coverage_funnel_summary.json`). Only Tier A (100%) and Tier B (80–99%, with sensitivity check) enter primary pooled estimates; Tier C (50–79%) is exploratory only; Tier D (<50%) is excluded and rerouted to *Future Research Agenda*.

### Stage 6: Evidence-Gated Drafting & Non-Negotiable Quality Floors
> **Strict Rule**: A Q1 SLR must not be an over-condensed summary or an 8-chapter university thesis. Follow `references/supervision-and-iteration-sop.md` and enforce the following floors:
1. **Target Language & Canonical 5-Section Journal Architecture**:
   - The manuscript language **MUST STRICTLY MATCH** the target chosen in Stage 0 (Default: English for Q1 submission). Writing in Indonesian when the target is an international Q1 journal is strictly prohibited.
   - The manuscript structure is **STRICTLY CONFINED TO THE CANONICAL 5-SECTION JOURNAL FORMAT** (NEVER an 8-chapter thesis format like `BAB 1... BAB 8`):
     * `Section 1: Introduction` (integrated background, puzzle, tension, demarcation, RQs).
     * `Section 2: Review Methodology` (PRISMA 2020 protocol, search, eligibility, citation audit, and category-aggregated Table 1 MMAT).
     * `Section 3: Systematic Results and Thematic Synthesis` (Table 2 Taxonomy, 3–5 dense paragraphs per subsection, Model figure, Table 3 Comparative matrix).
     * `Section 4: Testable Theoretical Propositions and Future Agenda` (Section 4.1 formal propositions $P_1$–$P_4$, **Section 4.2 Evidence-Driven Future Research Agenda** traced to Tier C/D coverage deficits, unresolved contradictions/$I^2$, enrichment/falsification anomalies, and methodological skew + Table 4 Roadmap).
     * `Section 5: Conclusion & Policy Implications`.
     * `References`: 100% complete APA 7th format sorted alphabetically.
2. **Prose Volume & Density Floor**:
   - Total analytical prose: **Minimum 4,500 to 6,000 words** (EXCLUDING the References section). Any draft under 4,000 words of actual prose is an incomplete skeleton and will be rejected.
   - Section 1 (Introduction): Minimum 800–1,200 words with analytical conceptual demarcation.
   - Section 2 (Methodology): Minimum 700–1,000 words with explicit category-aggregated MMAT quality appraisal.
   - Section 3 (Results & Thematic Synthesis): Minimum 1,800–2,500 words. **Every subsection must contain 3–5 dense analytical paragraphs (400–600 words per subsection)**. Single-paragraph summaries are strictly prohibited.
   - Section 4 (Discussion & Future Agenda): Minimum 900–1,300 words with formal testable propositions.
3. **The 4 Mandatory Structured Synthesis Tables**:
   - **Table 1**: Methodological Quality Appraisal & Risk of Bias Matrix (MMAT 2018 criteria aggregating 100% of included studies into methodological categories with $n$ counts and % quality distribution; never list just 5 random papers).
   - **Table 2**: Primary Mechanisms & Theoretical Taxonomy Matrix.
   - **Table 3**: Comparative Dimensions / Cross-Case or Regional Modalities Matrix.
   - **Table 4**: 4-Pillar Future Empirical Research Agenda Matrix.
4. **Mandatory Formal Testable Propositions ($P_1$–$P_4$)**:
   - In Section 4.1, the manuscript **MUST ALWAYS** formulate at least 3 to 4 formal propositions ($P_1, P_2, P_3, P_4$) derived from the conceptual model, specifying: (a) Proposition Title & Formal Hypothesis, (b) Causal Mechanism & Rationale, (c) Moderating Conditions, and (d) Suggested Empirical Testing Methodology.
5. **Standalone Visual Figures**:
   - PRISMA 2020 Flow Diagram (Collision-proof SVG with single-column rows and inline `<tspan>` tags).
   - Conceptual Framework Diagram (Vector SVG matching the theoretical model).
6. **Complete References (Daftar Pustaka) Section**:
   - Conclude with a complete `## References` section containing 100% of included studies parsed into APA 7th format sorted alphabetically by author.

### Stage 7: Mandatory Double-Iteration Supervision Loop, Humanizer & Multi-Format Export
Follow the strict protocol in `references/supervision-and-iteration-sop.md`:

1. **Iterasi 1 (Substantive Audit & Expansion Pass)**:
   - **Adversarial Senior Editor Audit (Score Ceiling: 8.5 / 10)**: On the initial draft, the supervisor **MUST NEVER award a score higher than 8.5 / 10.0**. Self-awarding 9.0+ on draft 1 is strictly forbidden (Anti-Premature Acceptance rule).
   - The supervisor must identify at least 3–4 concrete substantive gaps (Conceptual Demarcation, MMAT Appraisal Table 1, Comparative Nuance Table 3, Testable Propositions $P_1$–$P_4$).
   - The supervisor **MUST ALWAYS trigger the interactive modal `ask_question`** presenting these improvement packages to the researcher.
   - Upon user selection, execute the **Expansion Pass**: embed the missing tables, deepen subsections to 400+ words each, formalize $P_1$–$P_4$, and expand the manuscript by at least 1,000–1,500 words of analytical prose.

2. **Iterasi 2 (Editorial Quality Control & Sign-off)**:
   - The supervisor re-audits the expanded manuscript against the quality floors ($\ge 4,500$ words prose, 4 synthesis tables present, $P_1$–$P_4$ causal sharpness).
   - Re-evaluate the expanded draft and officially elevate the composite score to **9.5 / 10.0 (Top-Decile Q1 Standard)**.
   - Log `review/revision_changelog.md` detailing the before-vs-after score trajectory.
   - **Konfirmasi Kepuasan Peneliti (Chat)**: Agen memaparkan perbandingan hasil sebelum vs sesudah kepada peneliti dan bertanya: *"Apakah Anda sudah puas dengan hasil ekspansi naskah ini atau masih ada masukan perbaikan?"*
   - Agen **DILARANG KERAS** langsung melompat ke pembuatan PDF/Word sebelum peneliti memberikan konfirmasi *"oke / puas"*.

3. **Penawaran & Eksekusi Formal Humanizer & Zero-Trace AI Remover**:
   - Setelah peneliti mengonfirmasi puas, agen **WAJIB** mengeksekusi pembersihan gaya bahasa dan memaparkan tabel audit hasil humanizer secara transparan:
     * 0 em-dash (`—`) dan 0 en-dash (`–`).
     * 0 kata klise AI (*delve, tapestry, pivotal, crucial, interplay, foster, bolster*).
     * Rekonstruksi kalimat aktif dan eliminasi copula avoidance (*stands as, serves as*).
     * Pembersihan 100% nama engine internal (`SLRbyISS`, `Supervisor-Skills`, `ARIS`, dll.).

4. **Mandatory Final Export Format Modal (`ask_question`) & Technical Compilation Integrity**:
   - Agen **DILARANG KERAS** langsung men-generate dokumen PDF/Word secara sepihak atau menjalankan perintah `open` pada draf sementara!
   - Agen **WAJIB** memunculkan modal interaktif `ask_question`:
     * *Prompt*: *"Naskah akademik telah selesai di-humanize dan bebas watermark AI. Format dokumen apa yang ingin Anda generate untuk kebutuhan publikasi dan submit jurnal?"*
     * *Pilihan*:
       1. `(Recommended) Generate Lengkap: Microsoft Word (.docx APA 7th) + Camera-Ready PDF + LaTeX (.tex)`
       2. `Camera-Ready PDF saja (Tata letak publikasi siap cetak dengan penomoran halaman dan figur tersemat)`
       3. `Microsoft Word (.docx) saja (Format standar submit jurnal internasional / APA 7th, 12pt Times New Roman, double-spaced)`
       4. `LaTeX (.tex) + BibTeX (.bib) saja (Siap diunggah langsung ke Overleaf / template Elsevier & Wiley)`
   - Agen HANYA men-generate berkas sesuai dengan pilihan pengguna di modal tersebut, dengan mematuhi **3 Aturan Integritas Kompilasi Teknis**:
     * **Aturan Paritas Verbatim 100% (Anti-Skeleton HTML)**: Berkas HTML, PDF, DOCX, dan LaTeX **WAJIB** dikonversi secara langsung dan utuh kata demi kata (*verbatim*) dari berkas Markdown final menggunakan Pandoc (`pandoc -f markdown -t html`). Dilarang keras menulis *hardcoded string* ringkasan terpisah untuk HTML/PDF yang memotong sub-bab atau paragraf. Wajib melakukan verifikasi otomatis (`pypdf`/`pymupdf`) bahwa jumlah sub-bab dan panjang karakter di PDF identik 100% dengan berkas Markdown.
     * **Aturan Penyematan Inline Fluid-Responsive SVG (Anti-Broken-Image & Anti-Clipping)**: Dilarang menggunakan tag eksternal `<img src="figures/...">` di dalam HTML untuk kompilasi PDF (karena rentan *broken image* saat direktori kerja berbeda). Seluruh diagram SVG (**PRISMA 2020** dan **Conceptual Model**) **WAJIB disematkan secara langsung (*inline raw `<svg>...</svg>`*)** ke dalam HTML dengan atribut `viewBox="0 0 W H" style="width: 100%; max-width: 100%; height: auto; display: block; margin: 0 auto;"` (tanpa atribut `width`/`height` statis yang menyebabkan sisi kanan gambar terpotong batas halaman A4). Wajib merender halaman PDF yang memuat gambar menggunakan `pymupdf` (`fitz`) untuk memverifikasi secara visual bahwa gambar tampil utuh tanpa terpotong.
     * **Aturan Pencegahan Cache macOS Preview**: Jangan pernah menjalankan `open <.pdf>` pada draf yang belum final. Jika memperbarui berkas PDF di macOS, jalankan `killall Preview` untuk mereset buffer cache memori atau gunakan penamaan berkas baru yang bersih agar pengguna tidak melihat tampilan PDF lama yang tertahan di memori Preview.
     * **Gunakan Skrip Kompilasi Kanonikal**: Jalankan `scripts/compile_camera_ready_manuscript.py` untuk mengompilasi berkas `.md` secara otomatis menjadi HTML, PDF (dengan inline fluid-responsive SVG), DOCX, dan LaTeX sekaligus menjalankan audit paritas `pypdf`.

---

## Reference Guidelines & Helper Scripts
- `scripts/compile_camera_ready_manuscript.py`: Canonical compiler enforcing 100% verbatim Markdown-to-PDF/DOCX/LaTeX parity and inline fluid-responsive SVG embedding.
- `scripts/batch_download_and_verify_pdfs.py`: Batch PDF downloader and `%PDF-` magic-byte vault validator.
- `scripts/check_retracted_papers.py`: Layer 0 multi-source retraction double-check gate (OpenAlex, Crossref, Europe PMC, optional Retraction Watch CSV).
- `scripts/generate_coverage_funnel.py`: 4-Tier Indicator Coverage Funnel generator (SVG + Markdown + JSON meta-analysis gate).
- `scripts/run_meta_analysis.py`: Pure-Python statistical meta-analysis engine (DerSimonian-Laird RE/FE, $Q$, $I^2$, $\tau^2$, leave-one-out, Egger's test, SVG forest & funnel plots).
- `scripts/generate_prisma_svg.py`: Generator for collision-proof PRISMA 2020 flow diagram SVG.
- `scripts/generate_endnote_library.py`: Generator for optional interactive EndNote-like screening dashboard.
- `references/grill-me-sop.md`: Mandatory interactive interview SOP using `ask_question` (incl. Enrichment vs. Falsification & Meta-Analysis mode).
- `references/indicator-coverage-funnel.md`: 4-Tier Graduated Indicator Coverage Funnel rules and root-cause tracking.
- `references/bibliometric-discovery-and-meta-analysis.md`: Upstream bibliometric discovery/snowballing & downstream statistical meta-analysis specification.
- `references/screening-transparency-sop.md`: 100% corpus transparency & EndNote library generation SOP.
- `references/supervision-and-iteration-sop.md`: Quality floors, anti-premature acceptance barrier, and expansion pass.
- `references/prisma-2020-protocol.md`: PRISMA 2020 checklist & flow tracking.
- `references/citation-verification.md`: Layer 0 retraction gate + 3-layer anti-hallucination verification protocol.
- `references/mece-synthesis-framework.md`: Taxonomy clustering, anchor alignment, & evidence-driven future research agenda.
- `references/unpaywall-resolver.md`: Legal open-access resolution cascade.
- `references/de-ai-academic-tone.md`: Tone calibration & AI-tell elimination checklist.
