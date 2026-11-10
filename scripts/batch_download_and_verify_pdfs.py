#!/usr/bin/env python3
"""
batch_download_and_verify_pdfs.py
==================================
Batch PDF Downloader & Full-Text Vault Integrity Validator for SLRbyISS / AgentSLR.

Features:
- Reads screened corpus (JSON, CSV, or RIS).
- Resolves open access links or direct URLs.
- Downloads files with robust headers, timeouts, and redirects.
- Strictly validates `%PDF-` magic header (detects HTML paywalls, captcha gates, corrupt files).
- Generates `pdf_manifest.json` and a terminal audit table.
- Enforces the SLRbyISS Hard-Stop Gate: prevents synthetic extraction from proceeding
  without 100% verified full-text access.

Usage:
    python3 batch_download_and_verify_pdfs.py --input <screened_papers.json> --outdir <pdf_vault_dir> [--unpaywall-email <email>]
"""

import os
import sys
import json
import time
import argparse
import urllib.request
import urllib.error
import ssl

def is_valid_pdf(file_path):
    """Check if file exists, is > 1024 bytes, and starts with %PDF- magic bytes."""
    if not os.path.exists(file_path):
        return False
    if os.path.getsize(file_path) < 1024:
        return False
    try:
        with open(file_path, "rb") as f:
            header = f.read(5)
            return header == b"%PDF-"
    except Exception:
        return False

def sanitize_filename(title, max_len=60):
    clean = "".join(c for c in title if c.isalnum() or c in (" ", "_", "-")).rstrip()
    clean = "_".join(clean.split())
    return clean[:max_len] if clean else "paper"

def download_file(url, dest_path, timeout=30):
    """Download file with modern browser headers and redirect support."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/pdf,application/octet-stream,*/*",
        "Accept-Language": "en-US,en;q=0.9",
    }
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
            content_type = response.headers.get("Content-Type", "")
            data = response.read()

            # Reject if server sent HTML error page instead of PDF
            if "text/html" in content_type.lower() and not data.startswith(b"%PDF-"):
                return False, f"Server returned HTML ({content_type}) instead of PDF"

            with open(dest_path, "wb") as f:
                f.write(data)

            if is_valid_pdf(dest_path):
                return True, "Valid PDF"
            else:
                if os.path.exists(dest_path):
                    os.remove(dest_path)
                return False, "Downloaded content failed %PDF- validation"
    except Exception as e:
        if os.path.exists(dest_path):
            os.remove(dest_path)
        return False, str(e)

def resolve_unpaywall(doi, email):
    """Query Unpaywall API for legal OA PDF link."""
    if not doi or not email:
        return None
    url = f"https://api.unpaywall.org/v2/{doi}?email={email}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": f"AgentSLR/1.0 (mailto:{email})"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            best_loc = data.get("best_oa_location")
            if best_loc and best_loc.get("url_for_pdf"):
                return best_loc.get("url_for_pdf")
            elif best_loc and best_loc.get("url"):
                return best_loc.get("url")
    except Exception:
        pass
    return None

def main():
    parser = argparse.ArgumentParser(description="AgentSLR Batch PDF Downloader & Validator")
    parser.add_argument("--input", required=True, help="Path to screened corpus (JSON array of papers)")
    parser.add_argument("--outdir", default="pdf_vault", help="Target directory to store PDFs")
    parser.add_argument("--unpaywall-email", default="academic-review@iss-research.org", help="Email for Unpaywall OA resolver")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[!] Error: Input file '{args.input}' not found.")
        sys.exit(1)

    os.makedirs(args.outdir, exist_ok=True)

    with open(args.input, "r", encoding="utf-8") as f:
        corpus = json.load(f)

    if not isinstance(corpus, list):
        print("[!] Error: Expected input JSON to be an array of paper objects.")
        sys.exit(1)

    total_papers = len(corpus)
    print(f"============================================================")
    print(f"  AgentSLR PDF Vault Verification & Ingestion Engine")
    print(f"  Total Included Corpus: {total_papers} papers")
    print(f"  Destination Vault    : {os.path.abspath(args.outdir)}")
    print(f"============================================================\n")

    manifest = []
    success_count = 0
    missing_list = []

    for idx, paper in enumerate(corpus, 1):
        title = paper.get("title", f"Unknown_Title_{idx}")
        doi = paper.get("doi", "").strip()
        pdf_url = paper.get("pdf_url") or paper.get("oa_url") or paper.get("url")
        sanitized = sanitize_filename(title)
        filename = f"{idx:03d}_{sanitized}.pdf"
        dest_path = os.path.join(args.outdir, filename)

        print(f"[{idx:03d}/{total_papers:03d}] Checking: {title[:65]}...")

        # 1. Check if already exists and valid
        if is_valid_pdf(dest_path):
            print(f"      -> [EXISTS & VERIFIED] {filename}")
            manifest.append({
                "index": idx,
                "title": title,
                "doi": doi,
                "filename": filename,
                "path": os.path.abspath(dest_path),
                "status": "VERIFIED_EXISTING",
                "size_bytes": os.path.getsize(dest_path)
            })
            success_count += 1
            continue

        # 2. Resolve Unpaywall if no direct PDF URL
        if not pdf_url and doi:
            print("      -> Resolving OA via Unpaywall...")
            pdf_url = resolve_unpaywall(doi, args.unpaywall_email)

        # 3. Download attempt
        downloaded = False
        error_msg = "No accessible PDF URL found"
        if pdf_url:
            print(f"      -> Downloading from {pdf_url[:60]}...")
            downloaded, error_msg = download_file(pdf_url, dest_path)

        if downloaded and is_valid_pdf(dest_path):
            print(f"      -> [DOWNLOAD SUCCESS] {filename} ({os.path.getsize(dest_path) // 1024} KB)")
            manifest.append({
                "index": idx,
                "title": title,
                "doi": doi,
                "filename": filename,
                "path": os.path.abspath(dest_path),
                "status": "DOWNLOADED_AND_VERIFIED",
                "size_bytes": os.path.getsize(dest_path)
            })
            success_count += 1
        else:
            print(f"      -> [FAILED/BLOCKED] {error_msg}")
            manifest.append({
                "index": idx,
                "title": title,
                "doi": doi,
                "filename": None,
                "path": None,
                "status": "MISSING_OR_PAYWALLED",
                "error": error_msg,
                "manual_link": f"https://doi.org/{doi}" if doi else "N/A"
            })
            missing_list.append({
                "index": idx,
                "title": title,
                "doi": doi,
                "link": f"https://doi.org/{doi}" if doi else "N/A"
            })

        time.sleep(0.5)

    manifest_path = os.path.join(args.outdir, "pdf_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump({
            "total_papers": total_papers,
            "verified_count": success_count,
            "missing_count": len(missing_list),
            "completion_rate": f"{(success_count / total_papers * 100):.1f}%" if total_papers else "0%",
            "manifest": manifest
        }, f, indent=2)

    print(f"\n============================================================")
    print(f"  VERIFICATION AUDIT REPORT")
    print(f"  Verified Full-Text PDFs: {success_count}/{total_papers} ({(success_count/total_papers*100):.1f}%)")
    print(f"  Manifest written to     : {manifest_path}")
    print(f"============================================================")

    if missing_list:
        print(f"\n[!] HARD-STOP TRIGGERED: {len(missing_list)} full-text papers are missing or paywalled.")
        print(f"    In compliance with PRISMA 2020 & SLRbyISS Rigor Standards,")
        print(f"    synthesis CANNOT proceed until missing papers are supplied.")
        print(f"\n    Action required by researcher:")
        print(f"    1. Open EndNote Library or HTML Dashboard.")
        print(f"    2. Manually obtain the missing full texts using institutional proxy / VPN.")
        print(f"    3. Place them into '{args.outdir}' and re-run this script.")
        print(f"\n    Missing papers summary:")
        for m in missing_list[:10]:
            print(f"      - [{m['index']:03d}] {m['title'][:55]} | Link: {m['link']}")
        if len(missing_list) > 10:
            print(f"      ... and {len(missing_list) - 10} more (see pdf_manifest.json)")
        sys.exit(2)
    else:
        print(f"\n[+] SUCCESS: 100% Full-Text Vault Integrity Verified. Proceed to Stage 5 MECE Extraction.")
        sys.exit(0)

if __name__ == "__main__":
    main()
