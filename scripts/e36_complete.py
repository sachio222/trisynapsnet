"""E36 completion arithmetic: which change to CA3's recall would let it keep as much of a
lure's similarity as recorded hippocampal units (0.72 to 1.23 of the input's keep; E35)?

On one probe list, CA3's recall is reduced to k-winners rounds on its captured inputs and
stored recurrent weights (k = the stored pattern size; no feedforward inhibition, no
thresholds by cell type, no adaptation: a solving aid, checked against the full model's
own keep on the same list). State 0 is the k most driven cells under perforant x 1 +
mossy x m; each round adds g x (state @ W). Grid:

  m       mossy drive at recall: 1 (E10), 0.2 (largest recorded cut, Madronal 2016), 0
  pp_ltp  perforant potentiation: 1.567 (McMahon and Barrionuevo 2002), 3, 6, 12
  g       factor on recurrent input: 1, 2, 4

Per cell of the grid: CA3 keep = (lure share of its source's pattern - foil share of a
reference pattern) / (repeat share - foil share), mean over lures, its 10th percentile, the
ratio to the input's keep, and the repeat's raw share.

    python -I scripts/e36_complete.py --cond u0.07_T0.41

Writes results/e36_complete_<cond>.json.
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
import e35_probe as pr  # noqa: E402
import e36_quick as qk  # noqa: E402

fd = pr.fd
RES = REPO / "results"
CAP = {}
M = (1.0, 0.2, 0.0)
LTP = (1.567, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 12.0)
COARSE = (1.567, 3.0, 6.0, 12.0)
FINE = (1.567, 2.0, 2.5, 3.0, 4.0, 5.0)
G = (1.0, 2.0, 4.0)
ROUNDS = 8


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm == "intact" and "W" not in CAP:
            s = fd.SETTINGS[condition]
            c = codes if pp_codes is None else pp_codes
            CAP.update(pp={l: fd.perforant_input(mem.pp, c, s["naive"], l).float() for l in LTP},
                       mossy=(study.mossy_burst + study.mossy_single).float(),
                       W=W.clone().float(), stored=(mem.stored > 0).float(),
                       P=mem.ca3.W.clone().float(), S=mem.S.clone().float())
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def kwta(x, k):
    idx = x.topk(k, dim=1).indices
    out = torch.zeros_like(x)
    out.scatter_(1, idx, 1.0)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact"]
    u = inp.parse(a.cond)[0]
    pairs = inp.mst_pairs()
    with pr.sc.registered(pr.e34.ARM_INDEX) as (name, _s):
        gains = pr.gains_for(name, base, "base", u)
        out = pr.e34.one_list(a.cond, "probe", 0, 0, cfg, gains, name, pairs)
    ty = torch.tensor(out["types"])
    src = torch.tensor(out["paired"])
    n = inp.LOAD
    ref = torch.tensor([(p + 1) % n if p >= 0 else i % n for i, p in enumerate(src.tolist())])
    S = CAP["stored"]
    k = int(round(S.sum(dim=1).mean().item()))
    tgt = torch.where(src >= 0, src, ref)
    mask = S[tgt]
    in_phi = torch.tensor([v if v == v else 0.0 for v in out["input_phi"]])
    in_ref = torch.tensor(out["input_phi_ref"])
    in_keep = ((in_phi[ty == 1].mean() - in_ref[ty == 2].mean()) / (1 - in_ref[ty == 2].mean())).item()
    full = out["ca3"]["intact"]
    fp, fr = torch.tensor([v if v == v else 0.0 for v in full["phi_paired"]]), torch.tensor(full["phi_ref"])
    full_keep = ((fp[ty == 1].mean() - fr[ty == 2].mean()) / (fp[ty == 0].mean() - fr[ty == 2].mean())).item()
    res = {"cond": a.cond, "k": k, "input_keep": in_keep, "full_model_ca3_keep": full_keep,
           "full_model_ratio": full_keep / in_keep, "grid": {}}
    print("input keep {:.3f}; full model CA3 keep {:.3f} (ratio {:.2f})".format(in_keep, full_keep, full_keep / in_keep))
    for m in M:
        for l in COARSE:
            ff = CAP["pp"][l] + m * CAP["mossy"]
            for g in G:
                st = kwta(ff, k)
                for _ in range(ROUNDS):
                    st = kwta(ff + g * (st @ CAP["W"]), k)
                share = (st * mask).sum(1) / mask.sum(1).clamp_min(1)
                rep, foil = share[ty == 0].mean().item(), share[ty == 2].mean().item()
                kl = (share[ty == 1] - foil) / (rep - foil)
                row = {"repeat_share": rep, "foil_share": foil, "keep_mean": kl.mean().item(),
                       "keep_q10": kl.quantile(0.10).item(), "keep_median": kl.median().item(),
                       "ratio": kl.mean().item() / in_keep}
                res["grid"]["m{} ltp{} g{}".format(m, l, g)] = row
                print("m {:3.1f} pp_ltp {:6.3f} g {:3.1f}: repeat {:.2f}  lure keep mean {:.2f} median {:.2f} q10 {:.2f}  "
                      "ratio {:.2f}".format(m, l, g, rep, row["keep_mean"], row["keep_median"], row["keep_q10"],
                                            row["ratio"]), flush=True)
    # fine grid: one potentiation size L after a plateau, at perforant synapses only
    # (recurrent at 1.78) or at perforant and recurrent synapses alike; mossy x0.2 and x0.4
    res["fine"] = {}
    for m in (0.2, 0.4):
        for both in (False, True):
            for L in FINE:
                ff = CAP["pp"][L] + m * CAP["mossy"]
                W = CAP["P"] * (L - 1.0) + CAP["S"] if both else CAP["W"]
                st = kwta(ff, k)
                for _ in range(ROUNDS):
                    st = kwta(ff + st @ W, k)
                share = (st * mask).sum(1) / mask.sum(1).clamp_min(1)
                rep, foil = share[ty == 0].mean().item(), share[ty == 2].mean().item()
                kl = (share[ty == 1] - foil) / (rep - foil)
                row = {"repeat_share": rep, "foil_share": foil, "keep_mean": kl.mean().item(),
                       "keep_q10": kl.quantile(0.10).item(), "ratio": kl.mean().item() / in_keep}
                res["fine"]["m{} L{} {}".format(m, L, "pp+rec" if both else "pp")] = row
                print("fine m {:.1f} L {:.3f} {:6s}: repeat {:.2f}  lure keep mean {:.2f} q10 {:.2f}  ratio {:.2f}".format(
                    m, L, "pp+rec" if both else "pp", rep, row["keep_mean"], row["keep_q10"], row["ratio"]), flush=True)
    (RES / "e36_complete_{}.json".format(a.cond)).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
