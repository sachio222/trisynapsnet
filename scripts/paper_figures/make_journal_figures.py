"""Publication-grade journal figures (Nature Neuroscience / PLOS Computational Biology / eLife style)
built directly from raw simulation outputs (seed0_raw_dynamics.npz) and committed 5-seed
JSON result files (e106-e109, commit c2b7262).

Produces:
  - fig_plos_raw_dynamics.pdf / .png
  - fig_plos_phase_atlas.pdf  / .png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec
from matplotlib.patches import Rectangle
import numpy as np

OUT_DIR = Path(__file__).resolve().parents[2] / "figures" / "paper"
OUT_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR = Path(__file__).resolve().parents[2] / "results"
NPZ_PATH = RES_DIR / "fig4_seed0_raw_dynamics.npz"
if not NPZ_PATH.exists():
    NPZ_PATH = OUT_DIR / "seed0_raw_dynamics.npz"

# Restrained publication palette (paired with viridis for continuous data)
NAVY = "#1B365D"
TEAL = "#21918C"
TERRA = "#B84A39"
SLATE = "#555555"
INDIGO = "#3B528B"
OCHRE = "#C28B2C"
DARK = "#1A1A1A"
GRID_GRAY = "#E6E8EB"
WIN_SHADE = "#F1F3F6"

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.facecolor": "#FFFFFF",
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "mathtext.fontset": "dejavusans",
    "font.size": 7.5,
    "axes.titlesize": 7.6,
    "axes.titleweight": "normal",
    "axes.labelsize": 7.2,
    "axes.labelcolor": DARK,
    "text.color": DARK,
    "xtick.labelsize": 6.4,
    "ytick.labelsize": 6.4,
    "xtick.color": "#222222",
    "ytick.color": "#222222",
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.pad": 2.0,
    "ytick.major.pad": 2.0,
    "axes.edgecolor": DARK,
    "axes.linewidth": 0.65,
    "legend.fontsize": 6.0,
    "legend.frameon": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def style_line_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.65)
    ax.spines["bottom"].set_linewidth(0.65)


def style_img_ax(ax):
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_linewidth(0.55)
        sp.set_edgecolor("#333333")


def sort_subset_raster(r_trial, n_stored, pmask_stored):
    """Order rows: Plateau stored (by readout rate desc), Non-plateau stored (by readout rate desc),
    then 100 non-stored thorny cells (by overall rate desc)."""
    r_st = r_trial[:, :n_stored]
    r_ns = r_trial[:, n_stored:]
    readout_mean = r_st[47:, :].mean(axis=0)
    early_mean = r_st[5:25, :].mean(axis=0)
    score = readout_mean + 0.05 * early_mean

    plat_idx = np.where(pmask_stored)[0]
    nonplat_idx = np.where(~pmask_stored)[0]
    plat_ord = plat_idx[np.argsort(-score[plat_idx])]
    nonplat_ord = nonplat_idx[np.argsort(-score[nonplat_idx])]
    ns_ord = np.argsort(-r_ns.mean(axis=0))

    mat = np.concatenate([r_st[:, plat_ord], r_st[:, nonplat_ord], r_ns[:, ns_ord]], axis=1).T
    return mat, len(plat_ord), n_stored


def sort_uniform_raster(r_trial, n_stored, order_stored=None, order_ns=None):
    """Order rows: stored cells (by readout rate desc), then 100 non-stored thorny cells."""
    r_st = r_trial[:, :n_stored]
    r_ns = r_trial[:, n_stored:]
    if order_stored is None:
        score = r_st[47:, :].mean(axis=0) + 0.05 * r_st[5:25, :].mean(axis=0)
        order_stored = np.argsort(-score)
    if order_ns is None:
        order_ns = np.argsort(-r_ns.mean(axis=0))
    mat = np.concatenate([r_st[:, order_stored], r_ns[:, order_ns]], axis=1).T
    return mat, order_stored, order_ns


def ecdf_xy(vals):
    x = np.sort(vals)
    y = np.arange(1, len(x) + 1) / float(len(x))
    return np.concatenate([[0.0], x]), np.concatenate([[0.0], y])


# =============================================================================
# JOURNAL FIGURE 1: Raw Single-Neuron Spatiotemporal Dynamics
# =============================================================================
def make_figure1():
    d = np.load(NPZ_PATH)
    t = d["t_ms"]
    n_stored = int(d["n_stored"])
    pm30 = d["pmask_p030_stored"].astype(bool)
    pm80 = d["pmask_p080_stored"].astype(bool)

    fig = plt.figure(figsize=(7.2, 6.4))
    outer = GridSpec(
        2, 2, figure=fig,
        left=0.075, right=0.965, top=0.945, bottom=0.075,
        hspace=0.35, wspace=0.30,
        height_ratios=[1.08, 1.0],
        width_ratios=[1.12, 1.0],
    )

    VMIN, VMAX = 0.0, 60.0

    # -------------------------------------------------------------------------
    # PANEL A (Top-Left): Single-trial rasters p=0.30 vs p=0.80 + I_PV,T + active frac
    # -------------------------------------------------------------------------
    gs_a = GridSpecFromSubplotSpec(
        3, 3, subplot_spec=outer[0, 0],
        height_ratios=[2.35, 0.95, 1.05],
        width_ratios=[1.0, 1.0, 0.07],
        hspace=0.12, wspace=0.19,
    )

    mat30, n_plat30, _ = sort_subset_raster(d["p030_r_t"][0], n_stored, pm30)
    mat80, n_plat80, _ = sort_subset_raster(d["p080_r_t"][0], n_stored, pm80)

    im_ref = None
    for ci, (tag, mat, n_plat, title) in enumerate([
        ("p030", mat30, n_plat30, "30% plateaus: mild drop"),
        ("p080", mat80, n_plat80, "80% plateaus: sharp drop"),
    ]):
        # Row 0: Raster
        ax_r = fig.add_subplot(gs_a[0, ci])
        im = ax_r.imshow(
            mat, aspect="auto", interpolation="nearest", cmap="viridis",
            vmin=VMIN, vmax=VMAX, extent=[0, 150, mat.shape[0], 0],
        )
        im_ref = im
        style_img_ax(ax_r)
        ax_r.axhline(n_plat, color="#FFFFFF", lw=0.75)
        ax_r.axhline(n_stored, color="#FFFFFF", lw=0.75)
        ax_r.axvline(20, color="#FFFFFF", lw=0.55, ls="--", alpha=0.75)
        ax_r.axvline(94, color="#FFFFFF", lw=0.55, ls="--", alpha=0.75)
        ax_r.set_title(title, loc="left", pad=3.5, fontsize=7.0)
        ax_r.set_xticks([0, 50, 100, 150])
        ax_r.set_xticklabels([])
        ax_r.set_yticks([0, 200, 400])
        if ci == 0:
            ax_r.set_ylabel("Neuron index", labelpad=2.5)
            ax_r.text(146, n_plat * 0.5, "Plat.", color="#111111", fontsize=5.5,
                      ha="right", va="center", fontweight="bold",
                      bbox=dict(facecolor="#FFFFFF", alpha=0.74, edgecolor="none", pad=0.7))
            ax_r.text(146, n_plat + (n_stored - n_plat) * 0.65, "Non-plat.", color="#FFFFFF",
                      fontsize=5.5, ha="right", va="center")
            ax_r.text(146, n_stored + 52, "Non-st.", color="#FFFFFF",
                      fontsize=5.5, ha="right", va="center")
        else:
            ax_r.set_yticklabels([])
            ax_r.text(146, n_plat * 0.5, "Plat.", color="#111111", fontsize=5.5,
                      ha="right", va="center", fontweight="bold",
                      bbox=dict(facecolor="#FFFFFF", alpha=0.74, edgecolor="none", pad=0.7))
            ax_r.text(146, n_plat + (n_stored - n_plat) * 0.55, "Non-plat.", color="#FFFFFF",
                      fontsize=5.5, ha="right", va="center")

        # Row 1: I_PV,T(t)
        ax_i = fig.add_subplot(gs_a[1, ci])
        style_line_ax(ax_i)
        ax_i.axvspan(94, 150, color=WIN_SHADE, zorder=0)
        ax_i.axvline(20, color="#BBBBBB", lw=0.55, ls="--", zorder=1)
        ax_i.axvline(94, color="#BBBBBB", lw=0.55, ls="--", zorder=1)
        inh_k = d[f"{tag}_inh_T"][0] / 1000.0
        ax_i.plot(t, inh_k, color=NAVY, lw=1.15, zorder=3)
        ax_i.set_xlim(0, 150)
        ax_i.set_ylim(0, 2.05)
        ax_i.set_xticks([0, 50, 100, 150])
        ax_i.set_xticklabels([])
        ax_i.set_yticks([0, 1, 2])
        if ci == 0:
            ax_i.set_ylabel(r"$I_{\mathrm{PV,T}}$ ($\times 10^3$)", labelpad=3)
        else:
            ax_i.set_yticklabels([])

        # Row 2: Active fraction (plateau vs non-plateau)
        ax_f = fig.add_subplot(gs_a[2, ci])
        style_line_ax(ax_f)
        ax_f.axvspan(94, 150, color=WIN_SHADE, zorder=0)
        ax_f.axvline(20, color="#BBBBBB", lw=0.55, ls="--", zorder=1)
        ax_f.axvline(94, color="#BBBBBB", lw=0.55, ls="--", zorder=1)
        ax_f.plot(t, d[f"{tag}_active_plat"][0], color=TEAL, lw=1.15, label="Plateau", zorder=3)
        ax_f.plot(t, d[f"{tag}_active_nonplat"][0], color=TERRA, lw=1.15, label="Non-plat.", zorder=3)
        ax_f.set_xlim(0, 150)
        ax_f.set_ylim(0, 1.08)
        ax_f.set_xticks([0, 50, 100, 150])
        ax_f.set_yticks([0.0, 0.5, 1.0])
        ax_f.set_xlabel("Time (ms)", labelpad=2)
        if ci == 0:
            ax_f.set_ylabel("Active ($r > 0$)", labelpad=3)
            ax_f.legend(loc="lower right", handlelength=1.05, labelspacing=0.14,
                        borderpad=0.1, borderaxespad=0.25, fontsize=5.7)
        else:
            ax_f.set_yticklabels([])
            end_np = float(d["p080_active_nonplat"][0, -1])
            ax_f.text(146, end_np - 0.06, f"{end_np:.2f}", color=TERRA,
                      fontsize=5.8, ha="right", va="top")

    cax_a = fig.add_subplot(gs_a[0, 2])
    cb_a = fig.colorbar(im_ref, cax=cax_a, extend="max")
    cb_a.set_label("Rate (Hz)", fontsize=6.4, labelpad=2.0)
    cb_a.set_ticks([0, 20, 40, 60])
    cb_a.ax.tick_params(labelsize=5.9, length=2.0, width=0.5, pad=1.5)
    cb_a.outline.set_linewidth(0.5)

    # -------------------------------------------------------------------------
    # PANEL B (Top-Right): Single-cell 94-150 ms firing-rate ECDFs (n = 408)
    # -------------------------------------------------------------------------
    gs_b = GridSpecFromSubplotSpec(
        2, 1, subplot_spec=outer[0, 1],
        height_ratios=[0.22, 1.0],
        hspace=0.04,
    )
    ax_b_leg = fig.add_subplot(gs_b[0, 0])
    ax_b_leg.axis("off")
    ax_b = fig.add_subplot(gs_b[1, 0])
    style_line_ax(ax_b)
    ax_b.grid(axis="both", color=GRID_GRAY, lw=0.45, zorder=0)
    ax_b.axhline(0.5, color="#AAAAAA", lw=0.6, ls=":", zorder=1)

    ecdf_specs = [
        (f"$p = 0.80$ non-plat. ($n={int((~pm80).sum())}$)", d["p080_r_mean_stored"][0, ~pm80], TERRA, "-", 1.45),
        (f"$p = 0.30$ non-plat. ($n={int((~pm30).sum())}$)", d["p030_r_mean_stored"][0, ~pm30], OCHRE, "-", 1.25),
        (f"+25% uniform ($n={n_stored}$)", d["u025_r_mean_stored"][0], SLATE, "--", 1.20),
        (f"+50% uniform ($n={n_stored}$)", d["u050_r_mean_stored"][0], INDIGO, "-.", 1.25),
        (f"$p = 0.30$ plateau ($n={int(pm30.sum())}$)", d["p030_r_mean_stored"][0, pm30], TEAL, "-", 1.30),
        (f"$p = 0.80$ plateau ($n={int(pm80.sum())}$)", d["p080_r_mean_stored"][0, pm80], NAVY, "--", 1.25),
    ]

    handles, labels = [], []
    for lbl, vals, col, ls, lw in ecdf_specs:
        xs, ys = ecdf_xy(vals)
        line, = ax_b.plot(xs, ys, color=col, ls=ls, lw=lw, label=lbl, zorder=3)
        handles.append(line)
        labels.append(lbl)
        med = float(np.median(vals))
        ax_b.scatter([med], [0.5], color=col, edgecolor="#FFFFFF", linewidth=0.5,
                     s=20, zorder=5)

    # Clean non-overlapping annotations for zero-rate pileup in open whitespace
    z80 = 100.0 * float((d["p080_r_mean_stored"][0, ~pm80] == 0).mean())
    z30 = 100.0 * float((d["p030_r_mean_stored"][0, ~pm30] == 0).mean())
    ax_b.annotate(
        f"{z80:.0f}% at 0 Hz",
        xy=(0.4, z80 / 100.0), xytext=(8.0, 0.88),
        fontsize=6.0, color=TERRA,
        arrowprops=dict(arrowstyle="-", color=TERRA, lw=0.6),
    )
    ax_b.annotate(
        f"{z30:.0f}% at 0 Hz",
        xy=(0.4, z30 / 100.0), xytext=(8.0, 0.27),
        fontsize=6.0, color=OCHRE,
        arrowprops=dict(arrowstyle="-", color=OCHRE, lw=0.6),
    )

    ax_b.set_xlim(-1.5, 76.0)
    ax_b.set_ylim(-0.02, 1.03)
    ax_b.set_xticks([0, 20, 40, 60])
    ax_b.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax_b.set_xlabel("Mean firing rate, 94–150 ms (Hz)", labelpad=2.5)
    ax_b.set_ylabel("Empirical CDF (stored cells)", labelpad=3)

    ax_b_leg.set_title("Subset plateaus silence 31–61% of partners", loc="left", pad=3.5, fontsize=7.4)
    ax_b_leg.legend(
        handles, labels, loc="center left", bbox_to_anchor=(-0.03, 0.42),
        ncol=2, handlelength=1.35, columnspacing=0.9, labelspacing=0.22,
        fontsize=5.8, frameon=False,
    )

    # -------------------------------------------------------------------------
    # PANEL C (Bottom full-width): +25% vs +50% uniform across Repeat | Lure | Foil + phi(t)
    # -------------------------------------------------------------------------
    gs_c = GridSpecFromSubplotSpec(
        3, 4, subplot_spec=outer[1, :],
        height_ratios=[1.22, 1.22, 1.26],
        width_ratios=[1.0, 1.0, 1.0, 0.045],
        hspace=0.14, wspace=0.18,
    )

    _, ord_st_u, ord_ns_u = sort_uniform_raster(d["u050_r_t"][0], n_stored)

    trial_names = ["Repeat: both rules rebuild", "Lure: +25% overlap stalls", "Foil: near-zero overlap"]
    im_c = None
    for ti, tname in enumerate(trial_names):
        ax_u25 = fig.add_subplot(gs_c[0, ti])
        m25, _, _ = sort_uniform_raster(d["u025_r_t"][ti], n_stored, ord_st_u, ord_ns_u)
        im_c = ax_u25.imshow(
            m25, aspect="auto", interpolation="nearest", cmap="viridis",
            vmin=VMIN, vmax=VMAX, extent=[0, 150, m25.shape[0], 0],
        )
        style_img_ax(ax_u25)
        ax_u25.axhline(n_stored, color="#FFFFFF", lw=0.65)
        ax_u25.axvline(20, color="#FFFFFF", lw=0.5, ls="--", alpha=0.7)
        ax_u25.axvline(94, color="#FFFFFF", lw=0.5, ls="--", alpha=0.7)
        ax_u25.set_title(tname, loc="center", pad=3.0, fontsize=7.4)
        ax_u25.set_xticks([0, 75, 150])
        ax_u25.set_xticklabels([])
        ax_u25.set_yticks([0, n_stored])
        if ti == 0:
            ax_u25.set_ylabel("+25% unif.", labelpad=2, fontsize=6.7)
            ax_u25.set_yticklabels(["0", str(n_stored)], fontsize=5.9)
        else:
            ax_u25.set_yticklabels([])

        ax_u50 = fig.add_subplot(gs_c[1, ti])
        m50, _, _ = sort_uniform_raster(d["u050_r_t"][ti], n_stored, ord_st_u, ord_ns_u)
        ax_u50.imshow(
            m50, aspect="auto", interpolation="nearest", cmap="viridis",
            vmin=VMIN, vmax=VMAX, extent=[0, 150, m50.shape[0], 0],
        )
        style_img_ax(ax_u50)
        ax_u50.axhline(n_stored, color="#FFFFFF", lw=0.65)
        ax_u50.axvline(20, color="#FFFFFF", lw=0.5, ls="--", alpha=0.7)
        ax_u50.axvline(94, color="#FFFFFF", lw=0.5, ls="--", alpha=0.7)
        ax_u50.set_xticks([0, 75, 150])
        ax_u50.set_xticklabels([])
        ax_u50.set_yticks([0, n_stored])
        if ti == 0:
            ax_u50.set_ylabel("+50% unif.", labelpad=2, fontsize=6.7)
            ax_u50.set_yticklabels(["0", str(n_stored)], fontsize=5.9)
        else:
            ax_u50.set_yticklabels([])

        ax_phi = fig.add_subplot(gs_c[2, ti])
        style_line_ax(ax_phi)
        ax_phi.axvspan(94, 150, color=WIN_SHADE, zorder=0)
        ax_phi.axvline(20, color="#BBBBBB", lw=0.5, ls="--", zorder=1)
        ax_phi.axvline(94, color="#BBBBBB", lw=0.5, ls="--", zorder=1)
        ax_phi.plot(t, d["u025_phi_inst"][ti], color=TERRA, lw=1.1, ls="--", label="+25%", zorder=3)
        ax_phi.plot(t, d["u050_phi_inst"][ti], color=NAVY, lw=1.2, ls="-", label="+50%", zorder=4)
        ax_phi.set_xlim(0, 150)
        ax_phi.set_ylim(-0.03, 1.06)
        ax_phi.set_xticks([0, 75, 150])
        ax_phi.set_yticks([0.0, 0.5, 1.0])
        if ti == 1:
            ax_phi.set_xlabel("Time (ms)", labelpad=2)
            v50 = float(d["u050_phi_inst"][1, -1])
            v25 = float(d["u025_phi_inst"][1, -1])
            ax_phi.text(146, min(0.95, v50 + 0.07), f"{v50:.2f}", color=NAVY, fontsize=5.8, ha="right", va="bottom")
            ax_phi.text(146, max(0.05, v25 - 0.07), f"{v25:.2f}", color=TERRA, fontsize=5.8, ha="right", va="top")
        if ti == 0:
            ax_phi.set_ylabel(r"Overlap $\phi(t)$", labelpad=3)
            ax_phi.legend(loc="lower right", handlelength=1.05, labelspacing=0.12,
                          borderpad=0.05, borderaxespad=0.2, fontsize=5.7)
        else:
            ax_phi.set_yticklabels([])

    cax_c = fig.add_subplot(gs_c[0:2, 3])
    cb_c = fig.colorbar(im_c, cax=cax_c, extend="max")
    cb_c.set_label("Rate (Hz)", fontsize=6.3, labelpad=2.0)
    cb_c.set_ticks([0, 20, 40, 60])
    cb_c.ax.tick_params(labelsize=5.8, length=2.0, width=0.5, pad=1.5)
    cb_c.outline.set_linewidth(0.5)

    # Swiss-aligned figure-level panel letters (10 pt bold uppercase)
    fig.text(0.016, 0.968, "A", fontsize=10.0, fontweight="bold", color="#000000", va="top")
    fig.text(0.525, 0.968, "B", fontsize=10.0, fontweight="bold", color="#000000", va="top")
    fig.text(0.016, 0.468, "C", fontsize=10.0, fontweight="bold", color="#000000", va="top")

    fig.savefig(OUT_DIR / "fig_plos_raw_dynamics.pdf", dpi=300)
    fig.savefig(OUT_DIR / "fig_plos_raw_dynamics.png", dpi=300)
    plt.close(fig)
    print("Saved fig_plos_raw_dynamics.pdf & .png")


# =============================================================================
# JOURNAL FIGURE 2: Full 5-Seed Quantitative Phase-Space Atlas
# =============================================================================
def load_json(name):
    with open(RES_DIR / name) as f:
        return json.load(f)


def make_figure2():
    p7 = load_json("e107_part2_share_vs_strength_N21500.json")["runs"]
    p8 = load_json("e108_part1_fillin_N21500.json")["runs"]
    p9 = load_json("e109_frozen_gain_N21500.json")["runs"]
    p6a = load_json("e106_partA_threshold_N21500.json")["runs"]
    p6l64 = load_json("e106_partB_load64_N21500.json")["runs"]
    p6l256 = load_json("e106_partB_load256_N21500.json")["runs"]
    p6win = load_json("e106_partB_windows_N21500.json")["runs"]

    merged = dict(p7)
    merged.update({k: v for k, v in p8.items() if any(t in k for t in ("_p0.30_", "_u0.25_", "_u0.30_", "_p0.80_"))})

    specs = [
        "p0.30", "p0.50", "p0.70", "p0.80", "p0.90", "p1.00",
        "u0.05", "u0.10", "u0.15", "u0.20", "u0.25", "u0.30", "u0.35", "u0.50", "u0.74",
    ]
    row_labels = [
        "p = 0.30 (28%)", "p = 0.50 (42%)", "p = 0.70 (56%)",
        "p = 0.80 (64%)", "p = 0.90 (71%)", "p = 1.00 (78%)",
        "Unif. +5%", "Unif. +10%", "Unif. +15%", "Unif. +20%",
        "Unif. +25%", "Unif. +30%", "Unif. +35%", "Unif. +50%", "Unif. +74%",
    ]
    corners = [
        ("u0.07", "R0.80", "u=.07\nR=.80"),
        ("u0.07", "R0.67", "u=.07\nR=.67"),
        ("u0.19", "R0.80", "u=.19\nR=.80"),
        ("u0.19", "R0.67", "u=.19\nR=.67"),
    ]

    rep_mat = np.zeros((len(specs), len(corners)))
    pres_mat = np.zeros((len(specs), len(corners)))
    for ri, sp in enumerate(specs):
        for ci, (u, R, _) in enumerate(corners):
            rep_mat[ri, ci] = np.mean([merged[f"{u}_{R}_{sp}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)])
            pres_mat[ri, ci] = np.mean([merged[f"{u}_{R}_{sp}_eval_s{s}"]["keep_ratio_act"] for s in range(5)])

    fig = plt.figure(figsize=(7.2, 7.45))
    gs_top = GridSpec(
        1, 2, figure=fig,
        left=0.145, right=0.935, top=0.945, bottom=0.495,
        wspace=0.22,
        width_ratios=[1.0, 1.0],
    )
    gs_bot = GridSpec(
        1, 2, figure=fig,
        left=0.145, right=0.955, top=0.395, bottom=0.075,
        wspace=0.40,
        width_ratios=[0.96, 1.04],
    )

    # -------------------------------------------------------------------------
    # PANEL A (Top-Left): Held-out Repeat Recall heatmap (15 x 4)
    # -------------------------------------------------------------------------
    gs_a = GridSpecFromSubplotSpec(1, 2, subplot_spec=gs_top[0, 0], width_ratios=[1.0, 0.06], wspace=0.06)
    ax_a = fig.add_subplot(gs_a[0, 0])
    im_a = ax_a.imshow(rep_mat, aspect="auto", cmap="viridis", vmin=0.50, vmax=0.96, interpolation="nearest")
    style_img_ax(ax_a)
    ax_a.axhline(5.5, color="#FFFFFF", lw=2.0)

    for ri in range(len(specs)):
        for ci in range(len(corners)):
            v = rep_mat[ri, ci]
            txt_col = "#111111" if v >= 0.78 else "#FFFFFF"
            ax_a.text(ci, ri, f"{v:.3f}", ha="center", va="center", fontsize=5.55, color=txt_col)
            if v >= 0.81 - 1e-9:
                ax_a.add_patch(Rectangle((ci - 0.48, ri - 0.47), 0.96, 0.94,
                                         fill=False, edgecolor="#FFFFFF", lw=1.25, zorder=4))

    ax_a.set_xticks(range(len(corners)))
    ax_a.set_xticklabels([c[2] for c in corners], fontsize=6.2)
    ax_a.set_yticks(range(len(specs)))
    ax_a.set_yticklabels(row_labels, fontsize=6.15)
    ax_a.set_title(r"Repeat recall clears 0.81 at high LTP ($\geq\!0.81$ outlined)", loc="left", pad=4.5, fontsize=7.2)

    # Highlight 23-29% adult slice LTP rows via crisp terracotta y-tick label tint + thin left bar
    for idx_slice in [0, 10]:
        ax_a.get_yticklabels()[idx_slice].set_color(TERRA)
        ax_a.get_yticklabels()[idx_slice].set_fontweight("bold")

    ax_a.plot([-0.55, -0.55], [-0.42, 0.42], color=TERRA, lw=1.8, clip_on=False)
    ax_a.plot([-0.55, -0.55], [9.58, 10.42], color=TERRA, lw=1.8, clip_on=False)
    ax_a.text(
        -0.55, 16.05, "Red rows: 23–29% slice LTP band (p = 0.30, +25%)",
        color=TERRA, fontsize=5.7, ha="left", va="top", clip_on=False,
    )

    cax_a = fig.add_subplot(gs_a[0, 1])
    cb_a = fig.colorbar(im_a, cax=cax_a)
    cb_a.set_label("Repeat recall", fontsize=6.4, labelpad=2.5)
    cb_a.set_ticks([0.50, 0.65, 0.81, 0.95])
    cb_a.ax.tick_params(labelsize=5.9, length=2.0, width=0.5, pad=1.5)
    cb_a.outline.set_linewidth(0.5)

    # -------------------------------------------------------------------------
    # PANEL B (Top-Right): Held-out Lure Preservation heatmap (15 x 4, shared rows!)
    # -------------------------------------------------------------------------
    gs_b = GridSpecFromSubplotSpec(1, 2, subplot_spec=gs_top[0, 1], width_ratios=[1.0, 0.06], wspace=0.06)
    ax_b = fig.add_subplot(gs_b[0, 0])
    im_b = ax_b.imshow(pres_mat, aspect="auto", cmap="viridis", vmin=0.52, vmax=1.08, interpolation="nearest")
    style_img_ax(ax_b)
    ax_b.axhline(5.5, color="#FFFFFF", lw=2.0)

    for ri in range(len(specs)):
        for ci in range(len(corners)):
            v = pres_mat[ri, ci]
            r_v = rep_mat[ri, ci]
            txt_col = "#111111" if v >= 0.86 else "#FFFFFF"
            ax_b.text(ci, ri, f"{v:.3f}", ha="center", va="center", fontsize=5.55, color=txt_col)
            if (r_v >= 0.81 - 1e-9) and (0.72 - 1e-9 <= v <= 1.23 + 1e-9):
                ax_b.add_patch(Rectangle((ci - 0.48, ri - 0.47), 0.96, 0.94,
                                         fill=False, edgecolor="#FFFFFF", lw=1.35, zorder=4))

    ax_b.set_xticks(range(len(corners)))
    ax_b.set_xticklabels([c[2] for c in corners], fontsize=6.2)
    ax_b.set_yticks(range(len(specs)))
    ax_b.set_yticklabels([])  # Shared identical rows with Panel A!
    ax_b.tick_params(axis="y", length=0)
    ax_b.set_title(r"Joint pass needs $\geq\!+50\%$ mean LTP ($K_{\mathrm{CA3}}/K_{\mathrm{EC}}$)",
                   loc="left", pad=4.5, fontsize=7.2)

    # Matching terracotta left ticks marking the 23-29% slice LTP rows
    ax_b.plot([-0.56, -0.56], [-0.42, 0.42], color=TERRA, lw=1.8, clip_on=False)
    ax_b.plot([-0.56, -0.56], [9.58, 10.42], color=TERRA, lw=1.8, clip_on=False)
    ax_b.text(
        -0.56, 16.05, r"Outlined: recall $\geq 0.81$ and $K_{\mathrm{CA3}}/K_{\mathrm{EC}} \in [0.72, 1.23]$",
        color=SLATE, fontsize=5.8, ha="left", va="top", clip_on=False,
    )

    cax_b = fig.add_subplot(gs_b[0, 1])
    cb_b = fig.colorbar(im_b, cax=cax_b)
    cb_b.set_label(r"$K_{\mathrm{CA3}} / K_{\mathrm{EC}}$", fontsize=6.4, labelpad=2.5)
    cb_b.set_ticks([0.55, 0.72, 0.90, 1.05])
    cb_b.ax.tick_params(labelsize=5.9, length=2.0, width=0.5, pad=1.5)
    cb_b.outline.set_linewidth(0.5)

    # -------------------------------------------------------------------------
    # PANEL C (Bottom-Left): Load & Window invariance (e106, step onset, u=0.07)
    # -------------------------------------------------------------------------
    gs_c = GridSpecFromSubplotSpec(1, 2, subplot_spec=gs_bot[0, 0], width_ratios=[1.0, 0.06], wspace=0.06)
    ax_c = fig.add_subplot(gs_c[0, 0])

    arms = ["control", "0.20", "0.35", "0.50", "0.74", "1.00"]
    arm_labels = ["p=0.30", "+20%", "+35%", "+50%", "+74%", "+100%"]
    cond_rows = [
        ("R=.80, L=64", p6l64, "u0.07", "R0.80", "w150"),
        ("R=.80, L=128", p6a, "u0.07", "R0.80", "w150"),
        ("R=.80, L=256", p6l256, "u0.07", "R0.80", "w150"),
        ("R=.80, 100 ms", p6win, "u0.07", "R0.80", "w100"),
        ("R=.80, 200 ms", p6win, "u0.07", "R0.80", "w200"),
        ("R=.67, L=64", p6l64, "u0.07", "R0.67", "w150"),
        ("R=.67, L=128", p6a, "u0.07", "R0.67", "w150"),
        ("R=.67, L=256", p6l256, "u0.07", "R0.67", "w150"),
        ("R=.67, 100 ms", p6win, "u0.07", "R0.67", "w100"),
        ("R=.67, 200 ms", p6win, "u0.07", "R0.67", "w200"),
    ]
    c_mat = np.zeros((len(cond_rows), len(arms)))
    for ri, (_, src, u, R, w) in enumerate(cond_rows):
        for ci, arm in enumerate(arms):
            c_mat[ri, ci] = np.mean([src[f"{u}_{R}_{arm}_{w}_eval_s{s}"]["exact_copy_overlap"] for s in range(5)])

    im_c = ax_c.imshow(c_mat, aspect="auto", cmap="viridis", vmin=0.50, vmax=0.96, interpolation="nearest")
    style_img_ax(ax_c)
    ax_c.axhline(4.5, color="#FFFFFF", lw=1.8)
    ax_c.axvline(0.5, color="#FFFFFF", lw=1.4)

    for ri in range(len(cond_rows)):
        for ci in range(len(arms)):
            v = c_mat[ri, ci]
            txt_col = "#111111" if v >= 0.78 else "#FFFFFF"
            ax_c.text(ci, ri, f"{v:.3f}", ha="center", va="center", fontsize=5.15, color=txt_col)
            if v >= 0.81 - 1e-9:
                ax_c.add_patch(Rectangle((ci - 0.48, ri - 0.47), 0.96, 0.94,
                                         fill=False, edgecolor="#FFFFFF", lw=1.15, zorder=4))

    ax_c.set_xticks(range(len(arms)))
    ax_c.set_xticklabels(arm_labels, fontsize=6.0, rotation=24, ha="right")
    ax_c.set_yticks(range(len(cond_rows)))
    ax_c.set_yticklabels([r[0] for r in cond_rows], fontsize=6.05)
    ax_c.set_title("30% plateaus stay <0.69 across loads & windows", loc="left", pad=4.5, fontsize=7.1)
    ax_c.text(
        -0.50, 11.45, r"Outlined: recall $\geq 0.81$ (step onset, $u = 0.07$)",
        color=SLATE, fontsize=5.7, ha="left", va="top", clip_on=False,
    )

    cax_c = fig.add_subplot(gs_c[0, 1])
    cb_c = fig.colorbar(im_c, cax=cax_c)
    cb_c.set_label("Repeat recall", fontsize=6.4, labelpad=2.5)
    cb_c.set_ticks([0.50, 0.65, 0.81, 0.95])
    cb_c.ax.tick_params(labelsize=5.9, length=2.0, width=0.5, pad=1.5)
    cb_c.outline.set_linewidth(0.5)

    # -------------------------------------------------------------------------
    # PANEL D (Bottom-Right): Shared-gain vs. per-rule refit mechanism decomposition
    # -------------------------------------------------------------------------
    gs_d = GridSpecFromSubplotSpec(1, 2, subplot_spec=gs_bot[0, 1], width_ratios=[1.25, 1.05], wspace=0.40)
    ax_d1 = fig.add_subplot(gs_d[0, 0])
    style_line_ax(ax_d1)
    ax_d1.grid(axis="y", color=GRID_GRAY, lw=0.45, zorder=0)

    x_pos = np.array([0.0, 1.0, 2.0])
    decomp_rows = []
    for ck, col, mk, lbl in [
        ("u0.07_R0.80", NAVY, "o", "u=.07, R=.80"),
        ("u0.19_R0.67", TERRA, "s", "u=.19, R=.67"),
    ]:
        y0 = np.array([p8[f"{ck}_p0.30_eval_s{s}"]["rep_nonplateau"] for s in range(5)])
        y1 = np.array([p9[f"{ck}_p0.80_eval_s{s}"]["rep_nonplateau"] for s in range(5)])
        y2 = np.array([p8[f"{ck}_p0.80_eval_s{s}"]["rep_nonplateau"] for s in range(5)])
        j0 = float(np.mean([p8[f"{ck}_p0.30_eval_s{s}"]["joined_all"] for s in range(5)]))
        j1 = float(np.mean([p9[f"{ck}_p0.80_eval_s{s}"]["joined_all"] for s in range(5)]))

        tot = float(y0.mean() - y2.mean())
        dyn_pct = 100.0 * float(y0.mean() - y1.mean()) / tot
        ref_pct = 100.0 * float(y1.mean() - y2.mean()) / tot
        decomp_rows.append((lbl, dyn_pct, ref_pct, j0, j1, col))

        for s in range(5):
            ax_d1.plot(x_pos, [y0[s], y1[s], y2[s]], color=col, lw=0.6, alpha=0.32, zorder=2)
            ax_d1.scatter(x_pos, [y0[s], y1[s], y2[s]], color=col, s=11, alpha=0.45,
                          edgecolors="none", zorder=3)
        ax_d1.plot(x_pos, [y0.mean(), y1.mean(), y2.mean()], color=col, lw=1.65,
                   marker=mk, ms=4.5, markeredgecolor="#FFFFFF", markeredgewidth=0.5,
                   label=lbl, zorder=5)

    ax_d1.set_xticks(x_pos)
    ax_d1.set_xticklabels(["p = 0.30", "p = 0.80\n(shared)", "p = 0.80\n(refit)"], fontsize=6.1)
    ax_d1.set_xlim(-0.28, 2.28)
    ax_d1.set_ylim(0.10, 0.62)
    ax_d1.set_yticks([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    ax_d1.set_ylabel("Non-plateau cell recall", labelpad=2.5)
    ax_d1.set_title("Dropout holds at fixed gains", loc="left", pad=4.5, fontsize=7.2)
    ax_d1.legend(loc="upper right", handlelength=1.15, labelspacing=0.18, fontsize=5.9)

    ax_d2 = fig.add_subplot(gs_d[0, 1])
    style_line_ax(ax_d2)
    xb = np.arange(2)
    dyn_vals = [r[1] for r in decomp_rows]
    ref_vals = [r[2] for r in decomp_rows]

    ax_d2.bar(xb, dyn_vals, width=0.66, color=TEAL, edgecolor="#FFFFFF", lw=0.6, label="Dynamic PV")
    ax_d2.bar(xb, ref_vals, bottom=dyn_vals, width=0.66, color=TERRA, edgecolor="#FFFFFF", lw=0.6, label="Gain refit")

    for i, (lbl, dp, rp, j0, j1, _) in enumerate(decomp_rows):
        ax_d2.text(i, dp * 0.5, f"{dp:.1f}%", ha="center", va="center",
                   fontsize=5.9, color="#FFFFFF", fontweight="bold")
        ax_d2.text(i, dp + rp * 0.5, f"{rp:.1f}%", ha="center", va="center",
                   fontsize=5.8, color="#FFFFFF", fontweight="bold")
        ax_d2.text(i, 102.5, rf"${j0:.0f}\!\rightarrow\!{j1:.0f}$" + "\ncells", ha="center", va="bottom",
                   fontsize=5.5, color=SLATE, linespacing=1.05)

    ax_d2.set_xticks(xb)
    ax_d2.set_xticklabels(["u=.07\nR=.80", "u=.19\nR=.67"], fontsize=6.1)
    ax_d2.set_xlim(-0.62, 1.62)
    ax_d2.set_ylim(0, 146)
    ax_d2.set_yticks([0, 25, 50, 75, 100])
    ax_d2.spines["left"].set_bounds(0, 100)
    ax_d2.set_ylabel("Share of dropout (%)", labelpad=2)
    ax_d2.set_title("68–84% dynamic PV", loc="left", pad=4.5, fontsize=7.2)
    ax_d2.legend(loc="upper center", bbox_to_anchor=(0.52, 0.995), ncol=2,
                 handlelength=0.8, handletextpad=0.3, columnspacing=0.55, fontsize=5.4)

    # Swiss-aligned figure-level panel letters (10 pt bold uppercase)
    fig.text(0.018, 0.970, "A", fontsize=10.0, fontweight="bold", color="#000000", va="top")
    fig.text(0.530, 0.970, "B", fontsize=10.0, fontweight="bold", color="#000000", va="top")
    fig.text(0.018, 0.420, "C", fontsize=10.0, fontweight="bold", color="#000000", va="top")
    fig.text(0.530, 0.420, "D", fontsize=10.0, fontweight="bold", color="#000000", va="top")

    fig.savefig(OUT_DIR / "fig_plos_phase_atlas.pdf", dpi=300)
    fig.savefig(OUT_DIR / "fig_plos_phase_atlas.png", dpi=300)
    plt.close(fig)
    print("Saved fig_plos_phase_atlas.pdf & .png")


if __name__ == "__main__":
    make_figure1()
    make_figure2()
