"""Build a compact 3-panel Nature/PLOS-style introductory primer figure:
A: Normal action potential (1-2 ms needle) vs. Dendritic plateau potential
B: What sparse-plateau theory expects vs. competitive CA3 reality (real 5-seed E108/E109 means)
C: Scientific significance — three plasticity regimes against both memory benchmarks (real 5-seed E107/E108 means)
"""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec

OUT_DIR = Path(__file__).resolve().parents[2] / "figures" / "paper"
OUT_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR = Path(__file__).resolve().parents[2] / "results"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 7.0,
    "axes.titlesize": 7.5,
    "axes.labelsize": 7.0,
    "xtick.labelsize": 6.3,
    "ytick.labelsize": 6.3,
    "legend.fontsize": 6.0,
    "axes.linewidth": 0.65,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
})

INK = "#1A1A1A"
NAVY = "#1B365D"
TEAL = "#21918C"
TERRA = "#B84A39"
OCHRE = "#C28228"
SLATE = "#606B7A"
PEACH = "#F9E6DF"
MINT = "#E6F4F1"

def clean_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(INK)
    ax.spines["bottom"].set_color(INK)
    ax.tick_params(colors=INK)

def main():
    # Load exact 5-seed means from committed JSONs (u=0.07, R=0.80, held-out eval0)
    e107 = json.loads((RES_DIR / "e107_part2_share_vs_strength_N21500.json").read_text())["runs"]
    e108 = json.loads((RES_DIR / "e108_part1_fillin_N21500.json").read_text())["runs"]
    e109 = json.loads((RES_DIR / "e109_frozen_gain_N21500.json").read_text())["runs"]

    def vals5(src, sp, key):
        return np.array([src[f"u0.07_R0.80_{sp}_eval_s{s}"][key] for s in range(5)], dtype=float)

    v_p30_pl = vals5(e108, "p0.30", "rep_plateau")
    v_p30_np = vals5(e108, "p0.30", "rep_nonplateau")
    v_p30_all = vals5(e108, "p0.30", "exact_copy_overlap")
    v_p30_keep = vals5(e108, "p0.30", "keep_ratio_act")

    v_p80_pl = vals5(e108, "p0.80", "rep_plateau")
    v_p80_np = vals5(e108, "p0.80", "rep_nonplateau")
    v_p80_np_sh = vals5(e109, "p0.80", "rep_nonplateau")
    v_p80_all = vals5(e108, "p0.80", "exact_copy_overlap")

    v_u25_all = vals5(e108, "u0.25", "exact_copy_overlap")
    v_u25_keep = vals5(e108, "u0.25", "keep_ratio_act")

    v_u50_all = vals5(e107, "u0.50", "exact_copy_overlap")
    v_u50_keep = vals5(e107, "u0.50", "keep_ratio_act")

    fig = plt.figure(figsize=(7.2, 2.75))
    gs = GridSpec(1, 3, figure=fig, left=0.07, right=0.985, top=0.86, bottom=0.19,
                  wspace=0.33, width_ratios=[1.12, 1.0, 1.02])

    # =========================================================================
    # PANEL A: Schematic Voltage Trace — Normal Spike vs. Dendritic Plateau
    # =========================================================================
    gs_a = GridSpecFromSubplotSpec(2, 1, subplot_spec=gs[0, 0], hspace=0.32)
    t = np.linspace(0, 120, 600)

    # Top: Normal spike (sharp 1-2 ms needle)
    ax_a1 = fig.add_subplot(gs_a[0, 0])
    v_spike = -70.0 + 88.0 * np.exp(-0.5 * ((t - 22.0) / 0.85) ** 2) - 5.0 * np.exp(-0.5 * ((t - 25.0) / 2.2) ** 2)
    ax_a1.plot(t, v_spike, color=NAVY, lw=1.25)
    clean_ax(ax_a1)
    ax_a1.set_xlim(0, 120)
    ax_a1.set_ylim(-80, 32)
    ax_a1.set_yticks([-70, 0])
    ax_a1.set_xticklabels([])
    ax_a1.set_ylabel("mV", labelpad=2)
    ax_a1.set_title("Plateaus drive stronger LTP than spikes", loc="left", pad=7, fontsize=7.3)
    ax_a1.text(29, 12, "Normal spike (1–2 ms)", fontsize=6.1, fontweight="bold", color=NAVY, va="center")
    ax_a1.text(29, -24, "Modest plasticity (+1–2%/spike;\n7.85% of active pairs in model)", fontsize=5.6, color=SLATE, va="center")

    # Bottom: Dendritic plateau potential (flat 30-100 ms high depolarization)
    ax_a2 = fig.add_subplot(gs_a[1, 0])
    # Smooth rise at 20 ms, flat top from 22 to 76 ms (~54 ms plateau), decay back to -70 mV
    rise = 1.0 / (1.0 + np.exp(-(t - 20.0) / 1.1))
    fall = 1.0 / (1.0 + np.exp((t - 76.0) / 2.2))
    init_spk = 35.0 * np.exp(-0.5 * ((t - 21.5) / 1.0) ** 2)
    v_plat = -70.0 + 50.0 * (rise * fall) + init_spk
    ax_a2.axvspan(21, 76, color=PEACH, alpha=0.85, zorder=0)
    ax_a2.plot(t, v_plat, color=TERRA, lw=1.35, zorder=3)
    clean_ax(ax_a2)
    ax_a2.set_xlim(0, 120)
    ax_a2.set_ylim(-80, 32)
    ax_a2.set_xticks([0, 40, 80, 120])
    ax_a2.set_yticks([-70, -20])
    ax_a2.set_xlabel("Time (ms)", labelpad=2.5)
    ax_a2.set_ylabel("mV", labelpad=2)
    ax_a2.annotate("", xy=(21, -8), xytext=(76, -8),
                   arrowprops=dict(arrowstyle="<->", color=TERRA, lw=0.75))
    ax_a2.text(48.5, 6, "Dendritic voltage plateau", fontsize=5.8, fontweight="bold",
               color=TERRA, ha="center", va="bottom")
    ax_a2.text(48.5, -47, "One-shot LTP (CA1: Bittner 2017)\nModel assumes +78% (23–30% place cells)", fontsize=4.65,
               color=INK, ha="center", va="center",
               bbox=dict(facecolor="#FFFFFF", alpha=0.82, edgecolor="none", pad=1.2), zorder=4)

    # =========================================================================
    # PANEL B: Competitive CA3 Reality (Paired n=5 networks, E108 + E109, u=0.07 R=0.80)
    # =========================================================================
    ax_b = fig.add_subplot(gs[0, 1])
    x = np.array([0.0, 1.0])
    off_pl, off_np, off_all, off_sh = -0.18, -0.02, 0.18, 0.07

    for v0, v1, dx0, dx1, col, mk, ls, lbl in [
        (v_p30_pl, v_p80_pl, off_pl, off_pl, TEAL, "o", "-", "Plateau cells"),
        (v_p30_all, v_p80_all, off_all, off_all, NAVY, "s", "-", "Full ensemble"),
        (v_p30_np, v_p80_np, off_np, off_np, TERRA, "^", "-", "Non-plat. (refit)"),
    ]:
        for s in range(5):
            jit = (s - 2) * 0.015
            ax_b.plot([0.0 + dx0 + jit, 1.0 + dx1 + jit], [v0[s], v1[s]],
                      color=col, ls=ls, lw=0.55, alpha=0.28, zorder=2)
            ax_b.scatter([0.0 + dx0 + jit, 1.0 + dx1 + jit], [v0[s], v1[s]],
                         color=col, s=10, alpha=0.50, edgecolors="none", zorder=3)
        ax_b.plot([0.0 + dx0, 1.0 + dx1], [v0.mean(), v1.mean()],
                  color=col, ls=ls, lw=1.35, marker=mk, ms=4.2,
                  markeredgecolor="#FFFFFF", markeredgewidth=0.45, label=lbl, zorder=5)

    # Paired shared-gain non-plateau points at p=0.80 connected from p=0.30
    for s in range(5):
        jit = (s - 2) * 0.015
        ax_b.plot([0.0 + off_np + jit, 1.0 + off_sh + jit], [v_p30_np[s], v_p80_np_sh[s]],
                  color=TERRA, ls="--", lw=0.45, alpha=0.24, zorder=2)
        ax_b.scatter([1.0 + off_sh + jit], [v_p80_np_sh[s]], marker="D", s=10,
                     facecolor="#FFFFFF", edgecolor=TERRA, linewidth=0.65, alpha=0.75, zorder=4)
    ax_b.scatter([1.0 + off_sh], [v_p80_np_sh.mean()], marker="D", s=22, facecolor="#FFFFFF",
                 edgecolor=TERRA, linewidth=1.05, zorder=6, label="Non-plat. (shared)")

    ax_b.axhline(0.81, color=SLATE, ls="--", lw=0.75, zorder=1)
    ax_b.text(-0.33, 0.825, "0.81 target", fontsize=5.3, color=SLATE, ha="left", va="bottom")

    ax_b.text(0.0 + off_pl, v_p30_pl.mean() + 0.035, f"{v_p30_pl.mean():.2f}", ha="center", va="bottom", fontsize=5.3, color=TEAL)
    ax_b.text(1.0 + off_pl - 0.02, v_p80_pl.mean() + 0.035, f"{v_p80_pl.mean():.2f}", ha="center", va="bottom", fontsize=5.3, color=TEAL)
    ax_b.text(0.0 + off_all + 0.02, v_p30_all.mean() + 0.035, f"{v_p30_all.mean():.2f}", ha="center", va="bottom", fontsize=5.3, color=NAVY)
    ax_b.text(1.0 + off_all + 0.02, v_p80_all.mean() + 0.035, f"{v_p80_all.mean():.2f}", ha="center", va="bottom", fontsize=5.3, color=NAVY)
    ax_b.text(0.0 + off_np, v_p30_np.mean() - 0.055, f"{v_p30_np.mean():.2f}", ha="center", va="top", fontsize=5.3, color=TERRA)
    ax_b.text(1.0 + off_np - 0.03, v_p80_np.mean() - 0.055, f"{v_p80_np.mean():.2f}", ha="center", va="top", fontsize=5.3, fontweight="bold", color=TERRA)
    ax_b.text(1.0 + off_sh + 0.05, v_p80_np_sh.mean() + 0.03, f"{v_p80_np_sh.mean():.2f}", fontsize=5.2, color=TERRA, ha="left", va="bottom")

    clean_ax(ax_b)
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(["p = 0.30\n(top of 23–30%)", "p = 0.80\n(2.7–3.5× range)"])
    ax_b.set_xlim(-0.36, 1.38)
    ax_b.set_ylim(0.05, 1.34)
    ax_b.set_yticks([0.25, 0.50, 0.75, 1.0])
    ax_b.set_ylabel("Fraction recalled (n = 5 networks)", labelpad=2.5)
    ax_b.set_title("Competitive inhibition suppresses rest", loc="left", pad=7, fontsize=7.3)
    ax_b.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.50, 1.02),
                ncol=2, handlelength=0.9, columnspacing=0.65, labelspacing=0.20, fontsize=5.1)

    # =========================================================================
    # PANEL C: Scientific Significance — Three Regimes vs. Both Benchmarks (n=5 dots)
    # =========================================================================
    ax_c = fig.add_subplot(gs[0, 2])
    xc = np.array([0.0, 1.0, 2.0])
    dx_c = 0.14
    rep_sets = [v_p30_all, v_u25_all, v_u50_all]
    pre_sets = [v_p30_keep, v_u25_keep, v_u50_keep]

    ax_c.axhline(0.81, color=NAVY, ls="--", lw=0.7, alpha=0.75, zorder=1)
    ax_c.axhline(0.72, color=TEAL, ls=":", lw=0.85, alpha=0.85, zorder=1)

    for i in range(3):
        rv, pv = rep_sets[i], pre_sets[i]
        for s in range(5):
            jit = (s - 2) * 0.020
            ax_c.plot([xc[i] - dx_c + jit, xc[i] + dx_c + jit], [rv[s], pv[s]],
                      color=SLATE, lw=0.45, alpha=0.25, zorder=2)
            ax_c.scatter([xc[i] - dx_c + jit], [rv[s]], color=NAVY, s=10, alpha=0.50, edgecolors="none", zorder=3)
            ax_c.scatter([xc[i] + dx_c + jit], [pv[s]], color=TEAL, s=10, alpha=0.50, edgecolors="none", zorder=3)
        ax_c.scatter([xc[i] - dx_c], [rv.mean()], color=NAVY, marker="o", s=26,
                     edgecolor="#FFFFFF", linewidth=0.5, zorder=5,
                     label="Repeat recall (≥0.81)" if i == 0 else None)
        ax_c.scatter([xc[i] + dx_c], [pv.mean()], color=TEAL, marker="s", s=24,
                     edgecolor="#FFFFFF", linewidth=0.5, zorder=5,
                     label="Lure pres. (≥0.72)" if i == 0 else None)
        if i == 0:
            ax_c.text(xc[i] - dx_c - 0.02, rv.min() - 0.022, f"{rv.mean():.2f}",
                      ha="center", va="top", fontsize=5.3, color=NAVY)
            ax_c.text(xc[i] + dx_c + 0.09, pv.mean() + 0.012, f"{pv.mean():.2f}",
                      ha="left", va="center", fontsize=5.3, color=TEAL)
        elif i == 1:
            ax_c.text(xc[i] - dx_c - 0.02, rv.max() + 0.024, f"{rv.mean():.2f}",
                      ha="center", va="bottom", fontsize=5.3, color=NAVY)
            ax_c.text(xc[i] + dx_c + 0.02, pv.min() - 0.024, f"{pv.mean():.2f}",
                      ha="center", va="top", fontsize=5.3, color=TEAL)
        else:
            ax_c.text(xc[i] - dx_c - 0.02, rv.max() + 0.024, f"{rv.mean():.2f}",
                      ha="center", va="bottom", fontsize=5.3, color=NAVY)
            ax_c.text(xc[i] + dx_c + 0.02, pv.max() + 0.024, f"{pv.mean():.2f}",
                      ha="center", va="bottom", fontsize=5.3, color=TEAL)

    # Mark the single passing regime cleanly
    ax_c.annotate("Meets both", xy=(2.0, 1.01), xytext=(1.60, 1.17),
                  fontsize=5.5, fontweight="bold", color=NAVY,
                  arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.65))

    clean_ax(ax_c)
    ax_c.set_xticks(xc)
    ax_c.set_xticklabels(["Sparse\nplateaus\n(p=.30)", "Adult slice\nuniform\n(+25%)", "Broad\nstrong\n(+50%)"])
    ax_c.set_xlim(-0.42, 2.42)
    ax_c.set_ylim(0.42, 1.34)
    ax_c.set_yticks([0.50, 0.75, 1.0, 1.25])
    ax_c.set_ylabel("Held-out score (n = 5 networks)", labelpad=2.5)
    ax_c.set_title("Neither sparse nor slice meets both", loc="left", pad=7, fontsize=7.3)
    ax_c.legend(frameon=False, loc="upper left", bbox_to_anchor=(-0.02, 1.02),
                handlelength=1.0, labelspacing=0.20, fontsize=5.3)

    # Bold panel letters A, B, C
    fig.text(0.012, 0.945, "A", fontsize=10, fontweight="bold", color=INK)
    fig.text(0.365, 0.945, "B", fontsize=10, fontweight="bold", color=INK)
    fig.text(0.675, 0.945, "C", fontsize=10, fontweight="bold", color=INK)

    fig.savefig(OUT_DIR / "fig_plateau_primer.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / "fig_plateau_primer.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_plateau_primer.pdf & .png")

if __name__ == "__main__":
    main()
