"""E41 arithmetic: without the dentate gyrus, can CA3 pull a lure onto its source's stored pattern,
at the model's potentiation and with more of each pattern's recurrent pairs potentiated?

One list of E38's model (overlap 0.07, lure keep 0.68, the end where lures keep most), the no-DG
arm: stored CA3 patterns are the top cells of the perforant drive at study. Captured at the start
of recall: perforant input, recurrent weights, stored patterns. Static stand-in for the dynamics as
e39_ca3.py (the k most driven cells fire, the recurrent input is recomputed, five rounds), checked
against the model's own logged overlaps at the model's weights. Reported per item type: share of
the own or source pattern recalled, and B, the largest overlap with any stored pattern, at shares
q of within-pattern connected thorny pairs potentiated.

The DG patient's answers need about 2/3 of lures to reach the "old" level on B while repeats keep
their intact rate (results/e40.md addition and the arithmetic in this file's output).

    python -I scripts/e41_nodg.py

Writes results/e41_nodg.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e38_run as r38  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
ROUNDS = 5
QS = [None, 0.5, 0.8, 1.0]
CAP = {}


def install():
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm == "no_dg" and "W" not in CAP:
            s = fd.SETTINGS[condition]
            f = fd.ach_at(s, "recall")
            pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"]) * f["pp"]
            CAP.update(pp=pp.float(), W=(W * f["rec"]).float().clone(), stored=(mem.stored > 0).float().clone())
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def main():
    inp.keep_fractions = qk.keep_recorded
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["no_dg"]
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
    pp, W0, S = CAP["pp"], CAP["W"], CAP["stored"]
    n, k = W0.shape[0], int(round(S.sum(1).mean().item()))
    ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
    logged_best = torch.tensor([0.0 if v != v else v for v in out["ca3"]["no_dg"]["best_overlap"]])
    within = torch.zeros(n, n, dtype=torch.bool)
    for pt in S:
        idx = pt.nonzero().flatten()
        within[idx[:, None], idx[None, :]] = True
    within.fill_diagonal_(False)
    cand, pot0 = within & (W0 == 2.0), within & (W0 > 3.5)
    q0 = pot0.sum().item() / max(1, (cand | pot0).sum().item())
    u = torch.rand(n, n, generator=torch.Generator().manual_seed(0))
    res = {"cond": COND, "k": k, "model_share": q0, "logged_best_median": {}, "rows": []}
    for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
        res["logged_best_median"][nm] = logged_best[ty == t].median().item()
    print("k {}; share of within-pattern pairs potentiated in the model {:.2f}; logged B medians {}".format(
        k, q0, {a: round(b, 2) for a, b in res["logged_best_median"].items()}))
    for q in QS:
        W = W0.clone()
        if q is not None:
            W[cand & (u < (q - q0) / (1 - q0))] = 3.56
        state = torch.zeros_like(pp).scatter_(1, pp.topk(k, dim=1).indices, 1.0)
        for _ in range(ROUNDS):
            state = torch.zeros_like(pp).scatter_(1, (pp + state @ W).topk(k, dim=1).indices, 1.0)
        ov = (state @ S.T) / S.sum(1)[None, :]            # overlap with each stored pattern
        best = ov.max(dim=1).values
        row = {"share": q0 if q is None else q}
        for t, nm in ((0, "repeat"), (1, "lure"), (2, "foil")):
            sel = ty == t
            row[nm + "_B_median"] = best[sel].median().item()
            if t < 2:
                own = ov[sel].gather(1, src[sel].clamp_min(0)[:, None]).flatten()
                row[nm + "_own_mean"] = own.mean().item()
        rep_b = best[ty == 0]
        lvl = torch.quantile(rep_b, 0.188).item()
        row["lures_at_repeat_level"] = (best[ty == 1] >= lvl).float().mean().item()
        row["foils_at_repeat_level"] = (best[ty == 2] >= lvl).float().mean().item()
        res["rows"].append(row)
        print("share {:.2f}: B median repeat {:.2f} lure {:.2f} foil {:.2f}; own pattern recalled repeat {:.2f} lure {:.2f}; "
              "lures reaching the level 0.812 of repeats reach {:.2f} (foils {:.2f})".format(
                  row["share"], row["repeat_B_median"], row["lure_B_median"], row["foil_B_median"], row["repeat_own_mean"],
                  row["lure_own_mean"], row["lures_at_repeat_level"], row["foils_at_repeat_level"]))
    # what the patient's answers need under the gated rule (lures new about 0.10; familiarity passes 0.35 of lures)
    pf, new = 0.35, 0.10
    need_old = 5 / 6 * (1 - new)
    h = (need_old - (1 - new) * pf) / (1 - pf)
    res["patient_need"] = {"lures_old": need_old, "hippocampal_old_share": h}
    print("patient: lures old about {:.2f} (5 times similar, new 0.10) needs {:.2f} of lures at the repeat level".format(need_old, h))
    (RES / "e41_nodg.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
