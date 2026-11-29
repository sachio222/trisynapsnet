"""E82 (docs/e82_protocol.md): athorny share of the pooled feedback inhibition at the human input count.

Uses E81's harness: one list per overlap level, recall from silence, every
recall-window call kept, the 21,500-cell copy built as in E81. Each arm sets
every athorny cell's inh_scale to s on the copied cells.

    python -I scripts/e82_inhibition.py budget          # part a: drive budget at E81's state (s 1.83)
    python -I scripts/e82_inhibition.py ends            # part b: s 0.92 and 3.66
    python -I scripts/e82_inhibition.py bisect LO HI    # part c: bisect s (control, u0.07)
"""
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e81_dynamics as e81  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37, e78 = e81.torch, e81.fd, e81.pr, e81.sc, e81.ci, e81.inp, e81.qk, e81.r47, e81.r37, e81.e78
CAP, KEEP, DYN = e81.CAP, e81.KEEP, e81.DYN
N = 21500
OUT = r37.RESULTS / "e82_inhibition.json"
OUT83 = r37.RESULTS / "e83_watson.json"
S_MODEL = fd.ATHORNY_INHIBITION
ENDS = (fd.ATHORNY_INHIBITION_RANGE["apool_half"], fd.ATHORNY_INHIBITION_RANGE["apool_double"])
E81_M = {"u0.07_T0.68": 0.5752, "u0.19_T0.68": 0.5381}
E81_J = {"u0.07_T0.68": 430.2, "u0.19_T0.68": 428.0}


REPEAT_R = {"value": None}


def capture(cond):
    """Run E81's list for one level and return everything an arm needs. With
    REPEAT_R set (E88), test repeats and lures vary as E71's: repeats keep R x
    (1 + 0.197 z) of the studied code, lures T x R."""
    if REPEAT_R["value"] is not None:
        import e71_run as e71
        e71.p39.R["value"] = REPEAT_R["value"]
        e71.install_spread()
        e71.inp.ListInputs = e71.Background
    CAP.clear()
    KEEP.clear()
    e78.CALLS["start"] = 0
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r47.OVER)
        rates, ltp = s["rates"], s["rec_ltp"]
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
    assert e78.CALLS["start"] > 0 and KEEP, "silent start or capture missing"
    mem = CAP["mem"]
    S0, Wcap = mem.S.float(), CAP["W"].float()
    stored0 = (mem.stored > 0).float()
    thorny0 = CAP["study"].thorny.bool().reshape(-1)
    n0 = S0.shape[0]
    Wrec = KEEP[0][1].W.float()
    nz = Wcap > 0
    factor = (Wrec[nz] / Wcap[nz]).mean().item()
    ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
    return dict(n0=n0, S0=S0, stored0=stored0, thorny0=thorny0, factor=factor, rates=rates, ltp=ltp,
                rep=(ty == 0) & (src >= 0), foil=ty == 2, src=src, lure=(ty == 1) & (src >= 0))


def build(c, arm):
    """The 21,500-cell copy and its weights for one arm, the generator used as in E81."""
    gen = torch.Generator().manual_seed(81)
    n0 = c["n0"]
    reps = N // n0
    idx = torch.cat([torch.randperm(n0, generator=gen) for _ in range(reps)] +
                    [torch.randperm(n0, generator=gen)[:N - reps * n0]])
    thorny = c["thorny0"][idx]
    S = fd.recurrent_scale(N, thorny, c["rates"], 81).float()
    stored = c["stored0"][:, idx]
    W = e81.weights(arm, S, stored, gen, c["ltp"])
    return idx, thorny, S, stored, W


def set_s(calls, thorny, s):
    for _, _, fire, _, _ in calls:
        cells = fire.cells
        th = cells.thorny.bool() if torch.is_tensor(cells.thorny) else thorny
        cells.inh_scale = torch.where(th, torch.tensor(1.0), torch.tensor(float(s)))


def scores(c, J, stored, thorny):
    rep, foil, src = c["rep"], c["foil"], c["src"]
    nj = J.sum(1)
    exact = ((J[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
    share = ((J[rep] * stored[src[rep]]).sum(1) / nj[rep].clamp_min(1)).mean().item()
    foil_best = ((J[foil] @ stored.T) / stored.sum(1)[None, :]).max(1).values.mean().item()
    ath = ((J * (~thorny)[None, :].float()).sum() / J.sum().clamp_min(1)).item()
    return {"joined_all": round(nj.mean().item(), 1), "athorny_share_of_joined": round(ath, 3),
            "exact_copy_overlap": round(exact, 3), "stored_share_of_joined": round(share, 3),
            "foil_best_overlap": round(foil_best, 3)}


def join_multiple(cells, n_counted, thorny_type):
    """Net input over rheobase at which a cell gives one spike in the counted
    window at a steady rate (no burst, adaptation left out): K ln(x / c) =
    1 / window. An athorny cell bursts at onset, so it joins on crossing c."""
    fi_gain = float(torch.as_tensor(cells.fi_gain).flatten()[0])
    fi_c = float(torch.as_tensor(cells.fi_c).flatten()[0])
    if not thorny_type:
        return fi_c
    rate = 1.0 / (n_counted * fd.DT_MS / 1000.0)
    return fi_c * math.exp(rate / fi_gain)


def budget(c, cond):
    """Part a: drive budget by cell group at E81's state (control, s 1.83)."""
    idx, thorny, _, stored, W = build(c, "control")
    calls = e81.scaled_calls(idx, c["n0"], W, c["factor"])
    set_s(calls, thorny, S_MODEL)
    m = E81_M[cond]
    rows = []
    for ext, rec, fire, n, kw in calls:
        g0 = fire.gain
        fire.gain = g0 * m
        try:
            st, _, _, joined = DYN(fd.State(torch.zeros_like(ext)), ext, rec, fire, n, **kw)
        finally:
            fire.gain = g0
        cf = kw.get("count_from", 0)
        n_counted = n - cf
        out_mean = st.spikes / (n_counted * fd.DT_MS / 1000.0) * fire.cells.out
        Wd = rec.W
        a_src, t_src = (~thorny).float()[None, :], thorny.float()[None, :]
        R_A = (out_mean * a_src) @ Wd
        R_T = (out_mean * t_src) @ Wd
        mossy = kw.get("mossy")
        if mossy is not None:
            mossy = sum(fd.facilitated(mossy, kw.get("facilitation"), kw.get("step0", 0) + k) for k in range(n)) / n
        F = ext.clone()
        if mossy is not None:
            F = F + mossy
        if kw.get("mossy_single") is not None:
            F = F + kw["mossy_single"]
        ffi = kw.get("ffi")
        if ffi is not None:
            lo, hi = kw.get("ffi_from", 1), kw.get("ffi_until") or n
            share = max(0, min(n, hi) - max(0, lo)) / n
            F = F - ffi * share
        theta = fire.cells.theta
        theta = theta.float() if torch.is_tensor(theta) else torch.full_like(F, float(theta))
        theta = theta.expand_as(F) if theta.dim() < F.dim() or theta.shape != F.shape else theta
        I = st.inh.expand_as(F) * fire.cells.inh_scale
        rows.append(dict(F=F, R_A=R_A, R_T=R_T, I=I, theta=theta, joined=joined,
                         j_T=join_multiple(fire.cells, n_counted, True), j_A=join_multiple(fire.cells, n_counted, False)))
    cat = {k: torch.cat([r[k] for r in rows]) for k in ("F", "R_A", "R_T", "I", "theta", "joined")}
    j_T, j_A = rows[0]["j_T"], rows[0]["j_A"]
    B = cat["F"].shape[0]
    ath = (~thorny)[None, :].expand(B, N)
    mem = torch.zeros(B, N, dtype=torch.bool)
    rep, src = c["rep"], c["src"]
    mem[rep] = (stored[src[rep]] > 0) & thorny[None, :]
    groups = {"athorny_joined": ath & cat["joined"], "athorny_not_joined": ath & ~cat["joined"],
              "thorny_memory": mem, "thorny_other": (~ath) & ~mem}
    E = cat["F"] + cat["R_A"] + cat["R_T"]
    res = {"cond": cond, "s": round(S_MODEL, 3), "m": m, "j_T": round(j_T, 3), "j_A": round(j_A, 3),
           "sanity": scores(c, cat["joined"].float(), stored, thorny), "groups": {}}
    for gname, gm in groups.items():
        if gm.sum() == 0:
            continue
        med = lambda x: round(x[gm].median().item(), 2)  # noqa: E731
        res["groups"][gname] = {"cells": int(gm.sum()), "F": med(cat["F"]), "R_from_athorny": med(cat["R_A"]),
                                "R_from_thorny": med(cat["R_T"]), "I_times_s": med(cat["I"]), "theta": med(cat["theta"]),
                                "net_over_theta": med((E - cat["I"]) / cat["theta"]),
                                "R_share_of_E": med((cat["R_A"] + cat["R_T"]) / E)}
    # s_A: median joined athorny cell's excitation above its join level, over
    # the median thorny memory cell's, both in this (athorny) state
    a_m = groups["athorny_joined"]
    num = (E - j_A * cat["theta"])[a_m].median().item()
    den = (E - j_T * cat["theta"])[mem].median().item()
    num10 = (E - j_A * cat["theta"])[a_m].quantile(0.10).item()
    res["s_A_median"] = round(num / den, 3)
    res["s_A_weakest_tenth"] = round(num10 / den, 3)
    res["athorny_R_ratio_onto_athorny_over_thorny_memory"] = round(
        cat["R_A"][a_m].median().item() / cat["R_A"][mem].median().item(), 3)
    res["athorny_R_ratio_onto_athorny_over_thorny_other"] = round(
        cat["R_A"][a_m].median().item() / cat["R_A"][groups["thorny_other"]].median().item(), 3)
    return res


def set_mossy(calls, f):
    """E85: multiply the recall calls' mossy excitation (burst and single) and
    its feedforward inhibition by f."""
    for _, _, _, _, kw in calls:
        for k in ("mossy", "mossy_single", "ffi"):
            if kw.get(k) is not None:
                kw[k] = kw[k] * f


E47_INPUT_KEEP = {"u0.07_T0.68": 0.6815, "u0.19_T0.68": 0.6813}


def keep_ratio(c, J, stored, cond):
    """E86: CA3 lure keep over the input keep, as scripts/e37_score.py: (lure phi
    with source - foil phi with reference) / (repeat phi - foil phi), phi the
    pair score of joined cells against a stored pattern; foils' reference is
    stored pattern k mod n, as scripts/e34_run.py."""
    from trisynapsnet.model import entorhinal as ec
    src, n = c["src"], stored.shape[0]

    def phi(rows, pats):
        return sum(ec.pair_score(J[k], stored[p]) for k, p in zip(rows, pats)) / max(1, len(rows))
    rep_i = torch.nonzero(c["rep"]).flatten().tolist()
    lure_i = torch.nonzero(c["lure"]).flatten().tolist()
    foil_i = torch.nonzero(c["foil"]).flatten().tolist()
    p_rep = phi(rep_i, [int(src[k]) for k in rep_i])
    p_lure = phi(lure_i, [int(src[k]) for k in lure_i])
    p_foil = phi(foil_i, [k % n for k in foil_i])
    keep = (p_lure - p_foil) / (p_rep - p_foil)
    return {"phi_repeat": round(p_rep, 4), "phi_lure": round(p_lure, 4), "phi_foil": round(p_foil, 4),
            "ca3_keep": round(keep, 4), "keep_ratio": round(keep / E47_INPUT_KEEP[cond], 3),
            "lures": len(lure_i)}


def ff_ranking(calls, J):
    """E87: per item, the cells with the highest feedforward input over
    rheobase (perforant + mossy averaged over the window with its
    facilitation + single mossy - feedforward inhibition times its share of
    the window; no recurrent input), as many as joined in the dynamics."""
    rows = []
    for ext, _, fire, n, kw in calls:
        F = ext.clone()
        mossy = kw.get("mossy")
        if mossy is not None:
            F = F + sum(fd.facilitated(mossy, kw.get("facilitation"), kw.get("step0", 0) + k) for k in range(n)) / n
        if kw.get("mossy_single") is not None:
            F = F + kw["mossy_single"]
        if kw.get("ffi") is not None:
            lo, hi = kw.get("ffi_from", 1), kw.get("ffi_until") or n
            F = F - kw["ffi"] * max(0, min(n, hi) - max(0, lo)) / n
        theta = fire.cells.theta
        theta = theta.float() if torch.is_tensor(theta) else torch.full_like(F, float(theta))
        rows.append(F / theta.expand_as(F))
    R = torch.cat(rows)
    out = torch.zeros_like(J)
    for i in range(R.shape[0]):
        k = int(J[i].sum().item())
        if k:
            out[i, R[i].topk(k).indices] = 1.0
    return out


def arm_run(c, arm, s, mossy=1.0, cond=None, ff=False):
    idx, thorny, _, stored, W = build(c, arm)
    d = round(e81.separation(W, stored, thorny), 2)
    calls = e81.scaled_calls(idx, c["n0"], W, c["factor"])
    set_s(calls, thorny, s)
    if mossy != 1.0:
        set_mossy(calls, mossy)
    t0 = time.time()
    m, trace = e81.fit(calls, stored.sum(1).mean().item())
    J = e81.window(calls, m)
    r = {"N": N, "arm": arm, "s": round(s, 3), "d_measured": d, "m": round(m, 4), "bisection": trace}
    r.update(scores(c, J, stored, thorny))
    if cond is not None:
        r.update(keep_ratio(c, J, stored, cond))
    if ff:
        Jf = ff_ranking(calls, J)
        r["feedforward_ranking"] = dict(scores(c, Jf, stored, thorny), **keep_ratio(c, Jf, stored, cond))
    r["seconds"] = round(time.time() - t0, 1)
    del W, calls
    return r


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "budget"
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e78.install()
    torch.set_num_threads(8)
    res = json.loads(OUT.read_text()) if OUT.is_file() else {}
    conds = ["u0.07_T0.68"] if mode == "bisect" else ["u0.07_T0.68", "u0.19_T0.68"]
    level = [a for a in sys.argv[2:] if a.startswith("u0.")]
    if "e88" in sys.argv[1:]:
        REPEAT_R["value"] = float([a for a in sys.argv[2:] if a.startswith("R")][0][1:])
    if level:
        conds = [k for k in conds if k.startswith(level[0])]
    for cond in conds:
        c = capture(cond)
        row = res.setdefault(cond, {})
        if mode == "budget":
            b = budget(c, cond)
            row["budget"] = b
            print(cond, json.dumps(b), flush=True)
            print(cond, "sanity: E81 joined %.1f, here %.1f" % (E81_J[cond], b["sanity"]["joined_all"]), flush=True)
        elif mode == "ends":
            for s in ENDS:
                for arm in ("control", "0.29"):
                    r = arm_run(c, arm, s)
                    row["{}_s{:.2f}".format(arm, s)] = r
                    print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                    OUT.write_text(json.dumps(res, indent=1))
        elif mode == "bisect":
            lo, hi = float(sys.argv[2]), float(sys.argv[3])
            steps = row.setdefault("bisect", [])
            for _ in range(5):
                mid = 0.5 * (lo + hi)
                r = arm_run(c, "control", mid)
                steps.append(r)
                print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                OUT.write_text(json.dumps(res, indent=1))
                lo, hi = (mid, hi) if r["athorny_share_of_joined"] >= 0.5 else (lo, mid)
            row["s_star"] = round(0.5 * (lo + hi), 3)
        elif mode == "watson":
            # E83 (docs/e83_protocol.md): wiring drawn from Watson 2025 rates
            c["rates"] = fd.WATSON_RATES
            out83 = json.loads(OUT83.read_text()) if OUT83.is_file() else {}
            row83 = out83.setdefault(cond, {})
            todo = [(S_MODEL, "control"), (S_MODEL, "0.29")]
            if cond == "u0.07_T0.68":
                todo += [(0.91, "control"), (0.52, "control")]
            mossy = 1.0
            if "e88" in sys.argv[1:]:
                # E88 (docs/e88_protocol.md): repeats as variable as recorded, mossy x 1
                R = REPEAT_R["value"]
                OUT88 = r37.RESULTS / "e88_repeat_R{}_{}.json".format(R, cond.split("_")[0])
                out88 = json.loads(OUT88.read_text()) if OUT88.is_file() else {}
                row88 = out88.setdefault(cond, {})
                for arm in ("0.74", "control"):
                    r = arm_run(c, arm, S_MODEL, 5.0, cond)
                    r["rates"], r["mossy_recall"], r["repeat_R"] = "watson", 1.0, R
                    row88[arm] = r
                    print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                    OUT88.write_text(json.dumps(out88, indent=1))
                continue
            if "e87" in sys.argv[1:]:
                # E87 (docs/e87_protocol.md): where a lure's recall is lost, mossy x 1
                OUT87 = r37.RESULTS / "e87_lure_{}.json".format(cond.split("_")[0])
                out87 = json.loads(OUT87.read_text()) if OUT87.is_file() else {}
                row87 = out87.setdefault(cond, {})
                for arm in ("0.74", "control", "none"):
                    r = arm_run(c, arm, S_MODEL, 5.0, cond, ff=(arm != "none"))
                    r["rates"], r["mossy_recall"] = "watson", 1.0
                    row87[arm] = r
                    print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                    OUT87.write_text(json.dumps(out87, indent=1))
                continue
            if "e86" in sys.argv[1:]:
                # E86 (docs/e86_protocol.md): lure keep ratio, mossy at recall x 0.2 and x 1
                OUT86 = r37.RESULTS / "e86_keep_{}.json".format(cond.split("_")[0])
                out86 = json.loads(OUT86.read_text()) if OUT86.is_file() else {}
                row86 = out86.setdefault(cond, {})
                for f in (1.0, 5.0):
                    for arm in ("0.74", "control"):
                        r = arm_run(c, arm, S_MODEL, f, cond)
                        r["rates"], r["mossy_recall"] = "watson", round(0.2 * f, 2)
                        row86["{}_mossy{:.1f}".format(arm, 0.2 * f)] = r
                        print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                        OUT86.write_text(json.dumps(out86, indent=1))
                continue
            if "e85" in sys.argv[1:]:
                # E85 (docs/e85_protocol.md): mossy drive at recall x 1 (x 5 on the x 0.2 in use)
                OUT85 = r37.RESULTS / "e85_dentate_recall_{}.json".format(cond.split("_")[0])
                out83 = json.loads(OUT85.read_text()) if OUT85.is_file() else {}
                row83 = out83.setdefault(cond, {})
                todo, OUT83_here, mossy = [(S_MODEL, "0.74"), (S_MODEL, "control")], OUT85, 5.0
            elif "e84" in sys.argv[1:]:
                # E84 (docs/e84_protocol.md): recorded strengthening ends, Watson wiring, s 1.83
                OUT84 = r37.RESULTS / "e84_watson_ends.json"
                out83, row83 = (json.loads(OUT84.read_text()) if OUT84.is_file() else {}), None
                row83 = out83.setdefault(cond, {})
                todo = [(S_MODEL, "0.74"), (S_MODEL, "0.23")]
                OUT83_here = OUT84
            else:
                OUT83_here = OUT83
            for s, arm in todo:
                r = arm_run(c, arm, s, mossy)
                r["rates"] = "watson"
                r["mossy_recall"] = round(0.2 * mossy, 2)
                row83["{}_s{:.2f}".format(arm, s)] = r
                print(cond, json.dumps({k: v for k, v in r.items() if k != "bisection"}), flush=True)
                OUT83_here.write_text(json.dumps(out83, indent=1))
            continue
        OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
