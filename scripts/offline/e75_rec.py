import sys, json, torch
sys.path.insert(0, sys.argv[2])
import e75_ratio as e75
FAC = e75.FAC
U = {"u0.07_T0.68": 1.58, "u0.19_T0.68": 1.51}
for cond in U:
    c = torch.load(sys.argv[1] + "/e75_capture_%s.pt" % cond)
    I = c["ext"] + c["mossy"] * FAC + c["single"] - c["ffi"]
    th, thorny, joined, stored, ty, src, W = c["theta"], c["thorny"], c["joined"], c["stored"], c["types"], c["paired"], c["W"]
    rep = (ty == 0) & (src >= 0)
    I, joined = I[rep], joined[rep]; srcr = src[rep]
    jt = joined * thorny.float()[None, :]; ks = jt.sum(1).long().tolist()
    med = I[:, thorny].median(1).values[:, None]
    neg = torch.full_like(I, -1e9)
    def run(form, q, u):
        def sc(R):
            x = I + u * R
            s = (x - q * med) / th[None, :] if form == "ratio" else x - th[None, :]
            return torch.where(thorny[None, :], s, neg)
        a = e75.topk_rows(sc(torch.zeros_like(I)), ks)
        for _ in range(8):
            a = e75.topk_rows(sc(a @ W), ks)
        ag = ((a * jt).sum(1) / jt.sum(1)).mean().item()
        ex = ((a * stored[srcr]).sum(1) / stored[srcr].sum(1)).mean().item()
        return round(ag, 3), round(ex, 3)
    out = {"diff_u0": run("diff", 0, 0), "diff_ueff": run("diff", 0, U[cond])}
    for q in (1.2, 1.3, 1.4, 1.5):
        out["ratio_q%.1f_ueff" % q] = run("ratio", q, U[cond])
    print(cond, json.dumps(out))
