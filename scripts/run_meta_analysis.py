#!/usr/bin/env python3
"""
run_meta_analysis.py
====================
Pure-Python standard-library statistical meta-analysis engine for AgentSLR.

Computes per indicator:
  - Fixed-Effect pooled estimate (inverse-variance)
  - Random-Effects pooled estimate (DerSimonian-Laird)
  - 95% CI, z-score, two-tailed p-value
  - Heterogeneity: Cochran's Q, df, I^2, tau^2
  - Leave-one-out sensitivity range
  - Egger's regression intercept check (publication bias, k >= 5)

Optionally enforces the AgentSLR 4-Tier Coverage Funnel Gate via --coverage-summary:
  - Tier A (100%): POOLED_PRIMARY
  - Tier B (80-99%): POOLED_WITH_SENSITIVITY
  - Tier C (50-79%): EXPLORATORY_ONLY (excluded from primary claim)
  - Tier D (<50%): EXCLUDED_REROUTE_FUTURE (not pooled)

Outputs:
  - forest_plot.svg (fluid-responsive vector SVG)
  - funnel_plot.svg (fluid-responsive vector SVG)
  - meta_analysis_summary.json
  - meta_analysis_report.md

Usage:
    python3 run_meta_analysis.py \
      --input meta_analysis_data.json \
      --outdir figures \
      [--coverage-summary figures/coverage_funnel_summary.json]
"""

import argparse
import html
import json
import math
import os
import sys


Z_95 = 1.959963984540054


def norm_two_tailed_p(z):
    return math.erfc(abs(z) / math.sqrt(2.0))


def compute_pool(studies):
    """Compute Fixed-Effect and DerSimonian-Laird Random-Effects meta-analysis."""
    k = len(studies)
    if k == 0:
        return None

    yi = [float(s["effect_size"]) for s in studies]
    vi = []
    for s in studies:
        if "variance" in s and s["variance"] is not None:
            v = float(s["variance"])
        else:
            se = float(s["se"])
            v = se * se
        if v <= 0:
            raise ValueError(f"Study {s.get('study_id', '?')} has non-positive variance/SE")
        vi.append(v)

    wi = [1.0 / v for v in vi]
    sum_w = sum(wi)
    fe_est = sum(w * y for w, y in zip(wi, yi)) / sum_w
    fe_se = math.sqrt(1.0 / sum_w)
    fe_ci = [fe_est - Z_95 * fe_se, fe_est + Z_95 * fe_se]
    fe_z = fe_est / fe_se if fe_se > 0 else 0.0
    fe_p = norm_two_tailed_p(fe_z)

    q = sum(w * ((y - fe_est) ** 2) for w, y in zip(wi, yi))
    df = max(k - 1, 0)
    if df > 0:
        c = sum_w - (sum(w * w for w in wi) / sum_w)
        tau2 = max(0.0, (q - df) / c) if c > 0 else 0.0
        i2 = max(0.0, ((q - df) / q) * 100.0) if q > 0 else 0.0
    else:
        tau2 = 0.0
        i2 = 0.0

    wi_re = [1.0 / (v + tau2) for v in vi]
    sum_w_re = sum(wi_re)
    re_est = sum(w * y for w, y in zip(wi_re, yi)) / sum_w_re
    re_se = math.sqrt(1.0 / sum_w_re)
    re_ci = [re_est - Z_95 * re_se, re_est + Z_95 * re_se]
    re_z = re_est / re_se if re_se > 0 else 0.0
    re_p = norm_two_tailed_p(re_z)

    study_rows = []
    for s, y, v, w_re in zip(studies, yi, vi, wi_re):
        se = math.sqrt(v)
        study_rows.append({
            "study_id": str(s.get("study_id", "")),
            "label": str(s.get("label", s.get("study_id", "Study"))),
            "effect_size": round(y, 4),
            "se": round(se, 4),
            "ci_low": round(y - Z_95 * se, 4),
            "ci_high": round(y + Z_95 * se, 4),
            "weight_re_pct": round((w_re / sum_w_re) * 100.0, 2),
        })

    # Leave-one-out sensitivity (only if k >= 3)
    loo_estimates = []
    if k >= 3:
        for i in range(k):
            sub = [studies[j] for j in range(k) if j != i]
            sub_res = _re_estimate_only(sub)
            loo_estimates.append(sub_res)
    loo_range = [round(min(loo_estimates), 4), round(max(loo_estimates), 4)] if loo_estimates else None

    # Egger's regression test (standardized effect = yi/se vs precision = 1/se), k >= 5
    egger = None
    if k >= 5:
        xs = [1.0 / math.sqrt(v) for v in vi]
        ys = [y / math.sqrt(v) for y, v in zip(yi, vi)]
        mean_x = sum(xs) / k
        mean_y = sum(ys) / k
        sxx = sum((x - mean_x) ** 2 for x in xs)
        if sxx > 0:
            slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / sxx
            intercept = mean_y - slope * mean_x
            resid = [y - (intercept + slope * x) for x, y in zip(xs, ys)]
            dof = k - 2
            s2 = sum(r * r for r in resid) / dof if dof > 0 else 0.0
            se_int = math.sqrt(s2 * (1.0 / k + (mean_x ** 2) / sxx)) if s2 >= 0 else 0.0
            t_val = intercept / se_int if se_int > 0 else 0.0
            egger = {
                "intercept": round(intercept, 4),
                "slope": round(slope, 4),
                "se_intercept": round(se_int, 4),
                "t_stat": round(t_val, 4),
                "approx_p": round(norm_two_tailed_p(t_val), 4),
                "asymmetry_flag": abs(t_val) >= 2.0,
            }

    return {
        "k": k,
        "studies": study_rows,
        "fixed_effect": {
            "estimate": round(fe_est, 4),
            "se": round(fe_se, 4),
            "ci_low": round(fe_ci[0], 4),
            "ci_high": round(fe_ci[1], 4),
            "z": round(fe_z, 4),
            "p": round(fe_p, 6),
        },
        "random_effects": {
            "estimate": round(re_est, 4),
            "se": round(re_se, 4),
            "ci_low": round(re_ci[0], 4),
            "ci_high": round(re_ci[1], 4),
            "z": round(re_z, 4),
            "p": round(re_p, 6),
        },
        "heterogeneity": {
            "Q": round(q, 4),
            "df": df,
            "I2_pct": round(i2, 2),
            "tau2": round(tau2, 4),
        },
        "leave_one_out_range": loo_range,
        "egger_test": egger,
    }


def _re_estimate_only(studies):
    yi = [float(s["effect_size"]) for s in studies]
    vi = [float(s["variance"]) if "variance" in s and s["variance"] is not None else float(s["se"]) ** 2 for s in studies]
    wi = [1.0 / v for v in vi]
    sum_w = sum(wi)
    fe = sum(w * y for w, y in zip(wi, yi)) / sum_w
    q = sum(w * ((y - fe) ** 2) for w, y in zip(wi, yi))
    df = max(len(studies) - 1, 0)
    c = sum_w - (sum(w * w for w in wi) / sum_w)
    tau2 = max(0.0, (q - df) / c) if (df > 0 and c > 0) else 0.0
    wi_re = [1.0 / (v + tau2) for v in vi]
    return sum(w * y for w, y in zip(wi_re, yi)) / sum(wi_re)


def render_forest_svg(project, metric_label, null_val, pooled_blocks):
    width = 900
    row_h = 26
    total_rows = 0
    for b in pooled_blocks:
        total_rows += len(b["result"]["studies"]) + 2.4

    header_h = 74
    footer_h = 54
    height = int(header_h + total_rows * row_h + footer_h)

    all_vals = [null_val]
    for b in pooled_blocks:
        re = b["result"]["random_effects"]
        all_vals.extend([re["ci_low"], re["ci_high"]])
        for s in b["result"]["studies"]:
            all_vals.extend([s["ci_low"], s["ci_high"]])
    vmin = min(all_vals)
    vmax = max(all_vals)
    pad = (vmax - vmin) * 0.12 if vmax > vmin else 0.5
    vmin -= pad
    vmax += pad

    plot_x = 270
    plot_w = 390

    def sx(val):
        return plot_x + ((val - vmin) / (vmax - vmin)) * plot_w

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'style="width: 100%; max-width: 100%; height: auto; display: block; margin: 0 auto; font-family: -apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif;">',
        f'<rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>',
        f'<text x="26" y="32" font-size="17" font-weight="700" fill="#0f172a">Forest Plot — Random-Effects Meta-Analysis (DerSimonian-Laird)</text>',
        f'<text x="26" y="52" font-size="12" fill="#475569">{html.escape(project)} | Metric: {html.escape(metric_label)} | Dashed line = Null ({null_val})</text>',
        f'<line x1="26" y1="64" x2="{width - 26}" y2="64" stroke="#e2e8f0" stroke-width="1"/>',
        f'<text x="26" y="{header_h + 4}" font-size="10.5" font-weight="700" fill="#64748b">INDICATOR / STUDY</text>',
        f'<text x="{plot_x + plot_w / 2:.1f}" y="{header_h + 4}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748b">{html.escape(metric_label)} (95% CI)</text>',
        f'<text x="684" y="{header_h + 4}" font-size="10.5" font-weight="700" fill="#64748b">ESTIMATE [95% CI]</text>',
        f'<text x="840" y="{header_h + 4}" font-size="10.5" font-weight="700" fill="#64748b">WT%</text>',
    ]

    null_x = sx(null_val)
    y = header_h + 18
    for b in pooled_blocks:
        badge = b["meta_rule"]
        color = "#059669" if badge == "POOLED_PRIMARY" else ("#2563eb" if badge == "POOLED_WITH_SENSITIVITY" else "#d97706")
        title_str = f"{b['code']}: {b['name']} [{badge}]"
        lines.append(f'<text x="26" y="{y}" font-size="12" font-weight="700" fill="{color}">{html.escape(title_str)}</text>')
        y += row_h * 0.85

        for s in b["result"]["studies"]:
            x1 = sx(s["ci_low"])
            x2 = sx(s["ci_high"])
            xm = sx(s["effect_size"])
            box = 5.0 + (s["weight_re_pct"] / 100.0) * 6.0
            lines.extend([
                f'<text x="36" y="{y + 4}" font-size="11.5" fill="#1e293b">{html.escape(s["label"][:32])}</text>',
                f'<line x1="{x1:.1f}" y1="{y}" x2="{x2:.1f}" y2="{y}" stroke="#334155" stroke-width="1.5"/>',
                f'<rect x="{xm - box/2:.1f}" y="{y - box/2:.1f}" width="{box:.1f}" height="{box:.1f}" fill="#1e293b"/>',
                f'<text x="684" y="{y + 4}" font-size="11" fill="#334155">{s["effect_size"]:.2f} [{s["ci_low"]:.2f}, {s["ci_high"]:.2f}]</text>',
                f'<text x="840" y="{y + 4}" font-size="11" fill="#475569">{s["weight_re_pct"]:.1f}%</text>',
            ])
            y += row_h

        re = b["result"]["random_effects"]
        het = b["result"]["heterogeneity"]
        dx1, dxm, dx2 = sx(re["ci_low"]), sx(re["estimate"]), sx(re["ci_high"])
        dy = 7.0
        diamond = f"{dx1:.1f},{y:.1f} {dxm:.1f},{y - dy:.1f} {dx2:.1f},{y:.1f} {dxm:.1f},{y + dy:.1f}"
        lines.extend([
            f'<text x="36" y="{y + 4}" font-size="11" font-weight="700" fill="{color}">Pooled RE (I²={het["I2_pct"]:.1f}%, τ²={het["tau2"]:.3f})</text>',
            f'<polygon points="{diamond}" fill="{color}" opacity="0.9"/>',
            f'<text x="684" y="{y + 4}" font-size="11" font-weight="700" fill="{color}">{re["estimate"]:.2f} [{re["ci_low"]:.2f}, {re["ci_high"]:.2f}]</text>',
            f'<text x="840" y="{y + 4}" font-size="11" font-weight="700" fill="{color}">100%</text>',
            f'<line x1="26" y1="{y + 14}" x2="{width - 26}" y2="{y + 14}" stroke="#f1f5f9" stroke-width="1.5"/>',
        ])
        y += row_h * 1.4

    # Vertical null line behind ticks
    axis_y = height - footer_h + 6
    lines.append(f'<line x1="{null_x:.1f}" y1="{header_h + 10}" x2="{null_x:.1f}" y2="{axis_y}" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>')
    lines.append(f'<line x1="{plot_x}" y1="{axis_y}" x2="{plot_x + plot_w}" y2="{axis_y}" stroke="#475569" stroke-width="1.2"/>')

    for i in range(5):
        val = vmin + (i / 4.0) * (vmax - vmin)
        tx = sx(val)
        lines.append(f'<line x1="{tx:.1f}" y1="{axis_y}" x2="{tx:.1f}" y2="{axis_y + 5}" stroke="#475569" stroke-width="1"/>')
        lines.append(f'<text x="{tx:.1f}" y="{axis_y + 18}" text-anchor="middle" font-size="10.5" fill="#475569">{val:.2f}</text>')

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def render_funnel_svg(project, metric_label, primary_studies, pooled_est):
    width = 680
    height = 420
    pad_l, pad_r, pad_t, pad_b = 70, 40, 68, 56
    pw = width - pad_l - pad_r
    ph = height - pad_t - pad_b

    if not primary_studies:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'style="width:100%;max-width:100%;height:auto;display:block;margin:0 auto;">'
            f'<rect width="{width}" height="{height}" rx="12" fill="#ffffff" stroke="#e2e8f0"/>'
            f'<text x="340" y="210" text-anchor="middle" font-size="14" fill="#64748b">No eligible primary studies for funnel plot.</text></svg>\n'
        )

    effects = [s["effect_size"] for s in primary_studies] + [pooled_est]
    ses = [s["se"] for s in primary_studies]
    max_se = max(ses) * 1.15 if ses else 1.0
    span_x = max(abs(e - pooled_est) for e in effects)
    span_x = max(span_x, max_se * Z_95) * 1.15
    xmin = pooled_est - span_x
    xmax = pooled_est + span_x

    def sx(val):
        return pad_l + ((val - xmin) / (xmax - xmin)) * pw

    def sy(se):
        return pad_t + (se / max_se) * ph

    cx = sx(pooled_est)
    left_bot = sx(pooled_est - Z_95 * max_se)
    right_bot = sx(pooled_est + Z_95 * max_se)

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'style="width: 100%; max-width: 100%; height: auto; display: block; margin: 0 auto; font-family: -apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif;">',
        f'<rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>',
        f'<text x="26" y="30" font-size="17" font-weight="700" fill="#0f172a">Funnel Plot — Publication Bias Inspection</text>',
        f'<text x="26" y="50" font-size="12" fill="#475569">{html.escape(project)} | Pooled RE = {pooled_est:.3f} | Shaded cone = 95% pseudo-CI</text>',
        f'<polygon points="{cx:.1f},{pad_t} {left_bot:.1f},{pad_t + ph} {right_bot:.1f},{pad_t + ph}" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.2" stroke-dasharray="4 3"/>',
        f'<line x1="{cx:.1f}" y1="{pad_t}" x2="{cx:.1f}" y2="{pad_t + ph}" stroke="#2563eb" stroke-width="1.3" stroke-dasharray="5 4"/>',
        f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + ph}" stroke="#475569" stroke-width="1.2"/>',
        f'<line x1="{pad_l}" y1="{pad_t + ph}" x2="{pad_l + pw}" y2="{pad_t + ph}" stroke="#475569" stroke-width="1.2"/>',
    ]

    for s in primary_studies:
        lines.append(f'<circle cx="{sx(s["effect_size"]):.1f}" cy="{sy(s["se"]):.1f}" r="4.8" fill="#0f172a" opacity="0.82"/>')

    for i in range(5):
        v = xmin + (i / 4.0) * (xmax - xmin)
        tx = sx(v)
        lines.append(f'<text x="{tx:.1f}" y="{pad_t + ph + 18}" text-anchor="middle" font-size="10.5" fill="#475569">{v:.2f}</text>')
    for i in range(5):
        sv = (i / 4.0) * max_se
        ty = sy(sv)
        lines.append(f'<text x="{pad_l - 8}" y="{ty + 4:.1f}" text-anchor="end" font-size="10.5" fill="#475569">{sv:.2f}</text>')

    lines.extend([
        f'<text x="{pad_l + pw / 2:.1f}" y="{height - 16}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#334155">Effect Size ({html.escape(metric_label)})</text>',
        f'<text transform="translate(22, {pad_t + ph / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="11.5" font-weight="600" fill="#334155">Standard Error (SE)</text>',
        "</svg>",
    ])
    return "\n".join(lines) + "\n"


def render_markdown(project, metric_label, indicator_outputs):
    lines = [
        f"# Statistical Meta-Analysis Report — {project}",
        "",
        f"- **Effect-Size Metric**: `{metric_label}`",
        "- **Pooling Model**: Fixed-Effect (Inverse Variance) & Random-Effects (DerSimonian–Laird)",
        "",
        "| Indicator | k | Gate Status | Pooled RE [95% CI] | z / p | I² (%) | τ² | Leave-One-Out Range | Egger Intercept (p) |",
        "| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for item in indicator_outputs:
        if item["meta_rule"] == "EXCLUDED_REROUTE_FUTURE" or not item.get("result"):
            lines.append(
                f"| {item['code']}: {item['name']} | {item['k_input']} | `{item['meta_rule']}` | "
                f"*Excluded (<50% coverage)* | - | - | - | - | - |"
            )
            continue
        r = item["result"]
        re = r["random_effects"]
        het = r["heterogeneity"]
        loo = f"[{r['leave_one_out_range'][0]:.2f}, {r['leave_one_out_range'][1]:.2f}]" if r["leave_one_out_range"] else "N/A"
        eg = f"{r['egger_test']['intercept']:.2f} ({r['egger_test']['approx_p']:.3f})" if r["egger_test"] else "k<5"
        lines.append(
            f"| {item['code']}: {item['name']} | {r['k']} | `{item['meta_rule']}` | "
            f"**{re['estimate']:.3f}** [{re['ci_low']:.3f}, {re['ci_high']:.3f}] | "
            f"{re['z']:.2f} / {re['p']:.4f} | {het['I2_pct']:.1f}% | {het['tau2']:.4f} | {loo} | {eg} |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Statistical Meta-Analysis Engine (Pure Python stdlib)")
    parser.add_argument("--input", required=True, help="Path to meta_analysis_data.json")
    parser.add_argument("--outdir", default="figures", help="Output directory")
    parser.add_argument("--coverage-summary", default="", help="Optional coverage_funnel_summary.json gate")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"[!] Error: Input file '{args.input}' not found.")
        sys.exit(1)

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    gate_map = {}
    if args.coverage_summary and os.path.exists(args.coverage_summary):
        with open(args.coverage_summary, "r", encoding="utf-8") as f:
            cov = json.load(f)
        for ind in cov.get("indicators", []):
            gate_map[str(ind.get("code"))] = ind.get("meta_rule", "POOLED_PRIMARY")

    project = data.get("project", "Systematic Literature Review")
    metric_label = data.get("metric_label", "Hedges' g")
    null_val = float(data.get("null_value", 0.0))

    indicator_outputs = []
    pooled_blocks = []
    funnel_studies = []
    primary_ests = []

    for ind in data.get("indicators", []):
        code = str(ind.get("code", ""))
        name = str(ind.get("name", code))
        studies = ind.get("studies", [])
        meta_rule = gate_map.get(code, "POOLED_PRIMARY")

        if meta_rule == "EXCLUDED_REROUTE_FUTURE":
            indicator_outputs.append({
                "code": code,
                "name": name,
                "meta_rule": meta_rule,
                "k_input": len(studies),
                "result": None,
            })
            continue

        result = compute_pool(studies)
        rec = {
            "code": code,
            "name": name,
            "meta_rule": meta_rule,
            "k_input": len(studies),
            "result": result,
        }
        indicator_outputs.append(rec)
        if result:
            pooled_blocks.append(rec)
            if meta_rule in ("POOLED_PRIMARY", "POOLED_WITH_SENSITIVITY"):
                funnel_studies.extend(result["studies"])
                primary_ests.append(result["random_effects"]["estimate"])

    os.makedirs(args.outdir, exist_ok=True)
    forest_path = os.path.join(args.outdir, "forest_plot.svg")
    funnel_path = os.path.join(args.outdir, "funnel_plot.svg")
    json_path = os.path.join(args.outdir, "meta_analysis_summary.json")
    md_path = os.path.join(args.outdir, "meta_analysis_report.md")

    pooled_center = (sum(primary_ests) / len(primary_ests)) if primary_ests else null_val

    with open(forest_path, "w", encoding="utf-8") as f:
        f.write(render_forest_svg(project, metric_label, null_val, pooled_blocks))
    with open(funnel_path, "w", encoding="utf-8") as f:
        f.write(render_funnel_svg(project, metric_label, funnel_studies, pooled_center))
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "project": project,
                "metric_label": metric_label,
                "null_value": null_val,
                "indicators": indicator_outputs,
            },
            f,
            indent=2,
        )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(render_markdown(project, metric_label, indicator_outputs))

    print(f"Meta-analysis complete: {forest_path}, {funnel_path}, {json_path}, {md_path}")


if __name__ == "__main__":
    main()
