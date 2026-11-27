"""E55 chain arithmetic: which input chooses a test item's most driven thorny CA3 cells.

One intact list per overlap level supplies each cell's perforant drive at study
(unpotentiated, cholinergic factor) and at recall (potentiated), and the count of
active granule cells. Mossy sums are then drawn for a scenario: K inputs per
cell, e mV per active input, share r of granule cells left (active share from
the intact list at r = 1 and from E54 at r = 0.5). Among thorny cells, the k
most driven by perforant + mossy input are compared with the k most driven by
mossy input alone (share m) and by perforant input alone (share p).
Feedforward inhibition is equal across thorny cells and cancels. No dynamics.

    python -I scripts/e55_takeover.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
GOT = {}
M_RECALL = 0.2          # ledger 4.12
HALF_ACTIVE = 529.7     # active granule cells per item with half removed (results/e54_scores.json)


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if a_ == "intact" and not GOT:
            s = fd.SETTINGS[condition]
            c = codes if pp_codes is None else pp_codes
            GOT["pp_recall"] = (fd.perforant_input(mem.pp, c, s["naive"], s["pp_ltp"]) * fd.ach_at(s, "recall")["pp"]).float()
            GOT["pp_study"] = (fd.perforant_input(mem.pp, c, s["naive"], 1.0) * fd.ach_at(s, "study")["pp"]).float()
            GOT["thorny"] = study.thorny.bool()
            GOT["active"] = (study.dg_test > 0).float().sum(1).mean().item()
            GOT["n_dg"] = study.dg_test.shape[1]
            GOT["mossy_units"] = float(s["mossy"])
            GOT["ach_mossy"] = fd.ach_at(s, "study")["mossy"]
            GOT["k"] = study.k
        return rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def shares(pp, K, e_units, a, k, gen):
    n_items, n = pp.shape
    cnt = torch.binomial(torch.full((n_items, n), float(K)), torch.full((n_items, n), a), generator=gen)
    # sum of cnt uniform weights with mean e_units: normal approximation above 12, exact draw below
    mossy = torch.zeros(n_items, n)
    for c in range(1, int(cnt.max().item()) + 1):
        mossy += (cnt >= c).float() * torch.rand(n_items, n, generator=gen) * 2 * e_units
    top = lambda x: x.topk(k, dim=1).indices
    tot, mo, per = top(pp + mossy), top(mossy + 1e-6 * torch.rand(n_items, n, generator=gen)), top(pp)
    inter = lambda a_, b_: torch.zeros(n_items, n).scatter_(1, a_, 1.0).gather(1, b_).sum(1).mean().item() / k
    with_input = (cnt > 0).float().mean().item()
    return inter(mo, tot), inter(per, tot), with_input


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    out = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        GOT.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        th = GOT["thorny"]
        k = round(GOT["k"] * th.float().mean().item())
        mv = fd.RECURRENT_EPSP_MV
        info = {"n_dg": GOT["n_dg"], "active_intact": GOT["active"], "active_half": HALF_ACTIVE, "thorny": int(th.sum()),
                "k_thorny": k, "mossy_units_in_use": GOT["mossy_units"], "ach_mossy_study": GOT["ach_mossy"]}
        rows = []
        for phase, pp, fac in (("study", GOT["pp_study"][:, th], GOT["ach_mossy"]), ("recall", GOT["pp_recall"][:, th], M_RECALL)):
            info["pp_sd_mV_" + phase] = pp.std(dim=1).mean().item() * mv
            info["pp_top_gap_mV_" + phase] = (pp.topk(k, dim=1).values[:, -1] - pp.median(dim=1).values).mean().item() * mv
            for K in (280, 50):
                for e in (9.6, 4.29, 1.28):
                    for r, act in ((1.0, GOT["active"]), (0.5, HALF_ACTIVE)):
                        gen = torch.Generator().manual_seed(55)
                        m, p, w = shares(pp, K, e / mv * fac, act / GOT["n_dg"], k, gen)
                        rows.append({"phase": phase, "K": K, "mV": e, "left": r, "active_inputs": K * act / GOT["n_dg"],
                                     "m": round(m, 3), "p": round(p, 3), "cells_with_input": round(w, 3)})
                        print(cond, phase, "K", K, "mV", e, "left", r, "active inputs {:.2f}".format(K * act / GOT["n_dg"]),
                              "m {:.2f} p {:.2f}".format(m, p), flush=True)
        print(cond, info, flush=True)
        out[cond] = {"info": info, "rows": rows}
    (RES / "e55_takeover.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
