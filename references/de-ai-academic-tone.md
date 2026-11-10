# Q1 Academic Tone & De-AI Writing Standards

## 1. Why De-AI Writing is Vital for Q1 Journals
Editors and reviewers of premier journals (IEEE, ACM, Elsevier, Springer, Nature portfolio) actively reject submissions displaying formulaic AI generated tropes, superficial rhetoric, and inflated vocabulary.

The SLR manuscript must read as if authored by a seasoned domain authority, not an automated chatbot.

---

## 2. Banned AI Patterns & Clichés (Stop-Slop Checklist)

### Banned Promotional / Inflated Vocabulary:
* **Avoid**: "beacon of hope", "testament to", "game-changer", "paradigm shift" (unless quoting Kuhn), "groundbreaking", "revolutionary", "delve into", "pivotal role", "vital tapestry", "foster", "crucial interplay", "harnessing the power".
* **Prefer**: "significant", "primary", "mechanism", "investigated", "evaluated", "exhibits a 12% improvement", "demonstrates lower variance".

### Banned Structural Archetypes:
1. **The Predictable Summary Intro**:
   * *Bad*: "In today's rapidly evolving digital landscape, data has become the lifeblood of modern society..."
   * *Good*: "Enterprise query engines increasingly operate over distributed, heterogeneous key-value stores..."
2. **Superficial -ing Clauses**:
   * *Bad*: "...thereby highlighting the importance of security, ensuring better compliance, and unlocking new potential."
   * *Good*: "...which reduces mean authentication latency from 45 ms to 12 ms."
3. **The Rigid Rule of Three**:
   * AI loves bundling concepts in triplets (*"scalability, robustness, and flexibility"*). If only two attributes matter, name two. If four matter, name four.
4. **Vague Attributions**:
   * *Bad*: "Many scholars believe...", "Industry experts argue..."
   * *Good*: "Smith and Patel (2023) argue...", "Across four evaluated enterprise deployments (Chen et al., 2024)..."

---

## 3. Calibration of Tone & Voice

* **Hedging Calibration**: Align claims with evidence strength. If an observation rests on three papers on small datasets, write: *"Preliminary evidence suggests..."* rather than *"It has been conclusively demonstrated..."*
* **Active vs. Passive Voice**: Use active voice when the researcher acts (*"We extracted five architectural parameters..."*), and passive voice when the emphasis is on the object (*"Queries were partitioned across sixteen worker nodes..."*).
## 4. Strict Zero-Trace Rule: No Internal Framework or Tool Leakage
> **MANDATORY EDITORIAL RULE**: The agent **MUST NEVER** mention internal AI skill names, prompts, or framework labels (e.g. `SLRbyISS`, `Supervisor-Skills`, `ARIS`, `AI engine`, `automated agent`) inside the manuscript draft, abstracts, titles, SVG figures, or public deliverables.
> 
> * **Prohibited**: *"Guided by the PRISMA 2020 protocol and the SLRbyISS audit framework..."*
> * **Standard Human Scholarly Phrasing**: *"Guided by the PRISMA 2020 statement and systematic multi-database triangulation across international scholarly repositories..."*
> * **Author Affiliation**: Cite institutional human affiliations (e.g. *Indonesian Social Survey (ISS) Research Working Group*), never software frameworks. The final manuscript must read 100% human-authored by senior researchers.
