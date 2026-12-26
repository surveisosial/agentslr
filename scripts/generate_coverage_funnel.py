#!/usr/bin/env python3
"""
generate_coverage_funnel.py
===========================
Generates the 4-Tier Indicator Coverage Funnel (SVG + Markdown + JSON gate)
for AgentSLR. Pure Python 3 standard library — zero external dependencies.

Outputs:
  - indicator_coverage_funnel.svg  (fluid-responsive viewBox vector diagram)
  - coverage_funnel_report.md      (4-tier table + mandatory writing rules)
  - coverage_funnel_summary.json   (machine-readable gate for run_meta_analysis.py)

Usage:
    python3 generate_coverage_funnel.py --input indicator_coverage.json --outdir figures
"""

import argparse
import html
import json
import os
import sys


TIER_CONFIG = {
    "A": {
        "label": "Tier A (100%)",
        "color": "#059669",
        "bg": "#ecfdf5",
        "border": "#a7f3d0",
        "status": "Full Synthesis Ready",
        "meta_rule": "POOLED_PRIMARY",
        "meta_label": "Primary Pooled Meta-Analysis",
        "claim_strength": "High Confidence",
        "action": "Proceed with assertive claim; no coverage caveat required.",
    },
    "B": {
        "label": "Tier B (80-99%)",
        "color": "#2563eb",
        "bg": "#eff6ff",
        "border": "#bfdbfe",
        "status": "Robust with Attrition Disclosure",
        "meta_rule": "POOLED_WITH_SENSITIVITY",
        "meta_label": "Primary Pooled + Sensitivity Check",
        "claim_strength": "Moderate-High",
        "action": "Disclose missing studies in Appendix & Limitations; run leave-one-out sensitivity.",
    },
    "C": {
        "label": "Tier C (50-79%)",
        "color": "#d97706",
        "bg": "#fffbeb",
        "border": "#fde68a",
        "status": "Tentative / Downgraded",
        "meta_rule": "EXPLORATORY_ONLY",
        "meta_label": "Exploratory Only (Non-Primary)",
        "claim_strength": "Low-Moderate (Hedged)",
        "action": "Exclude from primary pooled estimate; use hedged language & note availability bias.",
    },
    "D": {
        "label": "Tier D (<50%)",
        "color": "#e11d48",
        "bg": "#fff1f2",
        "border": "#fecdd3",
        "status": "Critical Deficit",
        "meta_rule": "EXCLUDED_REROUTE_FUTURE",
        "meta_label": "Excluded -> Future Research Agenda",
        "claim_strength": "Insufficient Evidence",
        "action": "Exclude from pooled conclusion; report descriptively & reroute to Future Research Agenda.",
    },
}


def classify_tier(pct):
    if pct >= 100.0:
        return "A"
    if pct >= 80.0:
        return "B"
    if pct >= 50.0:
        return "C"
    return "D"


def root_cause_label(cause, missing):
    if missing <= 0 or cause == "ok":
        return "Complete (100% verified)"
    if cause == "scarcity":
        return f"True Literature Scarcity ({missing} unavailable)"
    return f"Access Barrier ({missing} paywall/unretrieved)"


def render_svg(project, items):
    width = 920
    row_h = 74
    header_h = 84
    footer_h = 56
    height = header_h + len(items) * row_h + footer_h

    track_x = 290
    track_w = 400
    bar_h = 30

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'style="width: 100%; max-width: 100%; height: auto; display: block; margin: 0 auto; font-family: -apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif;">',
        f'<rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>',
        f'<text x="28" y="34" font-size="18" font-weight="700" fill="#0f172a">Indicator Coverage Funnel</text>',
        f'<text x="28" y="56" font-size="12.5" fill="#475569">{html.escape(project)} — Verified Full-Text Coverage vs. Eligible Corpus</text>',
        f'<line x1="28" y1="68" x2="{width - 28}" y2="68" stroke="#e2e8f0" stroke-width="1"/>',
    ]

    for idx, item in enumerate(items):
        y0 = header_h + idx * row_h
        cy = y0 + row_h / 2
        cfg = TIER_CONFIG[item["tier"]]
        pct = item["coverage_pct"]
        fill_w = max((pct / 100.0) * track_w, 34.0)
        fill_x = track_x + (track_w - fill_w) / 2.0  # centered tapered funnel bar

        name_trunc = item["name"][:36] + ("..." if len(item["name"]) > 36 else "")
        rc_text = root_cause_label(item["root_cause"], item["missing"])

        lines.extend([
            f'<rect x="20" y="{y0 + 6}" width="{width - 40}" height="{row_h - 12}" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1"/>',
            f'<text x="34" y="{y0 + 25}" font-size="11" font-weight="700" fill="#64748b">{html.escape(item["code"])}</text>',
            f'<text x="34" y="{y0 + 43}" font-size="13" font-weight="700" fill="#0f172a">{html.escape(name_trunc)}</text>',
            f'<text x="34" y="{y0 + 58}" font-size="10.5" fill="#475569">{html.escape(rc_text)}</text>',
            f'<rect x="{track_x}" y="{cy - bar_h / 2}" width="{track_w}" height="{bar_h}" rx="6" fill="#e2e8f0"/>',
            f'<rect x="{fill_x:.1f}" y="{cy - bar_h / 2}" width="{fill_w:.1f}" height="{bar_h}" rx="6" fill="{cfg["color"]}"/>',
            f'<text x="{track_x + track_w / 2:.1f}" y="{cy + 4.5:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">{item["verified"]}/{item["eligible"]} ({pct:.0f}%)</text>',
            f'<rect x="712" y="{cy - 18}" width="174" height="22" rx="11" fill="{cfg["bg"]}" stroke="{cfg["border"]}" stroke-width="1"/>',
            f'<text x="799" y="{cy - 3}" text-anchor="middle" font-size="11" font-weight="700" fill="{cfg["color"]}">{cfg["label"]}</text>',
            f'<text x="799" y="{cy + 15}" text-anchor="middle" font-size="10.5" fill="#334155">{html.escape(cfg["meta_label"])}</text>',
        ])

    ly = height - 24
    legend_items = [
        ("A", "Tier A: 100%"),
        ("B", "Tier B: 80-99%"),
        ("C", "Tier C: 50-79%"),
        ("D", "Tier D: <50% (Future Research)"),
    ]
    lx = 28
    for key, text in legend_items:
        color = TIER_CONFIG[key]["color"]
        lines.append(f'<rect x="{lx}" y="{ly - 9}" width="10" height="10" rx="2" fill="{color}"/>')
        lines.append(f'<text x="{lx + 15}" y="{ly}" font-size="11" fill="#334155">{text}</text>')
        lx += 165 if key != "D" else 220

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def render_markdown(project, summary):
    lines = [
        f"# Indicator Coverage Funnel Report — {project}",
        "",
        f"- **Total Verified Full-Text PDFs**: {summary['total_verified']}/{summary['total_eligible']} ({summary['overall_pct']:.1f}%)",
        f"- **Gate Mode**: `{summary['gate_mode']}`",
        f"- **Indicators Eligible for Primary Meta-Analysis (Tier A/B)**: {summary['meta_eligible_count']}/{len(summary['indicators'])}",
        f"- **Indicators Rerouted to Future Research Agenda (Tier D)**: {summary['rerouted_count']}",
        "",
        "| Code | Indicator | Verified / Eligible | Coverage | Tier | Root Cause | Meta-Analysis Gate | Claim Strength | Required Action |",
        "| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |",
    ]
    for item in summary["indicators"]:
        cfg = TIER_CONFIG[item["tier"]]
        rc = root_cause_label(item["root_cause"], item["missing"])
        lines.append(
            f"| {item['code']} | {item['name']} | {item['verified']}/{item['eligible']} | "
            f"{item['coverage_pct']:.1f}% | **{cfg['label']}** | {rc} | "
            f"`{cfg['meta_rule']}` | {cfg['claim_strength']} | {cfg['action']} |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate 4-Tier Indicator Coverage Funnel (SVG + MD + JSON)")
    parser.add_argument("--input", required=True, help="Path to indicator_coverage.json")
    parser.add_argument("--outdir", default="figures", help="Output directory")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[!] Error: Input file '{args.input}' not found.")
        sys.exit(1)

    with open(args.input, "r", encoding="utf-8") as f:
        payload = json.load(f)

    project = payload.get("project", "Systematic Literature Review")
    raw_indicators = payload.get("indicators", [])
    if not raw_indicators:
        print("[!] Error: 'indicators' list is empty.")
        sys.exit(1)

    items = []
    total_v = 0
    total_e = 0
    for idx, raw in enumerate(raw_indicators, 1):
        eligible = int(raw.get("eligible", 0))
        verified = int(raw.get("verified", 0))
        if eligible <= 0:
            raise ValueError(f"Indicator {raw.get('code', idx)} must have eligible > 0")
        verified = max(0, min(verified, eligible))
        pct = (verified / eligible) * 100.0
        tier = classify_tier(pct)
        missing = eligible - verified
        cause = "ok" if missing == 0 else str(raw.get("root_cause", "access")).lower()
        cfg = TIER_CONFIG[tier]
        items.append({
            "code": str(raw.get("code", f"I{idx}")),
            "name": str(raw.get("name", f"Indicator {idx}")),
            "eligible": eligible,
            "verified": verified,
            "missing": missing,
            "coverage_pct": round(pct, 2),
            "tier": tier,
            "root_cause": cause,
            "meta_rule": cfg["meta_rule"],
            "claim_strength": cfg["claim_strength"],
        })
        total_v += verified
        total_e += eligible

    overall_pct = (total_v / total_e) * 100.0 if total_e else 0.0
    gate_mode = "HARD_STOP_PASSED_100" if total_v == total_e else "GRADUATED_COVERAGE_FUNNEL"
    meta_eligible = sum(1 for i in items if i["tier"] in ("A", "B"))
    rerouted = sum(1 for i in items if i["tier"] == "D")

    summary = {
        "project": project,
        "total_verified": total_v,
        "total_eligible": total_e,
        "overall_pct": round(overall_pct, 2),
        "gate_mode": gate_mode,
        "meta_eligible_count": meta_eligible,
        "rerouted_count": rerouted,
        "indicators": items,
    }

    os.makedirs(args.outdir, exist_ok=True)
    svg_path = os.path.join(args.outdir, "indicator_coverage_funnel.svg")
    md_path = os.path.join(args.outdir, "coverage_funnel_report.md")
    json_path = os.path.join(args.outdir, "coverage_funnel_summary.json")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(render_svg(project, items))
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_markdown(project, summary))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"Coverage funnel generated: {svg_path}, {md_path}, {json_path}")
    print(f"Gate mode: {gate_mode} | Overall: {total_v}/{total_e} ({overall_pct:.1f}%) | Meta-eligible: {meta_eligible}/{len(items)} | Rerouted Tier D: {rerouted}")


if __name__ == "__main__":
    main()
