"""E12 work-backwards solve on files already written (no model run).

1. Drive budget per event: active layer II inputs per CA3 cell when one study
   event receives the whole 2 s picture's union, against one theta cycle.
2. Perforant saturation: the share of perforant synapses potentiated per list
   against the input share, by the clipped-synapse arithmetic, and the input
   share that keeps it at E10's level.
3. Level against signal: the fall in LDI split into the rise of p(similar | foil)
   (level) and the change in lure-foil separation of the R1 signal (signal).
4. picture_hi: the repeat and foil R1 distributions on background lists that
   make the young-adult targets 0.812 old and 0.820 new impossible together.

Inputs: results/e10_{background,evaluation}_n128_d1_cand_p0.30.json,
results/e12_{background,evaluation}_e12_lec_picture_{lo,hi}.json (those present).
Writes results/e12_window_solve.json and replaces the section between the
markers in results/e12_backward_solve.md.
"""

import importlib.util
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RESULTS = REPO / "results"
T12 = _load("make_e12_table", "make_e12_table.py")
T11, T10 = T12.T11, T12.T10
K_IN = 710
PICTURE = {"picture_lo": 0.3559635789168586, "picture_hi": 0.6988057880877978}
CYCLE = {"cycle_lo": 0.22 * 0.125, "cycle_hi": 0.6 * 0.125}
VISION = 0.062
MARK0, MARK1 = "<!-- window solve: begin -->", "<!-- window solve: end -->"


def floats(v):
    return torch.tensor([float("nan") if x is None else x for x in v], dtype=torch.float64)


def pooled(rec, key=None, arm=None):
    out = []
    for seed in sorted(rec["per_seed"], key=int):
        it = rec["per_seed"][seed]
        out += it["signal"]["r1"][arm] if arm else it[key]
    return out


def perforant(rec):
    v = [s["potentiated_perforant_share"] for x in rec["per_seed"].values() for s in x["study"]]
    return sum(v) / len(v)


def clipped_share(a, c, f, m):
    """Share of synapses potentiated after m patterns, each with presynaptic
    share a, postsynaptic share c and potentiation probability f per pair."""
    return 1.0 - (1.0 - a * c * f) ** m


def solve_a(target, c, f, m):
    return (1.0 - (1.0 - target) ** (1.0 / m)) / (c * f)


def rates(rec, thr, edges):
    vals = []
    for seed in sorted(rec["per_seed"], key=int):
        hi = rec["per_seed"][seed]
        types, bins, keep = T11.lure_set(hi["types"], hi["level"], hi["similarity"], "close", edges)
        P = T11.answers(hi, None, "no_perirhinal", thr, None, "A")
        vals.append(T11.flat(T11.rates_from(P, types, bins, keep)))
    return {k: sum(v[k] for v in vals) / len(vals) for k in vals[0]}


def separation(rec):
    """R1 on closer lures (type 3) against foils (type 2), intact: d' and AUC."""
    t = torch.tensor(pooled(rec, "types"))
    s = floats(pooled(rec, arm="intact"))
    lu, fo = s[t == 3], s[t == 2]
    sd = math.sqrt(0.5 * (lu.var().item() + fo.var().item()))
    return {"lure_mean": lu.mean().item(), "foil_mean": fo.mean().item(), "pooled_sd": sd,
            "d_prime": (lu.mean().item() - fo.mean().item()) / sd, "auc": T11.auc(lu, fo),
            "repeat_mean": s[t == 0].mean().item()}


def infeasible(rec):
    t = torch.tensor(pooled(rec, "types"))
    s = floats(pooled(rec, arm="intact"))
    rep, fo = s[t == 0], s[t == 2]
    q = lambda x, p: torch.quantile(x, p).item()
    return {"repeat_quantile_0.188": q(rep, 0.188), "foil_quantile_0.820": q(fo, 0.820),
            "repeat": {p: q(rep, p) for p in (0.1, 0.25, 0.5, 0.75, 0.9)},
            "foil": {p: q(fo, p) for p in (0.1, 0.25, 0.5, 0.75, 0.9)},
            "auc_repeat_foil": T11.auc(rep, fo),
            "share_of_repeats_above_foil_q820": (rep > q(fo, 0.820)).double().mean().item()}


def main():
    edges = json.loads(T10.E8B.E8_CALIBRATION.read_text())["bin_edges"]
    out = {"drive": {}, "saturation": {}, "level_signal": {}, "picture_hi_r1": {}}
    # 1. drive per event
    for name, a in {"vision (E10)": VISION, **CYCLE, **PICTURE}.items():
        out["drive"][name] = {"input_share": a, "active_inputs_per_ca3_cell": a * K_IN}
    for e, a in PICTURE.items():
        out["drive"][e]["times_cycle_lo"] = a / CYCLE["cycle_lo"]
        out["drive"][e]["times_cycle_hi"] = a / CYCLE["cycle_hi"]
    # 2. saturation
    c = 68 / 3400.0
    f = 0.30 + 0.70 * 0.0785          # plateau share 0.30 at f 1; other stored cells f 0.0785
    m = 128
    recs = {"E10": ("e10_evaluation_n128_d1_cand_p0.30.json", "e10_background_n128_d1_cand_p0.30.json", VISION)}
    for e in PICTURE:
        recs[e] = ("e12_evaluation_e12_lec_{}.json".format(e), "e12_background_e12_lec_{}.json".format(e), PICTURE[e])
    loaded = {}
    for k, (ev, bg, a) in recs.items():
        pe, pb = RESULTS / ev, RESULTS / bg
        ev = json.loads(pe.read_text()) if pe.is_file() else None
        loaded[k] = {"ev": ev if ev and ev.get("complete") else None,   # only finished runs are read
                     "bg": json.loads(pb.read_text()) if pb.is_file() else None, "a": a}
        src = loaded[k]["bg"]
        out["saturation"][k] = {"input_share": a, "measured_share": perforant(src) if src else None,
                                "clipped_arithmetic": clipped_share(a, c, f, m)}
    e10_share = out["saturation"]["E10"]["measured_share"]
    out["saturation"]["needed_input_share_for_E10_level"] = {
        "arithmetic": solve_a(e10_share, c, f, m), "c": c, "f": f, "patterns": m}
    # 3. level against signal (closer lures, hippocampus alone)
    for k, d in loaded.items():
        if d["ev"] is None or d["bg"] is None:
            continue
        thr = T12.hippo_cal(d["bg"], "x", edges)["conditions"]["x"]["thresholds"]["r1"]["intact"]
        r = rates(d["ev"], thr, edges)
        out["level_signal"][k] = {"p_similar_lure": r["lure similar"], "p_similar_foil": r["foil similar"],
                                  "ldi": r["ldi"], "rec": r["rec"], "p_old_lure": r["lure old"],
                                  "separation": separation(d["ev"]), "thresholds": thr}
    if "E10" in out["level_signal"]:
        base = out["level_signal"]["E10"]
        for k, v in out["level_signal"].items():
            if k == "E10":
                continue
            v["ldi_fall"] = base["ldi"] - v["ldi"]
            v["from_foil_rise_level"] = v["p_similar_foil"] - base["p_similar_foil"]
            v["from_lure_change"] = base["p_similar_lure"] - v["p_similar_lure"]
    # 4. picture_hi R1
    if loaded.get("picture_hi", {}).get("bg"):
        out["picture_hi_r1"] = infeasible(loaded["picture_hi"]["bg"])
    if loaded.get("picture_lo", {}).get("bg"):
        out["picture_lo_r1"] = infeasible(loaded["picture_lo"]["bg"])
    out["e10_r1"] = infeasible(loaded["E10"]["bg"])
    (RESULTS / "e12_window_solve.json").write_text(json.dumps(out, indent=1))
    write_md(out)
    print(json.dumps(out, indent=1)[:6000])


def write_md(o):
    d, s, ls = o["drive"], o["saturation"], o["level_signal"]
    L = [MARK0, "", "## After the first scored lists: drive per event, perforant saturation, level against signal",
         "", "Built by `scripts/e12_window_solve.py` from result files already written; no model run. "
         "Added 2026-11-24, after the background runs and the picture_lo evaluation run, while the other runs went on.", "",
         "### 1. One study event receives a whole picture's union", "",
         "The model hands DG and CA3 one layer II pattern per drawing and stores it in one study window, a theta "
         "half-cycle (E10's `STUDY_WINDOW_MS`). At the picture ends that pattern is every cell active at any time in "
         "2 s, so one event carries the union of about 16 theta cycles.", "",
         "| Input | Share active | Active inputs per CA3 cell (of 710) |", "|---|---|---|"]
    for k, v in d.items():
        L.append("| {} | {:.2%} | {:.0f} |".format(k, v["input_share"], v["active_inputs_per_ca3_cell"]))
    pl, ph = d["picture_lo"], d["picture_hi"]
    L += ["", "At picture_lo an event carries {:.1f} times the cycle_lo share, and at picture_hi {:.1f} times the "
          "cycle_hi share. The share that matches Arc's window is not the share one event delivers.".format(
              pl["times_cycle_lo"], ph["times_cycle_hi"]), "",
          "### 2. Perforant saturation", "",
          "Clipped synapses switch once and stay on. If each of 128 drawings has presynaptic share a, stored "
          "share c = 68/3400 = 2% and potentiation probability f = 0.30 + 0.70 × 0.0785 = {:.3f} per pair (plateau "
          "share 0.30 at f 1, other stored cells at E10's 0.0785), the share potentiated is 1 − (1 − a c f)^128.".format(
              s["needed_input_share_for_E10_level"]["f"]), "",
          "| Input | a | Measured share potentiated per list (background lists) | Arithmetic |", "|---|---|---|---|"]
    for k in ("E10", "picture_lo", "picture_hi"):
        v = s[k]
        L.append("| {} | {:.3f} | {} | {:.3f} |".format(k, v["input_share"], "{:.3f}".format(v["measured_share"])
                                                       if v["measured_share"] is not None else "not run yet",
                                                       v["clipped_arithmetic"]))
    need = s["needed_input_share_for_E10_level"]["arithmetic"]
    L += ["", "The arithmetic overstates the measured shares ({:.3f} against {:.3f} for E10), and it does not predict ".format(
              s["E10"]["clipped_arithmetic"], s["E10"]["measured_share"]) +
          "that picture_hi potentiates fewer synapses than picture_lo. So the clipped-synapse count does not by itself "
          "explain the measured shares. Solved with the same arithmetic, the input share that keeps the share "
          "potentiated at E10's measured level is {:.1%}. E10's own 6.2% input gave that level. Both lie inside the "
          "per-cycle range from Deshmukh's rates (2.75% to 7.5%) and far below the per-picture shares (35.6% and "
          "69.9%).".format(need),
          "", "### 3. Level against signal (closer lures, hippocampus alone)", "",
          "| Input | p(similar \\| lure) | p(similar \\| foil) | LDI | REC | R1 lure − foil, d' | AUC lure > foil |",
          "|---|---|---|---|---|---|---|"]
    for k, v in ls.items():
        sp = v["separation"]
        L.append("| {} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.3f} | {:.3f} |".format(
            k, v["p_similar_lure"], v["p_similar_foil"], v["ldi"], v["rec"], sp["d_prime"], sp["auc"]))
    for k, v in ls.items():
        if "ldi_fall" in v:
            L += ["", "{}: LDI falls by {:.3f}. A rise in p(similar | foil) gives {:.3f} of that, which is level; a fall in "
                  "p(similar | lure) gives {:.3f}. The signal, R1's separation of lures from foils, goes from d' {:.2f} "
                  "(AUC {:.3f}) in E10 to d' {:.2f} (AUC {:.3f}).".format(
                      k, v["ldi_fall"], v["from_foil_rise_level"], v["from_lure_change"],
                      ls["E10"]["separation"]["d_prime"], ls["E10"]["separation"]["auc"],
                      v["separation"]["d_prime"], v["separation"]["auc"])]
    if o.get("picture_hi_r1"):
        h = o["picture_hi_r1"]
        L += ["", "### 4. Why picture_hi cannot meet both young-adult targets", "",
              "The R1 thresholds must call 81.2% of repeats old and 82.0% of foils new. That needs the 18.8th "
              "percentile of repeats' R1 to lie above the 82nd percentile of foils'.", "",
              "| Background R1 | 18.8th percentile of repeats | 82nd percentile of foils | AUC repeat > foil |",
              "|---|---|---|---|"]
        for k in ("e10_r1", "picture_lo_r1", "picture_hi_r1"):
            if o.get(k):
                v = o[k]
                L.append("| {} | {:.3f} | {:.3f} | {:.3f} |".format(k.replace("_r1", ""), v["repeat_quantile_0.188"],
                                                                    v["foil_quantile_0.820"], v["auc_repeat_foil"]))
        L += ["", "At picture_hi the repeats' 18.8th percentile ({:.3f}) lies below the foils' 82nd ({:.3f}). No pair of "
              "thresholds gives both rates.".format(h["repeat_quantile_0.188"], h["foil_quantile_0.820"])]
    L += ["", MARK1]
    p = RESULTS / "e12_backward_solve.md"
    t = p.read_text()
    block = "\n".join(L) + "\n"
    if MARK0 in t:
        t = t[:t.index(MARK0)] + block + t[t.index(MARK1) + len(MARK1) + 1:]
    else:
        t = t.rstrip("\n") + "\n\n" + block
    p.write_text(t)


if __name__ == "__main__":
    main()
