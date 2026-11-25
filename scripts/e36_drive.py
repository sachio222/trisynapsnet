"""E36 drive budget at CA3 recall (arithmetic on logged inputs, no change to the model).

For each test item, the inputs CA3 receives at the start of recall, in units of one
unpotentiated recurrent synapse (0.56 mV): perforant (direct entorhinal, with the study's
potentiation), mossy (DG; bursting and single granule cells), and recurrent input from the
cells the perforant input alone starts (start state @ W). The source's stored CA3 pattern
marks the cells a completed lure would end in.

Per lure: share of source-pattern cells among the k most driven cells (k = 68, the pattern
size) under each input alone and under perforant x a + mossy + recurrent, for factors a on
the perforant input. Feedforward inhibition and the dynamics are left out, so this is the
static first-round ranking, a solving aid. Lures are split into lost and kept by the quick
look's thresholds (results/e36_trace.json).

    python -I scripts/e36_drive.py --cond u0.07_T0.41 --variant base

Writes results/e36_drive_<variant>_<cond>.json.
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
import e35_probe as pr  # noqa: E402
import e36_quick as qk  # noqa: E402

fd = pr.fd
RES = REPO / "results"
FACTORS = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0]
CAP = {}


def install():
    # the candidate's rules (e10_cortical_inhibition.rules) replace fd.recall with a
    # wrapper that calls the module's saved _recall, so the hook goes there
    rec0 = pr.ci._recall

    def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
        if arm == "intact" and "done" not in CAP:
            s = fd.SETTINGS[condition]
            f = fd.ach_at(s, "recall")
            pp = fd.perforant_input(mem.pp, codes if pp_codes is None else pp_codes, s["naive"],
                                    s["pp_ltp"]) * f["pp"]
            mossy = (study.mossy_burst + study.mossy_single) * f["mossy"]
            fire = fd.recall_fire(condition, study)
            start = (fire.rates(fire.start(pp).V) > 0).float()
            rec = start @ (W * f["rec"])
            CAP.update(pp=pp.float(), mossy=mossy.float(), rec=rec.float(), stored=mem.stored.clone(),
                       done=True)
        return rec0(mem, codes, condition, study, arm, W, block=block, pp_codes=pp_codes)

    pr.ci._recall = recall


def src_share(drive, src_mask, k):
    top = drive.topk(k, dim=1).indices
    hit = torch.gather(src_mask, 1, top)
    return (hit.sum(dim=1) / src_mask.sum(dim=1).clamp_min(1)).tolist()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cond", required=True, choices=inp.CONDITIONS)
    ap.add_argument("--variant", default="base", choices=["base", "mr0.2"])
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()
    inp.keep_fractions = qk.keep_recorded
    install()
    v = pr.VARIANTS[a.variant]
    cfg, base = pr.e34.setup(a.threads)
    pr.e34.ARMS[:] = ["intact"]
    u = inp.parse(a.cond)[0]
    pairs = inp.mst_pairs()
    with pr.patched(v), pr.sc.registered(pr.e34.ARM_INDEX) as (name, _s):
        gains = pr.gains_for(name, base, a.variant, u)
        out = pr.e34.one_list(a.cond, "probe", 0, 0, cfg, gains, name, pairs)
    tr = json.loads((RES / "e36_trace.json").read_text())["e36_quick_{}_{}".format(a.variant, a.cond)]
    tn = tr["tn"]
    ty = torch.tensor(out["types"])
    src = torch.tensor(out["paired"])
    r1 = torch.tensor(out["r1"]["intact"])
    S = (CAP["stored"] > 0).float()
    sel = ty == 1
    mask = S[src[sel]]
    k = int(round(S.sum(dim=1).mean().item()))
    pp, mo, rc = CAP["pp"][sel], CAP["mossy"][sel], CAP["rec"][sel]
    lost = (r1[sel] <= tn).tolist()

    def stats(x):
        o = (1 - mask)
        m_src = (x * mask).sum(1) / mask.sum(1).clamp_min(1)
        m_oth = (x * o).sum(1) / o.sum(1)
        sd = ((((x - m_oth[:, None]) ** 2) * o).sum(1) / o.sum(1)).sqrt()
        return {"src_mean": m_src.mean().item(), "other_mean": m_oth.mean().item(),
                "other_sd": sd.mean().item(), "advantage_sd": ((m_src - m_oth) / sd.clamp_min(1e-9)).mean().item()}
    res = {"cond": a.cond, "variant": a.variant, "k": k, "share_lost": sum(lost) / len(lost),
           "components": {"perforant": stats(pp), "mossy": stats(mo), "recurrent": stats(rc)},
           "alone": {}, "combined": {}}
    for nm, x in (("perforant", pp), ("mossy", mo), ("recurrent", rc)):
        sh = src_share(x, mask, k)
        res["alone"][nm] = {"lost": sum(s for s, l in zip(sh, lost) if l) / max(1, sum(lost)),
                            "kept": sum(s for s, l in zip(sh, lost) if not l) / max(1, len(lost) - sum(lost))}
    for fa in FACTORS:
        sh = src_share(fa * pp + mo + rc, mask, k)
        res["combined"][str(fa)] = {"lost": sum(s for s, l in zip(sh, lost) if l) / max(1, sum(lost)),
                                    "kept": sum(s for s, l in zip(sh, lost) if not l) / max(1, len(lost) - sum(lost))}
    # repeats as the reference for full completion
    rsel = ty == 0
    rm = S[src[rsel]]
    res["repeat_combined_at_1"] = sum(src_share(CAP["pp"][rsel] + CAP["mossy"][rsel] + CAP["rec"][rsel], rm, k)) / int(rsel.sum())
    p = RES / "e36_drive_{}_{}.json".format(a.variant, a.cond)
    p.write_text(json.dumps(res, indent=1))
    print(json.dumps({kk: res[kk] for kk in ("k", "share_lost", "components", "alone", "repeat_combined_at_1")}, indent=1))
    print("combined, share of source cells in top k (lost / kept):",
          {f: (round(r["lost"], 2), round(r["kept"], 2)) for f, r in res["combined"].items()})


if __name__ == "__main__":
    main()
