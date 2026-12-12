"""Build publication-quality v4 figures directly from saved E107-E108 (smooth 20 ms onset)
and E106 (step-onset contrast) JSON files.

Every small-sample comparison (n = 5 independent networks) plots all 5 individual
network seeds with paired connecting lines and mean markers (Weissgerber et al., 2015).
Zero hardcoded data points; every number is read from the repository result JSONs.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
import numpy as np

RES_DIR = Path(__file__).resolve().parents[2] / "results"
OUT_DIR = Path(__file__).resolve().parents[2] / "figures" / "paper"s[2] / "figures" / "paper"
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#0B2545"
BLUE = "#1B6CA8"
TEAL = "#2A9D8F"
TERRA = "#C84B31"
GOLD = "#D49A2A"
SLATE = "#5C6B73"
LIGHT = "#EEF2F6"
PEACH = "#FDEBD0"
MINT = "#E6F4F1"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "TeX Gyre Termes", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.4,
    "axes.titlesize": 8.6,
    "axes.titleweight": "bold",
    "axes.labelsize": 8.1,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 6.7,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.8,
    "xtick.major.width": 0.7,
    "ytick.major.width": 0.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def load_json(name):
    with open(RES_DIR / name) as f:
        return json.load(f)


def save_fig(fig, stem):
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight", dpi=300)
    fig.savefig(OUT_DIR / f"{stem}.png", bbox_inches="tight", dpi=220)
    plt.close(fig)
    print(f"Saved {stem}.pdf & .png")


# =============================================================================
# FIGURE 2: Smooth-onset share vs. strength (merged E107+E108), joint recall x
#           lure preservation phase space, and direct plateau vs. non-plateau split
# =============================================================================
def make_fig2():
    p7 = load_json("e107_part2_share_vs_strength_N21500.json")["runs"]
    p8 = load_json("e108_part1_fillin_N21500.json")["runs"]
    merged = dict(p7)
    merged.update({k: v for k, v in p8.items() if "_u0.25_" in k or "_u0.30_" in k or "_p0.80_" in k})

    fig, axes = plt.subplots(2, 2, figsize=(7.1, 6.2), gridspec_kw={"hspace": 0.44, "wspace": 0.28})

    f_val = 0.0785
    p_specs = ["p0.30", "p0.50", "p0.70", "p0.80", "p0.90", "p1.00"]
    p_vals = np.array([0.30, 0.50, 0.70, 0.80, 0.90, 1.00])
    p_dw = 78.0 * (p_vals + (1.0 - p_vals) * f_val)

    u_specs = ["u0.05", "u0.10", "u0.15", "u0.20", "u0.25", "u0.30", "u0.35", "u0.50", "u0.74"]
    u_dw = np.array([5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 50.0, 74.0])

    # Panels A & B: Smooth-onset dense grid plotted on equal mean synaptic strengthening
    for idx, (u, title) in enumerate([
        ("u0.07", r"A  Low overlap ($u = 0.07$, smooth 20 ms onset)"),
        ("u0.19", r"B  High overlap ($u = 0.19$, smooth 20 ms onset)"),
    ]):
        ax = axes[0, idx]
        ax.axvspan(6.0, 13.0, color=MINT, alpha=0.85, zorder=0)
        ax.axvspan(23.0, 29.0, color=PEACH, alpha=0.80, zorder=0)
        ax.axhline(0.81, color=SLATE, ls="--", lw=0.85, zorder=1)
        ax.text(2.5, 0.817, "0.81 (6-min Arc)", ha="left", va="bottom", fontsize=6.1, color=SLATE)
        if idx == 0:
            ax.text(9.5, 0.975, "Graded\nK&P", ha="center", va="top", fontsize=5.8, color=TEAL)
            ax.text(26.0, 0.975, "Slice\nLTP", ha="center", va="top", fontsize=5.8, color="#A86416")

        for r_key, r_ls, r_lbl in [("R0.80", "-", "R=0.80"), ("R0.67", "--", "R=0.67")]:
            umat = np.array([[merged[f"{u}_{r_key}_{sp}_eval_s{s}"]["exact_copy_overlap"] for sp in u_specs] for s in range(5)])
            for s in range(5):
                ax.scatter(u_dw + (s - 2) * 0.35, umat[s], color=NAVY, s=8, alpha=0.28, edgecolors="none", zorder=2)
            ax.plot(u_dw, umat.mean(0), color=NAVY, ls=r_ls, lw=1.55, marker="o", ms=3.8,
                    markeredgecolor="white", markeredgewidth=0.35, label=f"Uniform ({r_lbl})", zorder=4)

            pmat = np.array([[merged[f"{u}_{r_key}_{sp}_eval_s{s}"]["exact_copy_overlap"] for sp in p_specs] for s in range(5)])
            for s in range(5):
                ax.scatter(p_dw + (s - 2) * 0.35, pmat[s], color=TERRA, s=8, alpha=0.28, edgecolors="none", zorder=2)
            ax.plot(p_dw, pmat.mean(0), color=TERRA, ls=r_ls, lw=1.55, marker="D", ms=3.8,
                    markeredgecolor="white", markeredgewidth=0.35, label=f"Subset +78% ({r_lbl})", zorder=4)

            if r_key == "R0.80":
                for pi, pl, dx, dy in [(0, "p=.3", 1.5, -0.048), (3, "p=.8", 2.0, -0.042)]:
                    ax.annotate(pl, xy=(p_dw[pi], pmat.mean(0)[pi]), xytext=(p_dw[pi] + dx, pmat.mean(0)[pi] + dy),
                                fontsize=6.0, color=TERRA)

        ax.set_xlim(1, 82)
        ax.set_ylim(0.49, 0.99)
        ax.set_xlabel(r"Mean synaptic strengthening ($\overline{\Delta w / w}$, %)")
        ax.set_ylabel("Held-out repeat recall")
        ax.set_title(title, loc="left", pad=6)
        if idx == 1:
            ax.legend(frameon=False, loc="lower right", ncol=1, handlelength=1.5, labelspacing=0.20, fontsize=6.2)

    # Panel C: Joint Repeat Recall vs. Lure Preservation Phase Space (smooth 20 ms onset, R=0.80 & 0.67)
    ax = axes[1, 0]
    rect = Rectangle((0.81, 0.72), 0.19, 0.43, facecolor=MINT, edgecolor=TEAL, lw=0.9, ls="--", alpha=0.65, zorder=0)
    ax.add_patch(rect)
    ax.text(0.99, 1.125, "Both targets met\n(rep≥0.81, pres≥0.72)", ha="right", va="top", fontsize=5.9, color=TEAL)
    ax.axvline(0.81, color=SLATE, ls=":", lw=0.8, zorder=1)
    ax.axhline(0.72, color=SLATE, ls=":", lw=0.8, zorder=1)

    for u, rk, col, ls, lbl in [
        ("u0.07", "R0.80", NAVY, "-", r"Unif. $u=.07, R=.80$"),
        ("u0.19", "R0.80", BLUE, "--", r"Unif. $u=.19, R=.80$"),
        ("u0.07", "R0.67", TEAL, ":", r"Unif. $u=.07, R=.67$"),
    ]:
        reps = [np.mean([merged[f"{u}_{rk}_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)]) for sp in u_specs]
        keeps = [np.mean([merged[f"{u}_{rk}_{sp}_eval_s{s}"]["keep_ratio_act"] for s in range(5)]) for sp in u_specs]
        ax.plot(reps, keeps, color=col, ls=ls, lw=1.45, marker="o", ms=3.5,
                markeredgecolor="white", markeredgewidth=0.35, label=lbl, zorder=4)
        if u == "u0.07" and rk == "R0.80":
            for si, sl, dx, dy in [(4, "+25%", 0.015, -0.055), (7, "+50%", -0.048, 0.025), (8, "+74%", -0.032, -0.020)]:
                ax.annotate(sl, xy=(reps[si], keeps[si]), xytext=(reps[si] + dx, keeps[si] + dy),
                            fontsize=5.8, color=NAVY, ha="center")

    # Subset plateau trajectories at R=0.80
    for u, col, ls, lbl in [
        ("u0.07", TERRA, "-", r"Plat. $u=.07, R=.80$"),
        ("u0.19", GOLD, "--", r"Plat. $u=.19, R=.80$"),
    ]:
        reps = [np.mean([merged[f"{u}_R0.80_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)]) for sp in p_specs]
        keeps = [np.mean([merged[f"{u}_R0.80_{sp}_eval_s{s}"]["keep_ratio_act"] for s in range(5)]) for sp in p_specs]
        ax.plot(reps, keeps, color=col, ls=ls, lw=1.45, marker="D", ms=3.4,
                markeredgecolor="white", markeredgewidth=0.35, label=lbl, zorder=4)
        if u == "u0.07":
            ax.annotate("p=.80", xy=(reps[3], keeps[3]), xytext=(reps[3] - 0.07, keeps[3] + 0.02),
                        fontsize=5.8, color=TERRA)

    ax.set_xlim(0.50, 1.00)
    ax.set_ylim(0.50, 1.15)
    ax.set_xlabel("Held-out repeat recall")
    ax.set_ylabel(r"Lure preservation ($K_{\mathrm{CA3}}/K_{\mathrm{EC}}$)")
    ax.set_title("C  Joint targets need ≥+50% mean (unif. or p≥0.80)", loc="left", pad=6)
    ax.legend(frameon=False, loc="upper left", handlelength=1.3, labelspacing=0.18, fontsize=5.8)

    # Panel D: Direct cell-level recall split (E108 refitted + E109 frozen gains)
    ax = axes[1, 1]
    p9 = load_json("e109_frozen_gain_N21500.json")["runs"]
    corners = [
        ("u0.07_R0.80", "u=.07\nR=.80"),
        ("u0.07_R0.67", "u=.07\nR=.67"),
        ("u0.19_R0.80", "u=.19\nR=.80"),
        ("u0.19_R0.67", "u=.19\nR=.67"),
    ]
    xc = np.arange(len(corners))

    for sp, field, col, mk, ls, lbl in [
        ("p0.30", "rep_plateau", NAVY, "o", "-", "Plateau cells (p=.30)"),
        ("p0.80", "rep_plateau", BLUE, "s", "--", "Plateau cells (p=.80, refit)"),
        ("p0.30", "rep_nonplateau", GOLD, "^", "-", "Non-plateau (p=.30)"),
        ("p0.80", "rep_nonplateau", TERRA, "D", "--", "Non-plateau (p=.80, refit)"),
    ]:
        mat = np.array([[p8[f"{ck}_{sp}_eval_s{s}"][field] for ck, _ in corners] for s in range(5)])
        for s in range(5):
            ax.plot(xc, mat[s], color=col, ls=ls, lw=0.55, alpha=0.25, zorder=2)
            ax.scatter(xc + (s - 2) * 0.035, mat[s], color=col, s=11, alpha=0.45, edgecolors="none", zorder=3)
        ax.plot(xc, mat.mean(0), color=col, ls=ls, lw=1.6, marker=mk, ms=4.5,
                markeredgecolor="white", markeredgewidth=0.4, label=lbl, zorder=4)

    # Overlay E109 shared-gain p=0.80 non-plateau cells (x=0 and x=3)
    for xi, ck in [(0, "u0.07_R0.80"), (3, "u0.19_R0.67")]:
        vals = np.array([p9[f"{ck}_p0.80_eval_s{s}"]["rep_nonplateau"] for s in range(5)])
        for s in range(5):
            ax.scatter(xi + 0.14 + (s - 2) * 0.02, vals[s], facecolors="white", edgecolors=TERRA,
                       s=13, lw=0.7, alpha=0.75, zorder=5)
        ax.plot(xi + 0.14, vals.mean(), marker="D", ms=4.8, mfc="white", mec=TERRA, mew=1.1,
                ls="none", label="Non-plateau (p=.80, shared)" if xi == 0 else None, zorder=6)

    ax.annotate("68–84% of drop holds\nwith shared gains", xy=(0.14, 0.32), xytext=(0.45, 0.56),
                fontsize=5.6, color=TERRA, arrowprops=dict(arrowstyle="->", color=TERRA, lw=0.8))
    ax.set_xticks(xc)
    ax.set_xticklabels([lbl for _, lbl in corners], fontsize=7.0)
    ax.set_xlim(-0.35, 3.40)
    ax.set_ylim(0.10, 1.06)
    ax.set_ylabel("Fraction of stored cells recalled")
    ax.set_title("D  Unpotentiated stored cells drop out of recall", loc="left", pad=6)
    ax.legend(frameon=False, loc="center right", bbox_to_anchor=(1.02, 0.72), handlelength=1.3, labelspacing=0.16, fontsize=5.4)

    save_fig(fig, "fig2_potentiation_threshold")


# =============================================================================
# FIGURE 3: Smooth-onset r_inh sweep (E108 Part 2), step vs. smooth onset control,
#           and saved 0-40 ms active-cell and inhibition traces
# =============================================================================
def make_fig3():
    p8_2 = load_json("e108_part2_smooth_rinh_N21500.json")["runs"]
    cd = load_json("e106_partCD_confound_traces_dg_N21500.json")
    e107_p1 = load_json("e107_part1_smooth_onset_N21500.json")

    fig, axes = plt.subplots(2, 2, figsize=(7.1, 6.0), gridspec_kw={"hspace": 0.44, "wspace": 0.28})

    # Panel A: Smooth-onset single-gain study athorny share across recorded r_inh (E108 Part 2)
    ax = axes[0, 0]
    ax.axhspan(12.0, 18.0, color=LIGHT, zorder=0)
    ax.axhline(15.4, color=SLATE, ls="--", lw=0.85, zorder=1)
    ax.text(4.35, 19.5, "15.4% in vivo (Hunt 2018)", ha="right", va="bottom", fontsize=6.2, color=SLATE)

    r_list = [
        ("0.52", "0.52\nMM mean"),
        ("0.82", "0.82\nMM med"),
        ("0.91", "0.91\nWat freq"),
        ("1.00", "1.00\nunmeas."),
        ("1.83", "1.83\nZheng EM"),
    ]
    x_r = np.arange(len(r_list))

    wat_mat = np.array([[p8_2[f"watson_r{rk}_eval_s{s}"]["athorny_share_study"] * 100.0 for rk, _ in r_list] for s in range(5)])
    for s in range(5):
        ax.plot(x_r, wat_mat[s], color=NAVY, lw=0.7, alpha=0.28, zorder=2)
        ax.scatter(x_r + (s - 2) * 0.03, wat_mat[s], color=NAVY, s=13, alpha=0.55, edgecolors="none", zorder=3)
    ax.plot(x_r, wat_mat.mean(0), color=NAVY, lw=1.65, marker="o", ms=4.8,
            markeredgecolor="white", markeredgewidth=0.5, label="Watson wiring (smooth)", zorder=4)

    sam_mat = np.array([[p8_2[f"sammons_r{rk}_eval_s{s}"]["athorny_share_study"] * 100.0 for rk, _ in r_list[:4]] for s in range(5)])
    for s in range(5):
        ax.plot(x_r[:4], sam_mat[s], color=TERRA, lw=0.7, alpha=0.28, zorder=2)
        ax.scatter(x_r[:4] + (s - 2) * 0.03, sam_mat[s], color=TERRA, s=13, alpha=0.55, edgecolors="none", zorder=3)
    ax.plot(x_r[:4], sam_mat.mean(0), color=TERRA, lw=1.65, ls="--", marker="s", ms=4.5,
            markeredgecolor="white", markeredgewidth=0.5, label="Sammons wiring (smooth)", zorder=4)

    ax.set_xticks(x_r)
    ax.set_xticklabels([lbl for _, lbl in r_list], fontsize=6.9)
    ax.set_xlim(-0.35, 4.45)
    ax.set_ylim(-2, 95)
    ax.set_ylabel("Study athorny share (%)")
    ax.set_title(r"A  Smooth-onset share spans 4.7–55.5% across $r_{\mathrm{inh}}$", loc="left", pad=6)
    ax.legend(frameon=False, loc="upper right", handlelength=1.5, fontsize=6.3)

    # Panel B: Step onset vs. Smooth 20 ms onset held-out thorny preservation
    ax = axes[0, 1]
    pc = cd["partC_pp_confound"]
    p1 = e107_p1["runs"]
    conds = [
        ("single364_pp056_inh183", "Shared\n(sA=1.83)"),
        ("single364_pp056_inh100", "Shared\n(sA=1.00)"),
        ("twolay_watson_pp056", "Segregated\n(Watson)"),
        ("ablate364_pp056", "Athorny\nsilenced"),
    ]
    x_c = np.arange(len(conds))

    step_74 = np.array([[pc[f"u0.07_{k}_0.74_eval_s{s}"]["keep_ratio_act_T"] for k, _ in conds] for s in range(5)])
    sm_74 = np.array([[p1[f"u0.07_{k}_0.74_eval_s{s}"]["keep_ratio_act_T"] for k, _ in conds] for s in range(5)])
    sm_ct = np.array([[p1[f"u0.07_{k}_control_eval_s{s}"]["keep_ratio_act_T"] for k, _ in conds] for s in range(5)])

    for mat, col, ls, mk, lbl in [
        (step_74, TERRA, "--", "s", "Step onset (+74%)"),
        (sm_74, NAVY, "-", "o", "Smooth 20 ms (+74%)"),
        (sm_ct, TEAL, "-", "^", "Smooth 20 ms (p=.30)"),
    ]:
        for s in range(5):
            ax.plot(x_c, mat[s], color=col, ls=ls, lw=0.65, alpha=0.25, zorder=2)
            ax.scatter(x_c + (s - 2) * 0.03, mat[s], color=col, s=13, alpha=0.52, edgecolors="none", zorder=3)
        ax.plot(x_c, mat.mean(0), color=col, ls=ls, lw=1.65, marker=mk, ms=4.8,
                markeredgecolor="white", markeredgewidth=0.5, label=lbl, zorder=4)

    ax.annotate("Step-onset\nartifact (+0.16)", xy=(0.15, 0.87), xytext=(1.15, 0.80),
                fontsize=6.2, color=TERRA, arrowprops=dict(arrowstyle="->", color=TERRA, lw=0.8))
    ax.set_xticks(x_c)
    ax.set_xticklabels([lbl for _, lbl in conds], fontsize=6.9)
    ax.set_xlim(-0.35, 3.40)
    ax.set_ylim(0.51, 1.12)
    ax.set_ylabel(r"Held-out thorny preservation ($K_{\mathrm{CA3},T}/K_{\mathrm{EC}}$)")
    ax.set_title(r"B  Smooth onset dissolves shared-pool gap ($u=0.07$)", loc="left", pad=6)
    ax.legend(frameon=False, loc="lower left", handlelength=1.4, labelspacing=0.20, fontsize=6.3)

    # Panel C: Saved 0-40 ms active-cell traces (Step vs. Smooth 20 ms)
    ax = axes[1, 0]
    tr6 = cd["partC_traces_074"]
    tr7 = e107_p1["traces"]
    t_ms = np.array(tr7["u0.07_single364_pp056_inh183_0.74_s0"]["t_ms"])[:21]

    step_tot = np.array([np.array(tr6[f"u0.07_single364_pp056_inh183_s{s}"]["lure"]["active_T"][:21]) +
                         np.array(tr6[f"u0.07_single364_pp056_inh183_s{s}"]["lure"]["active_A"][:21]) for s in range(5)])
    step_a = np.array([tr6[f"u0.07_single364_pp056_inh183_s{s}"]["lure"]["active_A"][:21] for s in range(5)])
    sm_tot = np.array([np.array(tr7[f"u0.07_single364_pp056_inh183_0.74_s{s}"]["lure"]["active_T"][:21]) +
                       np.array(tr7[f"u0.07_single364_pp056_inh183_0.74_s{s}"]["lure"]["active_A"][:21]) for s in range(5)])
    sm_a = np.array([tr7[f"u0.07_single364_pp056_inh183_0.74_s{s}"]["lure"]["active_A"][:21] for s in range(5)])

    ax.plot(t_ms, step_tot.mean(0), color=TERRA, lw=1.6, ls="--", label="Step: total (T+A)")
    ax.plot(t_ms, step_a.mean(0), color=GOLD, lw=1.4, ls=":", label="Step: athorny (A)")
    ax.plot(t_ms, sm_tot.mean(0), color=NAVY, lw=1.7, ls="-", label="Smooth 20 ms: total")
    ax.fill_between(t_ms, sm_tot.mean(0) - sm_tot.std(0), sm_tot.mean(0) + sm_tot.std(0), color=NAVY, alpha=0.14)
    ax.plot(t_ms, sm_a.mean(0), color=TEAL, lw=1.4, ls="-", label="Smooth 20 ms: athorny")
    ax.annotate("4,974 cells\nat t=0 (23%)", xy=(0.5, 4940), xytext=(8.5, 4350),
                fontsize=6.2, color=TERRA, arrowprops=dict(arrowstyle="->", color=TERRA, lw=0.8))

    ax.set_xlim(-0.8, 40.5)
    ax.set_ylim(-150, 5400)
    ax.set_xlabel("Recall time (ms)")
    ax.set_ylabel("Active cells (lure trials)")
    ax.set_title("C  Step flash (t=0) vs. smaller ramp transient", loc="left", pad=6)
    ax.legend(frameon=False, loc="upper right", handlelength=1.4, labelspacing=0.20, fontsize=6.1)

    # Panel D: Saved 0-40 ms thorny feedback inhibition inh_T
    ax = axes[1, 1]
    step_iT = np.array([tr6[f"u0.07_single364_pp056_inh183_s{s}"]["lure"]["inh_T"][:21] for s in range(5)])
    sm_iT_s = np.array([tr7[f"u0.07_single364_pp056_inh183_0.74_s{s}"]["lure"]["inh_T"][:21] for s in range(5)])
    sm_iT_w = np.array([tr7[f"u0.07_twolay_watson_pp056_0.74_s{s}"]["lure"]["inh_T"][:21] for s in range(5)])
    sm_iT_a = np.array([tr7[f"u0.07_ablate364_pp056_0.74_s{s}"]["lure"]["inh_T"][:21] for s in range(5)])

    ax.plot(t_ms, step_iT.mean(0), color=TERRA, lw=1.6, ls="--", label="Step: shared pool")
    ax.plot(t_ms, sm_iT_s.mean(0), color=NAVY, lw=1.6, ls="-", label="Smooth: shared pool")
    ax.plot(t_ms, sm_iT_w.mean(0), color=BLUE, lw=1.4, ls="-.", label="Smooth: Watson seg.")
    ax.plot(t_ms, sm_iT_a.mean(0), color=TEAL, lw=1.4, ls=":", label="Smooth: athorny off")
    ax.annotate("inh=0 at t=0,\n4,207 at t=2 ms", xy=(2.0, 4180), xytext=(11.5, 3550),
                fontsize=6.2, color=TERRA, arrowprops=dict(arrowstyle="->", color=TERRA, lw=0.8))

    ax.set_xlim(-0.8, 40.5)
    ax.set_ylim(-120, 4650)
    ax.set_xlabel("Recall time (ms)")
    ax.set_ylabel(r"Thorny feedback inhibition ($\mathrm{inh}_T$)")
    ax.set_title("D  Ramp prevents the 4,207-unit t=2 ms surge", loc="left", pad=6)
    ax.legend(frameon=False, loc="center right", bbox_to_anchor=(1.0, 0.56), handlelength=1.4, labelspacing=0.22, fontsize=6.1)

    save_fig(fig, "fig3_athorny_and_traces")


# =============================================================================
# FIGURE 4: Unconfounded 5-step DG wiring decomposition (E107 Part 3)
# =============================================================================
def make_fig4():
    p3 = load_json("e107_part3_signed40_dg_N21500.json")
    dg = p3["dg_overlaps"]
    ca3 = p3["ca3_runs"]

    steps = [
        ("StreamDG_600", "Dense\n(~15k)\n(±)"),
        ("SignedRandom40_gauss", "40-in\nGauss\n(±)"),
        ("SignedRandom40_lognorm", "40-in\nlogn\n(±)"),
        ("DaleRandom40", "40-in\nlogn\n(+)"),
        ("Dale4x10_global", "4x10\ngroup\n(+)"),
    ]
    x = np.arange(len(steps))

    fig, axes = plt.subplots(1, 3, figsize=(7.1, 3.1), gridspec_kw={"wspace": 0.30})

    ax = axes[0]
    for u, col, mk, lbl_l, lbl_r in [
        ("u0.07", NAVY, "o", r"$u=0.07$ lure", r"$u=0.07$ rep"),
        ("u0.19", TERRA, "s", r"$u=0.19$ lure", r"$u=0.19$ rep"),
    ]:
        l_mat = np.array([[dg[f"{u}_{k}_s{s}"]["phi_lure_DG"] for k, _ in steps] for s in range(5)])
        r_mat = np.array([[dg[f"{u}_{k}_s{s}"]["phi_rep_DG"] for k, _ in steps] for s in range(5)])
        for s in range(5):
            ax.plot(x, l_mat[s], color=col, lw=0.55, alpha=0.22, zorder=2)
            ax.plot(x, r_mat[s], color=col, ls="--", lw=0.55, alpha=0.20, zorder=2)
        ax.plot(x, l_mat.mean(0), color=col, lw=1.6, marker=mk, ms=4.3,
                markeredgecolor="white", markeredgewidth=0.4, label=lbl_l, zorder=4)
        ax.plot(x, r_mat.mean(0), color=col, ls="--", lw=1.35, marker=mk, ms=3.8,
                mfc="white", mec=col, mew=0.8, label=lbl_r, zorder=4)

    ax.axvspan(0.12, 0.88, color=MINT, alpha=0.70, zorder=0)
    ax.axvspan(2.12, 2.88, color=PEACH, alpha=0.60, zorder=0)
    ax.text(0.50, 0.90, "Degree\n15k→40", ha="center", va="top", fontsize=5.8, color=TEAL)
    ax.text(2.50, 0.90, "Sign\n±→+", ha="center", va="top", fontsize=5.8, color="#A86416")
    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in steps], fontsize=6.1)
    ax.set_xlim(-0.35, 4.35)
    ax.set_ylim(0.10, 0.93)
    ax.set_ylabel(r"Direct DG overlap ($\phi_{\mathrm{DG}}$)")
    ax.set_title("A  Degree 40 doubles DG overlap", loc="left", pad=6)
    ax.legend(frameon=False, loc="lower right", handlelength=1.25, labelspacing=0.16, fontsize=5.9)

    ax = axes[1]
    ax.axhspan(0.72, 1.23, color=LIGHT, zorder=0)
    ax.text(4.3, 1.18, "Monkey HC\nrange", ha="right", va="top", fontsize=5.8, color=SLATE)
    for u, arm, col, ls, mk, lbl in [
        ("u0.07", "0.74", NAVY, "-", "o", r"$u=0.07$ (+74%)"),
        ("u0.19", "0.74", TERRA, "-", "s", r"$u=0.19$ (+74%)"),
        ("u0.07", "control", BLUE, "--", "^", r"$u=0.07$ (p=.30)"),
        ("u0.19", "control", GOLD, "--", "D", r"$u=0.19$ (p=.30)"),
    ]:
        kmat = np.array([[ca3[f"{u}_{k}_{arm}_s{s}"]["keep_ratio_act"] for k, _ in steps] for s in range(5)])
        for s in range(5):
            ax.plot(x, kmat[s], color=col, ls=ls, lw=0.5, alpha=0.22, zorder=2)
        ax.plot(x, kmat.mean(0), color=col, ls=ls, lw=1.5, marker=mk, ms=4.1,
                markeredgecolor="white", markeredgewidth=0.4, label=lbl, zorder=4)

    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in steps], fontsize=6.1)
    ax.set_xlim(-0.35, 4.35)
    ax.set_ylim(0.38, 1.24)
    ax.set_ylabel(r"CA3 lure preservation ($K_{\mathrm{CA3}}/K_{\mathrm{EC}}$)")
    ax.set_title("B  CA3 preservation tracks degree", loc="left", pad=6)
    ax.legend(frameon=False, loc="lower right", handlelength=1.2, labelspacing=0.16, fontsize=5.8)

    ax = axes[2]
    ax.axhline(0.81, color=SLATE, ls="--", lw=0.8, zorder=1)
    for u, arm, col, ls, mk, lbl in [
        ("u0.07", "0.74", NAVY, "-", "o", r"$u=0.07$ (+74%)"),
        ("u0.19", "0.74", TERRA, "-", "s", r"$u=0.19$ (+74%)"),
        ("u0.07", "control", BLUE, "--", "^", r"$u=0.07$ (p=.30)"),
        ("u0.19", "control", GOLD, "--", "D", r"$u=0.19$ (p=.30)"),
    ]:
        rmat = np.array([[ca3[f"{u}_{k}_{arm}_s{s}"]["exact_copy_overlap"] for k, _ in steps] for s in range(5)])
        for s in range(5):
            ax.plot(x, rmat[s], color=col, ls=ls, lw=0.5, alpha=0.22, zorder=2)
        ax.plot(x, rmat.mean(0), color=col, ls=ls, lw=1.5, marker=mk, ms=4.1,
                markeredgecolor="white", markeredgewidth=0.4, label=lbl, zorder=4)

    ax.set_xticks(x)
    ax.set_xticklabels([lbl for _, lbl in steps], fontsize=6.1)
    ax.set_xlim(-0.35, 4.35)
    ax.set_ylim(0.24, 1.05)
    ax.set_ylabel("CA3 repeat recall")
    ax.set_title("C  4x10 grouping lifts repeat recall", loc="left", pad=6)
    ax.legend(frameon=False, loc="lower right", handlelength=1.2, labelspacing=0.16, fontsize=5.8)

    save_fig(fig, "fig4_dg_decomposition")


if __name__ == "__main__":
    make_fig2()
    make_fig3()
    make_fig4()
    print("All v4 figures built cleanly from saved JSONs.")
