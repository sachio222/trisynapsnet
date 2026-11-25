"""E36 trace: where along entorhinal input -> DG -> CA3 -> CA1 a lure is lost, meaning it is
called "new" (R1 at or below the "new" threshold set on background foils).

Per lure, from the quick-look runs: keep at each stage, (phi with source - unrelated phi) /
(repeat phi - unrelated phi), where unrelated is the foils' phi with a reference item. Lost
and kept lures are compared stage by stage. Two counterfactual R1 values bracket CA1:

  if CA3 had completed perfectly: CA1 returns the source's code, so R1 is about
    R1(repeat) x cos(lure input, source input), cos = f + phi (1 - f) for equal-size codes;
  if CA3 returned nothing of the source: R1 about the foils' mean.

If lost lures would pass the "new" threshold under perfect completion, the loss lies in DG
and CA3, not in CA1's comparison.
"""

import json
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
SHARE = 0.0621   # entorhinal active share (E34)


def cat(lists, f):
    out = []
    for x in lists:
        out += f(x)
    return np.array(out, dtype=float)


def main():
    out = {}
    for p in sorted(RES.glob("e36_quick_*_u*.json")):
        d = json.loads(p.read_text())
        bg = [x for x in d["lists"] if x["split"] == "background"]
        ev = [x for x in d["lists"] if x["split"] == "probe"]
        tn = float(np.quantile(cat(bg, lambda x: x["r1"]["intact"])[cat(bg, lambda x: x["types"]) == 2], 0.820))
        ty = cat(ev, lambda x: x["types"])
        r1 = cat(ev, lambda x: x["r1"]["intact"])
        st = {"input": (cat(ev, lambda x: x["input_phi"]), cat(ev, lambda x: x["input_phi_ref"])),
              "dg": (cat(ev, lambda x: x["dg"]["phi_paired"]), cat(ev, lambda x: x["dg"]["phi_ref"])),
              "ca3": (cat(ev, lambda x: x["ca3"]["intact"]["phi_paired"]),
                      cat(ev, lambda x: x["ca3"]["intact"]["phi_ref"]))}
        L = ty == 1
        lost = L & (r1 <= tn)
        kept = L & (r1 > tn)
        row = {"tn": tn, "share_lost": float(lost.sum() / L.sum()), "stages": {}}
        for name, (ps, pr) in st.items():
            rep, unr = ps[ty == 0].mean(), pr[ty == 2].mean()
            k = (ps - unr) / (rep - unr)
            row["stages"][name] = {"lost_median": float(np.median(k[lost])), "kept_median": float(np.median(k[kept])),
                                   "lost_q90": float(np.quantile(k[lost], 0.9)),
                                   "lost_share_at_unrelated": float(np.mean(k[lost] <= 0.05))}
        rep_r1 = r1[ty == 0].mean()
        phi_in = st["input"][0]
        perfect = rep_r1 * (SHARE + phi_in * (1 - SHARE))
        row["perfect_completion_pass_new_among_lost"] = float(np.mean(perfect[lost] > tn))
        row["foil_r1_mean"] = float(r1[ty == 2].mean())
        row["lost_r1_median"] = float(np.median(r1[lost]))
        out[p.stem] = row
        s = row["stages"]
        print(p.stem.replace("e36_quick_", ""), "lost {:.2f}".format(row["share_lost"]),
              "| keep, lost vs kept lures: input {:.2f}/{:.2f}  DG {:.2f}/{:.2f}  CA3 {:.2f}/{:.2f}".format(
                  s["input"]["lost_median"], s["input"]["kept_median"], s["dg"]["lost_median"],
                  s["dg"]["kept_median"], s["ca3"]["lost_median"], s["ca3"]["kept_median"]),
              "| lost at unrelated in DG {:.2f} CA3 {:.2f}".format(s["dg"]["lost_share_at_unrelated"],
                                                                  s["ca3"]["lost_share_at_unrelated"]),
              "| lost that perfect CA3 completion would save {:.2f}".format(
                  row["perfect_completion_pass_new_among_lost"]))
    (RES / "e36_trace.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
