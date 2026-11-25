"""E39 arithmetic on CA3 recall: why an exact repeat brings back half of its stored pattern.

One list of E37's model (overlap 0.07, lure keep 0.41, exact repeats). For each test item
the inputs CA3 receives at the start of recall are captured as in e36_drive.py, in units of
one unpotentiated recurrent synapse: perforant (entorhinal, with the study's potentiation),
mossy (dentate, at the recall factor) and recurrent (from the cells the perforant input
alone starts). The stored pattern of a repeat or of a lure's source marks the cells a
completed recall would end in.

Static stand-in for the dynamics: the k most driven cells fire (k the pattern size), and
the recurrent input is recomputed from them, for ROUNDS rounds. Reported per item type: each
input's advantage for the stored cells in sd of the other cells' input, the share of stored
cells recalled under the model's values, and the share under factors on the recurrent and
mossy inputs, to find what would reach the recorded 0.81 for a repeat (Vazdarjanova and
Guzowski 2004) and what that does to lures.

    python -I scripts/e39_ca3.py

Writes results/e39_ca3.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e36_drive as dv  # noqa: E402
import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.41"
ROUNDS = 5
REC_F = [0.0, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0]
MOSSY_F = [0.0, 1.0, 2.0, 5.0]       # x the recall value (0.2 of study): 5 is the study value
W_CAP = {}


def install_w():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm == "intact" and "W" not in W_CAP:
            f = fd.ach_at(fd.SETTINGS[condition], "recall")
            W_CAP["W"] = (W * f["rec"]).float().clone()
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def recalled(pp, mo, W, mask, k, b, m, allowed=None, composition=False):
    """Share of stored cells among the k firing cells after ROUNDS rounds. allowed: (cells,)
    1 for cells that may fire (None: all). composition: also the share of firing cells
    that are not allowed-type cells, when allowed is given only for counting."""
    off = 0.0 if allowed is None or composition else (allowed[None, :] - 1.0) * 1e9
    state = torch.zeros_like(pp).scatter_(1, (pp + off).topk(k, dim=1).indices, 1.0)
    for _ in range(ROUNDS):
        drive = pp + m * mo + b * (state @ W) + off
        state = torch.zeros_like(pp).scatter_(1, drive.topk(k, dim=1).indices, 1.0)
    share = ((state * mask).sum(1) / mask.sum(1).clamp_min(1)).mean().item()
    if composition:
        return share, ((state * (1 - allowed[None, :])).sum(1) / k).mean().item()
    return share


def stats(x, mask):
    o = 1 - mask
    m_src = (x * mask).sum(1) / mask.sum(1).clamp_min(1)
    m_oth = (x * o).sum(1) / o.sum(1)
    sd = ((((x - m_oth[:, None]) ** 2) * o).sum(1) / o.sum(1)).sqrt()
    return {"stored_mean": m_src.mean().item(), "other_mean": m_oth.mean().item(), "other_sd": sd.mean().item(),
            "advantage_sd": ((m_src - m_oth) / sd.clamp_min(1e-9)).mean().item()}


def main():
    inp.keep_fractions = qk.keep_recorded
    dv.install()
    install_w()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r37.gpath("0.07").read_text())
    pairs = inp.mst_pairs()
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        out = pr.e34.one_list(COND, "evaluation", 300, 0, cfg, g, name, pairs)
    CAP, W = dv.CAP, W_CAP["W"]
    ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
    S = (CAP["stored"] > 0).float()
    k = int(round(S.sum(dim=1).mean().item()))
    phi = torch.tensor([v if v == v else 0.0 for v in out["ca3"]["intact"]["phi_paired"]])
    res = {"cond": COND, "k": k, "cells": int(S.shape[1]), "rounds": ROUNDS, "types": {}}
    print("k", k, "cells", S.shape[1], "W nonzero share", (W > 0).float().mean().item(), "W max", W.max().item())
    for t, nm in ((0, "repeat"), (1, "lure")):
        sel = ty == t
        mask = S[src[sel]]
        pp, mo, rc = CAP["pp"][sel], CAP["mossy"][sel], CAP["rec"][sel]
        full = mask @ W          # recurrent input if the whole stored pattern fired
        row = {"model_ca3_phi": phi[sel].mean().item(),
               "components": {"perforant": stats(pp, mask), "mossy": stats(mo, mask), "recurrent_start": stats(rc, mask),
                              "recurrent_full_pattern": stats(full, mask)},
               "start_share": ((torch.zeros_like(pp).scatter_(1, pp.topk(k, dim=1).indices, 1.0) * mask).sum(1)
                               / mask.sum(1)).mean().item(),
               "grid": {}}
        print(nm, "model CA3 phi {:.2f}; stored cells among the k most driven by perforant input alone {:.2f}".format(
            row["model_ca3_phi"], row["start_share"]))
        for cn, st in row["components"].items():
            print("   {:22s} stored {:.2f} others {:.2f} sd {:.2f} advantage {:.2f} sd".format(
                cn, st["stored_mean"], st["other_mean"], st["other_sd"], st["advantage_sd"]))
        for m in MOSSY_F:
            vals = [recalled(pp, mo, W, mask, k, b, m) for b in REC_F]
            row["grid"][str(m)] = dict(zip(map(str, REC_F), vals))
            print("   mossy x{:<4} recurrent x{}: {}".format(m, REC_F, [round(v, 2) for v in vals]))
        thorny = (((W == 2.0) | (W > 3.5)).sum(0) > 0).float()
        sh, ath = recalled(pp, mo, W, mask, k, 1.0, 1.0, thorny, composition=True)
        row["athorny_share_of_firing_cells"] = ath
        row["thorny_only"] = {}
        print("   at the model's values {:.2f} of firing cells are athorny ({:.2f} of all cells are)".format(
            ath, 1 - thorny.mean().item()))
        for m in MOSSY_F:
            vals = [recalled(pp, mo, W, mask, k, b, m, thorny) for b in REC_F]
            row["thorny_only"][str(m)] = dict(zip(map(str, REC_F), vals))
            print("   thorny cells only, mossy x{:<4} recurrent x{}: {}".format(m, REC_F, [round(v, 2) for v in vals]))
        res["types"][nm] = row
    (RES / "e39_ca3.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
