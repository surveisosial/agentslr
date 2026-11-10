# SOP: Stage 2 Screening Transparency & EndNote Library Generation

## 1. Core Principle: 100% Corpus Visibility
In a Q1-grade Systematic Literature Review, **transparency is non-negotiable**.

A common methodological flaw in automated reviews is presenting only the final included studies, hiding the screening trail.  
**Under the `SLRbyISS` architecture, Stage 2 mandates that 100% of identified records must be displayed and accounted for before proceeding to synthesis.**

---

## 2. Mandatory PRISMA 2020 Status Badges

Every record retrieved in Stage 1 must be classified into one of three distinct statuses:

1. 🟢 **`INCLUDED` (Lolos Inklusi)**:
   * Passes all topic, methodological, and domain inclusion criteria.
   * Assigned to a specific theoretical pillar for MECE synthesis.
   * Direct Legal Open Access (OA) PDF link resolved.
2. 🔴 **`EXCLUDED` (Tereksklusi)**:
   * Fails predefined Inclusion/Exclusion criteria.
   * **Mandatory Audit Requirement**: Must record a specific reason for exclusion (e.g., *domain mismatch, non-political context, lack of empirical evaluation*).
3. 🟡 **`DUPLICATE` (Deduplikasi)**:
   * Identified across overlapping search queries/perspectives.
   * Logged with the specific matched OpenAlex Work ID or canonical title string.

---

## 3. Deliverables for Stage 2 (Mandatory vs. Optional)

The agent must handle screening deliverables according to user preference:

### Deliverable A: Comprehensive Markdown Catalog (`03_screened_papers_library.md`) [MANDATORY]
* Complete table listing every single identified record.
* Columns: `#`, `Status`, `Author (Year)`, `Title`, `Journal/Venue`, `Cites`, `Screening Rationale / Reason`, `Source Query Perspective`.
* Full quantitative summary matching the PRISMA 2020 identification and screening flow.

### Deliverable B: Interactive EndNote-Style Web Viewer (`endnote_library_viewer.html`) [OPTIONAL]
> **Strict Rule**: Pembuatan HTML viewer ini bersifat **opsional**. Agen **WAJIB** menanyakan kepada peneliti via modal `ask_question`:
> *"Apakah Anda ingin dibuatkan Dashboard Interaktif EndNote-like (HTML Web App mandiri), atau cukup tabulasi dalam chat dan file Markdown?"*
> 1. `(Recommended) Buatkan Dashboard Interaktif EndNote-like (HTML Web App dengan filter status & tombol unduh batch)`
> 2. `Cukup tabulasi ringkas dalam chat & katalog Markdown saja (lebih simpel dan cepat)`

Jika pengguna memilih opsi 1, hasilkan berkas `endnote_library_viewer.html` yang memiliki:
* **Top Toolbar**: Real-time search bar, quick stats badges, dan tombol **"📥 Unduh Semua Paper (Batch PDF)"**.
* **Left Sidebar**: Filter status (`All Records`, `Lolos Inklusi`, `Tereksklusi`, `Deduplikasi`) + `📄 Has Local PDF` filter.
* **Center Table**: Kolom sortable dengan indikator `PDF Lokal`.
* **Right Inspector Pane**: Kartu inspeksi detail dengan tombol `[📂 Buka PDF Lokal]` dan tautan legal OA.

Jika pengguna memilih opsi 2, agen cukup menyajikan tabulasi ringkas di chat, menyimpan `03_screened_papers_library.md`, dan langsung melanjutkan ke tahap berikutnya tanpa men-generate berkas `.html`.

### Deliverable C: Mandatory Batch PDF Download Prompt (`ask_question`)
Right after deduplication and screening are complete, the agent **MUST** call `ask_question` to ask the researcher:
*"Skrining Selesai: Apakah Anda ingin agen mengunduh secara otomatis seluruh dokumen PDF paper yang lolos skrining (n = X) ke dalam direktori lokal papers/ agar Anda memiliki berkas fisik untuk dibaca offline?"*
Options:
1. `(Recommended) Unduh Otomatis Seluruh Full-Text PDF ke folder lokal papers/ dan perbarui dashboard`
2. `Simpan Metadata & Tautan Akses saja (tanpa unduh berkas fisik)`
3. `Unduh Hanya Paper Terpenting / Sampel Terpilih`

### Deliverable D: Strict Full-Text Retrieval Hard-Stop Gate (`ask_question`)
> **STRICT HARD-STOP GATE (ANTI-FAKE-SYNTHESIS & ANTI-SILENT-PROCEED)**: Jika proses pengunduhan batch mengalami kegagalan pada sebagian artikel (misal hanya 4 atau 21 dari 63 paper yang berhasil terunduh ke `papers/` akibat `HTTP 403 Forbidden`, Cloudflare/Akamai bot-blocks, atau paywall penerbit komersial):
> 1. Agen **WAJIB MENGHENTIKAN PIPELINE SEkETIKA (HARD STOP)**! Agen **DILARANG KERAS** mengeksekusi ekstraksi data (Stage 4/5) atau penulisan naskah (Stage 6) menggunakan "Parametric Scientific Knowledge Base" (memori internal LLM) atau menebak isi paper dari judul/abstrak!
> 2. Agen **DILARANG KERAS** menulis `Reports not retrieved: n = 0` di dalam diagram PRISMA 2020 apabila masih ada paper yang belum memiliki berkas PDF fisik tervalidasi (`%PDF`) di folder `papers/`.
> 3. Saat terjadi kegagalan unduh (`unretrieved > 0`), pembuatan **Dashboard Interaktif (`endnote_library_viewer.html` / `paper_repository_hub.html`) otomatis menjadi WAJIB** agar peneliti memiliki daftar tautan 1-klik (DOI / Unpaywall / Google Scholar / Proxy Kampus) beserta nama file kanonikal (`[Sxx]_Author_Year.pdf`) untuk diunduh satu per satu secara manual melalui browser ke dalam folder `papers/`.
> 4. Agen **WAJIB** memunculkan modal interaktif `ask_question`:
>    - *Prompt*: *"HARD STOP — Integritas Data Full-Text: Baru [X] dari [Y] paper yang berhasil diunduh sebagai PDF fisik ke `papers/`. Sebanyak [Z] paper terhalang paywall/bot-block penerbit. Sesuai standar Q1 PRISMA 2020, pipeline dijeda agar kualitas data tidak dikompromikan. Bagaimana Anda ingin melanjutkan?"*
>    - *Pilihan*:
>      1. `(Recommended) Jeda Pipeline & Buka Dashboard: Saya akan mengunduh [Z] paper yang terkunci satu per satu via Dashboard/akses kampus ke folder papers/. Tunggu sampai saya konfirmasi file sudah lengkap.`
>      2. `Coba cari & unduh ulang otomatis via repositori preprint alternatif (Unpaywall / OSF / arXiv / PMC / Institutional Repository) terlebih dahulu`
>      3. `Keluarkan [Z] paper yang tidak dapat diakses dari sintesis (catat secara jujur di PRISMA 2020 sebagai 'Reports not retrieved: n = [Z]'), dan hanya proses [X] paper yang memiliki Full-Text PDF terverifikasi di folder papers/.`

---

## 4. Automation Utility
To generate both deliverables consistently across projects (`Riset 1`, `Riset 2`, etc.), execute the standardized generator script:
```bash
python3 <skill_dir>/scripts/generate_endnote_library.py <data_dir> <screening_dir> "<Project Name>"
```
