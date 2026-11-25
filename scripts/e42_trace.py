"""E42 arithmetic on the model's own recall dynamics: step by step, how much extra input the cells of
an item's stored CA3 pattern get over other cells, and how many of each fire.

E38's model (overlap 0.07, lure keep 0.68), one evaluation list, the first block of 128 test items
(64 repeats, 64 lures), intact or no-DG arm. During the recall window (28 steps of 2 ms) the
membrane input V, the firing rates and the recurrent input R are logged by wrapping Fire.rates and
DenseRecurrent; the perforant and mossy inputs are logged once. For each item, M is its own
(repeat) or its source's (lure) stored pattern. Per step: cells of M firing, other cells firing,
and the advantage of M's cells over thorny cells outside M, in sd of the latter, for V and R.

    python -I scripts/e42_trace.py --arm intact

Writes results/e42_trace_<arm>.json.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
COND = "u0.07_T0.68"
LOG = {"on": False, "ev": [], "rates_calls": 0, "cap": {}}
N_STEPS = fd.steps_of(fd.RECALL_WINDOW_MS)


def install(arm):
    rates0, full0, delta0, rec0 = fd.Fire.rates, fd.DenseRecurrent.full, fd.DenseRecurrent.delta, pr.ci._recall

    def rates(self, V, w=None):
        r = rates0(self, V, w)
        if LOG["on"]:
            LOG["ev"].append(("rates", V.clone(), r.clone()))
            LOG["rates_calls"] += 1
            if LOG["rates_calls"] >= N_STEPS + 1:
                LOG["on"] = False
        return r

    def full(self, out):
        R = full0(self, out)
        if LOG["on"]:
            LOG["ev"].append(("full", R.clone()))
        return R

    def delta(self, change):
        d = delta0(self, change)
        if LOG["on"]:
            LOG["ev"].append(("delta", d.to_dense() if d.is_sparse else d.clone()))
        return d

    def recall(mem, codes, condition, study, a_, W, block=128, pp_codes=None):
        if a_ == arm and "stored" not in LOG["cap"]:
            s = fd.SETTINGS[condition]
            f = fd.ach_at(s, "recall")
            LOG["cap"]["pp"] = (fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"], s["pp_ltp"]) * f["pp"])[:block].float()
            LOG["cap"]["mossy"] = None if arm == "no_dg" else ((study.mossy_burst + study.mossy_single) * f["mossy"])[:block].float()
            LOG["cap"]["stored"] = (mem.stored > 0).float().clone()
            LOG["cap"]["thorny"] = study.thorny.clone() if getattr(study, "has_types", False) else None
            LOG["on"], LOG["ev"], LOG["rates_calls"] = True, [], 0
        return rec0(mem, codes, condition, study, a_, W, block=block, pp_codes=pp_codes)

    fd.Fire.rates, fd.DenseRecurrent.full, fd.DenseRecurrent.delta, pr.ci._recall = rates, full, delta, recall


def adv(x, M, T):
    o = (1 - M) * T
    m_in = (x * M).sum(1) / M.sum(1).clamp_min(1)
    m_o = (x * o).sum(1) / o.sum(1)
    sd = ((((x - m_o[:, None]) ** 2) * o).sum(1) / o.sum(1)).sqrt()
    return ((m_in - m_o) / sd.clamp_min(1e-9)), m_in, m_o, sd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="intact", choices=["intact", "no_dg"])
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install(a.arm)
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = [a.arm]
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
    cap = LOG["cap"]
    ty, src = torch.tensor(out["types"])[:128], torch.tensor(out["paired"])[:128]
    M = cap["stored"][src.clamp_min(0)]
    T = torch.ones_like(M) if cap["thorny"] is None else cap["thorny"].float()[None, :].expand_as(M)
    k = int(M.sum(1).mean().item())
    # rebuild R per step
    R, steps = None, []
    for ev in LOG["ev"]:
        if ev[0] == "full":
            R = ev[1]
        elif ev[0] == "delta":
            R = R + ev[1]
        else:
            steps.append((ev[1], ev[2], None if R is None else R.clone()))
    res = {"arm": a.arm, "cond": COND, "pattern_cells": k, "inputs": {}, "steps": {}}
    for nm, x in (("perforant", cap["pp"]), ("mossy", cap["mossy"])):
        if x is None:
            continue
        for t, tn in ((0, "repeat"), (1, "lure")):
            s_ = ty == t
            ad, mi, mo, sd = adv(x[s_], M[s_], T[s_])
            res["inputs"].setdefault(nm, {})[tn] = {"advantage_sd": ad.mean().item(), "in": mi.mean().item(), "out": mo.mean().item(), "sd": sd.mean().item()}
    for t, tn in ((0, "repeat"), (1, "lure")):
        s_ = ty == t
        rows = []
        for i, (V, r, Rk) in enumerate(steps):
            fin = ((r[s_] > 0).float() * M[s_]).sum(1).mean().item()
            fout = ((r[s_] > 0).float() * (1 - M[s_])).sum(1).mean().item()
            av = adv(V[s_], M[s_], T[s_])[0].mean().item()
            ar = None if Rk is None else adv(Rk[s_], M[s_], T[s_])[0].mean().item()
            rv = None if Rk is None else adv(Rk[s_], M[s_], T[s_])
            rows.append({"step": i, "firing_in_pattern": fin, "firing_outside": fout, "V_advantage_sd": av,
                         "R_advantage_sd": ar, "R_in": None if rv is None else rv[1].mean().item(),
                         "R_out": None if rv is None else rv[2].mean().item()})
        res["steps"][tn] = rows
    print("arm", a.arm, "pattern cells", k, "steps logged", len(steps))
    for nm, d in res["inputs"].items():
        print("  {:9s} advantage of the pattern's cells: repeat {:.2f} sd (in {:.1f}, out {:.1f}, sd {:.1f}); lure {:.2f} sd".format(
            nm, d["repeat"]["advantage_sd"], d["repeat"]["in"], d["repeat"]["out"], d["repeat"]["sd"], d["lure"]["advantage_sd"]))
    for tn, rows in res["steps"].items():
        print(" ", tn)
        for r_ in rows[::3] + [rows[-1]]:
            print("    step {:2d}: firing in pattern {:5.1f}, outside {:6.1f}; V advantage {:5.2f} sd; R advantage {} (in {}, out {})".format(
                r_["step"], r_["firing_in_pattern"], r_["firing_outside"], r_["V_advantage_sd"],
                "n/a" if r_["R_advantage_sd"] is None else "{:5.2f} sd".format(r_["R_advantage_sd"]),
                "n/a" if r_["R_in"] is None else "{:.1f}".format(r_["R_in"]), "n/a" if r_["R_out"] is None else "{:.1f}".format(r_["R_out"])))
    (RES / "e42_trace_{}.json".format(a.arm)).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
