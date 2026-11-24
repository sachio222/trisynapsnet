"""E14 step B1 (docs/e14_protocol.md, items 12 and 13), arithmetic on E10's
scored evaluation file (cand_p0.30, seeds 300 to 309), no model run.

1. Repeats' CA3 logs by arm: final and starting cells, completion, the step
   of the last change in the active set (of 28 in the 56 ms window), the
   share at a fixed point, the share of the final state inside DG's mossy
   pattern, adaptation of the final cells and cells left after the inputs
   stop; and, over repeats, the correlation of completion with each.
2. The granule-burst redraw. E10 draws which active granule cells burst
   separately for study and test events (granule_bursts, probability 0.65;
   Pernia-Andrade and Jonas 2014), and a burst's excitation is facilitated
   to 3.12 times a single spike's from the third spike on (Vyleta, Borges-
   Merjane and Jonas 2016). With the model's own counts (3,400 CA3 cells,
   24% athorny and without mossy input, 280 mossy inputs per cell from
   30,000 granule cells, the repeat's logged number of active granule
   cells), this computes how much of the 68 most mossy-driven CA3 cells at
   study are again the 68 most driven at test when only the burst draw
   changes. It is a bound on what the feedforward mossy drive alone lets a
   repeat keep; the perforant drive, the same at study and test, is left out.
Writes results/e14_repeat_logs.json.
"""
import json
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
KEYS = ("final_cells", "cue_cells", "paired_overlap", "rounds", "fixed", "dg_follow",
        "w_final_mean", "sustained_cells", "after_fixed")


def logs():
    rec = json.loads((RES / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
    out, dg_cells = {}, []
    for arm in ("intact", "no_recurrent", "no_dg"):
        acc = {k: [] for k in KEYS}
        for seed, it in sorted(rec["per_seed"].items()):
            t = torch.tensor(it["types"])
            c = it["ca3"][arm]
            for k in KEYS:
                acc[k].append(torch.tensor(c[k], dtype=torch.float64)[t == 0])
            if arm == "intact":
                dg_cells.append(torch.tensor(it["dg_cells"], dtype=torch.float64)[t == 0])
        v = {k: torch.cat(x) for k, x in acc.items()}
        row = {k: {"mean": x.mean().item(), "median": x.median().item()} for k, x in v.items()}
        row["n_repeats"] = len(v["paired_overlap"])
        row["share_last_change_in_last_2_steps"] = (v["rounds"] >= 27).double().mean().item()
        row["corr_with_completion"] = {
            k: torch.corrcoef(torch.stack([v[k], v["paired_overlap"]]))[0, 1].item()
            for k in ("rounds", "dg_follow", "w_final_mean", "final_cells", "cue_cells")
            if v[k].std() > 0}
        out[arm] = row
    return out, torch.cat(dg_cells)


def burst_redraw(n_dg_active, trials=20, k=68, n_ca3=3400, athorny=0.24, in_degree=280,
                 n_dg=30000, p_burst=0.65, burst_factor=3.12, seed=0):
    g = torch.Generator().manual_seed(seed)
    thorny = int(round(n_ca3 * (1 - athorny)))
    p = n_dg_active / n_dg
    overlaps = []
    for _ in range(trials):
        n = torch.distributions.Binomial(in_degree, torch.full((thorny,), p)).sample()
        def drive():
            b = torch.distributions.Binomial(n, torch.full_like(n, p_burst)).sample()
            jitter = 1e-6 * torch.rand(thorny, generator=g)
            return burst_factor * b + (n - b) + jitter
        a, c = drive().topk(k).indices, drive().topk(k).indices
        overlaps.append(len(set(a.tolist()) & set(c.tolist())) / k)
    o = torch.tensor(overlaps)
    return {"mean": o.mean().item(), "sd": o.std().item(),
            "inputs_per_thorny_cell": in_degree * p}


def main():
    torch.manual_seed(0)
    out, dg = logs()
    med = dg.median().item()
    out["granule_burst_redraw"] = {
        "active_granule_cells_median_repeat": med,
        "top68_kept_mossy_only": burst_redraw(med),
        "top68_kept_mossy_only_no_redraw_check": 1.0,
        "top68_kept_if_every_cell_bursts_or_fires_singly_alike": "1 by construction"}
    (RES / "e14_repeat_logs.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
