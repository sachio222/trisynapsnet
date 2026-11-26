"""E45 arithmetic: CA3 recall under an E%-max rule (in each gamma cycle, only cells whose excitation is
within E of the most excited cell's fire; de Almeida, Idiart and Lisman 2009), on the model's own
recall inputs. No model change.

One list of E38's model (overlap 0.07, lure keep 0.68), intact and no-DG arms. Captured at the start
of recall: perforant input, mossy input (intact only), recurrent weights at recall, stored patterns.
Cycle 0 fires the cells within E of the most excited by external input; each later cycle adds the
recurrent input from the cells fired in the cycle before. Eight cycles (about 200 ms of gamma).
Reported for repeats, lures and foils: cells firing, own (or source) pattern recalled, best overlap
with any stored pattern (overlap over the larger of the two sets, as the model's B).

    python -I scripts/e45_emax.py

Writes results/e45_emax.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
CAP = {}
ES = [0.02, 0.05, 0.10, 0.20, 0.30]
CYCLES = 8


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm in ("intact", "no_dg") and arm not in CAP:
            s = fd.SETTINGS[condition]
            f = fd.ach_at(s, "recall")
            pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"]) * f["pp"]
            mo = None if arm == "no_dg" else (study.mossy_burst + study.mossy_single) * f["mossy"]
            CAP[arm] = {"pp": pp.float(), "mossy": None if mo is None else mo.float(),
                        "W": (W * f["rec"]).float().clone(), "stored": (mem.stored > 0).float().clone()}
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def emax(ext, W, E):
    def pick(x):
        m = x.max(dim=1, keepdim=True).values
        return (x >= m - E * m.abs()).float()
    st = pick(ext)
    for _ in range(CYCLES - 1):
        st = pick(ext + st @ W)
    return st


def main():
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact", "no_dg"]
    gz = json.loads(r37.gpath("0.07").read_text())
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        out = pr.e34.one_list(COND, "evaluation", 300, 0, cfg, g, name, inp.mst_pairs())
    ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
    res = {"cond": COND, "cycles": CYCLES, "rows": []}
    for arm, c in CAP.items():
        S = c["stored"]
        ext = c["pp"] + (0 if c["mossy"] is None else c["mossy"])
        for E in ES:
            for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
                sel = ty == t
                st = emax(ext[sel], c["W"], E)
                n = st.sum(1)
                inter = st @ S.T
                size = torch.maximum(n[:, None], S.sum(1)[None, :])
                best = (inter / size.clamp_min(1)).max(dim=1).values
                row = {"arm": arm, "E": E, "type": nm, "cells_median": n.median().item(), "best_median": best.median().item()}
                if t < 2:
                    own = inter.gather(1, src[sel][:, None]).flatten() / S[src[sel]].sum(1)
                    row["own_recalled"] = own.mean().item()
                res["rows"].append(row)
            r = [x for x in res["rows"] if x["arm"] == arm and x["E"] == E]
            print("{:7s} E {:.2f}: cells rep/lure/foil {}; own pattern recalled rep {:.2f} lure {:.2f}; best overlap rep/lure/foil {}".format(
                arm, E, [x["cells_median"] for x in r], r[0]["own_recalled"], r[1]["own_recalled"], [round(x["best_median"], 2) for x in r]), flush=True)
    (RES / "e45_emax.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
