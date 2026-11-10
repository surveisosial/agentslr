# Full-Text & Open-Access Retrieval Protocol (Legal Paywall Bypass)

## 1. Overview
In a Q1 SLR, authors need access to primary study full-texts to conduct rigorous data extraction. This protocol outlines how to systematically retrieve full-text articles through the legal **Green Open Access (OA)** ecosystem, avoiding unreliable or ethically compromised scrapers.

---

## 2. Multi-Tier Full-Text Resolution Cascade

When a primary study is marked as included during title/abstract screening, execute this automated resolution cascade based on the Round 0 Institutional License Audit:

```mermaid
flowchart TD
    A["Target Study DOI / Title"] --> B{"Check OpenAlex OA Link"}
    B -- Found OA URL --> C["Download / Extract Full Text PDF"]
    B -- Not Found --> D{"Query Unpaywall API"}
    D -- Found Repository PDF --> C
    D -- Not Found --> E{"Check arXiv / Europe PMC / PubMed"}
    E -- Found Preprint / PMC --> C
    E -- Not Found --> F{"Institutional Access / Campus Proxy Active?"}
    F -- Yes (VPN / EZProxy / LibKey) --> G["Direct Download via University Subscription"]
    F -- No --> H{"Scan Local Paper Library<br/>(papers/, literature/, Zotero)"}
    H -- Exists in Local Storage --> I["Parse via Local PDF Reader / ARIS"]
    H -- Absent Locally --> J["Mark as PAYWALL_MANUAL_REVIEW<br/>Prompt User to Drop PDF into papers/"]
```

---

## 3. Institutional Proxy & Campus License Integration (Round 0 Protocol)
If the user confirmed University Access during Round 0:
1. **EZProxy / OpenAthens Link Synthesis**: Automatically generate the proxied library link for paywalled studies:
   `https://ezproxy.[university_domain]/login?url=https://doi.org/{DOI}`
2. **Local Drop Folder Preparation**: Automatically create and monitor `./papers/` in the project root.
3. **ARIS Auto-Ingestion**: Any PDF dropped into `./papers/` is instantly parsed and mapped to its Study ID `[S01]`–`[S95]`.

---

## 3. Tool & API Specifications

### Tier 1: OpenAlex OA Resolver
OpenAlex records maintain a dedicated `open_access` dictionary containing:
* `is_oa`: Boolean flag.
* `oa_status`: `gold`, `green`, `hybrid`, `bronze`, or `closed`.
* `oa_url`: Direct URL to the publisher OA version or green OA institutional repository.

### Tier 2: Unpaywall REST API
Free, authoritative academic API used by Web of Science, Scopus, and international university libraries:
```bash
curl -s "https://api.unpaywall.org/v2/{DOI}?email=academic.researcher@domain.edu"
```
Key fields to extract:
* `best_oa_location.url_for_pdf` (Direct PDF download link)
* `best_oa_location.version` (`publishedVersion`, `acceptedVersion`, or `submittedVersion`)

### Tier 3: arXiv API & Europe PMC
* For CS, ML, Math, Physics: Check arXiv ID via `literature-search-arxiv` or export PDF via `https://arxiv.org/pdf/{arxiv_id}.pdf`.
* For Biomedical / Life Sciences: Check PMCID via `literature-search-europepmc` to fetch full-text XML or PDF.

### Tier 4: Local Paper Library & Zotero Integration (ARIS Protocol)
If external APIs return no open repository:
1. Check project directories in priority order:
   * `./papers/`
   * `./literature/`
   * User Zotero local storage directory.
2. If the user places their institutional PDF copy in `./papers/{doi_or_title}.pdf`, the system automatically parses it locally via Python/pdftotext.
