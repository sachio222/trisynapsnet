"""E57 chain arithmetic: how much mossy input must be lost before perforant input chooses the selected CA3 cells.

Uses E55's reading of one intact list per overlap level (perforant drive of each
thorny cell at recall). A cell's active mossy inputs are Poisson-like with mean
lam (5.6 in the intact model); each gives e mV at test. m is the share of the k
most driven thorny cells (perforant + mossy) that mossy input alone would
choose. From results/e54_chain.json the intact answers need m of at least about
0.3 (overlap 0.07) or 0.6 (overlap 0.19), and the DG patient's need m of 0.15
to 0.20 or 0.40 to 0.55.

    python -I scripts/e57_needed_loss.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import e55_takeover as e55  # noqa: E402

torch, fd, pr, sc, ci, inp, qk, r47, r37 = e55.torch, e55.fd, e55.pr, e55.sc, e55.ci, e55.inp, e55.qk, e55.r47, e55.r37
LAMS = [5.6, 4.7, 2.8, 1.4, 0.7, 0.35, 0.17, 0.08]
MVS = [1.92, 4.0, 7.0, 9.6, 15.0]


def main():
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e55.install()
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    out = {}
    for cond in ("u0.07_T0.68", "u0.19_T0.68"):
        e55.GOT.clear()
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        th = e55.GOT["thorny"]
        k = round(e55.GOT["k"] * th.float().mean().item())
        pp = e55.GOT["pp_recall"][:, th]
        rows = []
        for mv in MVS:
            line = []
            for lam in LAMS:
                gen = torch.Generator().manual_seed(57)
                m, p, w = e55.shares(pp, 280, mv / fd.RECURRENT_EPSP_MV, lam / 280, k, gen)
                rows.append({"mV_at_test": mv, "active_inputs": lam, "m": round(m, 3), "p": round(p, 3)})
                line.append("{:.2f}".format(m))
            print(cond, "mV at test {:5.2f} | m at active inputs {}: {}".format(mv, LAMS, " ".join(line)), flush=True)
        out[cond] = rows
    (r37.RESULTS / "e57_needed_loss.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
