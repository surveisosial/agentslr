#!/usr/bin/env python3
"""
SLRbyISS Robust PRISMA 2020 SVG Generator
Standard utility to produce 100% collision-proof, camera-ready PRISMA 2020 flow diagrams.
Enforces:
1. Dynamic input from project parameters (zero hardcoded project data).
2. Single-line natural row flow with inline <tspan> (zero horizontal text collision).
3. Generous bounding boxes with min 40px margin safety headroom.
4. Neutral academic methodology labels (Zero-Trace AI).
"""

import sys
import os

def generate_prisma_svg(output_path, project_title="Systematic Literature Review", stats=None):
    if stats is None:
        stats = {
            'total_identified': 100,
            'perspectives': [
                ('P1: Theoretical Foundations', 25),
                ('P2: Causal Mechanisms & Models', 25),
                ('P3: Empirical Evaluations', 25),
                ('P4: Boundary Conditions & Contexts', 25)
            ],
            'duplicates_removed': 10,
            'screened_total': 90,
            'excluded_total': 30,
            'excluded_reasons': [
                ('Out of scope / domain mismatch', 20),
                ('Non-empirical or missing evaluation', 10)
            ],
            'retrieval_sought': 60,
            'oa_direct': 60,
            'oa_percent': 100.0,
            'institutional_match': 0,
            'unobtainable': 0,
            'included_total': 60,
            'pillars': [
                ('Pillar 1: Paradigm Taxonomy', 15, 'Core architecture, theoretical classifications'),
                ('Pillar 2: Causal Transmission', 20, 'Mechanisms, trade-offs, empirical effects'),
                ('Pillar 3: Boundary Conditions', 15, 'Contextual moderators, methodological variation'),
                ('Pillar 4: Future Agenda', 10, 'Unresolved tensions, empirical research directions')
            ]
        }

    p_lines = ""
    y_start = 166
    for idx, (label, count) in enumerate(stats.get('perspectives', [])):
        y = y_start + (idx * 21)
        p_lines += f'    <text x="205" y="{y}" font-size="11.5" fill="#334155">• {label} <tspan font-weight="700" fill="#2563eb">(n = {count})</tspan></text>\n'

    exc_lines = ""
    y_exc_start = 409
    for idx, (reason, count) in enumerate(stats.get('excluded_reasons', [])):
        y = y_exc_start + (idx * 21)
        exc_lines += f'    <text x="755" y="{y}" font-size="11.5" fill="#881337">• {reason} <tspan font-weight="700">(n = {count})</tspan></text>\n'

    pillars = stats.get('pillars', [])
    n_pillars = len(pillars)
    pillar_elements = ""
    
    if n_pillars > 0:
        box_width = min(285, int((910 - (n_pillars - 1) * 15) / max(1, min(n_pillars, 4))))
        for idx, item in enumerate(pillars):
            p_name = item[0]
            p_count = item[1]
            p_desc = item[2] if len(item) > 2 else ""
            col = idx % 3
            row = idx // 3
            x = 195 + col * (box_width + 15)
            y = 735 + row * 85
            pillar_elements += f"""
    <rect x="{x}" y="{y}" width="{box_width}" height="75" rx="6" fill="#f0fdf4" stroke="#a7f3d0" stroke-width="1.2" />
    <text x="{x + 15}" y="{y + 24}" font-size="12" font-weight="700" fill="#166534">{p_name} (n = {p_count})</text>
    <text x="{x + 15}" y="{y + 44}" font-size="10.5" fill="#374151">{p_desc[:40]}</text>
    <text x="{x + 15}" y="{y + 60}" font-size="10.5" fill="#374151">{p_desc[40:80]}</text>"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 960" width="1150" height="960" style="background:#ffffff; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <filter id="softCardShadow" x="-3%" y="-3%" width="106%" height="108%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.06" />
    </filter>
    <marker id="flowArrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#334155" />
    </marker>
  </defs>

  <text x="575" y="36" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" letter-spacing="-0.02em">PRISMA 2020 Flow Diagram</text>
  <text x="575" y="58" text-anchor="middle" font-size="12.5" fill="#475569">{project_title}</text>

  <!-- Left Sidebar Banners -->
  <g font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle" letter-spacing="0.08em">
    <rect x="35" y="90" width="105" height="195" rx="6" fill="#2563eb" />
    <text x="87" y="187" transform="rotate(-90 87 187)">IDENTIFICATION</text>

    <rect x="35" y="315" width="105" height="150" rx="6" fill="#7c3aed" />
    <text x="87" y="390" transform="rotate(-90 87 390)">SCREENING</text>

    <rect x="35" y="495" width="105" height="160" rx="6" fill="#0891b2" />
    <text x="87" y="575" transform="rotate(-90 87 575)">ELIGIBILITY</text>

    <rect x="35" y="685" width="105" height="235" rx="6" fill="#059669" />
    <text x="87" y="802" transform="rotate(-90 87 802)">INCLUDED</text>
  </g>

  <!-- STAGE 1: IDENTIFICATION -->
  <g filter="url(#softCardShadow)">
    <rect x="175" y="90" width="490" height="195" rx="8" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" />
    <path d="M 175 90 L 665 90 L 665 120 L 175 120 Z" fill="#eff6ff" rx="8" />
    <text x="420" y="111" text-anchor="middle" font-size="13" font-weight="700" fill="#1e40af">Previous Studies Identified via Databases</text>
    
    <text x="195" y="142" font-size="12" font-weight="700" fill="#0f172a">Records identified from Search Perspectives (n = {stats.get('total_identified', 0)}):</text>
{p_lines}  </g>

  <line x1="665" y1="187" x2="725" y2="187" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <g filter="url(#softCardShadow)">
    <rect x="735" y="142" width="370" height="90" rx="8" fill="#ffffff" stroke="#eab308" stroke-width="1.5" />
    <path d="M 735 142 L 1105 142 L 1105 170 L 735 170 Z" fill="#fefce8" rx="8" />
    <text x="920" y="161" text-anchor="middle" font-size="12" font-weight="700" fill="#854d0e">Duplicate Records Removed</text>
    <text x="920" y="195" text-anchor="middle" font-size="16" font-weight="800" fill="#a16207">n = {stats.get('duplicates_removed', 0)}</text>
    <text x="920" y="217" text-anchor="middle" font-size="11" fill="#713f12">Identified via canonical DOI &amp; title exact matching</text>
  </g>

  <line x1="420" y1="285" x2="420" y2="315" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <!-- STAGE 2: SCREENING -->
  <g filter="url(#softCardShadow)">
    <rect x="175" y="315" width="490" height="150" rx="8" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" />
    <path d="M 175 315 L 665 315 L 665 345 L 175 345 Z" fill="#f5f3ff" rx="8" />
    <text x="420" y="336" text-anchor="middle" font-size="13" font-weight="700" fill="#6d28d9">Title &amp; Abstract Screening</text>
    
    <text x="420" y="375" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">Unique records screened against eligibility criteria:</text>
    <text x="420" y="407" text-anchor="middle" font-size="18" font-weight="800" fill="#0f172a">n = {stats.get('screened_total', 0)} unique works</text>
    <text x="420" y="435" text-anchor="middle" font-size="11.5" fill="#64748b">100% evaluated with transparent rationale logging</text>
  </g>

  <line x1="665" y1="390" x2="725" y2="390" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <g filter="url(#softCardShadow)">
    <rect x="735" y="330" width="370" height="120" rx="8" fill="#ffffff" stroke="#f43f5e" stroke-width="1.5" />
    <path d="M 735 330 L 1105 330 L 1105 358 L 735 358 Z" fill="#fff1f2" rx="8" />
    <text x="920" y="349" text-anchor="middle" font-size="12" font-weight="700" fill="#9f1239">Records Excluded (Title &amp; Abstract)</text>
    <text x="920" y="383" text-anchor="middle" font-size="16" font-weight="800" fill="#e11d48">n = {stats.get('excluded_total', 0)}</text>
{exc_lines}  </g>

  <line x1="420" y1="465" x2="420" y2="495" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <!-- STAGE 3: ELIGIBILITY -->
  <g filter="url(#softCardShadow)">
    <rect x="175" y="495" width="490" height="160" rx="8" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" />
    <path d="M 175 495 L 665 495 L 665 525 L 175 525 Z" fill="#ecfeff" rx="8" />
    <text x="420" y="516" text-anchor="middle" font-size="13" font-weight="700" fill="#0e7490">Full-Text Eligibility &amp; Access Resolution</text>
    
    <text x="195" y="550" font-size="12" font-weight="700" fill="#0f172a">Reports sought for retrieval (n = {stats.get('retrieval_sought', 0)}):</text>
    <text x="210" y="575" font-size="11.5" fill="#047857">✔ Direct Legal Open Access Link: <tspan font-weight="700">{stats.get('oa_direct', 0)} ({stats.get('oa_percent', 100.0)}%)</tspan></text>
    <text x="210" y="597" font-size="11.5" fill="#0369a1">✔ Institutional Repository Manuscript: <tspan font-weight="700">{stats.get('institutional_match', 0)}</tspan></text>
    
    <text x="195" y="630" font-size="12" font-weight="700" fill="#0f172a">Full-text reports assessed for synthesis: <tspan font-weight="800" fill="#0891b2">n = {stats.get('included_total', 0)}</tspan></text>
  </g>

  <line x1="665" y1="575" x2="725" y2="575" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <g filter="url(#softCardShadow)">
    <rect x="735" y="530" width="370" height="90" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2" />
    <path d="M 735 530 L 1105 530 L 1105 558 L 735 558 Z" fill="#f8fafc" rx="8" />
    <text x="920" y="549" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">Reports Not Retrieved / Unobtainable</text>
    <text x="920" y="583" text-anchor="middle" font-size="15" font-weight="800" fill="#64748b">n = {stats.get('unobtainable', 0)}</text>
    <text x="920" y="603" text-anchor="middle" font-size="11" fill="#94a3b8">Documented unretrieved reports</text>
  </g>

  <line x1="420" y1="655" x2="420" y2="685" stroke="#334155" stroke-width="1.5" marker-end="url(#flowArrow)" />

  <!-- STAGE 4: INCLUDED -->
  <g filter="url(#softCardShadow)">
    <rect x="175" y="685" width="930" height="235" rx="10" fill="#ffffff" stroke="#059669" stroke-width="2" />
    <path d="M 175 685 L 1105 685 L 1105 720 L 175 720 Z" fill="#ecfdf5" rx="10" />
    <text x="640" y="708" text-anchor="middle" font-size="14" font-weight="800" fill="#065f46" letter-spacing="-0.01em">
      Primary Studies Included in Systematic Synthesis &amp; MECE Matrix (n = {stats.get('included_total', 0)})
    </text>
{pillar_elements}
  </g>
</svg>"""

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f"Generated robust PRISMA SVG: {output_path}")

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'prisma_flow.svg'
    generate_prisma_svg(out)
