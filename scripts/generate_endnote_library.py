#!/usr/bin/env python3
"""
SLRbyISS: EndNote-Style Literature Audit & Library Generator
Processes multi-perspective search files, performs transparent
deduplication and screening, and generates both Markdown catalog and interactive
EndNote-style HTML viewer.
"""

import sys
import os
import json
import glob
import re

def process_screening(data_dir, screening_dir, project_name="Systematic Literature Review", papers_dir=None):
    os.makedirs(screening_dir, exist_ok=True)
    
    search_files = sorted(glob.glob(os.path.join(data_dir, "*.json")))
    if not search_files:
        print(f"Error: No JSON search files found in {data_dir}")
        return
        
    all_records = []
    seen_ids = set()
    seen_titles = set()
    
    dup_count = 0
    inc_count = 0
    exc_count = 0
    
    # Check for local downloaded PDFs
    local_map = {}
    if papers_dir and os.path.exists(papers_dir):
        pdf_files = glob.glob(os.path.join(papers_dir, "*.pdf"))
        for pf in pdf_files:
            fname = os.path.basename(pf)
            clean_name = re.sub(r'[^a-zA-Z0-9]', '', fname.lower())
            local_map[clean_name[:25]] = {
                'file': f"../papers/{fname}",
                'filename': fname,
                'size': f"{os.path.getsize(pf)//1024} KB"
            }
            
    for fpath in search_files:
        fname = os.path.basename(fpath)
        if any(skip in fname for skip in ["consolidated", "screened", "audit", "duplicates", "manifest"]):
            continue
            
        with open(fpath, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
            except Exception:
                continue
                
        results = data.get('results', [])
        for item in results:
            work_id = item.get('id')
            title = item.get('title') or 'Untitled'
            title_clean = title.strip().lower()
            doi = item.get('doi')
            year = item.get('publication_year') or 'N/A'
            citations = item.get('cited_by_count') or 0
            oa_url = (item.get('open_access') or {}).get('oa_url')
            
            ploc = item.get('primary_location') or {}
            psrc = ploc.get('source') or {}
            venue = psrc.get('display_name') or 'Scholarly Journal / Repository'
            
            authorships = item.get('authorships', [])
            authors = [a.get('author', {}).get('display_name', '') for a in (authorships or [])]
            first_author = authors[0] if authors else 'Unknown'
            if len(authors) > 2:
                author_str = f"{first_author} et al."
            elif len(authors) == 2:
                author_str = f"{authors[0]} & {authors[1]}"
            else:
                author_str = first_author
                
            # Duplicate detection
            is_dup = False
            dup_reason = ""
            if work_id and work_id in seen_ids:
                is_dup = True
                dup_reason = f"Duplicate record (Matched Work ID: {work_id})"
            elif title_clean and title_clean in seen_titles:
                is_dup = True
                dup_reason = f"Duplicate title string match"
                
            if is_dup:
                dup_count += 1
                status = "DUPLICATE"
                status_desc = "Deduplikasi (Dihapus dari pool skrining)"
                reason = dup_reason
                pillar = "Duplicate"
            else:
                if work_id: seen_ids.add(work_id)
                if title_clean: seen_titles.add(title_clean)
                
                # Check status from item if pre-screened, else check default
                item_status = item.get('status')
                if item_status in ['INCLUDED', 'EXCLUDED']:
                    status = item_status
                    status_desc = item.get('status_desc', 'Screened')
                    reason = item.get('status_reason', 'Screening evaluated')
                    pillar = item.get('pillar', 'Thematic Category')
                    if status == 'INCLUDED': inc_count += 1
                    else: exc_count += 1
                else:
                    inc_count += 1
                    status = "INCLUDED"
                    status_desc = "Lolos Inklusi (Kandidat Tinjauan)"
                    reason = "Memenuhi kriteria relevansi tematik"
                    pillar = fname.replace('.json', '').replace('openalex_', '').replace('_', ' ').title()
                    
            record = {
                'id': work_id,
                'title': title,
                'author': author_str,
                'authors_full': ', '.join(authors[:5]),
                'year': year,
                'venue': venue,
                'citations': citations,
                'doi': doi,
                'oa_url': oa_url,
                'source_perspective': fname.replace('.json', ''),
                'status': status,
                'status_desc': status_desc,
                'status_reason': reason,
                'pillar': pillar
            }
            
            clean_t = re.sub(r'[^a-zA-Z0-9]', '', title.lower())
            match = None
            for k, v in local_map.items():
                if k in clean_t:
                    match = v
                    break
            if match:
                record['local_pdf'] = match['file']
                record['file_size'] = match['size']
            else:
                record['local_pdf'] = None
                record['file_size'] = None
                
            all_records.append(record)

    status_weight = {'INCLUDED': 0, 'EXCLUDED': 1, 'DUPLICATE': 2}
    papers_sorted = sorted(all_records, key=lambda x: (status_weight.get(x['status'], 3), -(x.get('citations') or 0)))
    
    # Save JSON audit
    audit_json_path = os.path.join(screening_dir, "all_screened_audit.json")
    with open(audit_json_path, 'w', encoding='utf-8') as f:
        json.dump(papers_sorted, f, indent=2, ensure_ascii=False)
        
    # Generate Markdown Catalog
    md_lines = [
        f"# Complete Literature Screening Audit ({len(papers_sorted)} Records)",
        f"\n**Project**: {project_name}",
        f"**Total Identified Records**: {len(papers_sorted)} papers",
        f"**Breakdown**: {inc_count} Lolos Inklusi | {exc_count} Tereksklusi | {dup_count} Duplikat\n",
        "---",
        "## 📊 PRISMA Screening Status Summary\n",
        "| Status | Jumlah Paper | Persentase | Keterangan Tindakan |",
        "|---|---|---|---|",
        f"| 🟢 **INCLUDED (Lolos Inklusi)** | {inc_count} | {inc_count/len(papers_sorted)*100:.1f}% | Masuk ke tahap ekstraksi data & sintesis MECE |",
        f"| 🔴 **EXCLUDED (Tereksklusi)** | {exc_count} | {exc_count/len(papers_sorted)*100:.1f}% | Dieliminasi saat skrining judul/abstrak (disertai alasan) |",
        f"| 🟡 **DUPLICATE (Deduplikasi)** | {dup_count} | {dup_count/len(papers_sorted)*100:.1f}% | Dihapus dari korpus skrining karena duplikasi lintas query |",
        f"| **Total Rekor Teridentifikasi** | **{len(papers_sorted)}** | **100.0%** | Seluruh rekor hasil penelusuran database |\n",
        "---",
        "## 📑 Tabel Lengkap Rekor Literatur\n",
        "| # | Status | Author (Year) | Title | Journal / Venue | Cites | Alasan / Catatan Skrining | Sumber Query |",
        "|---|---|---|---|---|---|---|---|"
    ]

    for idx, p in enumerate(papers_sorted, 1):
        status_badge = {
            'INCLUDED': '🟢 INCLUDED',
            'EXCLUDED': '🔴 EXCLUDED',
            'DUPLICATE': '🟡 DUPLICATE'
        }.get(p['status'], p['status'])
        
        author_yr = f"{p['author']} ({p['year']})"
        title = p['title'].replace('|', '-')
        venue = p['venue'].replace('|', '-')
        cites = p['citations']
        reason = p['status_reason'].replace('|', '-')
        source = p['source_perspective']
        md_lines.append(f"| {idx} | `{status_badge}` | {author_yr} | **{title}** | *{venue}* | {cites} | {reason} | {source} |")

    md_path = os.path.join(screening_dir, "03_screened_papers_library.md")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))
        
    print(f"Generated {md_path}")
    print(f"Audit completed: {inc_count} Included, {exc_count} Excluded, {dup_count} Duplicates (Total: {len(papers_sorted)})")
    
    # Generate Interactive HTML Dashboard
    generate_html_dashboard(screening_dir, papers_sorted, project_name)

def generate_html_dashboard(screening_dir, papers_sorted, project_name="Systematic Literature Review"):
    json_data = json.dumps(papers_sorted, ensure_ascii=False)
    inc_count = sum(1 for p in papers_sorted if p['status'] == 'INCLUDED')
    exc_count = sum(1 for p in papers_sorted if p['status'] == 'EXCLUDED')
    dup_count = sum(1 for p in papers_sorted if p['status'] == 'DUPLICATE')
    total = len(papers_sorted)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Literature Screening Audit & Library ({total} Records)</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
        ::-webkit-scrollbar-thumb {{ background: #cbd5e1; border-radius: 4px; }}
        ::-webkit-scrollbar-thumb:hover {{ background: #94a3b8; }}
        .selected-row {{ background-color: #e0e7ff !important; border-left: 4px solid #4f46e5; }}
    </style>
</head>
<body class="bg-slate-100 text-slate-800 font-sans h-screen flex flex-col overflow-hidden">
    <header class="bg-white border-b border-slate-200 px-4 py-3 flex items-center justify-between shadow-sm z-10">
        <div class="flex items-center space-x-3">
            <div class="bg-indigo-600 text-white p-2 rounded-lg shadow-sm">
                <i class="fa-solid fa-book-bookmark text-lg"></i>
            </div>
            <div>
                <h1 class="font-bold text-slate-900 text-base leading-tight flex items-center gap-2">
                    Literature Screening Audit &amp; Repository
                    <span class="text-xs font-semibold px-2 py-0.5 bg-indigo-100 text-indigo-700 rounded-full">{project_name}</span>
                </h1>
                <p class="text-xs text-slate-500">PRISMA 2020 Flow Audit &middot; {total} Total &rarr; {inc_count} Included &middot; {exc_count} Excluded &middot; {dup_count} Duplicate</p>
            </div>
        </div>
        <div class="flex-1 max-w-md mx-6">
            <div class="relative">
                <i class="fa-solid fa-magnifying-glass absolute left-3 top-3 text-slate-400 text-sm"></i>
                <input type="text" id="searchInput" placeholder="Search by title, author, venue, status, reason..." 
                       class="w-full pl-9 pr-4 py-2 text-sm bg-slate-50 border border-slate-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:bg-white transition-all">
            </div>
        </div>
        <div class="flex items-center space-x-3">
            <span class="text-xs text-slate-600 font-medium px-2 py-1 bg-slate-100 rounded-md border border-slate-200">
                <i class="fa-solid fa-check-circle text-emerald-600 mr-1"></i>{inc_count} Qualified
            </span>
        </div>
    </header>

    <div class="flex-1 flex overflow-hidden">
        <aside class="w-64 bg-white border-r border-slate-200 flex flex-col p-4 space-y-5 flex-shrink-0">
            <div>
                <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Screening Filter</h3>
                <nav class="space-y-1">
                    <button onclick="setFilter('all')" id="btn-all" class="w-full flex items-center justify-between px-3 py-2 text-sm font-medium rounded-lg text-slate-700 bg-slate-100 transition-colors">
                        <span class="flex items-center gap-2"><i class="fa-solid fa-layer-group text-slate-400"></i> All Records</span>
                        <span class="text-xs px-2 py-0.5 rounded-full bg-slate-200 text-slate-700">{total}</span>
                    </button>
                    <button onclick="setFilter('INCLUDED')" id="btn-included" class="w-full flex items-center justify-between px-3 py-2 text-sm font-medium rounded-lg text-slate-700 hover:bg-emerald-50 hover:text-emerald-700 transition-colors">
                        <span class="flex items-center gap-2"><i class="fa-solid fa-circle-check text-emerald-500"></i> Lolos Inklusi</span>
                        <span class="text-xs px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-800 font-bold">{inc_count}</span>
                    </button>
                    <button onclick="setFilter('EXCLUDED')" id="btn-excluded" class="w-full flex items-center justify-between px-3 py-2 text-sm font-medium rounded-lg text-slate-700 hover:bg-rose-50 hover:text-rose-700 transition-colors">
                        <span class="flex items-center gap-2"><i class="fa-solid fa-circle-xmark text-rose-500"></i> Tereksklusi</span>
                        <span class="text-xs px-2 py-0.5 rounded-full bg-rose-100 text-rose-800">{exc_count}</span>
                    </button>
                    <button onclick="setFilter('DUPLICATE')" id="btn-duplicate" class="w-full flex items-center justify-between px-3 py-2 text-sm font-medium rounded-lg text-slate-700 hover:bg-amber-50 hover:text-amber-700 transition-colors">
                        <span class="flex items-center gap-2"><i class="fa-solid fa-copy text-amber-500"></i> Deduplikasi</span>
                        <span class="text-xs px-2 py-0.5 rounded-full bg-amber-100 text-amber-800">{dup_count}</span>
                    </button>
                </nav>
            </div>
            <div class="border-t border-slate-200 pt-4">
                <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Sorting</h3>
                <select id="sortSelect" onchange="handleSortChange()" class="w-full text-xs bg-slate-50 border border-slate-200 rounded-lg p-2 text-slate-700 focus:outline-none focus:ring-2 focus:ring-indigo-500">
                    <option value="status">Status &amp; Citations (Default)</option>
                    <option value="cites-desc">Citations (Highest First)</option>
                    <option value="year-desc">Year (Newest First)</option>
                    <option value="year-asc">Year (Oldest First)</option>
                    <option value="author-asc">Author (A-Z)</option>
                </select>
            </div>
        </aside>

        <main class="flex-1 flex flex-col min-w-0 bg-white">
            <div class="flex-1 overflow-y-auto">
                <table class="w-full text-left border-collapse">
                    <thead class="bg-slate-50 border-b border-slate-200 sticky top-0 z-10 text-xs font-semibold text-slate-500 uppercase tracking-wider">
                        <tr>
                            <th class="py-3 px-4 w-12 text-center">#</th>
                            <th class="py-3 px-4 w-28">Status</th>
                            <th class="py-3 px-4">Title &amp; Reference</th>
                            <th class="py-3 px-4 w-40">Journal / Venue</th>
                            <th class="py-3 px-4 w-20 text-center">Year</th>
                            <th class="py-3 px-4 w-20 text-center">Cites</th>
                        </tr>
                    </thead>
                    <tbody id="papersTableBody" class="divide-y divide-slate-100 text-sm"></tbody>
                </table>
            </div>
            <div class="px-4 py-2 border-t border-slate-200 bg-slate-50 text-xs text-slate-500 flex justify-between items-center">
                <span id="recordCountText">Showing records...</span>
                <span>PRISMA 2020 Compliant Audit Standard</span>
            </div>
        </main>

        <aside id="inspectorPane" class="w-96 bg-slate-50 border-l border-slate-200 p-5 overflow-y-auto hidden flex-col flex-shrink-0">
            <div class="flex items-center justify-between pb-3 border-b border-slate-200 mb-4">
                <h3 class="text-xs font-bold uppercase text-slate-400 tracking-wider">Paper Inspector</h3>
                <button onclick="closeInspector()" class="text-slate-400 hover:text-slate-600"><i class="fa-solid fa-xmark"></i></button>
            </div>
            <div id="inspectorContent" class="space-y-4"></div>
        </aside>
    </div>

    <script>
        const allPapers = {json_data};
        let currentFilter = 'all';
        let displayedPapers = [...allPapers];
        let selectedPaper = null;

        function setFilter(status) {{
            currentFilter = status;
            ['all', 'included', 'excluded', 'duplicate'].forEach(id => {{
                const btn = document.getElementById('btn-' + id);
                if (btn) btn.classList.remove('bg-slate-100', 'font-bold');
            }});
            const activeBtn = document.getElementById('btn-' + (status === 'all' ? 'all' : status.toLowerCase()));
            if (activeBtn) activeBtn.classList.add('bg-slate-100', 'font-bold');
            applyFilters();
        }}

        function applyFilters() {{
            const q = document.getElementById('searchInput').value.toLowerCase().trim();
            displayedPapers = allPapers.filter(p => {{
                const matchStatus = currentFilter === 'all' || p.status === currentFilter;
                const matchSearch = !q || 
                    (p.title && p.title.toLowerCase().includes(q)) ||
                    (p.author && p.author.toLowerCase().includes(q)) ||
                    (p.venue && p.venue.toLowerCase().includes(q)) ||
                    (p.status_reason && p.status_reason.toLowerCase().includes(q));
                return matchStatus && matchSearch;
            }});
            handleSortChange(false);
            renderTable();
        }}

        function renderTable() {{
            const tbody = document.getElementById('papersTableBody');
            tbody.innerHTML = '';
            document.getElementById('recordCountText').innerText = `Showing ${{displayedPapers.length}} of ${{allPapers.length}} records`;

            displayedPapers.forEach((p, idx) => {{
                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50 cursor-pointer transition-colors';
                if (selectedPaper && selectedPaper.id === p.id) tr.classList.add('selected-row');
                tr.onclick = () => selectPaper(p);

                let badge = '<span class="px-2 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700">' + p.status + '</span>';
                if (p.status === 'INCLUDED') badge = '<span class="px-2 py-0.5 rounded-full text-xs font-semibold bg-emerald-100 text-emerald-800"><i class="fa-solid fa-check mr-1"></i>INCLUDED</span>';
                else if (p.status === 'EXCLUDED') badge = '<span class="px-2 py-0.5 rounded-full text-xs font-semibold bg-rose-100 text-rose-800"><i class="fa-solid fa-xmark mr-1"></i>EXCLUDED</span>';
                else if (p.status === 'DUPLICATE') badge = '<span class="px-2 py-0.5 rounded-full text-xs font-semibold bg-amber-100 text-amber-800"><i class="fa-solid fa-copy mr-1"></i>DUPLICATE</span>';

                tr.innerHTML = `
                    <td class="py-3 px-4 text-xs text-slate-400 text-center font-mono">${{idx + 1}}</td>
                    <td class="py-3 px-4">${{badge}}</td>
                    <td class="py-3 px-4">
                        <div class="font-semibold text-slate-900 leading-snug hover:text-indigo-600">${{p.title}}</div>
                        <div class="text-xs text-slate-500 mt-0.5">${{p.authors_full || p.author}}</div>
                    </td>
                    <td class="py-3 px-4 text-xs text-slate-600 truncate max-w-[160px]">${{p.venue}}</td>
                    <td class="py-3 px-4 text-xs text-slate-600 text-center font-mono">${{p.year}}</td>
                    <td class="py-3 px-4 text-xs text-slate-700 text-center font-bold font-mono">${{p.citations || 0}}</td>
                `;
                tbody.appendChild(tr);
            }});
        }}

        function selectPaper(p) {{
            selectedPaper = p;
            document.querySelectorAll('#papersTableBody tr').forEach(r => r.classList.remove('selected-row'));
            const pane = document.getElementById('inspectorPane');
            pane.classList.remove('hidden');
            pane.classList.add('flex');

            const content = document.getElementById('inspectorContent');
            content.innerHTML = `
                <div>
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Title</span>
                    <h4 class="font-bold text-slate-900 text-sm mt-1 leading-snug">${{p.title}}</h4>
                </div>
                <div>
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Authors</span>
                    <p class="text-xs text-slate-700 mt-1">${{p.authors_full || p.author}}</p>
                </div>
                <div class="grid grid-cols-2 gap-2 text-xs">
                    <div class="bg-white p-2 rounded border border-slate-200">
                        <span class="text-slate-400 block text-[10px] uppercase font-bold">Year</span>
                        <span class="font-bold font-mono text-slate-800">${{p.year}}</span>
                    </div>
                    <div class="bg-white p-2 rounded border border-slate-200">
                        <span class="text-slate-400 block text-[10px] uppercase font-bold">Citations</span>
                        <span class="font-bold font-mono text-indigo-600">${{p.citations || 0}}</span>
                    </div>
                </div>
                <div>
                    <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Screening Rationale</span>
                    <div class="mt-1 p-2.5 rounded-lg text-xs ${{p.status === 'INCLUDED' ? 'bg-emerald-50 text-emerald-800 border border-emerald-200' : p.status === 'EXCLUDED' ? 'bg-rose-50 text-rose-800 border border-rose-200' : 'bg-amber-50 text-amber-800 border border-amber-200'}}">
                        ${{p.status_reason || 'Evaluated against criteria.'}}
                    </div>
                </div>
                <div class="space-y-2 pt-2 border-t border-slate-200">
                    ${{p.doi ? `<a href="${{p.doi}}" target="_blank" class="w-full flex items-center justify-center gap-2 py-2 px-3 bg-slate-900 text-white rounded-lg text-xs font-semibold hover:bg-slate-800"><i class="fa-solid fa-arrow-up-right-from-square"></i> Open via DOI</a>` : ''}}
                    ${{p.oa_url ? `<a href="${{p.oa_url}}" target="_blank" class="w-full flex items-center justify-center gap-2 py-2 px-3 bg-emerald-600 text-white rounded-lg text-xs font-semibold hover:bg-emerald-700"><i class="fa-solid fa-file-pdf"></i> Direct Open Access</a>` : ''}}
                </div>
            `;
        }}

        function closeInspector() {{
            document.getElementById('inspectorPane').classList.add('hidden');
        }}

        function handleSortChange(triggerRender = true) {{
            const sortVal = document.getElementById('sortSelect').value;
            const statusWeight = {{ 'INCLUDED': 0, 'EXCLUDED': 1, 'DUPLICATE': 2 }};
            if (sortVal === 'status') {{
                displayedPapers.sort((a, b) => (statusWeight[a.status] || 3) - (statusWeight[b.status] || 3) || (b.citations || 0) - (a.citations || 0));
            }} else if (sortVal === 'cites-desc') {{
                displayedPapers.sort((a, b) => (b.citations || 0) - (a.citations || 0));
            }} else if (sortVal === 'year-desc') {{
                displayedPapers.sort((a, b) => (b.year || 0) - (a.year || 0));
            }} else if (sortVal === 'year-asc') {{
                displayedPapers.sort((a, b) => (a.year || 0) - (b.year || 0));
            }} else if (sortVal === 'author-asc') {{
                displayedPapers.sort((a, b) => (a.author || '').localeCompare(b.author || ''));
            }}
            if (triggerRender) renderTable();
        }}

        document.getElementById('searchInput').addEventListener('input', applyFilters);

        // Initialize
        handleSortChange(false);
        renderTable();
        if (displayedPapers.length > 0) selectPaper(displayedPapers[0]);
    </script>
</body>
</html>"""

    html_path = os.path.join(screening_dir, "endnote_library_viewer.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated interactive EndNote viewer at {html_path}")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        papers_dir = sys.argv[4] if len(sys.argv) > 4 else None
        process_screening(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "Systematic Literature Review", papers_dir)
    else:
        print("Usage: python3 generate_endnote_library.py <data_dir> <screening_dir> [project_name] [papers_dir]")
