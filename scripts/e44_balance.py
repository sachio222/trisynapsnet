"""E44 arithmetic: the model's feedback inhibition and recurrent excitation per active CA3 cell at
recall, set beside recorded values (docs/sources/ca3_inhibition_circuit.md).

One list, intact arm, E38's model (overlap 0.07, lure keep 0.68). During the recall window, at each
step: the number of firing cells, their summed output, the pooled inhibition the model's rule would
reach from that output (gain x summed output, the steady state of its update) and its share per
firing cell, and the recurrent input a non-pattern thorny cell gets per firing cell. Units: one
unpotentiated recurrent EPSP (0.56 mV).

    python -I scripts/e44_balance.py

Writes results/e44_balance.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e37_run as r37  # noqa: E402
import e42_trace as tr  # noqa: E402

inp, pr, qk, sc, ci, fd, torch = r37.inp, r37.pr, r37.qk, r37.sc, r37.ci, r37.fd, r37.torch
RES = r37.RESULTS
G = {}


def main():
    inp.keep_fractions = qk.keep_recorded
    tr.install("intact")
    rates0 = fd.Fire.rates

    def rates(self, V, w=None):
        if tr.LOG["on"] and "gain" not in G:
            G["gain"], G["out"] = self.gain, self.cells.out.clone() if torch.is_tensor(self.cells.out) else self.cells.out
            G["inh_scale"] = self.cells.inh_scale.clone() if torch.is_tensor(self.cells.inh_scale) else self.cells.inh_scale
        return rates0(self, V, w)

    fd.Fire.rates = rates
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    gz = json.loads(r37.gpath("0.07").read_text())
    with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
        s.update(r37.OVER)
        g = sc.gains_for(name, base)
        g["dg"]["gain"] = gz["dg"]["gain"]
        for key in (name, ci.NAME, fd.gain_name(name)):
            g["ca3"][key] = {"gain": gz["study"]["gain"]}
        for key in (name, ci.NAME, fd.recall_name(name)):
            g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
        pr.e34.one_list(tr.COND, "evaluation", 300, 0, cfg, g, name, inp.mst_pairs())
    out_w = G["out"] if torch.is_tensor(G["out"]) else torch.tensor(float(G["out"]))
    scale = G["inh_scale"] if torch.is_tensor(G["inh_scale"]) else torch.tensor(float(G["inh_scale"]))
    R, rows = None, []
    for ev in tr.LOG["ev"]:
        if ev[0] == "full":
            R = ev[1]
        elif ev[0] == "delta":
            R = R + ev[1]
        else:
            V, r = ev[1], ev[2]
            firing = (r > 0).float()
            n = firing.sum(1).clamp_min(1)
            out = (r * out_w).sum(1)
            inh = G["gain"] * out
            row = {"firing": n.mean().item(), "summed_output": out.mean().item(),
                   "inhibition_steady": inh.mean().item(), "inhibition_per_firing_cell": (inh / n).mean().item(),
                   "mean_rate_hz": ((r * firing).sum(1) / n).mean().item()}
            if R is not None:
                row["recurrent_mean"] = R.mean().item()
                row["recurrent_per_firing_cell"] = (R.mean(1) / n).mean().item()
            rows.append(row)
    res = {"gain": float(G["gain"]), "inh_scale_mean": float(scale.float().mean()), "steps": rows}
    for i in (0, 6, 12, 18, 28):
        r_ = rows[i]
        print("step {:2d}: firing {:6.1f}, mean rate {:5.1f} Hz; inhibition {:6.1f} units ({:.2f} per firing cell); recurrent into an average cell {} ({} per firing cell)".format(
            i, r_["firing"], r_["mean_rate_hz"], r_["inhibition_steady"], r_["inhibition_per_firing_cell"],
            "{:.1f}".format(r_["recurrent_mean"]) if "recurrent_mean" in r_ else "n/a",
            "{:.2f}".format(r_["recurrent_per_firing_cell"]) if "recurrent_per_firing_cell" in r_ else "n/a"))
    print("gain", res["gain"], "inh scale mean", res["inh_scale_mean"])
    (RES / "e44_balance.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
