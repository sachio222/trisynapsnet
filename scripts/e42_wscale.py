import sys, json
sys.path.insert(0, "scripts")
import numpy as np
import e42_shrink as ks
r37, pr, fd, sc, ci, inp, qk = ks.r37, ks.pr, ks.fd, ks.sc, ks.ci, ks.inp, ks.qk
M = {"m": 1.0}
rec0 = pr.ci._recall
def recall(mem, codes, condition, study, arm, W, block=128, pp_codes=None):
    return rec0(mem, codes, condition, study, arm, W * M["m"], block=block, pp_codes=pp_codes)
pr.ci._recall = recall
inp.keep_fractions = qk.keep_recorded
cfg, base = pr.e34.setup(3)
pr.e34.ARMS[:] = ["intact"]
gz = json.loads(r37.gpath("0.07").read_text())
with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
    s.update(r37.OVER)
    g = sc.gains_for(name, base); g["dg"]["gain"] = gz["dg"]["gain"]
    for key in (name, ci.NAME, fd.gain_name(name)): g["ca3"][key] = {"gain": gz["study"]["gain"]}
    for key in (name, ci.NAME, fd.recall_name(name)): g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
    for m in (1.0, 0.0, 2.0):
        M["m"] = m
        x = pr.e34.one_list(ks.COND, "evaluation", 300, 0, cfg, g, name, inp.mst_pairs())
        ty = np.array(x["types"]); B = np.array([0 if v != v else v for v in x["ca3"]["intact"]["best_overlap"]]); fc = np.array(x["ca3"]["intact"]["final_cells"])
        print("W x", m, "final cells", [float(np.median(fc[ty == t])) for t in (0, 1, 2)], "B", [round(float(np.median(B[ty == t])), 2) for t in (0, 1, 2)], flush=True)
