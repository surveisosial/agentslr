# AgentSLR

Autonomous, reproducible, Q1-grade Systematic Literature Review engine adhering to the PRISMA 2020 protocol and MECE academic synthesis.

## Core Features

- **Protocol Compliance**: Adheres to PRISMA 2020 guidelines with automated PRISMA flow diagram generation.
- **Interactive Scoping**: Guided specification of research questions, criteria, and retrieval parameters.
- **Multi-Source Retrieval**: Queries OpenAlex, PubMed, Europe PMC, arXiv, and local repositories.
- **Verification Gates**: Validates full-text availability and authentic PDF headers before synthesis.
- **MECE Synthesis**: Structured thematic analysis avoiding disconnected paper-by-paper summaries.
- **Camera-Ready Output**: Compiles publication-ready manuscripts in PDF and DOCX formats with embedded vector graphics.

## Project Structure

- `SKILL.md`: Main skill definition and pipeline orchestration.
- `references/`: Methodological reference manuals and protocols.
- `scripts/`: Helper scripts for screening, visualization, verification, and compilation.

## Installation

Clone this repository into your agent's skills directory:

```bash
git clone https://github.com/surveisosial/agentslr.git ~/.gemini/config/skills/agentslr
```

## Requirements

- Python 3.9+
- Pandoc
- Headless Chromium or Google Chrome
- Python libraries: PyMuPDF, python-docx
