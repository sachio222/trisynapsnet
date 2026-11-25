"""E35 probe scores: DG and CA3 keep ratios (stage keep / input keep), DG read at
the recordings' share, and one-list REC and LDI (thresholds from background
seed 0, list 0 of the same variant). Writes results/e35_probe_scores.json."""

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import torch  # noqa: E402

import e34_inputs as inp  # noqa: E402
import e34_score as s34  # noqa: E402
from trisynapsnet.eval import behaviour as bh  # noqa: E402

RES = REPO / "results"
VARIANTS = ("base", "dg4", "mr0.4", "mr0.2")
TARGET = (0.7235, 1.2312)


def one(variant, cond):
    p = RES / "e35_probe_{}_{}.json".format(variant, cond)
    if not p.is_file():
        return None
    d = json.loads(p.read_text())
    pr, bg = d["lists"]["probe"], d["lists"]["background"]
    k = {"input": s34.keep([pr], lambda x: (x["input_phi"], x["input_phi_ref"])),
         "dg": s34.keep([pr], lambda x: (x["dg"]["phi_paired"], x["dg"]["phi_ref"])),
         "ca3": s34.keep([pr], lambda x: (x["ca3"]["intact"]["phi_paired"], x["ca3"]["intact"]["phi_ref"]))}
    for f in ("0.14", "0.19"):
        k["dg_read" + f] = s34.keep([pr], lambda x, f=f: (x["dg"]["read"][f]["phi_paired"],
                                                         x["dg"]["read"][f]["phi_ref"]))
    tin = k["input"]["T"]
    sig_b = torch.tensor(bg["r1"]["intact"], dtype=torch.float64)
    ty_b = torch.tensor(bg["types"])
    thr = bh.calibrate(sig_b[ty_b == 0], sig_b[ty_b == 2], s34.P_OLD_REPEAT, s34.P_NEW_FOIL)
    sig = torch.tensor(pr["r1"]["intact"], dtype=torch.float64)
    r = bh.rates(sig, torch.tensor(pr["types"]), thr)
    out = {"input_T": tin,
           "ratio": {st: k[st]["T"] / tin for st in k if st != "input"},
           "T": {st: k[st]["T"] for st in k},
           "ca3_repeat_phi": k["ca3"]["repeat_phi"],
           "rec": bh.rec(r), "ldi": bh.ldi(r), "lure_old": r["lure"]["old"],
           "dg_cells": sum(pr["dg"]["cells"]) / len(pr["dg"]["cells"]),
           "ca3_cells": sum(pr["ca3"]["intact"]["final_cells"]) / len(pr["ca3"]["intact"]["final_cells"])}
    out["both_in_range"] = all(TARGET[0] <= out["ratio"][st] <= TARGET[1] for st in ("dg", "ca3"))
    return out


def main():
    res = {"target_ratio": TARGET, "scores": {}}
    for v in VARIANTS:
        for c in inp.CONDITIONS:
            o = one(v, c)
            if o is None:
                continue
            res["scores"]["{} {}".format(v, c)] = o
            print("{:6s} {}  DG {:.2f}  CA3 {:.2f}  DGread14 {:.2f}  DGread19 {:.2f}  REC {:.3f}  LDI {:.3f}  "
                  "lure old {:.3f}  DG cells {:.0f}  CA3 cells {:.1f}  in range {}".format(
                      v, c, o["ratio"]["dg"], o["ratio"]["ca3"], o["ratio"]["dg_read0.14"],
                      o["ratio"]["dg_read0.19"], o["rec"], o["ldi"], o["lure_old"], o["dg_cells"],
                      o["ca3_cells"], o["both_in_range"]))
    (RES / "e35_probe_scores.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
