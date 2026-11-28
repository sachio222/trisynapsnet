"""E73 (docs/e73_protocol.md): top-edge binding at recall in the model's dynamics, one list per overlap level.

    python -I scripts/e73_check.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e49_support as e49  # noqa: E402
import e72_binding as b72  # noqa: E402

r47, r37 = e49.r47, e49.r37
inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
P_PLATEAU, F = 0.09, 0.737
MODE = {"replace": False}
INFO = {}


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if MODE["replace"] and a_ == "intact":
            S = mem.S
            W0 = (S * fd.REC_BASE).clone().fill_diagonal_(0.0)
            gen = torch.Generator().manual_seed(73)
            P = b72.rebuild((mem.stored > 0).float(), (S > 0).float(), P_PLATEAU, F, gen)
            Wn = (W0 + (P * S) * ((r47.OVER["rec_ltp"] - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0)
            INFO["mean_W_before"], INFO["mean_W_after"] = W.float().mean().item(), Wn.float().mean().item()
            W = Wn.to(W.dtype)
        return rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    out_all = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        for replace in (False, True):
            MODE["replace"] = replace
            INFO.clear()
            with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
                s.update(r47.OVER)
                g = sc.gains_for(name, base)
                g["dg"]["gain"] = gz["dg"]["gain"]
                for key in (name, ci.NAME, fd.gain_name(name)):
                    g["ca3"][key] = {"gain": gz["study"]["gain"]}
                for key in (name, ci.NAME, fd.recall_name(name)):
                    g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
                out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
            ty = torch.tensor(out["types"])
            c = out["ca3"]["intact"]
            row = {"mean_W": dict(INFO)}
            for key in ("best_overlap", "paired_overlap", "final_cells"):
                if key in c:
                    v = torch.tensor([x if x is not None else float("nan") for x in c[key]], dtype=torch.float)
                    row[key] = {nm: round(v[(ty == t) & ~torch.isnan(v) & (v >= 0)].mean().item(), 3) for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil"))}
            out_all["{}_{}".format(cond, "top_edge" if replace else "model")] = row
            print(cond, "top edge" if replace else "model   ", json.dumps(row), flush=True)
    (r37.RESULTS / "e73_check.json").write_text(json.dumps(out_all, indent=1))


if __name__ == "__main__":
    main()
