"""Builds E10's calibration, checks, scores and tables from results/e10_*.json.

    python scripts/make_e10_table.py --calibrate   thresholds and the
                                                   reproduction checks, from
                                                   the background run only
    python scripts/make_e10_table.py --check       exits 1 unless the checks
                                                   in the calibration passed
    python scripts/make_e10_table.py               scores and tables

E10 (docs/e10_protocol.md) recalls each list under forty-six conditions,
one result file each, results/e10_<split>_n128_d1_<condition>.json: two
reproduction conditions on E9's model (e9_ec, e9_dg1.9); the full model
with every fix on (full, the main condition; fix 4 is the readout); six
knockouts, the full model with one fix removed (ko_record, ko_inhibition,
ko_mossy, ko_ec_ca1, ko_naive, ko_celltypes); and, each on the full model,
the 1 Hz, 3 Hz and 10 Hz in-vivo mossy values (mossy0.86, mossy1.59,
mossy3.02), CA3
activity targets of 5% and 14% (target5, target14), the slice threshold
(theta7.3), the bounds on the share of athorny CA3 cells (athorny12,
athorny34), the lowest and highest measured potentiation (ltp_low,
ltp_high), the deep and superficial connection rates (rates_watson), equal
thresholds for both cell types and two other measured ratios
(athorny_theta1, athorny_theta0.60, athorny_theta0.345), the in-vivo upper
bound on mossy facilitation (facil_high), the other measured spread of
thresholds within a type and none (spread_watson, spread0), athorny cells
without their onset burst (noburst), half and twice the feedback inhibition
onto athorny cells (apool_half, apool_double), and feedforward inhibition
delivered only to contacted cells (localffi).

--calibrate reads the background files and writes results/e10_calibration.json:
for each condition, readout (R1, CA1 comparator; R2, final-state support;
R3, starting-state familiarity; R3s, the starting state's self-support)
and arm, the two thresholds that give young adults' p(old | repeat) 0.812
and p(new | foil) 0.820 on background lists, and for the intact model and
the thinned perforant paths the thresholds for adults 60 to 74 (0.822,
0.734; Stark and colleagues 2013, Table 2). It runs the reproduction
check: e9_ec and e9_dg1.9 must equal E9's EC-on control and DG 1.9
condition on every readout and arm (results/e9_background_n128_d1_ec.json
and _dg1.9.json) and give E9's young-adult thresholds
(results/e9_calibration.json). "passed" is true only if every difference
is 0; otherwise --calibrate and --check exit 1, and scripts/run_e10.sh
stops before the evaluation run.

The default run scores the evaluation files (seeds 300 to 309) and writes
results/e10_scores.json and the tables in results/e10.md below the line
"## Tables" (text above it is kept). Each prediction is scored as
docs/e10_protocol.md fixes it. Values are means over seeds; the numbers
after ± are one standard deviation over seeds. Signal detection measures
(protocol item 33) are computed per seed from the same responses that give
the task's rates.
"""

import argparse
import importlib.util
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / "{}.py".format(name))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


E9T = _load("make_e9_table")
E8C = E9T.E8C
E8B = E8C.E8B
RESULTS = REPO / "results"
CALIBRATION = RESULTS / "e10_calibration.json"
SCORES = RESULTS / "e10_scores.json"
TABLES = RESULTS / "e10.md"
GAINS = RESULTS / "e10_gains.json"
E9_CALIBRATION = RESULTS / "e9_calibration.json"
REPRO = {"e9_ec": "ec", "e9_dg1.9": "dg1.9"}
KNOCKOUTS = ("ko_record", "ko_inhibition", "ko_mossy", "ko_ec_ca1", "ko_naive", "ko_celltypes",
             "ko_ach", "ko_adapt", "ko_graded", "ko_rearm")
RANGES = ("mossy0.86", "mossy1.59", "mossy3.02", "target5", "target14", "theta7.3", "athorny12",
          "athorny34", "ltp_low", "ltp_high", "rates_watson", "athorny_theta1",
          "athorny_theta0.60", "athorny_theta0.345", "facil_high", "spread_watson", "spread0",
          "noburst", "apool_half", "apool_double", "ach_rec0.524", "ach_rec0.52", "ach_rec0.94",
          "ach_mossy1", "ach_ffi0.293", "ach_pp1", "ach_pp1.12", "ach_fbi0.86", "ach_burst0",
          "ach_burst1", "ach_recall", "adapt_tau50", "adapt_athorny0.63", "adapt_study",
          "n2", "n14", "n27", "eta0.82", "eta2.13", "express_ca1", "ach_mossy1.7", "rearm130",
          "rearm260", "inh0.86", "pp0", "pp_f1")
CONDITIONS = tuple(REPRO) + ("full",) + KNOCKOUTS + RANGES + ("localffi",)
NEW = tuple(c for c in CONDITIONS if c not in REPRO)
INHIBITION = tuple(c for c in NEW if c != "ko_inhibition")
CELL_TYPES = tuple(c for c in NEW if c != "ko_celltypes")
MAIN = "full"
CONDITION_NAMES = {
    "e9_ec": "E9's EC-on control (reproduction)",
    "e9_dg1.9": "E9's model at 1.9 units (reproduction control)",
    "full": "the full model, every fix on (main)",
    "ko_record": "full model, DG record restored (knockout of fix 1)",
    "ko_inhibition": "full model, E9's k-winners rule in DG and CA3 (knockout of fix 2)",
    "ko_mossy": "full model, mossy input at slice strength without feedforward inhibition "
                "(knockout of fix 3)",
    "ko_ec_ca1": "full model, no direct EC input to CA1 (knockout of fix 5)",
    "ko_naive": "full model, synapses silent before learning (knockout of fix 6)",
    "ko_celltypes": "full model, one CA3 cell type (knockout of fix 7)",
    "ko_ach": "full model, no cholinergic encoding state at study (knockout of change 18)",
    "ko_adapt": "full model, no spike-frequency adaptation (knockout of change 20)",
    "ko_graded": "full model, every eligible synapse potentiates at once, f = 1 (knockout of "
                 "change 21)",
    "ko_rearm": "full model, athorny cells burst at every onset of firing (knockout of change 23)",
    "mossy0.86": "full at the 1 Hz mossy values (0.86 units, -5.93; the earlier main)",
    "mossy1.59": "full at the 3 Hz mossy values (1.59 units, -6.91)",
    "mossy3.02": "full at the 10 Hz mossy values (3.02 units, -3.91)",
    "target5": "full, CA3 target 5%",
    "target14": "full, CA3 target 14%",
    "theta7.3": "full, CA3 threshold 7.3 units",
    "athorny12": "full, 12% athorny CA3 cells",
    "athorny34": "full, 34% athorny CA3 cells",
    "ltp_low": "full, lowest measured potentiation (x 1.55 recurrent, x 1.321 perforant)",
    "ltp_high": "full, highest measured potentiation (x 3.19 recurrent, x 1.567 perforant)",
    "rates_watson": "full, connection rates by depth (Watson, Vargas-Barroso and Jonas 2025)",
    "athorny_theta1": "full, athorny threshold equal to thorny",
    "athorny_theta0.60": "full, athorny threshold x 0.60 (deep against superficial rheobase)",
    "athorny_theta0.345": "full, athorny threshold x 0.345 (rheobase in models)",
    "facil_high": "full, mossy facilitation up to 501% (in vivo, 20 Hz train)",
    "spread_watson": "full, threshold spread within type from Watson and colleagues 2025",
    "spread0": "full, one threshold per cell type",
    "noburst": "full, athorny cells without their onset burst",
    "apool_half": "full, half the feedback inhibition onto athorny cells (x 0.91)",
    "apool_double": "full, twice the feedback inhibition onto athorny cells (x 3.66)",
    "ach_rec0.524": "full, recurrent synapses x 0.524 at study (Kremin and Hasselmo 2007)",
    "ach_rec0.52": "full, recurrent synapses x 0.52 at study (Vogt and Regehr 2001)",
    "ach_rec0.94": "full, recurrent synapses x 0.937 at study (light-released ACh, Humphries 2023)",
    "ach_mossy1": "full, mossy excitation unchanged at study",
    "ach_ffi0.293": "full, mossy feedforward inhibition x 0.293 at study",
    "ach_pp1": "full, perforant synapses unchanged at study",
    "ach_pp1.12": "full, perforant synapses x 1.122 at study (light-released ACh, Humphries 2023)",
    "ach_fbi0.86": "full, feedback inhibition x 0.86 in the encoding state (Humphries 2023)",
    "ach_burst0": "full, no athorny onset burst at study",
    "ach_burst1": "full, athorny onset burst unchanged at study",
    "adapt_tau50": "full, adaptation time constant 50 ms (CA1 medium AHP)",
    "adapt_athorny0.63": "full, athorny adaptation 0.627 per spike (model ratio)",
    "adapt_study": "full, adaptation also at study under the encoding state",
    "ach_recall": "full, the cholinergic encoding state at study and at recall",
    "n2": "full, potentiation at 2 spikes per picture (f 0.026)",
    "n14": "full, potentiation at 14 spikes per picture (f 0.183)",
    "n27": "full, potentiation at 27 spikes per picture (f 0.353)",
    "eta0.82": "full, 0.82% potentiation per spike (f 0.063)",
    "eta2.13": "full, 2.13% potentiation per spike (f 0.164)",
    "express_ca1": "full, potentiation expressed over 3 to 22.5 s (CA1 time course)",
    "ach_mossy1.7": "full, mossy excitation x 1.7 at study (endogenous M2 tone)",
    "rearm130": "full, athorny cells can burst again 130 ms after a whole spike",
    "rearm260": "full, athorny cells can burst again 260 ms after a whole spike",
    "inh0.86": "full, recall gain = study gain / 0.86 (perisomatic IPSC ratio)",
    "pp0": "full, no perforant synapse potentiates within the list (lower bound)",
    "pp_f1": "full, every eligible perforant synapse potentiates at once (upper bound)",
    "localffi": "full, feedforward inhibition to contacted thorny cells only (check)"}
# What each knockout's effect is read on: the difference from the full
# model, per seed, for each readout (closer lures, fixed thresholds, intact
# model).
KNOCKOUT_MEASURES = ("ldi", "rec", "rates lure old", "rates lure similar", "rates foil old",
                     "rates repeat old")
READOUTS = E8C.READOUTS
READOUT_NAMES = E9T.READOUT_NAMES
YOUNG_TARGETS, OLDER_TARGETS = E8C.YOUNG_TARGETS, E8C.OLDER_TARGETS
YOUNG_SIMILAR_LURE, YOUNG_REC, YOUNG_OLD_LURE = 0.476, 0.786, 0.403
OLDER_ARMS, PP_ARMS = E8C.OLDER_ARMS, E8C.PP_ARMS
E8B.ARM_NAMES.setdefault("ca1_partial", "CA1, 57% of cells removed")
E8B.ARM_NAMES.setdefault("no_ca1", "No CA1")
ARMS = ("intact", "no_recurrent", "no_ca3", "no_dg", "pp_keep0.75", "pp_keep0.5",
        "pp_keep0.25", "ca1_partial", "no_ca1", "vc_baseline", "no_hippocampus")
SETS = E8B.SETS
mean = E8B.mean
TYPE_NAMES = E9T.TYPE_NAMES
# E9's evaluation values (results/e9.md, closer lures, fixed thresholds,
# intact model) that prediction 7 compares the reproduction control with.
E9_EVALUATION = {("r1", "ldi"): 0.260, ("r1", "rec"): 0.743,
                 ("r1", "rates lure similar"): 0.483, ("r1", "rates lure old"): 0.046,
                 ("r2", "rates foil old"): 0.379}
SDT_PAIRS = (("repeat", "foil"), ("lure", "foil"), ("repeat", "lure"))
GROUPINGS = {"old": "old = yes", "old_or_similar": "old or similar = yes"}


def path(split, condition):
    return RESULTS / "e10_{}_n128_d1_{}.json".format(split, condition)


def e9_path(split, condition):
    return RESULTS / "e9_{}_n128_d1_{}.json".format(split, condition)


def load_split(split, conditions=CONDITIONS):
    records = {}
    for c in conditions:
        rec = json.loads(path(split, c).read_text())
        if not rec["complete"]:
            raise SystemExit("{} is incomplete".format(path(split, c).name))
        rec["args"] = dict(rec["args"], arms=rec.get("arms", rec["args"]["arms"]))
        records[c] = rec
    return records


# ---------------------------------------------------------------- checks

def checks(records, e9_records, e9_cal, cal):
    """The reproduction check: each reproduction condition equals E9's
    condition on every readout and arm, and gives E9's thresholds."""
    out = {"signals": {}, "thresholds": {}}
    ok = True
    for c, e9c in REPRO.items():
        ref = e9_records.get(e9c) if e9_records else None
        if ref is None or c not in records:
            out["signals"][c] = {"error": "E9's {} file or this condition is missing".format(e9c)}
            ok = False
            continue
        d = E9T.max_difference(records[c], ref)
        out["signals"][c] = d
        ok = ok and "error" not in d and all(v == 0 for v in d.values())
        if e9_cal is None:
            out["thresholds"][c] = float("inf")
            ok = False
            continue
        t = E9T.threshold_difference(cal["conditions"][c]["thresholds"],
                                     {"thresholds": e9_cal["conditions"][e9c]["thresholds"]})
        out["thresholds"][c] = t
        ok = ok and t == 0
    out["passed"] = bool(ok)
    return out


# ---------------------------------------------------------------- calibration

def calibrate(records, e9_records=None, e9_cal=None, edges=None):
    cal = {"source": {c: "results/{}".format(path("background", c).name) for c in records},
           "targets": {"young": YOUNG_TARGETS, "older": OLDER_TARGETS}, "bin_edges": edges,
           "conditions": {}}
    for c, rec in records.items():
        thr = {r: {} for r in READOUTS}
        older = {r: {} for r in READOUTS}
        for r in READOUTS:
            for arm in rec["args"]["arms"]:
                if not E8C.has_signal(r, arm):
                    continue
                thr[r][arm] = E8C.thresholds(rec, r, arm, YOUNG_TARGETS)
                if arm in OLDER_ARMS:
                    older[r][arm] = E8C.thresholds(rec, r, arm, OLDER_TARGETS)
        cal["conditions"][c] = {"thresholds": thr, "older": older}
    cal["checks"] = checks(records, e9_records, e9_cal, cal)
    return cal


def condition_cal(cal, c):
    return E9T.condition_cal(cal, c)


# ---------------------------------------------------------------- signal detection

def z(p):
    return NormalDist().inv_cdf(p)


def loglinear(count, n):
    """Rate with the log-linear correction: 0.5 added to the count of yes
    answers and 1 to the number of items, for every rate (so that no rate is
    0 or 1)."""
    return (count + 0.5) / (n + 1.0)


def dprime_c(hit, fa):
    """d' = z(H) - z(F) and c = -(z(H) + z(F)) / 2."""
    zh, zf = z(hit), z(fa)
    return zh - zf, -(zh + zf) / 2


def auc(a, b):
    """Area under the ROC curve for signals a (should be higher) against b:
    P(a > b) + P(a = b) / 2 over all pairs, the trapezoidal area of the
    empirical ROC."""
    a = torch.as_tensor(a, dtype=torch.float64).flatten()
    b = torch.as_tensor(b, dtype=torch.float64).flatten()
    if len(a) == 0 or len(b) == 0:
        return float("nan")
    allv = torch.cat([a, b])
    order = allv.argsort()
    ranks = torch.empty_like(allv)
    sv = allv[order]
    i = 0
    n = len(allv)
    while i < n:
        j = i
        while j + 1 < n and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    ra = ranks[:len(a)].sum().item()
    return (ra - len(a) * (len(a) + 1) / 2.0) / (len(a) * len(b))


def seed_sdt(items, readout, arm, thr, edges, which):
    """Per seed: d', c (both groupings) for each pair, and AUC from the
    continuous signal, on one lure set."""
    types, bins, keep = E8B.lure_set(items, which, edges)
    s = E8B.floats(items["signal"][readout][arm])
    types, s = types[keep], s[keep]
    p = bh.respond(s, thr)
    yes = {"old": p[:, 0], "old_or_similar": p[:, 0] + p[:, 1]}
    idx = {"repeat": 0, "lure": 1, "foil": 2}
    out = {}
    for g, y in yes.items():
        for a, b in SDT_PAIRS:
            ma, mb = types == idx[a], types == idx[b]
            h = loglinear(y[ma].sum().item(), int(ma.sum()))
            f = loglinear(y[mb].sum().item(), int(mb.sum()))
            d, c = dprime_c(h, f)
            out["{} {}-{} dprime".format(g, a, b)] = d
            out["{} {}-{} c".format(g, a, b)] = c
    for a, b in SDT_PAIRS:
        out["auc {}-{}".format(a, b)] = auc(s[types == idx[a]], s[types == idx[b]])
    return out


def human_sdt(h):
    """People's d' and c from the rates in Stark and colleagues 2013, Table 2
    (no rate there is 0 or 1, so no correction)."""
    out = {}
    yes = {"old": {t: h[t]["old"] for t in h},
           "old_or_similar": {t: h[t]["old"] + h[t]["similar"] for t in h}}
    for g, y in yes.items():
        for a, b in SDT_PAIRS:
            d, c = dprime_c(y[a], y[b])
            out["{} {}-{} dprime".format(g, a, b)] = d
            out["{} {}-{} c".format(g, a, b)] = c
    return out


def sdt_record(record, cal, readout, which, mode="fixed"):
    """{arm: {key: summary over seeds}} of the signal detection measures."""
    out = {}
    for arm in record["args"]["arms"]:
        if mode != "fixed" and not E8C.has_signal(readout, arm):
            continue
        thr = E8C.thresholds_for(cal, readout, arm, mode)
        per_seed = [seed_sdt(record["per_seed"][s], readout, arm, thr, cal["bin_edges"], which)
                    for s in sorted(record["per_seed"], key=int)]
        out[arm] = {k: E8B.summarise([p[k] for p in per_seed]) for k in per_seed[0]}
    return out


# ---------------------------------------------------------------- scoring

def with_no_ca1(scored, readout, n_seeds):
    """No CA1: the comparator has nothing to compare, so every answer is new
    (as without a hippocampus); CA3's readouts are the intact model's, since
    nothing in the model feeds CA1 back to CA3."""
    if readout == "r1":
        flat = E8B.flatten(E8B.no_hippocampus())
        scored["no_ca1"] = {k: E8B.summarise([v] * n_seeds) for k, v in flat.items()}
    elif "intact" in scored:
        scored["no_ca1"] = scored["intact"]
    return scored


def score_all(records, cal):
    """{condition: (fixed, own, older, sdt)}, each {(readout, set): {arm: summary}}."""
    out = {}
    for c, rec in records.items():
        cc = condition_cal(cal, c)
        n = len(rec["per_seed"])
        fixed = {(r, w): with_no_ca1(E8C.score_record(rec, cc, r, w, "fixed"), r, n)
                 for r in READOUTS for w in SETS}
        own = {(r, w): E8C.score_record(rec, cc, r, w, "own") for r in READOUTS for w in SETS}
        older = {(r, w): E8C.score_record(rec, cc, r, w, "older") for r in READOUTS for w in SETS}
        sdt = {(r, w): sdt_record(rec, cc, r, w) for r in READOUTS for w in SETS}
        out[c] = (fixed, own, older, sdt)
    return out


nanmean = E9T.nanmean
per_seed_share = E9T.per_seed_share
is_type = E9T.is_type
sign_test = E9T.sign_test
verdict = E9T.verdict
fmt = E9T.fmt


def per_seed_field(record, arm, field, select, transform=None):
    """Per seed: the mean of a logged CA3 field (optionally transformed)
    over the items select(types, level, paired) picks."""
    out = []
    for s in sorted(record["per_seed"], key=int):
        items = record["per_seed"][s]
        ca3 = items["ca3"].get(arm)
        if not ca3 or field not in ca3:
            out.append(float("nan"))
            continue
        types = torch.tensor(items["types"])
        level = torch.tensor(items["level"])
        paired = torch.tensor(items["paired"])
        v = torch.tensor(ca3[field], dtype=torch.float64)
        if transform is not None:
            v = transform(v)
        v = v[select(types, level, paired)]
        out.append(v.mean().item() if len(v) else float("nan"))
    return out


def at_least_half(v):
    return (v >= 0.5).double()


def ca3_summary(record, arm="intact"):
    """The logged CA3 quantities, per seed and as means over seeds. Every
    value reads the stored list or the logs, never a readout."""
    rows = {}
    is3 = lambda lv: (lambda ty, le, pa: (ty == 3) & (le == lv))  # noqa: E731
    for lv in range(1, 6):
        rows["closer lures C{} overlapping their studied pattern by half".format(lv)] = \
            per_seed_field(record, arm, "paired_overlap", is3(lv), at_least_half)
    for t in (0, 1, 2):
        rows["{} overlapping any stored pattern by half".format(TYPE_NAMES[t])] = \
            per_seed_field(record, arm, "best_overlap", is_type(t), at_least_half)
    rows["repeats overlapping their own pattern by half"] = per_seed_field(
        record, arm, "paired_overlap", is_type(0), at_least_half)
    for t in (0, 3, 1, 2):
        rows["sustained share of target, {}".format(TYPE_NAMES[t])] = per_seed_field(
            record, arm, "sustained_share", is_type(t))
    for lv in range(1, 6):
        rows["sustained share of target, closer lures C{}".format(lv)] = per_seed_field(
            record, arm, "sustained_share", is3(lv))
    for t in (0, 3, 1, 2):
        rows["starting cells, {}".format(TYPE_NAMES[t])] = per_seed_field(
            record, arm, "cue_cells", is_type(t))
        rows["final cells under input, {}".format(TYPE_NAMES[t])] = per_seed_field(
            record, arm, "final_cells", is_type(t))
        rows["silent under input, {}".format(TYPE_NAMES[t])] = per_seed_field(
            record, arm, "final_cells", is_type(t), lambda v: (v == 0).double())
    rows["repeats on their own pattern exactly"] = per_seed_share(record, arm, "exact_paired",
                                                                  is_type(0))
    rows["foils on a stored pattern exactly"] = per_seed_share(record, arm, "exact_any",
                                                               is_type(2))
    for t in (0, 3, 2):
        rows["rounds, {}".format(TYPE_NAMES[t])] = per_seed_share(record, arm, "rounds",
                                                                  is_type(t))
    any_item = lambda ty, le, pa: ty >= 0  # noqa: E731
    fixed = per_seed_share(record, arm, "fixed", any_item)
    rows["items without a fixed point under input"] = [1 - v for v in fixed]
    rows["items alternating under input"] = per_seed_share(record, arm, "cycle", any_item)
    after = per_seed_share(record, arm, "after_fixed", any_item)
    rows["items without a fixed point after withdrawal"] = [1 - v for v in after]
    for t in (0, 3, 2):
        rows["final state's share in DG's own pattern, {}".format(TYPE_NAMES[t])] = \
            per_seed_share(record, arm, "dg_follow", is_type(t))
    rows["athorny cells active under input, any item"] = per_seed_field(
        record, arm, "athorny_final", any_item)
    return {k: {"mean": nanmean(v), "values": v} for k, v in rows.items()}


def dg_summary(record):
    """Logged only: DG overlap of repeats and lures with their studied
    drawing's DG pattern, the smallest repeat overlap, DG activity at test,
    and the study log (DG and stored CA3 pattern sizes)."""
    out = E9T.dg_overlap_summary(record)
    smallest, cells, study = [], [], []
    for s in sorted(record["per_seed"], key=int):
        items = record["per_seed"][s]
        types = torch.tensor(items["types"])
        ov = torch.tensor(items["dg_paired_overlap"], dtype=torch.float64)
        if (types == 0).any():
            smallest.append(ov[types == 0].min().item())
        if items.get("dg_cells"):
            cells.append(torch.tensor(items["dg_cells"], dtype=torch.float64).mean().item())
        study += items.get("study", [])
    out["smallest repeat overlap"] = min(smallest) if smallest else float("nan")
    out["DG cells at test"] = nanmean(cells)
    for key in ("dg_cells_mean", "stored_cells_mean", "stored_cells_min", "stored_cells_max"):
        vals = [x[key] for x in study if key in x]
        out["study " + key] = nanmean(vals)
    out["study stored_empty"] = sum(x.get("stored_empty", 0) for x in study)
    out["study drawings above DG saturation"] = sum(x.get("dg_above_saturation", 0)
                                                    for x in study)
    out["study athorny cells"] = nanmean([x["athorny_cells"] for x in study
                                          if "athorny_cells" in x])
    out["study stored athorny cells"] = sum(x.get("stored_athorny_cells", 0) for x in study)
    out["study stored cells"] = sum(x.get("stored_cells_total", 0) for x in study)
    out["study athorny share of stored cells"] = (
        out["study stored athorny cells"] / out["study stored cells"]
        if out["study stored cells"] else float("nan"))
    cells = sum(x.get("ca3_cells", 0) for x in study)
    out["study athorny share of cells"] = (
        sum(x.get("athorny_cells", 0) for x in study) / cells if cells else float("nan"))
    return out


def h1(record):
    s = ca3_summary(record)
    lure = s["closer lures C1 overlapping their studied pattern by half"]
    foil = s["foils overlapping any stored pattern by half"]
    by_level = [s["closer lures C{} overlapping their studied pattern by half".format(lv)]["mean"]
                for lv in range(1, 6)]
    diff = lure["mean"] - foil["mean"]
    falls = E8B.monotone(by_level, falling_with_level=True)
    pos, neg, p = sign_test([a - b for a, b in zip(lure["values"], foil["values"])])
    alt = diff > 0.10 and falls
    null = diff < 0.10
    return verdict(alt, null), ("C1 lures overlapping their studied pattern by half {:.3f}, foils "
                                "overlapping any stored pattern by half {:.3f} (difference {:.3f}; "
                                "{} of {} seeds higher, p = {:.3g}); by level {}{}").format(
        lure["mean"], foil["mean"], diff, pos, len(lure["values"]), p, fmt(by_level),
        " (falls)" if falls else "")


def h2(record):
    s = ca3_summary(record)
    rep = s["sustained share of target, repeats"]
    foil = s["sustained share of target, foils"]
    by_level = [s["sustained share of target, closer lures C{}".format(lv)]["mean"]
                for lv in range(1, 6)]
    if any(math.isnan(x) for x in [rep["mean"], foil["mean"]]):
        return "not defined", "no sustained activity logged (k-winners-take-all)"
    diff = rep["mean"] - foil["mean"]
    falls = E8B.monotone(by_level, falling_with_level=True)
    pos, neg, p = sign_test([a - b for a, b in zip(rep["values"], foil["values"])])
    alt = diff > 0.10 and falls
    null = abs(diff) < 0.10
    return verdict(alt, null), ("sustained share of the target, repeats {:.3f}, foils {:.3f} "
                                "(foils lower by {:.3f}; {} of {} seeds, p = {:.3g}); closer lures "
                                "by level {}{}").format(
        rep["mean"], foil["mean"], diff, pos, len(rep["values"]), p, fmt(by_level),
        " (falls)" if falls else "")


def h3(fixed, readout="r1"):
    s = fixed[(readout, "close")]["intact"]
    sim, rec = mean(s, "rates lure similar"), mean(s, "rec")
    foil, ldi = mean(s, "rates foil old"), mean(s, "ldi")
    alt = (abs(sim - YOUNG_SIMILAR_LURE) <= 0.15 and abs(rec - YOUNG_REC) <= 0.10
           and foil <= 0.10 and ldi > 0)
    null = abs(sim - YOUNG_SIMILAR_LURE) > 0.15
    return verdict(alt, null), ("p(similar | lure) {:.3f} (people 0.476), REC {:.3f} (0.786), "
                                "p(old | foil) {:.3f}, LDI {:.3f}").format(sim, rec, foil, ldi)


def h4(fixed, readout="r1"):
    s = fixed[(readout, "close")]["intact"]
    o = mean(s, "rates lure old")
    return verdict(o < 0.253, o >= 0.253), "p(old | lure) {:.3f} (people 0.403; limit 0.253)".format(o)


def h5(fixed, readout="r1"):
    f = fixed[(readout, "close")]
    a, b = f["intact"], f.get("ca1_partial")
    if b is None:
        return "not run", "no partial CA1 arm"
    d = {k: mean(b, k) - mean(a, k) for k in ("rates repeat new", "rates lure new",
                                              "rates lure old", "rates foil old")}
    alt = (d["rates repeat new"] > 0.05 and d["rates lure new"] > 0.05
           and d["rates lure old"] <= 0.05 and d["rates foil old"] <= 0.05)
    null = d["rates repeat new"] < 0.05 and d["rates lure new"] < 0.05
    return verdict(alt, null), ("with 57% of CA1 removed, change in p(new | repeat) {:+.3f}, "
                                "p(new | lure) {:+.3f}, p(old | lure) {:+.3f}, p(old | foil) "
                                "{:+.3f}").format(*d.values())


def prediction_13(scores, main=None):
    """Prediction 13: the full model against the knockout without fix 5, under R1, intact. A run
    without ko_ec_ca1 (the twenty-fifth amendment's candidates) reports it as not run."""
    main = MAIN if main is None else main
    if "ko_ec_ca1" not in scores:
        return ("13", "not run", "no ko_ec_ca1 condition in this run")
    a5 = scores["ko_ec_ca1"][3][("r1", "close")]["intact"]
    b5 = scores[main][3][("r1", "close")]["intact"]
    parts, held = [], True
    for pair in ("repeat-foil", "repeat-lure"):
        x, y = mean(a5, "auc " + pair), mean(b5, "auc " + pair)
        held = held and y > x
        parts.append("AUC({}) {:.3f} without fix 5, {:.3f} with it".format(pair, x, y))
    return ("13", "held" if held else "failed", "R1, intact: " + "; ".join(parts))


def prediction_10(records, conditions=NEW):
    """Prediction 10, without recurrent synapses: R2, R3 and R3s are 0 for
    every item and, under feedback inhibition, no activity is sustained. The
    row's text states what was measured: which conditions have a nonzero
    signal, and each condition's sustained share of the target for repeats,
    closer lures and foils."""
    held, zero_signal, nonzero, sustained = True, [], [], []
    for c in conditions:
        zero = all(v == 0 for items in records[c]["per_seed"].values()
                   for r in ("r2", "r3", "r3s") for v in items["signal"][r]["no_recurrent"])
        (zero_signal if zero else nonzero).append(c)
        held = held and zero
        if c in INHIBITION:
            sus = ca3_summary(records[c], "no_recurrent")
            v = [sus["sustained share of target, {}".format(TYPE_NAMES[t])]["mean"]
                 for t in (0, 3, 2)]
            held = held and all(x == 0 for x in v)
            sustained.append((c, v))
    parts = []
    if nonzero:
        parts.append("R2, R3 and R3s are not 0 for every item in " + ", ".join(nonzero))
        if zero_signal:
            parts.append("they are 0 for every item in " + ", ".join(zero_signal))
    else:
        parts.append("R2, R3 and R3s are 0 for every item in " + ", ".join(zero_signal))
    if sustained and all(x == 0 for _, v in sustained for x in v):
        parts.append("no activity is sustained in " + ", ".join(c for c, _ in sustained))
    elif sustained:
        parts.append("sustained share of the target (repeats, closer lures, foils): " + "; ".join(
            "{} {}".format(c, ", ".join("{:.4f}".format(x) for x in v)) for c, v in sustained))
    return ("10", "held" if held else "failed", "without recurrent synapses: " + "; ".join(parts))


def predictions(records, cal, scores):
    """Each prediction, scored as docs/e10_protocol.md fixes it. H1 to H5 on
    the main condition under the CA1 comparator (primary), then the same
    rules for every E10 condition and readout (reported)."""
    out = []
    fixed = scores[MAIN][0]
    for name, fn in (("H1", lambda: h1(records[MAIN])), ("H2", lambda: h2(records[MAIN])),
                     ("H3", lambda: h3(fixed)), ("H4", lambda: h4(fixed)),
                     ("H5", lambda: h5(fixed))):
        v, t = fn()
        out.append((name, v, t))
    for c in NEW:
        if c == MAIN:
            continue
        f = scores[c][0]
        for name, fn in (("H1", lambda: h1(records[c])), ("H2", lambda: h2(records[c])),
                         ("H3", lambda: h3(f)), ("H4", lambda: h4(f)), ("H5", lambda: h5(f))):
            v, t = fn()
            out.append(("{} ({}, reported)".format(name, c), v, t))
    for c in NEW:
        f = scores[c][0]
        for r in ("r2", "r3", "r3s"):
            for name, fn in (("H3", h3), ("H4", h4), ("H5", h5)):
                v, t = fn(f, r)
                out.append(("{} ({}, {}, reported)".format(name, c, r.upper()), v, t))
    # 6: no record
    # every E10 condition but the knockout that restores the record
    smallest = {c: dg_summary(records[c])["smallest repeat overlap"] for c in NEW
                if c != "ko_record"}
    held = all(v == 1.0 for v in smallest.values())
    out.append(("6", "held" if held else "failed",
                "smallest repeat DG overlap with its study pattern: " + ", ".join(
                    "{} {:.3f}".format(c, v) for c, v in smallest.items())))
    # 7: E9's model on E10's lists
    lines, held = [], True
    f9 = scores["e9_dg1.9"][0]
    for (r, key), ref in E9_EVALUATION.items():
        v = mean(f9[(r, "close")]["intact"], key)
        held = held and abs(v - ref) <= 0.05
        lines.append("{} {}: {:.3f} against E9's {:.3f}".format(r.upper(), key, v, ref))
    out.append(("7", "held" if held else "failed", "; ".join(lines)))
    # 8: without DG
    s = fixed[("r1", "close")]
    ldi_i, ldi_d = mean(s["intact"], "ldi"), mean(s["no_dg"], "ldi")
    o_d, sim_d = mean(s["no_dg"], "rates lure old"), mean(s["no_dg"], "rates lure similar")
    held = (ldi_i - ldi_d > 0.10) and o_d > sim_d
    out.append(("8", "held" if held else "failed",
                "R1 LDI intact {:.3f}, without DG {:.3f}; without DG p(old | lure) {:.3f}, "
                "p(similar | lure) {:.3f}".format(ldi_i, ldi_d, o_d, sim_d)))
    # 9: thinned perforant path
    ldis = [mean(s[a], "ldi") for a in ("intact",) + PP_ARMS]
    held = all(ldis[i + 1] <= ldis[i] for i in range(3)) and ldis[3] < ldis[0]
    out.append(("9", "held" if held else "failed",
                "R1 LDI intact, 75%, 50%, 25% kept: {}".format(fmt(ldis))))
    # 10: no recurrent synapses
    out.append(prediction_10(records))
    # 11: no CA1
    s1 = fixed[("r1", "close")]["no_ca1"]
    held = all(mean(s1, "rates {} new".format(t)) == 1 for t in ("repeat", "lure", "foil"))
    out.append(("11", "held" if held else "failed", "without CA1, R1 calls every item new"))
    # 13: fix 5, the plateau gain on coincident CA3 and EC3 input: the full
    # model against the knockout without it
    out.append(prediction_13(scores))
    # 14: fix 7, athorny cells store and fire
    held, parts = True, []
    for c in CELL_TYPES:
        d = dg_summary(records[c])
        fired, repeats = 0, 0
        for items in records[c]["per_seed"].values():
            types = items["types"]
            log = items["ca3"].get("intact", {})
            for ty, v in zip(types, log.get("athorny_final", [])):
                if ty == 0:
                    repeats += 1
                    fired += v > 0
        held = held and d["study stored athorny cells"] > 0 and fired > 0
        parts.append("{}: {:.1f}% of stored cells athorny ({:.1f}% of cells), athorny cells "
                     "active in {:.1f}% of repeats' final states".format(
                         c, 100 * d["study athorny share of stored cells"],
                         100 * d["study athorny share of cells"],
                         100 * fired / repeats if repeats else float("nan")))
    out.append(("14", "held" if held else "failed",
                "athorny cells in stored patterns and in the intact model's final states: " +
                "; ".join(parts)))
    # 12: signal detection
    sd = scores[MAIN][3][("r1", "close")]["intact"]
    d_rf = mean(sd, "old repeat-foil dprime")
    d_lf = mean(sd, "old lure-foil dprime")
    c_rf = mean(sd, "old repeat-foil c")
    held = d_rf > d_lf > 0 and c_rf > 0
    hum = human_sdt(E8B.YOUNG)
    out.append(("12", "held" if held else "failed",
                "R1, old = yes: d'(repeat-foil) {:.3f}, d'(lure-foil) {:.3f}, c(repeat-foil) "
                "{:.3f}; young adults {:.3f}, {:.3f}, {:.3f}".format(
                    d_rf, d_lf, c_rf, hum["old repeat-foil dprime"],
                    hum["old lure-foil dprime"], hum["old repeat-foil c"])))
    out += knockout_effects(scores)
    return out


def knockout_effects(scores):
    """Each knockout's effect, reported without a predicted direction: the
    difference from the full model on every readout, per seed (closer
    lures, fixed thresholds, intact model), as mean +- sd over seeds."""
    out = []
    for c in KNOCKOUTS:
        if c not in scores:
            continue
        parts = []
        for r in READOUTS:
            a = scores[MAIN][0][(r, "close")]["intact"]
            b = scores[c][0][(r, "close")]["intact"]
            cells = []
            for key in KNOCKOUT_MEASURES:
                d = [y - x for x, y in zip(a[key]["values"], b[key]["values"])]
                s = E8B.summarise(d)
                cells.append("{} {:+.3f} ± {:.3f}".format(key, s["mean"], s["std"]))
            parts.append("{}: {}".format(r.upper(), ", ".join(cells)))
        out.append(("effect of {} (reported)".format(c), "reported", "; ".join(parts)))
    return out


# ---------------------------------------------------------------- tables

def summary_cell(s, digits=3):
    return "n/a" if s is None or (isinstance(s, float) and math.isnan(s)) else \
        "{:.{}f}".format(s, digits)


def sdt_table(sdt, arms, human=None):
    keys = ["{} {}-{} {}".format(g, a, b, m) for g in GROUPINGS for a, b in SDT_PAIRS
            for m in ("dprime", "c")] + ["auc {}-{}".format(a, b) for a, b in SDT_PAIRS]
    rows = ["| Arm | " + " | ".join(keys) + " |", "|---|" + "---|" * len(keys)]
    if human:
        rows.append("| Young adults (Stark and colleagues 2013) | " + " | ".join(
            summary_cell(human.get(k, float("nan"))) for k in keys) + " |")
    for arm in arms:
        if arm in sdt:
            rows.append("| {} | ".format(E8B.ARM_NAMES[arm]) + " | ".join(
                E8B.num(sdt[arm].get(k)) for k in keys) + " |")
    return "\n".join(rows)


def tables(cal, scores, ca3, dg, preds, gains=None):
    lines = ["## Tables", "",
             "Built by `scripts/make_e10_table.py` from `results/e10_*.json`, with the thresholds "
             "in `results/e10_calibration.json`. Evaluation lists from every evaluation drawing, "
             "seeds 300 to 309. Means over seeds ± one standard deviation; rates in percent.", ""]
    ch = cal["checks"]
    lines += ["Reproduction check on background lists: signals against E9's, largest absolute "
              "difference " + json.dumps(ch["signals"]) + "; thresholds " +
              json.dumps(ch["thresholds"]) + "; passed: " + str(ch["passed"]) + ".", ""]
    if gains:
        lines += ["Gains (set on background study drawings): DG {:.6g} (mean {:.1f} of {} target "
                  "cells); ".format(gains["dg"]["gain"], gains["dg"]["mean_cells"],
                                    gains["dg"]["target_cells"]) + "; ".join(
            "CA3 {} {:.6g} (mean {:.1f} of {}, reached: {})".format(
                k, v["gain"], v["mean_cells"], v["target_cells"], v["reached"])
            for k, v in gains["ca3"].items()) + ".", ""]
    lines += ["### Predictions, scored as the protocol fixes", "",
              "| Prediction | Outcome | Numbers |", "|---|---|---|"]
    lines += ["| {} | {} | {} |".format(k, v, t.replace("|", "\\|")) for k, v, t in preds]
    lines += ["", "### Calibration on background alphabets, 128 drawings", "",
              "| Condition | Readout | Arm | Criteria | θ_old | θ_new | Room for similar |",
              "|---|---|---|---|---|---|---|"]
    for c in CONDITIONS:
        for r in READOUTS:
            for group, label in (("thresholds", "young adults"), ("older", "adults 60 to 74")):
                for arm, t in cal["conditions"][c][group][r].items():
                    lines.append("| {} | {} | {} | {} | {:.4f} (tie share {:.3f}) | {:.4f} (tie "
                                 "share {:.3f}) | {} |".format(
                                     c, READOUT_NAMES[r], E8B.ARM_NAMES[arm], label, t["old"],
                                     t["q_old"], t["new"], t["q_new"],
                                     "yes" if t["feasible"] else "no"))
    lines += ["", "### CA3, intact model (logged, never used to decide)", "",
              "| Quantity | " + " | ".join(NEW) + " |", "|---|" + "---|" * len(NEW)]
    for k in ca3[MAIN]:
        lines.append("| {} | ".format(k) + " | ".join(
            summary_cell(ca3[c].get(k, {}).get("mean", float("nan"))) for c in NEW) + " |")
    lines += ["", "### DG (logged)", "", "| Quantity | " + " | ".join(NEW) + " |",
              "|---|" + "---|" * len(NEW)]
    for k in dg[MAIN]:
        lines.append("| {} | ".format(k) + " | ".join(
            summary_cell(dg[c].get(k, float("nan"))) for c in NEW) + " |")
    humans = [("Young adults, 20 to 39", E8B.YOUNG), ("Adults 60 to 74", E8B.OLDER)]
    hum_sdt = human_sdt(E8B.YOUNG)
    for c in CONDITIONS:
        fixed, own, older, sdt = scores[c]
        lines += ["", "## {}".format(CONDITION_NAMES[c])]
        for r in READOUTS:
            for which in SETS:
                s = fixed[(r, which)]
                lines += ["", "### {}, {}, {}, fixed thresholds".format(
                    c, READOUT_NAMES[r], E8B.SET_NAMES[which]), "",
                    E8B.score_table(s, ARMS, which), "", "Response rates:", "",
                    E8B.response_table(s, ARMS, humans), "", "p(old | lure) by level:", "",
                    E8B.rate_by_level_table(s, ARMS, which, "old_bins"), "",
                    "p(similar | lure) by level:", "",
                    E8B.rate_by_level_table(s, ARMS, which, "sim_bins"), "",
                    "Signal detection (log-linear rates; AUC from the continuous signal):", "",
                    sdt_table(sdt[(r, which)], ARMS, hum_sdt)]
        for r in READOUTS:
            lines += ["", "### {}, each arm with its own thresholds, {}, closer lures "
                      "(secondary)".format(c, READOUT_NAMES[r]), "",
                      E8B.score_table(own[(r, "close")], ARMS, "close", human=False)]
        for r in READOUTS:
            s = older[(r, "close")]
            lines += ["", "### {}, older adults' criteria, {}, closer lures".format(
                c, READOUT_NAMES[r]), "", E8B.response_table(s, OLDER_ARMS, humans)]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- main

def load_e9(split="background"):
    out = {}
    for c in REPRO.values():
        p = e9_path(split, c)
        if p.is_file():
            out[c] = json.loads(p.read_text())
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--calibrate", action="store_true")
    p.add_argument("--check", action="store_true")
    args = p.parse_args(argv)
    if args.check:
        cal = json.loads(CALIBRATION.read_text())
        print(json.dumps(cal["checks"]))
        if not cal["checks"]["passed"]:
            raise SystemExit("the reproduction check failed; the evaluation run must not start")
        return
    if args.calibrate:
        records = load_split("background")
        e9_cal = json.loads(E9_CALIBRATION.read_text()) if E9_CALIBRATION.is_file() else None
        edges = json.loads(E8B.E8_CALIBRATION.read_text())["bin_edges"]
        cal = calibrate(records, load_e9("background"), e9_cal, edges)
        CALIBRATION.write_text(json.dumps(cal, indent=1))
        for c in CONDITIONS:
            print(c, json.dumps({r: {a: (round(t["old"], 4), round(t["new"], 4), t["feasible"])
                                     for a, t in v.items() if a == "intact"}
                                 for r, v in cal["conditions"][c]["thresholds"].items()}))
        print("checks:", json.dumps(cal["checks"]))
        if not cal["checks"]["passed"]:
            raise SystemExit("the reproduction check failed; see results/e10_calibration.json")
        return
    cal = json.loads(CALIBRATION.read_text())
    if not cal["checks"]["passed"]:
        raise SystemExit("the reproduction check failed; nothing is scored")
    records = load_split("evaluation")
    scores = score_all(records, cal)
    ca3 = {c: ca3_summary(records[c]) for c in NEW}
    dg = {c: dg_summary(records[c]) for c in NEW}
    preds = predictions(records, cal, scores)
    gains = json.loads(GAINS.read_text()) if GAINS.is_file() else None
    SCORES.write_text(json.dumps({
        "fixed": {c: {"{} {}".format(*k): v for k, v in scores[c][0].items()} for c in scores},
        "own": {c: {"{} {}".format(*k): v for k, v in scores[c][1].items()} for c in scores},
        "older": {c: {"{} {}".format(*k): v for k, v in scores[c][2].items()} for c in scores},
        "sdt": {c: {"{} {}".format(*k): v for k, v in scores[c][3].items()} for c in scores},
        "human_sdt": human_sdt(E8B.YOUNG), "ca3": ca3, "dg": dg,
        "predictions": [{"prediction": k, "outcome": v, "numbers": t} for k, v, t in preds]}))
    head = TABLES.read_text().split("## Tables")[0] if TABLES.is_file() else "# E10 results\n\n"
    TABLES.write_text(head + tables(cal, scores, ca3, dg, preds, gains))
    print("Wrote {}, {}".format(TABLES.relative_to(REPO), SCORES.relative_to(REPO)))


if __name__ == "__main__":
    main()
