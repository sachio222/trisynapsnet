"""E13 step 1, model side (docs/e13_protocol.md, item 6): the model's CA3
completion against its input change, from E10's scored evaluation file.

For evaluation seeds 300 to 309 and every list, the vision codes of the study
drawings, the test drawings and the closer lures are rebuilt with E10's own
list and lure generators (foundations.cmd_run); no model is run. For each test
item paired with a studied drawing (repeats, other-drawer lures, closer lures)
the overlap score of its code with the studied drawing's code is paired with
its CA3 completion (`ca3.intact.paired_overlap`) and its DG overlap
(`dg_paired_overlap`) from results/e10_evaluation_n128_d1_cand_p0.30.json.
The unrelated overlap u of a list is the overlap score over pairs of its study
drawings. Normalised input overlap = (o - u) / (1 - u); normalised completion
= (c - chance) / (median repeat completion - chance), chance = 68 / 3400.

Writes results/e13_model_curve.json.
"""

import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import entorhinal as ec  # noqa: E402

RESULTS = REPO / "results"
EVAL = RESULTS / "e10_evaluation_n128_d1_cand_p0.30.json"
OUT = RESULTS / "e13_model_curve.json"
CHANCE = 68 / 3400
BINS = [i / 10 for i in range(-2, 11)]
LOAD, LISTS = 128, 8


def pair_scores(A, B):
    """Overlap score of paired binary rows, p the pair's mean active share."""
    A, B = (A > 0).double(), (B > 0).double()
    n = A.shape[1]
    ka, kb = A.sum(1), B.sum(1)
    ratio = (A * B).sum(1) / (ka * kb / n)
    p = (ka + kb) / (2 * n)
    return (ratio - 1.0) / (1.0 / p - 1.0)


def main():
    torch.set_num_threads(2)
    rec = json.loads(EVAL.read_text())
    codes = bh.Codes(bh.encode_split("evaluation"))
    enc = rc.Encoder("evaluation")
    lv = json.loads((RESULTS / "e8b_lure_levels.json").read_text())
    mags = [x["magnitude"] for x in lv["levels"]]
    items = {"type": [], "level": [], "input": [], "input_norm": [], "ca3": [], "dg": [], "seed": []}
    per_seed = {}
    for seed in range(300, 310):
        it = rec["per_seed"][str(seed)]
        off, t0 = 0, time.time()
        po = it["ca3"]["intact"]["paired_overlap"]
        rep_c = []
        us = []
        for i in range(LISTS):
            lst = bh.build_list(codes.n_characters, LOAD, 1,
                                ca3space.generator("e8 list", "evaluation", LOAD, 1, seed, i))
            close = rc.closer_lures(enc, codes, lst, mags,
                                    ca3space.generator("e8b distort", "evaluation", LOAD, 1, seed, i))
            study = codes.dense([codes.index(c, d) for c, d in lst["study"].tolist()])
            test = codes.dense([codes.index(c, d) for c, d in lst["test"].tolist()])
            test = torch.cat([test, close[0].float()])
            types = torch.cat([lst["types"], torch.full((len(close[1]),), 3, dtype=lst["types"].dtype)])
            paired = torch.cat([lst["paired"], close[2]])
            n = len(types)
            assert types.tolist() == it["types"][off:off + n], "item order differs from the scored file"
            u = ec.score(study > 0)
            us.append(u)
            has = paired >= 0
            o = torch.full((n,), float("nan"), dtype=torch.float64)
            o[has] = pair_scores(test[has], study[paired[has]])
            for j in range(n):
                if not has[j]:
                    continue
                items["type"].append(int(types[j]))
                items["level"].append(int(it["level"][off + j]))
                items["input"].append(o[j].item())
                items["input_norm"].append((o[j].item() - u) / (1 - u))
                items["ca3"].append(po[off + j])
                items["dg"].append(it["dg_paired_overlap"][off + j])
                items["seed"].append(seed)
                if int(types[j]) == 0:
                    rep_c.append(po[off + j])
            off += n
        assert off == len(it["types"])
        per_seed[seed] = {"repeat_median": torch.tensor(rep_c).median().item(), "unrelated_input": sum(us) / len(us)}
        print(seed, json.dumps(per_seed[seed]), "{:.0f} s".format(time.time() - t0), flush=True)
    # normalised completion against each seed's median repeat
    items["ca3_norm"] = [(c - CHANCE) / (per_seed[s]["repeat_median"] - CHANCE)
                         for c, s in zip(items["ca3"], items["seed"])]
    t = torch.tensor(items["type"])
    lvl = torch.tensor(items["level"])
    x = torch.tensor(items["input_norm"], dtype=torch.float64)
    y = torch.tensor(items["ca3_norm"], dtype=torch.float64)
    dg = torch.tensor(items["dg"], dtype=torch.float64)
    raw = torch.tensor(items["ca3"], dtype=torch.float64)
    inp = torch.tensor(items["input"], dtype=torch.float64)
    groups = {"repeat": t == 0, "other_drawer": t == 1, **{"C{}".format(k): (t == 3) & (lvl == k) for k in range(1, 6)}}
    summary = {}
    for name, m in groups.items():
        summary[name] = {"n": int(m.sum()), "input": inp[m].mean().item(), "input_norm": x[m].mean().item(),
                         "ca3": raw[m].mean().item(), "ca3_median": raw[m].median().item(),
                         "ca3_norm": y[m].mean().item(), "dg": dg[m].mean().item()}
    lures = (t == 1) | (t == 3)
    curve = []
    for a, b in zip(BINS[:-1], BINS[1:]):
        m = lures & (x >= a) & (x < b)
        if m.sum() < 20:
            continue
        curve.append({"input_norm_from": a, "input_norm_to": b, "n": int(m.sum()),
                      "input_norm": x[m].mean().item(), "ca3_norm": y[m].mean().item(),
                      "ca3_norm_sd": y[m].std().item(), "ca3": raw[m].mean().item(), "dg": dg[m].mean().item()})
    out = {"source": EVAL.name, "chance": CHANCE, "per_seed": per_seed, "groups": summary, "curve": curve,
           "unrelated_input_mean": sum(v["unrelated_input"] for v in per_seed.values()) / len(per_seed)}
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({"groups": summary, "curve": curve}, indent=1))


if __name__ == "__main__":
    main()
