"""E74 (docs/e74_protocol.md): recurrent output per firing cell in the model's recall dynamics, one list per overlap level.

Nothing in the model changes. A hook on the recall window's dynamics call keeps
each item's feedforward input, the cells that join and their spikes in the
window; static competition is then run from the same inputs at the measured
output per cell, with the model's record and with E73's top-edge record.

    python -I scripts/e74_output.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e66_completion as e66  # noqa: E402
import e72_binding as b72  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, top, FAC = e66.CAP, e66.top, e66.FAC
OUT = {}


def install():
    e66.install()
    dyn = ci._step

    def step_dynamics(state, ext, rec, fire, n_steps, **kw):
        res = dyn(state, ext, rec, fire, n_steps, **kw)
        if CAP.get("live"):
            OUT.setdefault("calls", []).append((kw.get("step0", 0), n_steps, kw.get("count_from", 0)))
            if kw.get("step0", 0) == 0 and n_steps == fd.steps_of(fd.RECALL_WINDOW_MS):
                OUT.setdefault("spikes", []).append(res[0].spikes.float())
                OUT.setdefault("joined", []).append(res[3].float())
        return res

    ci._step = step_dynamics


def static(ff, W, u, k, thorny_only, thorny):
    f = ff.clone()
    if thorny_only:
        f[:, ~thorny] = -1e9
    a = top(f, k)
    for _ in range(e66.ROUNDS):
        r = f + u * (a @ W)
        if thorny_only:
            r[:, ~thorny] = -1e9
        a = top(r, k)
    return a


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    res = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        CAP.clear()
        OUT.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        blocks = [b[2:] for b in CAP["blocks"] if b[0] == 0 and b[1] == fd.steps_of(fd.RECALL_WINDOW_MS)]
        ext = torch.cat([b[0] for b in blocks])
        ff = ext + torch.cat([b[1] * FAC + b[2] - b[3] for b in blocks]) - CAP["study"].theta.float()[None, :]
        spikes, joined = torch.cat(OUT["spikes"]), torch.cat(OUT["joined"])
        ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
        assert joined.shape[0] == len(ty) == ff.shape[0], (joined.shape, len(ty), ff.shape)
        mem = CAP["mem"]
        stored = (mem.stored > 0).float()
        thorny = CAP["study"].thorny.bool()
        rep = (ty == 0) & (src >= 0)

        def own(a):
            return ((a[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()

        n_j = joined.sum(1)
        sp_t = (spikes * joined * thorny.float()[None, :]).sum(1) / (joined * thorny.float()[None, :]).sum(1).clamp_min(1)
        sp_a = (spikes * joined * (~thorny).float()[None, :]).sum(1) / (joined * (~thorny).float()[None, :]).sum(1).clamp_min(1)
        ath = ((joined * (~thorny).float()[None, :]).sum(1) / n_j.clamp_min(1))
        u_eff = 0.97 * ((spikes * joined).sum(1) / n_j.clamp_min(1))
        ff_top = top(ff, 68)
        k = int(round(n_j[rep].mean().item()))
        row = {
            "calls_per_list": sorted(set(map(tuple, OUT["calls"]))),
            "exact_copy_overlap_from_hook": round(own(joined), 3),
            "cells_joined_repeats": round(n_j[rep].mean().item(), 1),
            "spikes_per_joined_thorny": round(sp_t[rep].mean().item(), 2),
            "spikes_per_joined_athorny": round(sp_a[rep].mean().item(), 2),
            "athorny_share_of_joined": round(ath[rep].mean().item(), 3),
            "u_eff_repeats": round(u_eff[rep].mean().item(), 2),
            "u_eff_all_items": round(u_eff.mean().item(), 2),
            "joined_in_ff_top68": round(((joined * ff_top).sum(1) / n_j.clamp_min(1))[rep].mean().item(), 3),
            "ff_only_top68_exact": round(own(ff_top), 3),
        }
        W, S = CAP["W"].float(), mem.S
        W0 = (S * fd.REC_BASE).clone().fill_diagonal_(0.0).float()
        P = b72.rebuild(stored, (S > 0).float(), 0.09, 0.737, torch.Generator().manual_seed(73))
        Wt = (W0 + (P * S) * ((r47.OVER["rec_ltp"] - 1.0) * fd.REC_BASE)).fill_diagonal_(0.0).float()
        ue = row["u_eff_repeats"]
        for rec_name, Wx in (("model", W), ("top_edge", Wt)):
            for t_only in (True, False):
                for u in (1.0, ue):
                    key = "static_{}_{}_u{}".format(rec_name, "thorny" if t_only else "all", "_eff" if u == ue else "1")
                    row[key] = round(own(static(ff, Wx, u, 68, t_only, thorny)), 3)
        row["k_joined_used_for_reference"] = k
        res[cond] = row
        print(cond, json.dumps(row), flush=True)
    (r37.RESULTS / "e74_output.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
