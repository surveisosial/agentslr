# SOP: Autonomous Academic Supervision Review, Quality Floor, & Iteration Protocol

## 1. Purpose & Philosophy
A major failure mode in automated academic writing is **premature acceptance** and **lazy over-condensation**:
* The agent writes a skeletal draft (e.g., 2,500 words where each subsection is only a single 150-word paragraph).
* When asked to review itself, the agent uncritically self-awards a high score (e.g. 9.6/10 "Accepted"), skips the revision pass, and rushes to compile a thin PDF.
* The resulting paper is superficial, lacks comparative matrices, lacks quality appraisal, and lacks formal testable propositions, leading to inevitable rejection at premier Q1 journals (*Political Psychology*, *AJPS*, *IEEE*, *ACM CSUR*).

**This SOP establishes enforceable quality floors, an anti-premature acceptance barrier, and a mandatory two-phase iteration loop.**

---

## 2. Enforceable Manuscript Quality Floors (Non-Negotiable)

Every manuscript compiled under `SLRbyISS` **MUST MEET OR EXCEED** the following quantitative and structural benchmarks:

### Benchmark A: Target Language & Canonical 5-Section Journal Format
* **Language Compliance**: If the target journal is Q1 International (*Political Psychology*, *AJPS*, etc.), the manuscript **MUST BE WRITTEN IN 100% ACADEMIC ENGLISH**, regardless of the chat prompt language. A draft submitted in Indonesian for a Q1 international journal is an automatic `MAJOR REVISION / FORMAT REJECTION`.
* **Canonical 5-Section Architecture (Anti-Thesis Bloat Rule)**: The manuscript **MUST ALWAYS FOLLOW THE 5-SECTION JOURNAL FORMAT** (NEVER an 8-chapter thesis format like `BAB 1... BAB 8`). The theoretical foundations are woven directly into Section 1 and Section 3, not separated into a thesis-style "BAB 2 Landasan Teori":
  1. `Section 1: Introduction` (integrated background, puzzle, tension, demarcation, RQs).
  2. `Section 2: Review Methodology` (PRISMA 2020 protocol, search, eligibility, citation audit, and category-aggregated Table 1 MMAT).
  3. `Section 3: Systematic Results and Thematic Synthesis` (Table 2 Taxonomy, 3–5 dense paragraphs per subsection, Model figure, Table 3 Comparative matrix).
  4. `Section 4: Testable Theoretical Propositions and Future Agenda` (Section 4.1 formal propositions $P_1$–$P_4$, Table 4 Roadmap).
  5. `Section 5: Conclusion & Policy Implications`.
  6. `References`: 100% complete APA 7th format sorted alphabetically.

### Benchmark B: Prose Volume & Paragraph Density Floor
* **Total Manuscript Prose Volume**: **Minimum 4,500 to 6,000 words** (EXCLUDING the References section). Any draft with under 4,000 words of actual analytical prose is classified as a *Preliminary Skeleton* and is **STRICTLY BLOCKED** from camera-ready export.
* **Section 1 (Introduction)**: Minimum 800–1,200 words. Must contain:
  1. Real-world empirical puzzle and societal stakes.
  2. Competing theoretical hypotheses (e.g., Top-Down vs. Bottom-Up).
  3. **Analytical Conceptual Demarcation**: Explicitly distinguishing adjacent, conflated, or confusing constructs (e.g., Moral Pardon vs. Cognitive Amnesia vs. Pragmatic Accommodation).
  4. Critique of naive or monolithic explanations (e.g., why pure propaganda/oligarchy models fail).
  5. The frozen Research Questions (flexible: 1, 2, 3, or 4–5 RQs as ratified by the researcher in Stage 0).
* **Section 2 (Methodology)**: Minimum 700–1,000 words. Must contain:
  1. PRISMA 2020 protocol compliance, Boolean search strings, and optional upstream bibliometric discovery/snowballing log.
  2. Deduplication, eligibility criteria, and **Layer 0 Multi-Source Retraction Double-Check** log (`02b_retraction_audit.md` — explicitly reporting retracted exclusions, e.g., $n = 0$ or $n = X$).
  3. ARIS 3-tier citation verification, full-text retrieval, and **Indicator Coverage Funnel disclosure** whenever any indicator has <100% verified full text (`coverage_funnel_report.md`).
  4. **Table 1: Methodological Quality Appraisal (MMAT 2018 / Risk of Bias Matrix)** evaluating 100% of included studies across quantitative, qualitative, and computational categories.
  5. Publication bias (e.g., funnel plot / Egger's test if meta-analysis is enabled) and database indexing analysis.
* **Section 3 (Results & Thematic Synthesis)**: Minimum 1,800–2,500 words. Must contain:
  1. Opening overview and **Table 2: Synthesis Taxonomy of Primary Mechanisms**.
  2. Deep in-sentence cross-comparison. **Every subsection must have at least 3–5 dense analytical paragraphs (minimum 400–600 words per subsection)**. Single-paragraph subsections are strictly forbidden.
  3. **Table 3: Comparative Dimensions / Cross-Case Matrix** (comparing models, modalities, or regional manifestations).
  4. Dedicated conceptual framework diagram (ASCII diagram in text + standalone vector SVG figure).
* **Section 4 (Discussion & Future Agenda)**: Minimum 900–1,300 words. Must contain:
  1. Theoretical contributions, critique of WEIRD or conventional assumptions, and explicit verdict on the anchor theory/paper if running in `enrichment` or `falsification` mode.
  2. **Section 4.1: Mandatory Formal Testable Propositions ($P_1, P_2, P_3, P_4$)**: Each proposition must state: (a) Proposition Title & Formal Hypothesis, (b) Causal Mechanism & Socio-Psychological Rationale, (c) Moderating Conditions, and (d) Suggested Empirical Testing Methodology.
  3. **Section 4.2: Evidence-Driven Future Research Agenda** + **Table 4: 4-Pillar Future Empirical Research Agenda Matrix**: Every proposed future study MUST explicitly trace back to concrete corpus signals (Tier C/D coverage deficits with root cause `access` vs. `scarcity`, unresolved contradictions / high $I^2$, enrichment/falsification anomalies, or geographic/methodological skew) — generic closing statements are prohibited.
* **Section 5 (Conclusion)**: Minimum 300–500 words on governance, democratic resilience, or practical implications.
* **Section 6 (References)**: Complete 100% APA 7th format sorted alphabetically.

### Benchmark B: The 4 Mandatory Synthesis Tables
A Q1 systematic review cannot be published without high-density structured tables. The compiled manuscript **MUST** contain all four tables:
1. **Table 1**: Methodological Quality Appraisal & Risk of Bias Matrix (MMAT 2018).
2. **Table 2**: Primary Mechanism & Theoretical Taxonomy Matrix.
3. **Table 3**: Comparative Dimensions / Regional Modalities Matrix.
4. **Table 4**: 4-Pillar Future Empirical Research Agenda Matrix.

---

## 3. The Mandatory Double-Iteration Supervision Loop (Dual-Pass Review)

Proses supervisi akademik pada **Stage 7** tidak boleh hanya satu kali audit kilat. Sistem diwajibkan menjalankan **Dua Putaran Iterasi Supervisi Penuh (Double-Iteration Supervision Protocol)**:

```
[ DRAF AWAL SELESAI (Stage 6) ]
               │
               ▼
┌─────────────────────────────────────────────────────────────┐
│ ITERASI 1: SUBSTANTIVE & THEORETICAL EXPANSION PASS         │
│  1. Audit Kritis Editor Senior (Skor Draf 1 Maksimal 8.5/10)│
│  2. Identifikasi 4 Kesenjangan Substantif Wajib             │
│  3. Modal Popup ask_question: Peneliti Memilih Paket Revisi │
│  4. Eksekusi Ekspansi Besar-besaran (+1.000–1.500 kata prosa│
│     + 4 Tabel Sintesis + 4 Proposisi Formal P1–P4)          │
└──────────────────────────────┬──────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ ITERASI 2: EDITORIAL QUALITY CONTROL & DE-AI CALIBRATION    │
│  1. Audit Putaran Kedua terhadap Naskah Hasil Ekspansi       │
│  2. Verifikasi Batas Lantai Kualitas:                        │
│     - Volume Prosa >= 4.500 kata (tanpa referensi)           │
│     - Keberadaan 4 Tabel Sintesis & 4 Proposisi Formal       │
│  3. Pemberian Skor Akhir (9.5/10 - Top-Decile Q1 Standard)   │
│  4. Penerbitan revision_changelog.md point-by-point          │
│  5. Konfirmasi Kepuasan Peneliti di Chat                     │
│  6. Eksekusi Engine Humanizer & Zero-Trace AI Remover        │
│  7. Modal Popup ask_question: Pemilihan Format Ekspor Akhir │
└─────────────────────────────────────────────────────────────┘
```

### Rincian Iterasi 1: Substantive Expansion Pass
1. **Hard Rule on Initial Score**: Supervisor **DILARANG KERAS** memberi skor > 8.5/10 pada draf 1. Status harus selalu `ACCEPT WITH MINOR REVISION (Score: 8.0 - 8.5 / 10.0)`.
2. **Identifikasi 4 Kesenjangan Wajib**:
   - *Kesenjangan Demarkasi Konsep*: Apakah ada istilah yang tertukar?
   - *Kesenjangan Metodologi*: Apakah Tabel 1 (MMAT 2018) belum ada?
   - *Kesenjangan Komparasi*: Apakah analisis komparasi atau Tabel 3 belum mendalam?
   - *Kesenjangan Empiris*: Apakah Proposisi $P_1$–$P_4$ belum dirumuskan secara formal?
3. **Mandatory Modal Selection (`ask_question`)**:
   Supervisor memunculkan modal interaktif yang menampilkan temuan audit dan mewajibkan peneliti memilih paket perbaikan (default: `(Recommended) Jalankan Seluruh Perbaikan`).
4. **Eksekusi Ekspansi**:
   Agen menulis ulang bagian yang kurang, menyematkan tabel-tabel sintesis, dan memperluas sub-bab Bab 3 masing-masing menjadi minimal 400–600 kata.

### Rincian Iterasi 2: Editorial Quality Control, Humanizer, & Mandatory Export Modal
1. **Audit Ulang Ketat**: Supervisor membaca ulang seluruh naskah hasil ekspansi Iterasi 1.
2. **Pemeriksaan Batas Lantai (*Floor Audit*)**:
   - Memverifikasi apakah jumlah kata teks murni sudah mencapai minimal 4.500 kata (di luar referensi).
   - Memastikan ke-4 tabel sintesis tersemat rapi di dalam teks.
   - Memastikan 4 proposisi formal ($P_1$–$P_4$) memiliki hipotesis teruji, mekanisme kausal, dan metodologi pengujian.
3. **Pemberian Skor Akhir**: Skor resmi dinaikkan ke level **9.5 / 10.0 (Top-Decile Q1 Standard)**.
4. **Dokumentasi Perubahan**: Menyusun dan menyimpan matriks respons revisi di `review/revision_changelog.md`.
5. **Konfirmasi Kepuasan Peneliti (Chat)**:
   - Agen memaparkan perbandingan hasil sebelum vs sesudah kepada peneliti dan bertanya: *"Apakah Anda sudah puas dengan hasil ekspansi naskah ini atau masih ada masukan perbaikan?"*
   - Agen **DILARANG KERAS** langsung melompat ke pembuatan PDF/Word sebelum peneliti memberikan konfirmasi *"oke / puas"*.
6. **Eksekusi & Laporan Audit Humanizer & Zero-Trace AI Remover**:
   - Setelah peneliti mengonfirmasi puas, agen **WAJIB** menjalankan pembersihan gaya bahasa dan memaparkan tabel audit hasil humanizer secara transparan:
     * Eliminasi total em-dash (`—`) dan en-dash (`–`) (wajib 0 kemunculan).
     * Eliminasi kosakata klise AI (*delve, tapestry, pivotal, crucial, interplay, foster, bolster*) (wajib 0 kemunculan).
     * Rekonstruksi kalimat aktif dan eliminasi copula avoidance (*stands as, serves as*).
     * Pembersihan 100% nama engine internal (`SLRbyISS`, `Supervisor-Skills`, `ARIS`, dll.).
7. **Mandatory Final Export Format Modal (`ask_question`)**:
   - Agen **DILARANG KERAS** langsung men-generate dokumen PDF/Word secara sepihak!
   - Agen **WAJIB** memunculkan modal interaktif `ask_question`:
     * *Prompt*: *"Naskah akademik telah selesai di-humanize dan bebas watermark AI. Format dokumen apa yang ingin Anda generate untuk kebutuhan publikasi dan submit jurnal?"*
     * *Pilihan*:
       1. `(Recommended) Generate Lengkap: Microsoft Word (.docx) + Camera-Ready PDF + LaTeX (.tex)`
       2. `Camera-Ready PDF saja (Tata letak publikasi siap cetak dengan penomoran halaman dan figur tersemat)`
       3. `Microsoft Word (.docx) saja (Format standar submit jurnal internasional / APA 7th, 12pt Times New Roman, double-spaced)`
       4. `LaTeX (.tex) + BibTeX (.bib) saja (Siap diunggah langsung ke Overleaf / template Elsevier & Wiley)`
   - Agen HANYA men-generate berkas sesuai dengan pilihan pengguna di modal tersebut.

---

## 4. Technical Compilation & Visual Integrity SOP (Anti-Truncation & Anti-Broken-Image Rules)

Saat mengeksekusi kompilasi dokumen publikasi akhir (`.html`, `.pdf`, `.docx`, `.tex`), agen **WAJIB** mematuhi 3 aturan teknis berikut:

### Rule 1: 100% Verbatim Markdown-to-PDF/DOCX Parity (No Skeleton HTML)
* **Larangan Template Terpisah**: Agen **DILARANG KERAS** menulis *hardcoded string* HTML yang diringkas secara terpisah dari berkas `.md` utama (kesalahan fatal yang menyebabkan PDF kehilangan sub-bab dan berbeda dari isi Markdown).
* **Konversi Langsung via Pandoc**: Seluruh isi HTML wajib dikonversi **100% langsung kata demi kata (*verbatim*)** dari berkas Markdown final (`pandoc -f markdown -t html --no-highlight`).
* **Audit Paritas Otomatis**: Sebelum menyerahkan berkas ke peneliti, jalankan skrip audit `pypdf` / `pymupdf` untuk memastikan jumlah seluruh sub-bab (`#`, `##`, `###`, `####`) dan jumlah karakter di PDF 100% cocok dengan berkas Markdown.

### Rule 2: Mandatory Inline Fluid-Responsive SVG Embedding & Visual Verification
* **Larangan Tag `<img src="figures/...">` Eksternal**: Jangan pernah membiarkan tag `<img src="figures/...">` di dalam HTML saat merender PDF melalui Chrome Headless, karena perbedaan *working directory* akan menyebabkan ikon *broken image* di PDF.
* **Penyematan Inline Raw `<svg>`**: Baca isi berkas `.svg` (**PRISMA 2020** dan **Conceptual Model**) lalu sematkan kode `<svg>...</svg>` secara langsung (*inline*) ke dalam HTML.
* **Fluid Responsive Scaling (Anti-Clipping)**: Hapus atribut `width="1100"` / `height="890"` statis pada elemen `<svg>` dan ganti dengan `viewBox="0 0 W H" style="width: 100%; max-width: 100%; height: auto; display: block; margin: 0 auto;"` di dalam kontainer `<div style="width: 100%; margin: 20px 0; page-break-inside: avoid; text-align: center;">`. Ini menjamin sisi kanan diagram tidak pernah terpotong oleh batas margin halaman A4.
* **Verifikasi Render Visual (`pymupdf`)**: Wajib merender halaman PDF yang memuat Figure 1 dan Figure 2 menjadi citra PNG menggunakan `pymupdf` (`fitz`) dan memeriksanya secara visual untuk memastikan diagram tampil utuh 100% tanpa duplikasi dan tanpa terpotong.

### Rule 3: macOS Preview Memory Cache Prevention
* **Larangan Auto-Open Draf**: Jangan pernah menjalankan perintah `open <.pdf>` pada draf sementara yang belum final, karena aplikasi Apple Preview di macOS akan mengunci berkas tersebut di *memory buffer* dan tidak melakukan *auto-reload* saat berkas ditimpa di latar belakang.
* **Reset Cache Preview**: Saat memperbarui berkas PDF di macOS, jalankan `killall Preview` untuk menutup buffer lama atau gunakan nama berkas baru yang bersih agar peneliti langsung melihat dokumen terbaru.
