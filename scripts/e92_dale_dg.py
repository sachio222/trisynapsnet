"""E92 (docs/e92_protocol.md): Dale-compliant sparse positive log-normal DG with co-tuned
entorhinal feature columns + independent per-neuron trial noise.

Part A (fast): Woods 2020 single-trial check + calibrated EC->DG overlaps.
Part B (21,500-cell CA3): Full Watson-wiring CA3 harness combining E92 DG/EC with E91 CA3 dynamics.

    python -I scripts/e92_dale_dg.py partA
    python -I scripts/e92_dale_dg.py ca3 u0.07 R0.8
    python -I scripts/e92_dale_dg.py ca3 u0.07 R0.67
    python -I scripts/e92_dale_dg.py ca3 u0.19 R0.8
    python -I scripts/e92_dale_dg.py ca3 u0.19 R0.67
"""
import json
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e91_ca3_dynamics as e91  # noqa: E402
import e82_inhibition as e82    # noqa: E402

torch, fd, e81 = e82.torch, e82.fd, e82.e81
inp, rc = e82.inp, e82.inp.rc
OUT_DIR = e82.r37.RESULTS

N_COLS_EC = 512
DG_N_COLS = 10
DG_SYN_PER_COL = 20
DG_LOG_SD = 1.2


class DaleConvergentDG():
    """Drop-in replacement for recognition.StreamDG:
    strictly positive (Dale's principle) sparse log-normal synapses sampled from
    n_cols random EC feature columns (syn_per_col synapses per column).
    Zero negative weights, zero learning."""

    def __init__(self, in_dim, units, k, gamma=0.95, knockout=0.25, seed=0, block=512,
                 d_ec=N_COLS_EC, n_cols=DG_N_COLS, syn_per_col=DG_SYN_PER_COL, log_sd=DG_LOG_SD,
                 per_cell_norm=False):
        self.in_dim, self.units, self.k = in_dim, units, k
        self.seed, self.block = seed, block
        self.d_ec = d_ec
        self.n_cols = n_cols
        self.syn_per_col = syn_per_col
        self.deg = n_cols * syn_per_col
        self.log_sd = log_sd
        self.per_cell_norm = per_cell_norm
        self.per_col_min = in_dim // d_ec  # 39 for 20449 // 512, 9 for 20449 // 2048

    def _block_wiring(self, start, stop):
        n = stop - start
        g = torch.Generator().manual_seed(rc.derive("e92 dale dg", self.seed, start,
                                                    self.n_cols, self.syn_per_col, self.log_sd))
        cols = torch.randint(0, self.d_ec, (n, self.n_cols), generator=g)
        idx = torch.empty((n, self.deg), dtype=torch.long)
        for ci in range(self.n_cols):
            offs = torch.randint(0, self.per_col_min, (n, self.syn_per_col), generator=g)
            idx[:, ci * self.syn_per_col:(ci + 1) * self.syn_per_col] = (
                cols[:, ci:ci + 1] + self.d_ec * offs
            )
        w = torch.exp(torch.randn((n, self.deg), generator=g) * self.log_sd)
        if self.per_cell_norm:
            # Homeostatic per-cell synaptic scaling (Turrigiano 2008): equal total synaptic weight
            # per granule cell while preserving full within-cell log-normal heavy tail.
            w = w / w.sum(dim=1, keepdim=True) * self.deg
        else:
            # Global mean scaling (ablation: leaves cell-to-cell total-weight variance)
            w = w / w.mean()
        return idx, w

    def drive(self, X):
        X = X.detach().float().cpu()
        out = torch.empty(X.shape[0], self.units)
        for start in range(0, self.units, self.block):
            stop = min(start + self.block, self.units)
            idx, w = self._block_wiring(start, stop)
            out[:, start:stop] = (X[:, idx] * w[None]).sum(dim=2)
        return out


class ColumnarInputs():
    """Drop-in replacement for e34_inputs.ListInputs / e71_run.Background:
    M=20,449 EC units organized into D=512 co-tuned feature columns (~40 units/column),
    with independent per-neuron trial noise calibrated so post-threshold EC binary overlaps
    match u (foils), u + R*(1-u) (repeats), and u + T*R*(1-u) (lures) identically to E71/E88."""

    R_VALUE = 0.80
    REL_SD = 0.197

    def __init__(self, cond, split, seed, index, pairs=None):
        self.cond = cond
        self.u, self.T = inp.parse(cond)
        share, quantiles = inp.load_values()
        self.share = share
        pairs = pairs or inp.mst_pairs()
        tp = inp.keep_fractions(pairs, self.T)

        g = torch.Generator().manual_seed(rc.derive("e34 inputs", split, seed, index))
        g_rep = torch.Generator().manual_seed(rc.derive("e71 repeat spread", split, seed, index))
        g_noise = torch.Generator().manual_seed(rc.derive("e92 neuron noise", split, seed, index))

        M = inp.N_UNITS
        D = N_COLS_EC
        col_of = torch.arange(M) % D
        half = inp.LOAD // 2
        perm = torch.randperm(inp.LOAD, generator=g)
        repeats, lures = sorted(perm[:half].tolist()), sorted(perm[half:].tolist())
        pick = torch.randint(0, len(pairs), (half,), generator=g).tolist()

        # Calibrate signal variance share v from repeat keep R (exact marginal binary overlap)
        r_mean = float(self.R_VALUE)
        rep_keeps = [min(0.99, max(0.05, r_mean * (1.0 + self.REL_SD * zz)))
                     for zz in torch.randn(half, generator=g_rep).tolist()]
        u_rep_mean = self.u + r_mean * (1.0 - self.u)
        v_study = inp.rho_for(u_rep_mean, share)
        rho_u = inp.rho_for(self.u, share)
        c_u = min(0.99, max(0.0, rho_u / max(v_study, 1e-6)))
        self.c = c_u
        a_u, b_u = math.sqrt(c_u), math.sqrt(1.0 - c_u)
        sv, sn = math.sqrt(v_study), math.sqrt(max(0.0, 1.0 - v_study))

        g0 = torch.randn(D, generator=g)
        E_s = torch.randn(inp.LOAD, D, generator=g)
        E_l = torch.randn(half, D, generator=g)
        E_f = torch.randn(half, D, generator=g)
        E_b = torch.randn(inp.N_BASELINE, D, generator=g)

        def expand_noisy(Z_feat, v_sig):
            s1, s2 = math.sqrt(v_sig), math.sqrt(max(0.0, 1.0 - v_sig))
            return s1 * Z_feat[:, col_of] + s2 * torch.randn(Z_feat.shape[0], M, generator=g_noise)

        Z_study_feat = a_u * g0[None] + b_u * E_s
        Zs = expand_noisy(Z_study_feat, v_study)

        # Repeats: SAME stimulus feature vector Z_study_feat[i], fresh per-neuron trial noise!
        # Match per-item repeat keep variation via per-item v_test (slight trial noise spread).
        Zr = torch.empty(half, M)
        rep_targets = []
        for j, (i, rk) in enumerate(zip(repeats, rep_keeps)):
            tgt = self.u + rk * (1.0 - self.u)
            rho_t = inp.rho_for(tgt, share)
            # Study has signal sqrt(v_study); test has signal sqrt(v_test) so corr = sqrt(v_study * v_test) = rho_t
            v_test = min(0.999, max(0.01, (rho_t * rho_t) / max(v_study, 1e-6)))
            s1, s2 = math.sqrt(v_test), math.sqrt(max(0.0, 1.0 - v_test))
            Zr[j] = s1 * Z_study_feat[i, col_of] + s2 * torch.randn(M, generator=g_noise)
            rep_targets.append(tgt)

        # Lures: COHERENT feature shift in Z_feat + same independent per-neuron trial noise!
        Zl = torch.empty(half, M)
        self.lure_T, self.lure_bin, self.lure_pair, self.lure_target = [], [], [], []
        for j, (i, pk) in enumerate(zip(lures, pick)):
            T = tp[pk]
            # Match E71/E88 EC binary lure target u + (T * r_mean) * (1 - u)
            tgt = self.u + (T * r_mean) * (1.0 - self.u)
            rho_t = inp.rho_for(tgt, share)
            # Latent unit correlation = v_study * (c_u + (1 - c_u) * q) = rho_t
            q = min(1.0, max(0.0, (rho_t / max(v_study, 1e-6) - c_u) / max(1.0 - c_u, 1e-6)))
            zf_lure = a_u * g0 + b_u * (q * E_s[i] + math.sqrt(max(0.0, 1.0 - q * q)) * E_l[j])
            Zl[j] = sv * zf_lure[col_of] + sn * torch.randn(M, generator=g_noise)
            self.lure_T.append(T)
            self.lure_bin.append(pairs[pk]["bin"])
            self.lure_pair.append("{}:{}".format(pairs[pk]["set"], pairs[pk]["item"]))
            self.lure_target.append(tgt)

        Zf = expand_noisy(a_u * g0[None] + b_u * E_f, v_study)
        Zb = expand_noisy(a_u * g0[None] + b_u * E_b, v_study)

        self.study = inp.to_code(Zs, share, quantiles)
        rep_codes = inp.to_code(Zr, share, quantiles)
        lure_codes = inp.to_code(Zl, share, quantiles)
        foil_codes = inp.to_code(Zf, share, quantiles)
        self.baseline = inp.to_code(Zb, share, quantiles).mean(dim=0)
        self.test = torch.cat([rep_codes, lure_codes, foil_codes])

        n_test = 3 * half
        types = [0] * half + [1] * half + [2] * half
        paired = repeats + lures + [-1] * half
        self.bins = [0] * half + self.lure_bin + [0] * half
        self.Ts = rep_keeps + self.lure_T + [float("nan")] * half
        self.target_phi = rep_targets + self.lure_target + [float("nan")] * half
        self.pair_id = [""] * half + self.lure_pair + [""] * half
        self.lst = {"study": torch.tensor([[i, 0] for i in range(inp.LOAD)]),
                    "test": torch.tensor([[inp.LOAD + k, 0] for k in range(n_test)]),
                    "types": torch.tensor(types), "paired": torch.tensor(paired)}
        self.codes = inp.Codes(torch.cat([self.study, self.test]))


def calibrate_dale_dg_gain(dg_obj, study_codes, target_k=600):
    """Calibrate dg_inhibition gain on study_codes so mean active granule cells = 600 (2%)."""
    dr = dg_obj.drive(study_codes)
    # Sort top 2048 drives per item
    vals = dr.topk(min(2048, dr.shape[1]), dim=1).values
    gain, mean_act, reached = fd.calibrate_gain(vals, target_k, fd.DG_THETA,
                                                cap=fd.dg_cap(dr.shape[1]))
    return gain, mean_act, reached


def parse_spec(spec):
    """Map named E92 DG specs to (d_ec, n_cols, syn_per_col, log_sd, per_cell_norm)."""
    specs = {
        "dg_10x20_s1.2": (512, 10, 20, 1.2, False),
        "dg_4x10_s1.0": (512, 4, 10, 1.0, False),
        "dg_4x10_s1.0_D2048": (2048, 4, 10, 1.0, True),
        "dg_8x5_s1.0_D2048": (2048, 8, 5, 1.0, True),
    }
    if spec not in specs:
        raise ValueError(f"Unknown spec {spec}; choices: {list(specs)}")
    return specs[spec]


def part_a(spec_list=None, out_name="e92_partA_dg.json"):
    """Part A: Woods 2020 single-trial check + calibrated EC->DG overlaps for named wiring specs."""
    global N_COLS_EC
    from trisynapsnet.model import entorhinal as ec
    inp.keep_fractions = e82.qk.keep_recorded
    out = {"woods": {}, "mst_dg": {}}
    g = torch.Generator().manual_seed(92)
    M, N_dg, k_dg = inp.N_UNITS, 30000, 600

    spec_list = spec_list or ["dg_10x20_s1.2", "dg_4x10_s1.0", "dg_4x10_s1.0_D2048", "dg_8x5_s1.0_D2048"]

    for name in spec_list:
        D, n_cols, syn_per_col, log_sd, per_cell_norm = parse_spec(name)
        N_COLS_EC = D
        col_of = torch.arange(M) % D
        dg = DaleConvergentDG(M, N_dg, k_dg, seed=0, d_ec=D, n_cols=n_cols,
                              syn_per_col=syn_per_col, log_sd=log_sd, per_cell_norm=per_cell_norm)
        # 1) Woods 2020 single-trial regime (LEC same ~ 0.145, diff ~ 0.07)
        noise_w = math.sqrt((1.0 - 0.145) / 0.145)
        z_bg = torch.randn(D, generator=g)
        z_od = [math.sqrt(0.48) * z_bg + math.sqrt(0.52) * torch.randn(D, generator=g) for _ in range(6)]
        t1 = torch.stack([(z[col_of] + noise_w * torch.randn(M, generator=g)).clamp(min=0) for z in z_od])
        t2 = torch.stack([(z[col_of] + noise_w * torch.randn(M, generator=g)).clamp(min=0) for z in z_od])

        def corr_rows(A, B):
            Am = A - A.mean(1, keepdim=True)
            Bm = B - B.mean(1, keepdim=True)
            return ((Am * Bm).sum(1) / (Am.norm(dim=1) * Bm.norm(dim=1)).clamp_min(1e-9))

        ec_same = corr_rows(t1, t2).mean().item()
        ec_diff = corr_rows(t1, t2.roll(1, 0)).mean().item()
        dr1, dr2 = dg.drive(t1), dg.drive(t2)
        thr1 = dr1.topk(k_dg, dim=1).values[:, -1:]
        thr2 = dr2.topk(k_dg, dim=1).values[:, -1:]
        r1, r2 = (dr1 - thr1).clamp(min=0), (dr2 - thr2).clamp(min=0)
        dg_same = corr_rows(r1, r2).mean().item()
        dg_diff = corr_rows(r1, r2.roll(1, 0)).mean().item()
        out["woods"][name] = {
            "d_ec": D, "per_cell_norm": per_cell_norm,
            "ec_same": round(ec_same, 4), "ec_diff": round(ec_diff, 4),
            "dg_same": round(dg_same, 4), "dg_diff": round(dg_diff, 4),
            "k_same": round(math.log(max(dg_same, 1e-6)) / math.log(max(ec_same, 1e-6)), 3),
        }

        # 2) Calibrated MST EC->DG check across u in {0.07, 0.19}, R in {0.8, 0.67}
        rows = {}
        for u in ("0.07", "0.19"):
            for R in (0.8, 0.67):
                ColumnarInputs.R_VALUE = R
                li = ColumnarInputs(f"u{u}_T0.68", "background", 0, 0)
                gain, mean_act, _ = calibrate_dale_dg_gain(dg, li.study, k_dg)
                ds = fd.dg_inhibition(dg.drive(li.study), gain)
                dt = fd.dg_inhibition(dg.drive(li.test), gain)
                ty = li.lst["types"]
                src = li.lst["paired"]
                def avg_phi(X_ref, X_q, mask, paired_src):
                    idxs = torch.nonzero(mask).flatten().tolist()
                    return sum(ec.pair_score(X_q[i], X_ref[int(paired_src[i])] if int(paired_src[i]) >= 0 else X_ref[i % X_ref.shape[0]])
                               for i in idxs) / max(1, len(idxs))
                ec_r = avg_phi(li.study, li.test, ty == 0, src)
                ec_l = avg_phi(li.study, li.test, ty == 1, src)
                ec_f = avg_phi(li.study, li.test, ty == 2, src)
                dg_r = avg_phi(ds, dt, ty == 0, src)
                dg_l = avg_phi(ds, dt, ty == 1, src)
                dg_f = avg_phi(ds, dt, ty == 2, src)
                eb_s, eb_t = (li.study > 0).float(), (li.test > 0).float()
                ec_fb = ((eb_t[ty == 2] @ eb_s.T) / eb_s.sum(1)[None, :]).max(1).values.mean().item()
                db_s, db_t = (ds > 0).float(), (dt > 0).float()
                dg_fb = ((db_t[ty == 2] @ db_s.T) / db_s.sum(1)[None, :]).max(1).values.mean().item()
                ec_k = (ec_l - ec_f) / max(ec_r - ec_f, 1e-6)
                dg_k = (dg_l - dg_f) / max(dg_r - dg_f, 1e-6)
                k_rep = math.log(max((dg_r - dg_f) / (1 - dg_f), 1e-6)) / math.log(max((ec_r - ec_f) / (1 - ec_f), 1e-6))
                rows[f"u{u}_R{R}"] = {
                    "dg_gain": gain, "dg_active_study": round(mean_act, 1),
                    "ec_phi_rep": round(ec_r, 4), "ec_phi_lure": round(ec_l, 4), "ec_phi_foil": round(ec_f, 4),
                    "ec_keep": round(ec_k, 4), "ec_foil_best": round(ec_fb, 4),
                    "dg_phi_rep": round(dg_r, 4), "dg_phi_lure": round(dg_l, 4), "dg_phi_foil": round(dg_f, 4),
                    "dg_keep": round(dg_k, 4), "dg_keep_ratio": round(dg_k / max(ec_k, 1e-6), 3),
                    "dg_foil_best": round(dg_fb, 4),
                    "k_dg_rep": round(k_rep, 3),
                }
        out["mst_dg"][name] = rows
    path = OUT_DIR / out_name
    path.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


def run_ca3(level, r_arg, spec="dg_4x10_s1.0_D2048"):
    """Part B: Full 21,500-cell Watson-wiring CA3 harness combining E92 DG/EC + E91 CA3 dynamics."""
    global N_COLS_EC
    R_val = float(r_arg[1:])
    cond = f"{level}_T0.68"
    d_ec, n_cols, syn_per_col, log_sd, per_cell_norm = parse_spec(spec)
    N_COLS_EC = d_ec

    e82.inp.keep_fractions = e82.qk.keep_recorded
    e82.r47.install()
    e82.e78.install()
    e91.install_drive_bursts()
    torch.set_num_threads(5)

    # Swap StreamDG -> DaleConvergentDG and ListInputs -> ColumnarInputs!
    ColumnarInputs.R_VALUE = R_val
    e82.inp.ListInputs = ColumnarInputs
    e82.REPEAT_R["value"] = None  # ColumnarInputs already handles R_val directly

    def make_dale_dg(in_dim, units, k, gamma=0.95, knockout=0.25, seed=0, block=512):
        return DaleConvergentDG(in_dim, units, k, gamma, knockout, seed=seed, block=block,
                                d_ec=d_ec, n_cols=n_cols, syn_per_col=syn_per_col, log_sd=log_sd,
                                per_cell_norm=per_cell_norm)

    rc.StreamDG = make_dale_dg

    # Calibrate DG gain on this background list's study codes (zero behaviour fit!)
    li0 = ColumnarInputs(cond, "background", 0, 0)
    dg_cal = make_dale_dg(inp.N_UNITS, 30000, 600, seed=0)
    dg_gain, dg_mean, _ = calibrate_dale_dg_gain(dg_cal, li0.study, 600)
    print(f"Calibrated Dale DG gain ({spec}, {cond}, {r_arg}): {dg_gain:.6g} (mean {dg_mean:.1f} active)", flush=True)

    # Override r47.gpath reader so capture() uses our calibrated DG gain
    orig_gpath = e82.r47.gpath
    tmp_gpath = OUT_DIR / f"e92_tmp_gains_{spec}_{level}_{r_arg}.json"
    gz = json.loads(orig_gpath(level[1:]).read_text())
    gz["dg"]["gain"] = dg_gain
    tmp_gpath.write_text(json.dumps(gz))
    e82.r47.gpath = lambda u: tmp_gpath

    try:
        c = e82.capture(cond)
    finally:
        e82.r47.gpath = orig_gpath
        if tmp_gpath.is_file():
            tmp_gpath.unlink()

    c["rates"] = fd.WATSON_RATES

    out_path = OUT_DIR / f"e92_ca3_{spec}_{level}_{r_arg}.json"
    res = json.loads(out_path.read_text()) if out_path.is_file() else {}
    row = res.setdefault(cond, {})

    # Measure actual EC keep on this list so keep_ratio is reported against both E47's 0.681 and actual EC
    from trisynapsnet.model import entorhinal as ec_mod
    ty_ec, src_ec = li0.lst["types"], li0.lst["paired"]
    def _ec_avg(mask):
        idxs = torch.nonzero(mask).flatten().tolist()
        return sum(ec_mod.pair_score(li0.test[i], li0.study[int(src_ec[i])] if int(src_ec[i]) >= 0 else li0.study[i % li0.study.shape[0]])
                   for i in idxs) / max(1, len(idxs))
    ec_r, ec_l, ec_f = _ec_avg(ty_ec == 0), _ec_avg(ty_ec == 1), _ec_avg(ty_ec == 2)
    ec_keep_actual = (ec_l - ec_f) / max(ec_r - ec_f, 1e-6)

    for variant in ("burst_only", "burst_win150"):
        for arm in ("control", "0.74"):
            key = f"{variant}_{arm}"
            if key in row:
                print(cond, r_arg, spec, key, "already done", flush=True)
                continue
            r = e91.run_arm(c, arm, cond, variant)
            r["dg_spec"] = spec
            r["repeat_R"] = R_val
            r["ec_phi_rep"] = round(ec_r, 4)
            r["ec_keep_actual"] = round(ec_keep_actual, 4)
            r["keep_ratio_actual"] = round(r["ca3_keep"] / max(ec_keep_actual, 1e-6), 3)
            row[key] = r
            summary = {k: v for k, v in r.items() if k != "bisection"}
            print(cond, r_arg, spec, key, json.dumps(summary), flush=True)
            out_path.write_text(json.dumps(res, indent=1))


def main():
    cmd = sys.argv[1]
    if cmd == "partA":
        part_a()
    elif cmd == "ca3":
        level, r_arg = sys.argv[2], sys.argv[3]
        spec = sys.argv[4] if len(sys.argv) > 4 else "dg_10x20_s1.2"
        run_ca3(level, r_arg, spec)
    else:
        raise ValueError(cmd)


if __name__ == "__main__":
    main()
