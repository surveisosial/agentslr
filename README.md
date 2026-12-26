# AgentSLR (v2)

Autonomous, reproducible, Q1-grade Systematic Literature Review & Meta-Analysis engine adhering to the PRISMA 2020 protocol and MECE academic synthesis.

## Core Features

- **Protocol Compliance**: Adheres to PRISMA 2020 guidelines with automated PRISMA flow diagram generation and flexible Research Questions (1–5 RQs).
- **Interactive Scoping (Enrichment vs. Falsification)**: Guided `ask_question` scoping allowing researchers to target standard landscape mapping, **enrichment** of an anchor theory/paper, or **falsification** using counter-evidence.
- **Upstream Bibliometric Discovery & Paper Mapping**: Seed-paper citation snowballing (backward/forward via OpenAlex), keyword co-occurrence clustering, and thematic overlap checks to strengthen Stage 1 recall.
- **Layer 0 Multi-Source Retraction Double-Check Gate**: Zero-tolerance retraction screening across OpenAlex, Crossref, Europe PMC, and optional local Retraction Watch CSV before synthesis.
- **Full-Text Verification & 4-Tier Indicator Coverage Funnel**: Enforces 100% `%PDF-` vault verification by default, with an optional **Graduated Coverage Funnel** mode (Tier A 100%, Tier B 80–99%, Tier C 50–79%, Tier D <50%) distinguishing *Access Barrier* vs. *True Literature Scarcity*.
- **MECE Synthesis & Statistical Meta-Analysis**: Structured thematic analysis plus pure-Python DerSimonian–Laird Random-Effects / Fixed-Effect pooling (`Q`, `I²`, `τ²`, leave-one-out sensitivity, Egger's test, SVG forest & funnel plots) gated by the Coverage Funnel.
- **Evidence-Driven Future Research Agenda**: Every future-study recommendation traces directly to corpus signals (Tier C/D deficits, high heterogeneity/contradictions, enrichment/falsification anomalies, or methodological skew).
- **Camera-Ready Output**: Compiles publication-ready manuscripts in PDF, DOCX, and LaTeX formats with embedded fluid-responsive vector graphics.

## Project Structure

- `SKILL.md`: Main skill definition and 7-stage pipeline orchestration.
- `references/`: Methodological reference manuals:
  - `grill-me-sop.md` (interactive scoping incl. Enrichment/Falsification & Meta-Analysis toggle)
  - `indicator-coverage-funnel.md` (4-Tier Coverage Funnel matrix & root-cause rules)
  - `bibliometric-discovery-and-meta-analysis.md` (upstream discovery vs. downstream statistical pooling)
  - `citation-verification.md` (Layer 0 retraction gate + 3-layer audit)
  - `mece-synthesis-framework.md` (anchor alignment & evidence-driven future agenda)
  - `supervision-and-iteration-sop.md`, `screening-transparency-sop.md`, `prisma-2020-protocol.md`, `unpaywall-resolver.md`, `de-ai-academic-tone.md`
- `scripts/`:
  - `check_retracted_papers.py`: Multi-source retraction & expression-of-concern double-check gate (stdlib only).
  - `generate_coverage_funnel.py`: 4-Tier Indicator Coverage Funnel generator (SVG + MD + JSON gate, stdlib only).
  - `run_meta_analysis.py`: Statistical meta-analysis engine with Coverage Funnel gating (SVG forest/funnel plots + MD + JSON, stdlib only).
  - `batch_download_and_verify_pdfs.py`: Batch PDF downloader and `%PDF-` magic-byte validator.
  - `generate_endnote_library.py`: RIS/XML export and optional interactive HTML dashboard.
  - `generate_prisma_svg.py`: Collision-proof PRISMA 2020 flow diagram generator.
  - `compile_camera_ready_manuscript.py`: Verbatim Pandoc compiler for PDF/DOCX/LaTeX with inline SVG embedding.

## Installation

Clone this repository into your agent's skills directory:

```bash
git clone https://github.com/surveisosial/agentslr.git ~/.gemini/config/skills/agentslr
```

## Requirements

- Python 3.9+ (all new v2 audit, funnel, and meta-analysis scripts use standard library only)
- Pandoc
- Headless Chromium or Google Chrome
- Optional Python libraries for PDF text extraction & DOCX export: PyMuPDF, python-docx
