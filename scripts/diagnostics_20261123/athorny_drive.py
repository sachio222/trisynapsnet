"""Unscored diagnostic: why no athorny CA3 cell stores in the evaluation candidate (twenty-third
amendment, cand_p0.09). One gain list (background seed 0, list 0, 128 study drawings) is studied at
the candidate's study gain with a logged copy of foundations.step_dynamics. For every cell it records
each input term over the 56 ms study window (mossy excitation, mossy feedforward inhibition,
perforant input before and after the cortical feedforward inhibition, recurrent input, pooled
feedback inhibition), its threshold, and its closest approach to threshold; then reports them by cell
type, in units (one recurrent unitary EPSP, 0.56 mV) and in mV. Counterfactual studies at the same
gain change one athorny factor at a time and count athorny cells that store. Nothing is scored.

    python scripts/diagnostics_20261123/athorny_drive.py \
        --out results/diagnostics_20261123/athorny_drive.json
"""
import argparse
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
_spec = importlib.util.spec_from_file_location("e10_candidate", REPO / "scripts" / "e10_candidate.py")
cand = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cand)
fd, pl, ci, sw, bh, rc = cand.fd, cand.pl, cand.ci, cand.sw, cand.bh, cand.rc

MV = fd.RECURRENT_EPSP_MV            # mV per unit
TERMS = ("mossy", "mossy_ffi", "pp_raw", "cortical_ffi", "pp_net", "recurrent", "feedback_inh",
         "net", "V")
# counterfactual knobs, all None in the candidate as it is
CF = {"athorny_inh": None, "athorny_no_cortical": False, "athorny_pp": None, "athorny_rec": None,
      "athorny_theta": None, "pp_no_ach": False}
LOG = []


def logged_step(state, ext, rec, fire, n_steps, mossy=None, facilitation=None, ffi=None, ffi_from=1,
                ffi_until=None, step0=0, count_from=0, mossy_single=None):
    """foundations.step_dynamics (the candidate's study path: no adaptation at study, no change-23
    rule for thorny cells) with the cortical feedforward inhibition of
    e10_cortical_inhibition.inhibited applied here, every input term logged per cell, and the
    counterfactual knobs of CF."""
    c = fire.cells
    t = c.thorny
    a = (~t).float()
    raw = ext
    if CF["pp_no_ach"]:
        raw = raw / fd.ach_at(fd.SETTINGS[sw.NAME], "study")["pp"]
    rho = ci.STATE["rho"] * (ci.STATE["recall_factor"] if ci.STATE["phase"] == "recall" else 1.0)
    cortical = rho * raw.mean(dim=1, keepdim=True) * torch.ones_like(raw)
    if CF["athorny_pp"] is not None:
        raw = raw * torch.where(t, torch.tensor(1.0), torch.tensor(float(CF["athorny_pp"])))
    if CF["athorny_no_cortical"]:
        cortical = cortical * t.float()
    ext = raw - cortical
    if CF["athorny_inh"] is not None:
        c.inh_scale = torch.where(t, torch.tensor(1.0), torch.tensor(float(CF["athorny_inh"])))
    if CF["athorny_theta"] is not None and not getattr(c, "_cf_theta", False):
        c.theta = torch.where(t, c.theta, c.theta * float(CF["athorny_theta"]))
        c._cf_theta = True
    rec_scale = None if CF["athorny_rec"] is None else torch.where(
        t, torch.tensor(1.0), torch.tensor(float(CF["athorny_rec"])))

    V, age, inh, syn = state.V.clone(), state.age.clone(), state.inh.clone(), state.exc.clone()
    w = state.w.clone()
    ruled = c.has_rule_d
    since, left, acc = state.since.clone(), state.left.clone(), state.acc.clone()
    r = fire.rates(V, w)
    window = None
    if ruled:
        if state.fresh:
            left = torch.where(c.rule_d & (r > 0), torch.full_like(left, c.burst_steps - 1), left)
        window = c.rule_d & (r > 0) & (left > 0)
    out = c.output(r, age, window)
    used = out.clone()
    R = rec.full(used)
    last = torch.zeros(V.shape[0], dtype=torch.long)
    spikes = torch.zeros(V.shape)
    keep = math.exp(-fd.DT_MS / fd.IPSC_DECAY_MS)
    keep_e = math.exp(-fd.DT_MS / fd.EPSC_DECAY_MS)
    per_step = fd.DT_MS / 1000.0
    theta = c.theta.float() if torch.is_tensor(c.theta) else torch.full_like(V, float(c.theta))
    sums = {k: torch.zeros_like(V) for k in TERMS}
    peak_margin = torch.full_like(V, -1e9)
    first_fire = torch.full(V.shape, -1, dtype=torch.long)
    trace = []

    def parts(step):
        Rs = R if rec_scale is None else R * rec_scale
        m = torch.zeros_like(V)
        if mossy is not None:
            m = m + fd.facilitated(mossy, facilitation, step)
        if mossy_single is not None:
            m = m + mossy_single
        f = torch.zeros_like(V)
        if ffi is not None and ffi_from <= step and (ffi_until is None or step < ffi_until):
            f = ffi * torch.ones_like(V)
        return Rs, m, f

    def excitation(step):
        Rs, m, f = parts(step)
        return Rs + ext + m - f

    for k in range(n_steps):
        Rs, m, f = parts(step0 + k)
        syn = keep_e * syn + (1.0 - keep_e) * (Rs + ext + m - f)
        if fire.k is None:
            inh = keep * inh + (1.0 - keep) * fire.gain * out.sum(dim=1, keepdim=True)
        V = c.decay * V + (1.0 - c.decay) * (syn - inh * c.inh_scale)
        fb = inh * c.inh_scale
        for key, val in (("mossy", m), ("mossy_ffi", f), ("pp_raw", raw), ("cortical_ffi", cortical),
                         ("pp_net", ext), ("recurrent", Rs), ("feedback_inh", fb),
                         ("net", Rs + ext + m - f - fb), ("V", V)):
            sums[key] += val
        margin = V - theta * (c.fi_c + w)
        peak_margin = torch.maximum(peak_margin, margin)
        new = fire.rates(V, w)
        first_fire = torch.where((first_fire < 0) & (new > 0), torch.full_like(first_fire, k), first_fire)
        trace.append({"thorny": {"recurrent": Rs[t].mean().item(), "mossy": m[t].mean().item(),
                                 "feedback_inh": fb[t].mean().item(), "V": V[t].mean().item(),
                                 "firing": (new[t] > 0).float().sum().item()},
                      "athorny": {"recurrent": Rs[~t].mean().item() if (~t).any() else 0.0,
                                  "feedback_inh": fb[~t].mean().item() if (~t).any() else 0.0,
                                  "pp_net": ext[~t].mean().item() if (~t).any() else 0.0,
                                  "V": V[~t].mean().item() if (~t).any() else 0.0,
                                  "firing": (new[~t] > 0).float().sum().item()}})
        age = torch.where(new > 0, torch.where(r > 0, age + 1, torch.zeros_like(age)),
                          torch.zeros_like(age))
        if ruled:
            since = since + 1
            start = c.rule_d & (new > 0) & ~(r > 0) & (left == 0) & (since >= c.rearm_steps)
            left = torch.where(start, torch.full_like(left, c.burst_steps), left)
            window = c.rule_d & (left > 0) & fire.above(V)
        rate_now = c.firing(new, age, window)
        if ruled:
            acc = acc + rate_now * per_step
            whole = torch.floor(acc + 1e-6)
            acc = acc - whole
            since = torch.where(whole >= 1, torch.zeros_like(since), since)
            left = (left - 1).clamp_min(0)
        out = rate_now * c.out
        if c.beta is not None:
            w = w * c.adapt_keep + c.beta * rate_now * per_step
        diff = out - used
        move = (diff.abs() > fd.OUT_TOL) | ((out > 0) != (used > 0))
        if move.any():
            change = torch.where(move, diff, torch.zeros_like(diff))
            R = R + rec.delta(change)
            used = used + change
        flipped = ((new > 0) != (r > 0)).any(dim=1)
        last[flipped] = k + 1
        if k >= count_from:
            spikes += rate_now * per_step
        r = new
    E = excitation(step0 + n_steps)
    if fire.k is None:
        target = c.rate(E - fire.gain * out.sum(dim=1, keepdim=True) * c.inh_scale, w)
    else:
        target = fire.rates(E, w)
    fixed = ((target - r).abs() <= fd.RATE_TOL_HZ).all(dim=1)
    final = fd.State(V, age, inh, syn, w, since, left, acc)
    final.spikes = spikes
    stored = spikes >= fd.SPIKES_TO_JOIN
    LOG.append({"means": {k: v / n_steps for k, v in sums.items()}, "peak_margin": peak_margin,
                "theta": theta * c.fi_c, "thorny": t.clone(), "stored": stored.clone(),
                "first_fire": first_fire, "trace": trace})
    return final, last, fixed, stored


def summarise(log):
    """Mean of each term by type and storage over drawings, the best athorny cell per drawing,
    and the step trace averaged over drawings."""
    groups = {"thorny_stored": (True, True), "thorny_not": (True, False),
              "athorny_stored": (False, True), "athorny_not": (False, False)}
    acc = {g: {k: 0.0 for k in TERMS} for g in groups}
    counts = {g: 0 for g in groups}
    best = []
    first_thorny = []
    for e in log:
        t, s = e["thorny"], e["stored"]
        for g, (ty, st) in groups.items():
            sel = (t if ty else ~t) & (s if st else ~s)
            nsel = int(sel.sum().item())
            if nsel == 0:
                continue
            counts[g] += nsel
            for k in TERMS:
                acc[g][k] += e["means"][k][sel].sum().item()
        am = torch.where(~t, e["peak_margin"], torch.full_like(e["peak_margin"], -1e9))
        b, j = am.view(-1).max(dim=0)
        row = {k: e["means"][k].view(-1)[j].item() for k in TERMS}
        row["peak_margin"] = b.item()
        row["threshold"] = e["theta"].view(-1)[j].item()
        best.append(row)
        ff = e["first_fire"][t & s]
        if ff.numel():
            first_thorny.append(ff.float().mean().item())
    by_group = {}
    for g in groups:
        n = max(counts[g], 1)
        by_group[g] = {"cell_events": counts[g],
                       "units": {k: acc[g][k] / n for k in TERMS},
                       "mV": {k: acc[g][k] / n * MV for k in TERMS}}
    margins = torch.tensor([b["peak_margin"] for b in best])
    i = int(margins.argmax().item())
    steps = len(log[0]["trace"])
    trace = []
    for k in range(steps):
        row = {}
        for ty in ("thorny", "athorny"):
            row[ty] = {key: sum(e["trace"][k][ty][key] for e in log) / len(log)
                       for key in log[0]["trace"][k][ty]}
        trace.append(row)
    return {"by_group": by_group,
            "best_athorny_peak_margin_units": {"max": margins.max().item(),
                                               "median": margins.median().item(),
                                               "mean": margins.mean().item()},
            "best_athorny_overall": {"drawing": i, **best[i],
                                     "peak_margin_mV": best[i]["peak_margin"] * MV},
            "best_athorny_median_drawing_terms_units": {
                k: float(torch.tensor([b[k] for b in best]).median().item()) for k in TERMS + ("threshold",)},
            "mean_first_step_thorny_stored": sum(first_thorny) / max(len(first_thorny), 1),
            "trace_means_per_step": trace}


def study(s, cfg, gin, base, gain):
    LOG.clear()
    with sw.sweep_rules(s):
        parts = sw.dt.sc.study_parts_of(sw.NAME, cfg, gin, base)
        batches = fd.batches_of(parts, len(gin))
        res = fd.run_batches(batches, s, gain, None, sw.NAME)
        log = fd.study_log(res, batches)
        cells = fd.make_cells(s, batches[0]["theta"], batches[0]["thorny"], phase="study")
    th = batches[0]["thorny"][0]
    theta = batches[0]["theta"][0]
    types = {}
    for name, sel in (("thorny", th), ("athorny", ~th)):
        tv = theta[sel]
        types[name] = {"cells": int(sel.sum().item()),
                       "rheobase_units_median": tv.median().item(),
                       "rheobase_mV_median": tv.median().item() * MV,
                       "rheobase_units_q25_q75": [tv.quantile(0.25).item(), tv.quantile(0.75).item()],
                       "rate_threshold_factor_c": float(cells.fi_c if not torch.is_tensor(cells.fi_c)
                                                        else cells.fi_c[0][sel].mean().item()),
                       "rate_scale_K_hz": float(cells.fi_gain if not torch.is_tensor(cells.fi_gain)
                                                else cells.fi_gain[0][sel].mean().item()),
                       "feedback_inhibition_scale": cells.inh_scale[0][sel].mean().item(),
                       "burst_hz_at_study": cells.burst_hz[0][sel].mean().item(),
                       "max_rate_hz": cells.rmax[0][sel].mean().item()}
    return log, types


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--out", default=str(REPO / "results" / "diagnostics_20261123" / "athorny_drive.json"))
    p.add_argument("--threads", type=int, default=2)
    args = p.parse_args(argv)
    t0 = time.time()
    name, plateau = cand.CANDIDATES[0]
    gains = json.loads((REPO / "results" / "e10_candidate.json").read_text())["points"][name]
    gain = gains["study"]["gain"]
    cfg, base, codes, baseline = cand.setup(args.threads)
    gin = sw.list_inputs([(0, sw.study_codes(codes, 0, cand.SHARE))], cfg)
    keep_step = ci.step
    ci.step = logged_step
    out = {"candidate": name, "plateau_share": plateau, "study_gain": gain,
           "list": "background seed 0, list 0 (a gain list), 128 study drawings",
           "mV_per_unit": MV, "window_ms": fd.STUDY_WINDOW_MS, "step_ms": fd.DT_MS,
           "encoding_state_at_study": dict(zip(fd.ACH_PARTS, fd.ACH)),
           "rho_cortical_ffi_at_study": None, "runs": {}}
    try:
        with cand.candidate(plateau) as s:
            out["rho_cortical_ffi_at_study"] = ci.STATE["rho"]
            # the unpatched study at the same gain, to confirm the logged copy changes nothing
            ci.step = keep_step
            with sw.sweep_rules(s):
                parts = sw.dt.sc.study_parts_of(sw.NAME, cfg, gin, base)
                batches = fd.batches_of(parts, len(gin))
                fd.step_dynamics = keep_step
                ref = fd.study_log(fd.run_batches(batches, s, gain, None, sw.NAME), batches)
            fd.step_dynamics = logged_step
            ci.step = logged_step
            cases = [("candidate", {}),
                     ("athorny_inhibition_x1", {"athorny_inh": 1.0}),
                     ("athorny_no_cortical_ffi", {"athorny_no_cortical": True}),
                     ("athorny_inh_x1_and_no_cortical_ffi", {"athorny_inh": 1.0,
                                                             "athorny_no_cortical": True}),
                     ("athorny_recurrent_x2.36_no_ach", {"athorny_rec": 1 / 0.424}),
                     ("athorny_perforant_x1.55_no_ach", {"athorny_pp": 1 / 0.645}),
                     ("athorny_threshold_x0.5", {"athorny_theta": 0.5}),
                     # not candidates for a fix: they locate the term that blocks
                     ("athorny_feedback_inh_x0", {"athorny_inh": 0.0}),
                     ("athorny_inh_x1_and_recurrent_x2.36", {"athorny_inh": 1.0,
                                                             "athorny_rec": 1 / 0.424}),
                     ("athorny_perforant_x4", {"athorny_pp": 4.0}),
                     ("athorny_perforant_x16", {"athorny_pp": 16.0}),
                     ("athorny_perforant_x64", {"athorny_pp": 64.0})]
            for label, knobs in cases:
                t1 = time.time()
                CF.update({"athorny_inh": None, "athorny_no_cortical": False, "athorny_pp": None,
                           "athorny_rec": None, "athorny_theta": None, "pp_no_ach": False})
                CF.update(knobs)
                log, types = study(s, cfg, gin, base, gain)
                run = {"knobs": knobs, "study_log": log, "seconds": time.time() - t1}
                if label == "candidate":
                    run["types"] = types
                    run["unpatched_study_log"] = ref
                    run["logged_copy_equals_unpatched"] = (
                        abs(ref["mean_cells"] - log["mean_cells"]) < 1e-9
                        and abs(ref["stored_athorny_share"] - log["stored_athorny_share"]) < 1e-12)
                    run["drive"] = summarise(LOG)
                else:
                    sm = summarise(LOG)
                    run["best_athorny_peak_margin_units"] = sm["best_athorny_peak_margin_units"]
                    run["athorny_stored_cell_events"] = sm["by_group"]["athorny_stored"]["cell_events"]
                print("{}: {:.1f} cells per drawing, athorny share {:.3%} ({:.0f} s)".format(
                    label, log["mean_cells"], log["stored_athorny_share"], run["seconds"]), flush=True)
                out["runs"][label] = run
    finally:
        ci.step = keep_step
    out["seconds"] = time.time() - t0
    out["peak_rss_gb"] = rc.peak_rss_gb()
    Path(args.out).write_text(json.dumps(out, indent=1, default=str))
    d = out["runs"]["candidate"]["drive"]
    print(json.dumps({g: v["mV"] for g, v in d["by_group"].items()}, indent=1))
    print(json.dumps(d["best_athorny_overall"], indent=1))


if __name__ == "__main__":
    main()
