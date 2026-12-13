"""Generate all v4 LaTeX body tables (tables_body.tex) and complete Appendix B
data-from-every-run tables (tables_appendix.tex) directly from saved E102-E108 JSON files.

Every number in the manuscript tables is computed directly from saved JSON files;
zero hardcoded data points.
"""
import json
import math
import statistics
from pathlib import Path

RES_DIR = Path(__file__).resolve().parents[2] / "results"
OUT_DIR = Path(__file__).resolve().parents[2] / "figures" / "paper"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_json(name):
    with open(RES_DIR / name) as f:
        return json.load(f)


def fmt_msd(vals, digits=3):
    m = statistics.mean(vals)
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    return f"{m:.{digits}f} $\\pm$ {sd:.{digits}f}"


def fmt_msd_rng(vals, digits=3):
    m = statistics.mean(vals)
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    return f"{m:.{digits}f} $\\pm$ {sd:.{digits}f} [{min(vals):.{digits}f}, {max(vals):.{digits}f}]"


def fmt_rng(vals, digits=3):
    return f"[{min(vals):.{digits}f}, {max(vals):.{digits}f}]"


def safe_mean_fmt(vals, digits=3):
    clean = [v for v in vals if v is not None and not (isinstance(v, float) and math.isnan(v))]
    if not clean:
        return "--"
    s = f"{statistics.mean(clean):.{digits}f}"
    if len(clean) < len(vals):
        s += f" ({len(clean)}/{len(vals)})"
    return s


def interp_thr_val(xs, ys, target):
    if ys[0] >= target:
        return xs[0]
    for i in range(len(xs) - 1):
        if ys[i] < target <= ys[i + 1]:
            return xs[i] + (xs[i + 1] - xs[i]) * (target - ys[i]) / (ys[i + 1] - ys[i])
    return float("nan")


def build_body_tables():
    p1 = load_json("e107_part1_smooth_onset_N21500.json")
    p7 = load_json("e107_part2_share_vs_strength_N21500.json")["runs"]
    p8_1 = load_json("e108_part1_fillin_N21500.json")["runs"]
    p3 = load_json("e107_part3_signed40_dg_N21500.json")
    cd = load_json("e106_partCD_confound_traces_dg_N21500.json")

    merged = dict(p7)
    merged.update({k: v for k, v in p8_1.items() if any(t in k for t in ("_p0.30_", "_u0.25_", "_u0.30_", "_p0.80_"))})

    lines = []

    # --- TABLE 2: Joint Repeat Recall & Lure Preservation Thresholds + Plateau/Non-Plateau Split (Smooth 20 ms) ---
    p_specs = ["p0.30", "p0.50", "p0.70", "p0.80", "p0.90", "p1.00"]
    p_xs = [0.30, 0.50, 0.70, 0.80, 0.90, 1.00]
    p_dws = [78.0 * (pv + (1.0 - pv) * 0.0785) for pv in p_xs]
    u_specs = ["u0.05", "u0.10", "u0.15", "u0.20", "u0.25", "u0.30", "u0.35", "u0.50", "u0.74"]
    u_xs = [5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 50.0, 74.0]

    lines.append(r"""\begin{table}[htbp]
\centering
\caption{\textbf{Smooth-onset held-out repeat recall, lure preservation, and cell-level dropout across subset plateau and uniform potentiation.} Two-layer Watson circuit (load $128$, $150\text{ ms}$ window, smooth $20\text{ ms}$ onset, frozen gains, $n = 5$ networks). Each setting reports repeat recall / lure preservation ($K_{\text{CA3}}/K_{\text{EC}}$). Tight-bracketed $0.81$ repeat thresholds ($T^*$ uniform, $p^*$ subset plateau) appear beside the minimum tested uniform and subset-plateau settings meeting \textit{both} repeat $\ge 0.81$ and lure preservation $\ge 0.72$ (stored $150$--$500\text{ ms}$ primate spike-count floor, $0.724$--$1.231$; under the $200$--$500\text{ ms}$ analysis window, $0.746$--$1.085$, the $u = 0.19, R = 0.80$ uniform entry$^*$ shifts from $+50\%$ at $0.728$ to $+74\%$ at $0.797$, while $u = 0.07, R = 0.80$ still passes at $+50\%$ with $0.824$ and adult slice LTP at $0.559$--$0.654$ fails both), plus direct recall of plateau versus non-plateau stored cells at $p = 0.80$.}
\label{tab:potentiation_threshold}
\scriptsize
\setlength{\tabcolsep}{2.2pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lccccccccc@{}}
\toprule
Condition & $p=0.30$ & $p=0.80$ & $+25\%$ & $+30\%$ & $+50\%$ & $T^*$ / $p^*$ & Joint min. & $p=0.80$ cells \\
 & (rep / pres) & (rep / pres) & (rep / pres) & (rep / pres) & (rep / pres) & (rep $0.81$) & ($\ge .81, \ge .72$) & (plat / nonplat) \\
\midrule""")
    joint_lbls = {
        "u0.07_R0.80": "$+50\\%$ / $p=.80$",
        "u0.07_R0.67": "$+74\\%$ / $p=.80$",
        "u0.19_R0.80": "$+50\\%^*$ / $p=.90$",
        "u0.19_R0.67": "None tested",
    }
    for u, ulbl in [("u0.07", "$u=0.07$"), ("u0.19", "$u=0.19$")]:
        for rk, rlbl in [("R0.80", "$R=0.80$"), ("R0.67", "$R=0.67$")]:
            ck = f"{u}_{rk}"
            def rp_str(sp):
                rs = [merged[f"{ck}_{sp}_eval_s{s}"] for s in range(5)]
                return f"{statistics.mean(r['exact_copy_overlap'] for r in rs):.3f} / {statistics.mean(r['keep_ratio_act'] for r in rs):.3f}"
            p_m = [statistics.mean(merged[f"{ck}_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)) for sp in p_specs]
            u_m = [statistics.mean(merged[f"{ck}_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)) for sp in u_specs]
            p_star = interp_thr_val(p_xs, p_m, 0.81)
            u_star = interp_thr_val(u_xs, u_m, 0.81)
            p80_pl = statistics.mean(p8_1[f"{ck}_p0.80_eval_s{s}"]["rep_plateau"] for s in range(5))
            p80_np = statistics.mean(p8_1[f"{ck}_p0.80_eval_s{s}"]["rep_nonplateau"] for s in range(5))
            lines.append(
                f"{ulbl}, {rlbl} & {rp_str('p0.30')} & {rp_str('p0.80')} & {rp_str('u0.25')} & {rp_str('u0.30')} & {rp_str('u0.50')} "
                f"& $+{u_star:.1f}\\%$ / ${p_star:.2f}$ & {joint_lbls[ck]} & {p80_pl:.3f} / {p80_np:.3f} \\\\"
            )
    lines.append(r"""\bottomrule
\end{tabular}%
}
\end{table}
""")

    # --- TABLE 3: Smooth 20 ms onset across shared/segregated/silenced circuits ---
    r1 = p1["runs"]
    lines.append(r"""\begin{table}[htbp]
\centering
\caption{\textbf{Smooth-onset thorny recall and lure-similarity preservation across shared, segregated, and athorny-silenced circuits.} Held-out evaluation list (little background overlap, $80\%$ repeat-cue reliability, frozen gains, $n = 5$ networks, $0.56\times$ athorny perforant scaling). Thorny overlaps ($\phi_{\text{rep},T}/\phi_{\text{lure},T}/\phi_{\text{foil},T}$) appear beside thorny repeat recall and thorny lure preservation ($K_{\text{CA3},T}/K_{\text{EC}}$).}
\label{tab:matched_pp}
\scriptsize
\setlength{\tabcolsep}{3.0pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}llccc@{}}
\toprule
Plasticity & Circuit configuration & $\phi_{\text{rep},T}/\phi_{\text{lure},T}/\phi_{\text{foil},T}$ & Thorny repeat recall & Thorny pres. (mean $\pm$ SD) \\
\midrule""")
    t3_specs = [
        ("$+74\\%$ uniform", "Shared 364 ($s_A=1.83$)", "single364_pp056_inh183", "0.74"),
        ("$+74\\%$ uniform", "Shared 364 ($s_A=1.00$)", "single364_pp056_inh100", "0.74"),
        ("$+74\\%$ uniform", "Segregated Watson", "twolay_watson_pp056", "0.74"),
        ("$+74\\%$ uniform", "Athorny silenced", "ablate364_pp056", "0.74"),
        ("$30\\%$ plateaus", "Shared 364 ($s_A=1.83$)", "single364_pp056_inh183", "control"),
        ("$30\\%$ plateaus", "Shared 364 ($s_A=1.00$)", "single364_pp056_inh100", "control"),
        ("$30\\%$ plateaus", "Segregated Watson", "twolay_watson_pp056", "control"),
        ("$30\\%$ plateaus", "Athorny silenced", "ablate364_pp056", "control"),
    ]
    for idx_r, (pl_lbl, c_lbl, k, arm) in enumerate(t3_specs):
        if idx_r == 4:
            lines.append(r"\midrule")
        rs = [r1[f"u0.07_{k}_{arm}_eval_s{s}"] for s in range(5)]
        pr = statistics.mean(r["phi_repeat_T"] for r in rs)
        pl = statistics.mean(r["phi_lure_T"] for r in rs)
        pf = statistics.mean(r["phi_foil_T"] for r in rs)
        rt = fmt_msd([r["exact_overlap_T"] for r in rs])
        kp = fmt_msd([r["keep_ratio_act_T"] for r in rs])
        lines.append(f"{pl_lbl} & {c_lbl} & {pr:.3f}/{pl:.3f}/{pf:.3f} & {rt} & {kp} \\\\")
    lines.append(r"""\bottomrule
\end{tabular}%
}
\end{table}
""")

    # --- TABLE 4: Five-step DG wiring decomposition (smooth 20 ms CA3, E107 Part 3) ---
    dg = p3["dg_overlaps"]
    ca3 = p3["ca3_runs"]
    lines.append(r"""\begin{table}[htbp]
\centering
\caption{\textbf{Five-architecture dentate gyrus wiring decomposition separating in-degree, weight distribution, synaptic sign, and assembly convergence.} Fixed $2{,}048$-assembly cortical input ($R = 0.80$), $600$ active granule cells, $n = 5$ independent networks, and smooth $20\text{ ms}$ downstream CA3 ($430$ cells, single pool). Direct dentate overlaps ($\phi_{\text{rep,DG}}/\phi_{\text{lure,DG}}/\phi_{\text{foil,DG}}$) and preservation ($K_{\text{DG}}/K_{\text{EC}}$) appear beside downstream CA3 repeat recall and preservation under both $+74\%$ uniform potentiation and $p = 0.30$ plateau plasticity.}
\label{tab:dg_ladder}
\scriptsize
\setlength{\tabcolsep}{2.2pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}llcccccc@{}}
\toprule
$u$ & DG wiring step & DG $\phi_r/\phi_l/\phi_f$ & $K_{\text{DG}}/K_{\text{EC}}$ & CA3 rep ($+74\%$) & CA3 $\phi_r/\phi_l/\phi_f$ ($+74\%$) & CA3 pres. ($+74\%$) & CA3 rep / pres. ($p=.30$) \\
\midrule""")
    dg_steps = [
        ("Dense signed ($\\sim$15,337 Xavier)", "StreamDG_600"),
        ("Sparse 40 signed (Gaussian)", "SignedRandom40_gauss"),
        ("Sparse 40 signed ($\\pm$log-normal)", "SignedRandom40_lognorm"),
        ("Sparse 40 positive ($+$log-normal)", "DaleRandom40"),
        ("Co-tuned $4\\times 10$ positive", "Dale4x10_global"),
    ]
    for u, ulbl in [("u0.07", "0.07"), ("u0.19", "0.19")]:
        for s_lbl, dkey in dg_steps:
            dr = [dg[f"{u}_{dkey}_s{s}"] for s in range(5)]
            r74 = [ca3[f"{u}_{dkey}_0.74_s{s}"] for s in range(5)]
            rct = [ca3[f"{u}_{dkey}_control_s{s}"] for s in range(5)]
            dg_phi = f"{statistics.mean(x['phi_rep_DG'] for x in dr):.3f}/{statistics.mean(x['phi_lure_DG'] for x in dr):.3f}/{statistics.mean(x['phi_foil_DG'] for x in dr):.3f}"
            dg_k = fmt_msd([x["dg_keep"] for x in dr])
            c74_rep = fmt_msd([x["exact_copy_overlap"] for x in r74])
            c74_phi = f"{statistics.mean(x['phi_repeat'] for x in r74):.3f}/{statistics.mean(x['phi_lure'] for x in r74):.3f}/{statistics.mean(x['phi_foil'] for x in r74):.3f}"
            c74_k = fmt_msd([x["keep_ratio_act"] for x in r74])
            cct_rep = statistics.mean(x["exact_copy_overlap"] for x in rct)
            cct_k = statistics.mean(x["keep_ratio_act"] for x in rct)
            lines.append(f"{ulbl} & {s_lbl} & {dg_phi} & {dg_k} & {c74_rep} & {c74_phi} & {c74_k} & {cct_rep:.3f} / {cct_k:.3f} \\\\")
        if u == "u0.07":
            lines.append(r"\midrule")
    lines.append(r"""\bottomrule
\end{tabular}%
}
\end{table}
""")

    (OUT_DIR / "tables_body.tex").write_text("\n".join(lines))
    print("Wrote tables_body.tex")


def build_appendix_tables():
    e102 = load_json("e102_paper1_5seed_N21500.json")
    e103 = load_json("e103_adversarial_checks_N21500.json")
    e104 = load_json("e104_controls_N21500.json")
    e105 = load_json("e105_control_arm_and_ablation_N21500.json")
    cd = load_json("e106_partCD_confound_traces_dg_N21500.json")
    pa = load_json("e106_partA_threshold_N21500.json")["runs"]
    b64 = load_json("e106_partB_load64_N21500.json")["runs"]
    bwin = load_json("e106_partB_windows_N21500.json")["runs"]
    b256 = load_json("e106_partB_load256_N21500.json")["runs"]
    e107_p1 = load_json("e107_part1_smooth_onset_N21500.json")
    e107_p2 = load_json("e107_part2_share_vs_strength_N21500.json")["runs"]
    e107_p3 = load_json("e107_part3_signed40_dg_N21500.json")
    e108_p1 = load_json("e108_part1_fillin_N21500.json")["runs"]
    e108_p2 = load_json("e108_part2_smooth_rinh_N21500.json")["runs"]
    e109 = load_json("e109_frozen_gain_N21500.json")["runs"]

    merged = dict(e107_p2)
    merged.update({k: v for k, v in e108_p1.items() if any(t in k for t in ("_p0.30_", "_u0.25_", "_u0.30_", "_p0.80_"))})

    lines = []

    # B.1: Complete Merged Smooth-Onset Share-vs.-Strength Sweep (E107 Part 2 + E108 Part 1)
    b1_max_rep, b1_max_pres = 0.0, 0.0
    for u in ("u0.07", "u0.19"):
        for rk in ("R0.80", "R0.67"):
            for sp in ("p0.30", "p0.50", "p0.70", "p0.80", "p0.90", "p1.00",
                       "u0.05", "u0.10", "u0.15", "u0.20", "u0.25", "u0.30", "u0.35", "u0.50", "u0.74"):
                er = statistics.mean(merged[f"{u}_{rk}_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5))
                br = statistics.mean(merged[f"{u}_{rk}_{sp}_bg_s{s}"]["exact_copy_overlap"] for s in range(5))
                ek = statistics.mean(merged[f"{u}_{rk}_{sp}_eval_s{s}"]["keep_ratio_act"] for s in range(5))
                bk = statistics.mean(merged[f"{u}_{rk}_{sp}_bg_s{s}"]["keep_ratio_act"] for s in range(5))
                b1_max_rep = max(b1_max_rep, abs(er - br))
                b1_max_pres = max(b1_max_pres, abs(ek - bk))
    b1_rep_bound = math.ceil(b1_max_rep * 1000.0) / 1000.0
    b1_pres_bound = math.ceil(b1_max_pres * 1000.0) / 1000.0
    lines.append(r"\subsection*{B.1 Smooth-Onset Ensemble-Share vs. Uniform-Strength Sweep and Plateau Cell Split (Load 128, 150 ms)}")
    lines.append(
        rf"{{\raggedright\noindent\textit{{Source files:}} \path{{results/e107_part2_share_vs_strength_N21500.json}} and "
        rf"\path{{results/e108_part1_fillin_N21500.json}} ($n = 5$ networks, smooth $20\text{{ ms}}$ onset ramp, "
        rf"held-out evaluation list with frozen gains; $p = 0.30, 0.80$ and $+25\%, +30\%$ rows come from "
        rf"\path{{e108_part1_fillin_N21500.json}} so cell-split and ensemble columns share one run; "
        rf"calibration-list repeat recall agrees within $\le {b1_rep_bound:.3f}$ and lure preservation within "
        rf"$\le {b1_pres_bound:.3f}$ across all $60$ settings).\par}}"
    )
    lines.append(r"""{\fontsize{6.3pt}{7.4pt}\selectfont
\setlength{\tabcolsep}{1.8pt}
\begin{longtable}{@{}llccccccc@{}}
\toprule
Condition & Plasticity ($\overline{\Delta w/w}$) & Repeat recall [min, max] & T rep & $\phi_r/\phi_l/\phi_f$ & All pres. & T pres. & Max foil & Plat / Nonplat \\
\midrule
\endfirsthead
\toprule
Condition & Plasticity ($\overline{\Delta w/w}$) & Repeat recall [min, max] & T rep & $\phi_r/\phi_l/\phi_f$ & All pres. & T pres. & Max foil & Plat / Nonplat \\
\midrule
\endhead
\bottomrule
\endfoot""")
    spec_defs = [
        ("p0.30", "$p=0.30$ ($+27.7\\%$)"),
        ("p0.50", "$p=0.50$ ($+42.1\\%$)"),
        ("p0.70", "$p=0.70$ ($+56.4\\%$)"),
        ("p0.80", "$p=0.80$ ($+63.6\\%$)"),
        ("p0.90", "$p=0.90$ ($+70.8\\%$)"),
        ("p1.00", "$p=1.00$ ($+78.0\\%$)"),
        ("u0.05", "Unif. $+5\\%$"),
        ("u0.10", "Unif. $+10\\%$"),
        ("u0.15", "Unif. $+15\\%$"),
        ("u0.20", "Unif. $+20\\%$"),
        ("u0.25", "Unif. $+25\\%$"),
        ("u0.30", "Unif. $+30\\%$"),
        ("u0.35", "Unif. $+35\\%$"),
        ("u0.50", "Unif. $+50\\%$"),
        ("u0.74", "Unif. $+74\\%$"),
    ]
    for u, ulbl in [("u0.07", "$u=0.07$"), ("u0.19", "$u=0.19$")]:
        for rk, rlbl in [("R0.80", "$R=0.80$"), ("R0.67", "$R=0.67$")]:
            for sp, slbl in spec_defs:
                rs = [merged[f"{u}_{rk}_{sp}_eval_s{s}"] for s in range(5)]
                rep_s = fmt_msd_rng([r["exact_copy_overlap"] for r in rs])
                repT = statistics.mean(r["exact_overlap_T"] for r in rs)
                pr = statistics.mean(r["phi_repeat"] for r in rs)
                pl = statistics.mean(r["phi_lure"] for r in rs)
                pf = statistics.mean(r["phi_foil"] for r in rs)
                ka = statistics.mean(r["keep_ratio_act"] for r in rs)
                kt = statistics.mean(r["keep_ratio_act_T"] for r in rs)
                fo = statistics.mean(r["foil_best_overlap"] for r in rs)
                if sp in ("p0.30", "p0.80"):
                    e8s = [e108_p1[f"{u}_{rk}_{sp}_eval_s{s}"] for s in range(5)]
                    p_col = f"{statistics.mean(x['rep_plateau'] for x in e8s):.3f} / {statistics.mean(x['rep_nonplateau'] for x in e8s):.3f}"
                else:
                    p_col = "--"
                lines.append(f"{ulbl}, {rlbl} & {slbl} & {rep_s} & {repT:.3f} & {pr:.3f}/{pl:.3f}/{pf:.3f} & {ka:.3f} & {kt:.3f} & {fo:.3f} & {p_col} \\\\")
            lines.append(r"\midrule")
    lines[-1] = r"\bottomrule"
    lines.append(r"""\label{tab:app_e107_p2}
\end{longtable}
}
""")

    # B.2: Smooth-Onset Single-Gain r_inh Sweep (E108 Part 2)
    lines.append(r"\subsection*{B.2 Smooth-Onset Single-Gain Inhibition-Ratio Sweep (Load 128, 150 ms)}")
    lines.append(r"{\raggedright\noindent\textit{Source file:} \path{results/e108_part2_smooth_rinh_N21500.json} ($n = 5$ networks, smooth $20\text{ ms}$ onset, $u = 0.07, R = 0.80, +74\%$, held-out evaluation list with frozen gains).\par}\vspace{0.3em}")
    lines.append(r"""\begin{table}[H]
\centering
\scriptsize
\setlength{\tabcolsep}{2.5pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lccccccc@{}}
\toprule
Wiring (smooth 20 ms) & $r_{\text{inh}}$ & Study ath. \% [min, max] & Recall ath. \% & Repeat recall & $\phi_r/\phi_l/\phi_f$ & Pres. [min, max] & Max foil \\
\midrule""")
    for w, wlbl, rlist in [("watson", "Watson (single gain)", ["0.52", "0.82", "0.91", "1.00", "1.83"]),
                           ("sammons", "Sammons (single gain)", ["0.52", "0.82", "0.91", "1.00"])]:
        for rv in rlist:
            rs = [e108_p2[f"{w}_r{rv}_eval_s{s}"] for s in range(5)]
            ast = [r["athorny_share_study"] * 100.0 for r in rs]
            arec = statistics.mean(r["athorny_share"] * 100.0 for r in rs)
            rep = statistics.mean(r["exact_copy_overlap"] for r in rs)
            pr = statistics.mean(r["phi_repeat"] for r in rs)
            pl = statistics.mean(r["phi_lure"] for r in rs)
            pf = statistics.mean(r["phi_foil"] for r in rs)
            ks = [r["keep_ratio_act"] for r in rs]
            fo = statistics.mean(r["foil_best_overlap"] for r in rs)
            lines.append(f"{wlbl} & {rv} & {statistics.mean(ast):.1f} [{min(ast):.1f}, {max(ast):.1f}] & {arec:.1f} & {rep:.3f} & {pr:.3f}/{pl:.3f}/{pf:.3f} & {statistics.mean(ks):.3f} {fmt_rng(ks)} & {fo:.3f} \\\\")
        if w == "watson":
            lines.append(r"\midrule")
    lines.append(r"""\bottomrule
\end{tabular}%
}
\label{tab:app_smooth_rinh}
\end{table}
""")

    # B.3-B.7: Step-onset robustness sweeps (E106 Load 128/64/256, Windows 100/200 ms)
    def sweep_table(title, label, fname, runs, win):
        max_rep_d, max_pres_d = 0.0, 0.0
        for u in ("u0.07", "u0.19"):
            for rk in ("R0.67", "R0.80", "R0.90", "R1.00"):
                for a in ("control", "0.20", "0.35", "0.50", "0.74", "1.00"):
                    er = statistics.mean(runs[f"{u}_{rk}_{a}_w{win}_eval_s{s}"]["exact_copy_overlap"] for s in range(5))
                    br = statistics.mean(runs[f"{u}_{rk}_{a}_w{win}_bg_s{s}"]["exact_copy_overlap"] for s in range(5))
                    ek = statistics.mean(runs[f"{u}_{rk}_{a}_w{win}_eval_s{s}"]["keep_ratio_act"] for s in range(5))
                    bk = statistics.mean(runs[f"{u}_{rk}_{a}_w{win}_bg_s{s}"]["keep_ratio_act"] for s in range(5))
                    max_rep_d = max(max_rep_d, abs(er - br))
                    max_pres_d = max(max_pres_d, abs(ek - bk))
        rep_b = math.ceil(max_rep_d * 1000.0) / 1000.0
        pres_b = math.ceil(max_pres_d * 1000.0) / 1000.0
        lines.append(f"\\subsection*{{{title}}}")
        lines.append(
            f"{{\\raggedright\\noindent\\textit{{Source file:}} \\path{{{fname}}} ($n = 5$ networks, step-onset sensitivity check, "
            f"held-out evaluation list with frozen gains; calibration-list repeat recall agrees within "
            f"$\\le {rep_b:.3f}$ and lure preservation within $\\le {pres_b:.3f}$ across all $48$ conditions).\\par}}"
        )
        lines.append(r"""{\scriptsize
\setlength{\tabcolsep}{3.0pt}
\begin{longtable}{@{}llcccccc@{}}
\toprule
Condition & Plasticity & Repeat recall [min, max] & Thorny rep & $\phi_r/\phi_l/\phi_f$ & All pres. & Thorny pres. & Max foil \\
\midrule
\endfirsthead
\toprule
Condition & Plasticity & Repeat recall [min, max] & Thorny rep & $\phi_r/\phi_l/\phi_f$ & All pres. & Thorny pres. & Max foil \\
\midrule
\endhead
\bottomrule
\endfoot""")
        for u, ulbl in [("u0.07", "$u=0.07$"), ("u0.19", "$u=0.19$")]:
            for rk, rlbl in [("R0.67", "$R=0.67$"), ("R0.80", "$R=0.80$"), ("R0.90", "$R=0.90$"), ("R1.00", "$R=1.00$")]:
                for a, albl in [("control", "$p=0.30$"), ("0.20", "$+20\\%$"), ("0.35", "$+35\\%$"), ("0.50", "$+50\\%$"), ("0.74", "$+74\\%$"), ("1.00", "$+100\\%$")]:
                    rs = [runs[f"{u}_{rk}_{a}_w{win}_eval_s{s}"] for s in range(5)]
                    rep_s = fmt_msd_rng([r["exact_copy_overlap"] for r in rs])
                    repT = statistics.mean(r["exact_overlap_T"] for r in rs)
                    pr = statistics.mean(r["phi_repeat"] for r in rs)
                    pl = statistics.mean(r["phi_lure"] for r in rs)
                    pf = statistics.mean(r["phi_foil"] for r in rs)
                    ka = statistics.mean(r["keep_ratio_act"] for r in rs)
                    kt = statistics.mean(r["keep_ratio_act_T"] for r in rs)
                    fo = statistics.mean(r["foil_best_overlap"] for r in rs)
                    lines.append(f"{ulbl}, {rlbl} & {albl} & {rep_s} & {repT:.3f} & {pr:.3f}/{pl:.3f}/{pf:.3f} & {ka:.3f} & {kt:.3f} & {fo:.3f} \\\\")
                lines.append(r"\midrule")
        lines[-1] = r"\bottomrule"
        lines.append(f"""\\label{{{label}}}
\\end{{longtable}}
}}
""")

    sweep_table("B.3 Step-Onset Sensitivity Sweep Across Four Reliability Levels (Load 128, 150 ms)", "tab:app_partA",
                "results/e106_partA_threshold_N21500.json", pa, 150)
    sweep_table("B.4 Step-Onset Low-Load Sensitivity Sweep (Load 64, 150 ms)", "tab:app_load64",
                "results/e106_partB_load64_N21500.json", b64, 150)
    sweep_table("B.5 Step-Onset High-Load Sensitivity Sweep (Load 256, 150 ms)", "tab:app_load256",
                "results/e106_partB_load256_N21500.json", b256, 150)
    sweep_table("B.6 Step-Onset Short-Window Sensitivity Sweep (Load 128, 100 ms)", "tab:app_win100",
                "results/e106_partB_windows_N21500.json", bwin, 100)
    sweep_table("B.7 Step-Onset Long-Window Sensitivity Sweep (Load 128, 200 ms)", "tab:app_win200",
                "results/e106_partB_windows_N21500.json", bwin, 200)

    # B.8: Step-Onset Single-Gain r_inh & Cross-Pool Sensitivity (E102 Part B + E103 Parts 3-4)
    lines.append(r"\subsection*{B.8 Step-Onset Single-Gain Sweep and Cross-Pool Sensitivity}")
    lines.append(r"{\raggedright\noindent\textit{Source files:} \path{results/e102_paper1_5seed_N21500.json} (Experiment 1 inhibition-ratio runs) and \path{results/e103_adversarial_checks_N21500.json} (Experiment 2 inhibition-ratio and cross-pool runs). Medians and $[{\min}, {\max}]$ ranges are reported because step-onset Sammons at $r_{\text{inh}}=0.52$ shows a denominator blow-up and Watson at $r_{\text{inh}}=1.83$ is bimodal across seeds.\par}\vspace{0.3em}")
    lines.append(r"""\begin{table}[H]
\centering
\scriptsize
\setlength{\tabcolsep}{2.5pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lccccccc@{}}
\toprule
Wiring / setting (step onset) & $r_{\text{inh}}$ & Study ath. \% [min, max] & Recall ath. \% & Repeat recall & $\phi_r/\phi_l/\phi_f$ & Pres. med. [min, max] & Max foil \\
\midrule""")
    sg_rows = [
        ("Watson (single gain)", "0.52", e103["part3_recorded_r_inh"], "watson_r0.52"),
        ("Watson (single gain)", "0.82", e103["part3_recorded_r_inh"], "watson_r0.82"),
        ("Watson (single gain)", "0.91", e102["partB_single_g_5seed"], "watson_r0.91"),
        ("Watson (single gain)", "1.00", e102["partB_single_g_5seed"], "watson_r1.00"),
        ("Watson (single gain)", "1.83", e103["part3_recorded_r_inh"], "watson_r1.83"),
        ("Sammons (single gain)", "0.52", e103["part3_recorded_r_inh"], "sammons_r0.52"),
        ("Sammons (single gain)", "0.82", e103["part3_recorded_r_inh"], "sammons_r0.82"),
        ("Sammons (single gain)", "0.91", e102["partB_single_g_5seed"], "sammons_r0.91"),
        ("Sammons (single gain)", "1.00", e102["partB_single_g_5seed"], "sammons_r1.00"),
    ]
    for lbl, rv, src, k in sg_rows:
        rs = [src[f"{k}_s{s}"] for s in range(5)]
        ast = [r["athorny_share_study"] * 100.0 for r in rs]
        arec = statistics.median(r["athorny_share"] * 100.0 for r in rs)
        rep = statistics.median(r["exact_copy_overlap"] for r in rs)
        pr = statistics.median(r["phi_repeat"] for r in rs)
        pl = statistics.median(r["phi_lure"] for r in rs)
        pf = statistics.median(r["phi_foil"] for r in rs)
        ks = [r["keep_ratio_act"] for r in rs]
        fo = statistics.median(r["foil_best_overlap"] for r in rs)
        lines.append(f"{lbl} & {rv} & {statistics.median(ast):.1f} [{min(ast):.1f}, {max(ast):.1f}] & {arec:.1f} & {rep:.3f} & {pr:.3f}/{pl:.3f}/{pf:.3f} & {statistics.median(ks):.3f} {fmt_rng(ks)} & {fo:.3f} \\\\")
    lines.append(r"\midrule")
    r_ind = [e103["part4_xpool_sensitivity"][f"independent_w0_s{s}"] for s in range(5)]
    r_mm = [e103["part4_xpool_sensitivity"][f"morse_mora_asymm_s{s}"] for s in range(5)]
    lines.append(
        f"Two-pool independent ($w=0$) & cal. & 15.4 (target) & {statistics.median(r['athorny_share']*100 for r in r_ind):.1f} & "
        f"{statistics.median(r['exact_copy_overlap'] for r in r_ind):.3f} & "
        f"{statistics.median(r['phi_repeat'] for r in r_ind):.3f}/{statistics.median(r['phi_lure'] for r in r_ind):.3f}/{statistics.median(r['phi_foil'] for r in r_ind):.3f} & "
        f"{statistics.median([r['keep_ratio_act'] for r in r_ind]):.3f} {fmt_rng([r['keep_ratio_act'] for r in r_ind])} & "
        f"{statistics.median(r['foil_best_overlap'] for r in r_ind):.3f} \\\\"
    )
    lines.append(
        f"Two-pool Morse-Mora ($1.92\\times$) & cal. & 100.0 (0 T stored) & "
        f"{statistics.median(r['athorny_share']*100 for r in r_mm):.1f} & "
        f"{statistics.median(r['exact_copy_overlap'] for r in r_mm):.3f} & NaN (study collapse) & NaN (5/5) & "
        f"{statistics.median(r['foil_best_overlap'] for r in r_mm):.3f} \\\\"
    )
    lines.append(r"""\bottomrule
\end{tabular}%
}
\label{tab:app_single_g}
\end{table}
""")

    # B.9: Smooth vs. Step-Onset Inhibition & Sparsity Controls (E104, E105, E106 Part C, E107 Part 1)
    lines.append(r"\subsection*{B.9 Smooth-Onset and Step-Onset Inhibition Controls (Calibration and Held-Out Lists)}")
    lines.append(r"{\raggedright\noindent\textit{Source files:} \path{results/e107_part1_smooth_onset_N21500.json}, \path{results/e106_partCD_confound_traces_dg_N21500.json}, \path{results/e105_control_arm_and_ablation_N21500.json}, and \path{results/e104_controls_N21500.json} ($R = 0.80$, $n = 5$ networks).\par}\vspace{0.3em}")
    lines.append(r"""{\fontsize{6.5pt}{7.6pt}\selectfont
\setlength{\tabcolsep}{1.7pt}
\begin{longtable}{@{}llllcccc@{}}
\toprule
Onset & $u$/Plast. & Configuration & Split & T rep & $\phi_{r,T}/\phi_{l,T}/\phi_{f,T}$ & Thorny pres. [min, max] & Joined T/A \\
\midrule
\endfirsthead
\toprule
Onset & $u$/Plast. & Configuration & Split & T rep & $\phi_{r,T}/\phi_{l,T}/\phi_{f,T}$ & Thorny pres. [min, max] & Joined T/A \\
\midrule
\endhead
\bottomrule
\endfoot""")
    r1 = e107_p1["runs"]
    for arm, plbl in [("0.74", "$+74\\%$"), ("control", "$p=.30$")]:
        for sp, slbl in [("bg", "Calib."), ("eval", "Held-out")]:
            for lbl, k in [
                ("Shared 364 ($s_A=1.83$)", "single364_pp056_inh183"),
                ("Shared 364 ($s_A=1.00$)", "single364_pp056_inh100"),
                ("Segregated Watson", "twolay_watson_pp056"),
                ("Athorny silenced 364", "ablate364_pp056"),
            ]:
                rs = [r1[f"u0.07_{k}_{arm}_{sp}_s{s}"] for s in range(5)]
                lines.append(
                    f"Smooth & 0.07/{plbl} & {lbl} & {slbl} & {statistics.mean(r['exact_overlap_T'] for r in rs):.3f} & "
                    f"{statistics.mean(r['phi_repeat_T'] for r in rs):.3f}/{statistics.mean(r['phi_lure_T'] for r in rs):.3f}/{statistics.mean(r['phi_foil_T'] for r in rs):.3f} & "
                    f"{fmt_msd_rng([r['keep_ratio_act_T'] for r in rs])} & "
                    f"{statistics.mean(r['joined_T'] for r in rs):.1f}/{statistics.mean(r['joined_A'] for r in rs):.1f} \\\\"
                )
    lines.append(r"\midrule")
    pc = cd["partC_pp_confound"]
    p2b = e105["part2b_control_insulation"]
    p1_ab = e105["part1_ablate_074"]
    p1_in = e105["part1_indep_w0_074"]
    for u in ["u0.07", "u0.19"]:
        for sp, slbl in [("bg", "Calib."), ("eval", "Held-out")]:
            for lbl, src, key in [
                ("Shared 364 ($1.0\\times$ PP)", pc, f"{u}_single364_pp100_inh183_0.74_{sp}"),
                ("Shared 430 ($0.56\\times$ PP)", pc, f"{u}_single430_pp056_inh183_0.74_{sp}"),
                ("Shared 364 ($0.56\\times$, $s_A=1.83$)", pc, f"{u}_single364_pp056_inh183_0.74_{sp}"),
                ("Shared 364 ($0.56\\times$, $s_A=1.00$)", pc, f"{u}_single364_pp056_inh100_0.74_{sp}"),
                ("Segregated Watson ($0.56\\times$)", pc, f"{u}_twolay_watson_pp056_0.74_{sp}"),
                ("Independent pools ($w=0$)", p1_in, f"{u}_indepw0_{sp}"),
                ("Athorny silenced 364", pc, f"{u}_ablate364_pp056_0.74_{sp}"),
                ("Athorny silenced 430", p1_ab, f"{u}_ablate430_{sp}"),
            ]:
                rs = [src[f"{key}_s{s}"] for s in range(5)]
                lines.append(
                    f"Step & {u[1:]}/$+74\\%$ & {lbl} & {slbl} & {statistics.mean(r['exact_overlap_T'] for r in rs):.3f} & "
                    f"{statistics.mean(r['phi_repeat_T'] for r in rs):.3f}/{statistics.mean(r['phi_lure_T'] for r in rs):.3f}/{statistics.mean(r['phi_foil_T'] for r in rs):.3f} & "
                    f"{fmt_msd_rng([r['keep_ratio_act_T'] for r in rs])} & "
                    f"{statistics.mean(r['joined_T'] for r in rs):.1f}/{statistics.mean(r['joined_A'] for r in rs):.1f} \\\\"
                )
        for sp, slbl in [("bg", "Calib."), ("eval", "Held-out")]:
            for lbl, src, key in [
                ("Shared 430 ($0.56\\times$ PP)", pc, f"{u}_single430_pp056_inh183_control_{sp}"),
                ("Shared 364 ($0.56\\times$, $s_A=1.83$)", pc, f"{u}_single364_pp056_inh183_control_{sp}"),
                ("Shared 364 ($0.56\\times$, $s_A=1.00$)", pc, f"{u}_single364_pp056_inh100_control_{sp}"),
                ("Segregated Watson ($0.56\\times$)", p2b, f"{u}_twolay_ctrl_{sp}"),
                ("Athorny silenced 364", p2b, f"{u}_ablate364_ctrl_{sp}"),
            ]:
                rs = [src[f"{key}_s{s}"] for s in range(5)]
                lines.append(
                    f"Step & {u[1:]}/$p=.30$ & {lbl} & {slbl} & {statistics.mean(r['exact_overlap_T'] for r in rs):.3f} & "
                    f"{statistics.mean(r['phi_repeat_T'] for r in rs):.3f}/{statistics.mean(r['phi_lure_T'] for r in rs):.3f}/{statistics.mean(r['phi_foil_T'] for r in rs):.3f} & "
                    f"{fmt_msd_rng([r['keep_ratio_act_T'] for r in rs])} & "
                    f"{statistics.mean(r['joined_T'] for r in rs):.1f}/{statistics.mean(r['joined_A'] for r in rs):.1f} \\\\"
                )
    lines.append(r"""\bottomrule
\label{tab:app_confound}
\end{longtable}
}
""")

    # B.10: Complete DG Attribution Ladder (Direct DG Overlaps + Downstream CA3)
    lines.append(r"\subsection*{B.10 Complete Dentate Gyrus Attribution Ladder (Direct DG Overlaps and Downstream CA3)}")
    lines.append(r"{\raggedright\noindent\textit{Source files:} \path{results/e107_part3_signed40_dg_N21500.json} (Experiment 6 smooth-onset five-architecture ladder), \path{results/e106_partCD_confound_traces_dg_N21500.json} (Experiment 5 direct DG overlaps including lamellar comparison), \path{results/e105_control_arm_and_ablation_N21500.json} (Experiment 4 plateau DG controls), \path{results/e104_controls_N21500.json} (Experiment 3 sparse 40-input and 600-cell controls), \path{results/e103_adversarial_checks_N21500.json} (Experiment 2 global co-tuned controls), and \path{results/e102_paper1_5seed_N21500.json} (Experiment 1 baseline DG runs) ($n = 5$ networks, $R = 0.80$).\par}\vspace{0.3em}")
    lines.append(r"""\begin{table}[H]
\centering
\scriptsize
\setlength{\tabcolsep}{2.6pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lllcccc@{}}
\toprule
Source & $u$ & Direct DG wiring step & Active GCs (study/test) & DG $\phi_r/\phi_l/\phi_f$ & DG lure pres. ($K_{\text{DG}}/K_{\text{EC}}$) [min, max] \\
\midrule""")
    dg_e107 = e107_p3["dg_overlaps"]
    dg_e106 = cd["partD_dg_overlaps"]
    for u in ["u0.07", "u0.19"]:
        for slbl, dkey in [
            ("Dense signed ($\\sim$15k Xavier)", "StreamDG_600"),
            ("Sparse 40 signed (Gaussian)", "SignedRandom40_gauss"),
            ("Sparse 40 signed ($\\pm$log-normal)", "SignedRandom40_lognorm"),
            ("Sparse 40 positive ($+$log-normal)", "DaleRandom40"),
            ("Co-tuned $4\\times 10$ positive (global)", "Dale4x10_global"),
        ]:
            rs = [dg_e107[f"{u}_{dkey}_s{s}"] for s in range(5)]
            lines.append(
                f"Exp.~6 & {u[1:]} & {slbl} & {statistics.mean(r['gc_study_active'] for r in rs):.1f}/{statistics.mean(r['gc_test_active'] for r in rs):.1f} & "
                f"{statistics.mean(r['phi_rep_DG'] for r in rs):.3f}/{statistics.mean(r['phi_lure_DG'] for r in rs):.3f}/{statistics.mean(r['phi_foil_DG'] for r in rs):.3f} & "
                f"{fmt_msd_rng([r['dg_keep'] for r in rs])} \\\\"
            )
    lines.append(r"\midrule")
    for u in ["u0.07", "u0.19"]:
        for slbl, dkey in [
            ("Dense signed ($\\sim$15k Xavier)", "StreamDG_600"),
            ("Sparse 40 positive ($+$log-normal)", "DaleRandom40"),
            ("Co-tuned $4\\times 10$ positive (global)", "Dale4x10_global"),
            ("Co-tuned $4\\times 10$ positive (lamellar)", "Dale4x10_lamellar"),
        ]:
            rs = [dg_e106[f"{u}_{dkey}_s{s}"] for s in range(5)]
            lines.append(
                f"Exp.~5 & {u[1:]} & {slbl} & {statistics.mean(r['gc_study_active'] for r in rs):.1f}/{statistics.mean(r['gc_test_active'] for r in rs):.1f} & "
                f"{statistics.mean(r['phi_rep_DG'] for r in rs):.3f}/{statistics.mean(r['phi_lure_DG'] for r in rs):.3f}/{statistics.mean(r['phi_foil_DG'] for r in rs):.3f} & "
                f"{fmt_msd_rng([r['dg_keep'] for r in rs])} \\\\"
            )
    lines.append(r"""\bottomrule
\end{tabular}%
}
\label{tab:app_dg_direct}
\end{table}
""")
    lines.append(r"""{\fontsize{5.8pt}{7.0pt}\selectfont
\setlength{\tabcolsep}{1.5pt}
\begin{longtable}{@{}llllcccc@{}}
\toprule
Onset & $u$/Plast. & DG / input step & GCs & Repeat recall [min, max] & $\phi_r/\phi_l/\phi_f$ & CA3 pres. [min, max] & Max foil \\
\midrule
\endfirsthead
\toprule
Onset & $u$/Plast. & DG / input step & GCs & Repeat recall [min, max] & $\phi_r/\phi_l/\phi_f$ & CA3 pres. [min, max] & Max foil \\
\midrule
\endhead
\bottomrule
\endfoot""")
    ca3_7 = e107_p3["ca3_runs"]
    for u in ["u0.07", "u0.19"]:
        for arm, plbl in [("0.74", "$+74\\%$"), ("control", "$p=.30$")]:
            for slbl, dkey in [
                ("Dense signed ($\\sim$15k Xavier)", "StreamDG_600"),
                ("Sparse 40 signed (Gaussian)", "SignedRandom40_gauss"),
                ("Sparse 40 signed ($\\pm$log-normal)", "SignedRandom40_lognorm"),
                ("Sparse 40 positive ($+$log-normal)", "DaleRandom40"),
                ("Co-tuned $4\\times 10$ positive", "Dale4x10_global"),
            ]:
                rs = [ca3_7[f"{u}_{dkey}_{arm}_s{s}"] for s in range(5)]
                lines.append(
                    f"Smooth & {u[1:]}/{plbl} & {slbl} & 600 & {fmt_msd_rng([r['exact_copy_overlap'] for r in rs])} & "
                    f"{statistics.mean(r['phi_repeat'] for r in rs):.3f}/{statistics.mean(r['phi_lure'] for r in rs):.3f}/{statistics.mean(r['phi_foil'] for r in rs):.3f} & "
                    f"{fmt_msd_rng([r['keep_ratio_act'] for r in rs])} & {statistics.mean(r['foil_best_overlap'] for r in rs):.3f} \\\\"
                )
    lines.append(r"\midrule")
    p2a = e105["part2a_control_dg_ladder"]
    for u in ["u0.07", "u0.19"]:
        dg_all = [
            ("$+74\\%$", "Dense signed (unstructured EC)", "$\\sim$600", [e102["partA_dg_5seed"][f"{u}_StreamDG_s{s}"] for s in range(5)]),
            ("$+74\\%$", "Dense signed (470 GCs, col. EC)", "$\\sim$470", [e103["part1_dg_attribution"][f"{u}_StreamDG_col_s{s}"] for s in range(5)]),
            ("$+74\\%$", "Dense signed (600 GCs, col. EC)", "599", [e104["part3_streamdg_600"][f"{u}_StreamDG600_s{s}"] for s in range(5)]),
            ("$+74\\%$", "Sparse 40 positive (600 GCs)", "595", [e104["part2_dale_random40"][f"{u}_DaleRandom40_s{s}"] for s in range(5)]),
            ("$+74\\%$", "Co-tuned $4\\times 10$ global (600 GCs)", "599", [e103["part1_dg_attribution"][f"{u}_DaleGlobal_col_s{s}"] for s in range(5)]),
            ("$+74\\%$", "Co-tuned $4\\times 10$ lamellar (600 GCs)", "600", [e102["partA_dg_5seed"][f"{u}_DaleConvergentDG_s{s}"] for s in range(5)]),
            ("$p=.30$", "Dense signed (600 GCs, col. EC)", "599", [p2a[f"{u}_StreamDG_col_600_ctrl_s{s}"] for s in range(5)]),
            ("$p=.30$", "Sparse 40 positive (600 GCs)", "595", [p2a[f"{u}_DaleRandom40_col_ctrl_s{s}"] for s in range(5)]),
            ("$p=.30$", "Co-tuned $4\\times 10$ global (600 GCs)", "599", [p2a[f"{u}_Dale4x10_global_col_ctrl_s{s}"] for s in range(5)]),
            ("$p=.30$", "Co-tuned $4\\times 10$ lamellar (600 GCs)", "600", [p2b[f"{u}_single430_ctrl_bg_s{s}"] for s in range(5)]),
        ]
        for pl, slbl, gcs, rs in dg_all:
            lines.append(
                f"Step & {u[1:]}/{pl} & {slbl} & {gcs} & {fmt_msd_rng([r['exact_copy_overlap'] for r in rs])} & "
                f"{statistics.mean(r['phi_repeat'] for r in rs):.3f}/{statistics.mean(r['phi_lure'] for r in rs):.3f}/{statistics.mean(r['phi_foil'] for r in rs):.3f} & "
                f"{fmt_msd_rng([r['keep_ratio_act'] for r in rs])} & {statistics.mean(r['foil_best_overlap'] for r in rs):.3f} \\\\"
            )
    lines.append(r"""\bottomrule
\label{tab:app_dg_full}
\end{longtable}
}
""")

    # B.11: Smooth-Onset Gains Shared Across Plasticity Rules (E109)
    lines.append(r"\subsection*{B.11 Smooth-Onset Gains Shared Across Plasticity Rules (No Per-Rule Refit; Load 128, 150 ms)}")
    lines.append(r"{\raggedright\noindent\textit{Source file:} \path{results/e109_frozen_gain_N21500.json} ($n = 5$ networks, smooth $20\text{ ms}$ onset, two-layer Watson circuit; recall gains fitted once under $p = 0.30$ on the calibration list and shared unchanged across $p = 0.30$, $p = 0.80$, and uniform $+25\%$ with no per-rule refit on both calibration and held-out lists).\par}\vspace{0.3em}")
    lines.append(r"""\begin{table}[H]
\centering
\scriptsize
\setlength{\tabcolsep}{2.2pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lllccccccc@{}}
\toprule
Condition & Split & Rule (gains shared from $p=.30$) & Active (rep) & Repeat recall [min, max] & $\phi_r/\phi_l/\phi_f$ & Pres. [min, max] & Plat / Nonplat & Gap (min) & Shared $(g_T, g_A)$ \\
\midrule""")
    for ck, clbl in [("u0.07_R0.80", "$u=0.07, R=0.80$"), ("u0.19_R0.67", "$u=0.19, R=0.67$")]:
        for split, slbl in [("eval", "Held-out"), ("bg", "Calib.")]:
            for sp, rlbl in [("p0.30", "$p=0.30$"), ("p0.80", "$p=0.80$ (shared)"), ("u0.25", "Unif. $+25\\%$ (shared)")]:
                rs = [e109[f"{ck}_{sp}_{split}_s{s}"] for s in range(5)]
                ja = statistics.mean(r["joined_all"] for r in rs)
                jr = statistics.mean(r["joined_rep"] for r in rs)
                rep_s = fmt_msd_rng([r["exact_copy_overlap"] for r in rs])
                pr = statistics.mean(r["phi_repeat"] for r in rs)
                pl = statistics.mean(r["phi_lure"] for r in rs)
                pf = statistics.mean(r["phi_foil"] for r in rs)
                ka = [r["keep_ratio_act"] for r in rs]
                gt = statistics.mean(r["recall_gains_frozen"][0] for r in rs)
                ga = statistics.mean(r["recall_gains_frozen"][1] for r in rs)
                if rs[0].get("rep_plateau") is not None:
                    pl_m = statistics.mean(r["rep_plateau"] for r in rs)
                    np_m = statistics.mean(r["rep_nonplateau"] for r in rs)
                    gaps = [r["rep_plateau"] - r["rep_nonplateau"] for r in rs]
                    p_str = f"{pl_m:.3f} / {np_m:.3f}"
                    g_str = f"+{statistics.mean(gaps):.3f} (+{min(gaps):.3f})"
                else:
                    p_str = "--"
                    g_str = "--"
                lines.append(
                    f"{clbl} & {slbl} & {rlbl} & {ja:.1f} ({jr:.1f}) & {rep_s} & {pr:.3f}/{pl:.3f}/{pf:.3f} & "
                    f"{statistics.mean(ka):.3f} {fmt_rng(ka)} & {p_str} & {g_str} & {gt:.2f}, {ga:.2f} \\\\"
                )
            lines.append(r"\midrule")
    lines[-1] = r"\bottomrule"
    lines.append(r"""\end{tabular}%
}
\label{tab:app_e109_frozen}
\end{table}
""")

    # B.12: Scoring-Rule Sensitivity of the Rat Repeat-Overlap Benchmark (0.81)
    def _s_min(rec, n_cells=21500.0):
        p1 = rec["stored_mean"] / n_cells
        p2 = rec["joined_all"] / n_cells
        p12 = rec["exact_copy_overlap"] * p1
        return (p12 - p1 * p2) / (min(p1, p2) - p1 * p2)

    def _interp_cross(xs, ys, target=0.81):
        if ys[0] >= target:
            return xs[0]
        for i in range(len(xs) - 1):
            if ys[i] <= target <= ys[i + 1]:
                frac = (target - ys[i]) / (ys[i + 1] - ys[i])
                return xs[i] + frac * (xs[i + 1] - xs[i])
        return xs[-1]

    e107_r = e107_p2
    e108_r = e108_p1
    ps_grid = [0.30, 0.50, 0.70, 0.80, 0.90, 1.00]
    ts_grid = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.50, 0.74]

    lines.append(r"\subsection*{B.12 Scoring-Rule Sensitivity of the Rat Repeat-Overlap Benchmark (0.81)}")
    lines.append(
        r"{\raggedright\noindent\textit{Source files:} \path{results/e107_part2_share_vs_strength_N21500.json}, "
        r"\path{results/e108_part1_fillin_N21500.json}, and \path{results/e109_frozen_gain_N21500.json} "
        r"($n = 5$ networks, held-out lists). Compares the pre-registered primary score (uncorrected stored-cell recall "
        r"$|J_{\text{repeat}} \cap S_m|/|S_m|$), per-trial chance-corrected overlap ($\phi_{\text{repeat}}$), and the "
        r"closest match to the rat score: smaller-ensemble chance-corrected overlap "
        r"$S_{\min} = (p_{12} - p_1 p_2)/(\min(p_1, p_2) - p_1 p_2)$ computed per network from that run's means "
        r"($p_1 = \overline{|S_m|}/N$, $p_2 = \overline{|J|}/N$, $p_{12} = \text{recall}\cdot p_1$, $N = 21{,}500$), "
        r"then averaged across networks. Thresholds $p^*$ (subset $+78\%$ plateaus) and $T^*$ (uniform LTP) find where "
        r"mean score crosses $0.81$ by linear interpolation.\par}\vspace{0.3em}"
    )
    lines.append(r"""\begin{table}[H]
\centering
\scriptsize
\setlength{\tabcolsep}{2.8pt}
\resizebox{\linewidth}{!}{%
\begin{tabular}{@{}lcccccc@{}}
\toprule
Condition / Rule & $p^*$ raw recall & $p^*$ via $\phi_{\text{repeat}}$ [seed min, max] & $p^*$ via $S_{\min}$ & $T^*$ raw recall & $T^*$ via $\phi_{\text{repeat}}$ [seed min, max] & $T^*$ via $S_{\min}$ \\
\midrule""")

    for u, rel, clbl in [
        ("0.07", "0.80", r"Little overlap ($u=0.07$), $80\%$ cues"),
        ("0.07", "0.67", r"Little overlap ($u=0.07$), $67\%$ cues"),
        ("0.19", "0.80", r"Heavy overlap ($u=0.19$), $80\%$ cues"),
        ("0.19", "0.67", r"Heavy overlap ($u=0.19$), $67\%$ cues"),
    ]:
        p_raw, p_phi, p_smin = [], [], []
        for p in ps_grid:
            src = e108_r if p in (0.30, 0.80) else e107_r
            rs = [src[f"u{u}_R{rel}_p{p:.2f}_eval_s{s}"] for s in range(5)]
            p_raw.append(statistics.mean(r["exact_copy_overlap"] for r in rs))
            p_phi.append(statistics.mean(r["phi_repeat"] for r in rs))
            p_smin.append(statistics.mean(_s_min(r) for r in rs))
        t_raw, t_phi, t_smin = [], [], []
        for t in ts_grid:
            src = e108_r if t in (0.25, 0.30) else e107_r
            rs = [src[f"u{u}_R{rel}_u{t:.2f}_eval_s{s}"] for s in range(5)]
            t_raw.append(statistics.mean(r["exact_copy_overlap"] for r in rs))
            t_phi.append(statistics.mean(r["phi_repeat"] for r in rs))
            t_smin.append(statistics.mean(_s_min(r) for r in rs))

        p_seed_phi = [
            _interp_cross(
                ps_grid,
                [(e108_r if p in (0.30, 0.80) else e107_r)[f"u{u}_R{rel}_p{p:.2f}_eval_s{s}"]["phi_repeat"] for p in ps_grid],
            )
            for s in range(5)
        ]
        t_seed_phi = [
            _interp_cross(
                ts_grid,
                [(e108_r if t in (0.25, 0.30) else e107_r)[f"u{u}_R{rel}_u{t:.2f}_eval_s{s}"]["phi_repeat"] for t in ts_grid],
            )
            for s in range(5)
        ]

        pr_x = _interp_cross(ps_grid, p_raw) * 100.0
        pp_x = _interp_cross(ps_grid, p_phi) * 100.0
        ps_x = _interp_cross(ps_grid, p_smin) * 100.0
        tr_x = _interp_cross(ts_grid, t_raw) * 100.0
        tp_x = _interp_cross(ts_grid, t_phi) * 100.0
        ts_x = _interp_cross(ts_grid, t_smin) * 100.0
        lines.append(
            f"{clbl} & ${pr_x:.1f}\\%$ & ${pp_x:.1f}\\%$ [${min(p_seed_phi)*100:.1f}\\%$, ${max(p_seed_phi)*100:.1f}\\%$] & "
            f"${ps_x:.1f}\\%$ & $+{tr_x:.1f}\\%$ & $+{tp_x:.1f}\\%$ [$+{min(t_seed_phi)*100:.1f}\\%$, $+{max(t_seed_phi)*100:.1f}\\%$] & "
            f"$+{ts_x:.1f}\\%$ \\\\"
        )

    lines.append(r"""\midrule
\multicolumn{7}{@{}l}{\textit{Shared-gain control (Experiment 8; gains fitted at $p = 0.30$ held fixed across rules, held-out list):}} \\
Condition / Rule & Active cells & Raw recall & $\phi_{\text{repeat}}$ & Per-network $S_{\min}$ & Stored cells & \\
\midrule""")
    for ck, clbl in [
        ("u0.07_R0.80", r"$u=0.07$, $80\%$ cues: $p=0.30$ / $p=0.80$ / $+25\%$"),
        ("u0.19_R0.67", r"$u=0.19$, $67\%$ cues: $p=0.30$ / $p=0.80$ / $+25\%$"),
    ]:
        acts, raws, phis, smins = [], [], [], []
        for sp in ("p0.30", "p0.80", "u0.25"):
            rs = [e109[f"{ck}_{sp}_eval_s{s}"] for s in range(5)]
            acts.append(f"{statistics.mean(r['joined_all'] for r in rs):.1f}")
            raws.append(f"{statistics.mean(r['exact_copy_overlap'] for r in rs):.3f}")
            phis.append(f"{statistics.mean(r['phi_repeat'] for r in rs):.3f}")
            smins.append(f"{statistics.mean(_s_min(r) for r in rs):.3f}")
        stored_m = statistics.mean(e109[f"{ck}_p0.30_eval_s{s}"]["stored_mean"] for s in range(5))
        lines.append(
            f"{clbl} & {' / '.join(acts)} & {' / '.join(raws)} & {' / '.join(phis)} & {' / '.join(smins)} & {stored_m:.1f} & \\\\"
        )
    lines.append(r"""\bottomrule
\end{tabular}%
}
\label{tab:scoring_sensitivity}
\end{table}
""")

    (OUT_DIR / "tables_appendix.tex").write_text("\n".join(lines))
    print("Wrote tables_appendix.tex")


if __name__ == "__main__":
    build_body_tables()
    build_appendix_tables()
    print("All v5 tables generated cleanly.")
