import sys, json, torch
sys.path.insert(0, sys.argv[2])
import e75_ratio as e75
FAC = e75.FAC
for cond in ("u0.07_T0.68", "u0.19_T0.68"):
    c = torch.load(sys.argv[1] + "/e75_capture_%s.pt" % cond)
    I = c["ext"] + c["mossy"] * FAC + c["single"] - c["ffi"]
    th, thorny, joined, stored, ty, src = c["theta"], c["thorny"], c["joined"], c["stored"], c["types"], c["paired"]
    rep = (ty == 0) & (src >= 0)
    jt = joined * thorny.float()[None, :]; ks = jt.sum(1).long().tolist()
    med = I[:, thorny].median(1).values
    neg = torch.full_like(I, -1e9)
    out = {}
    for q in [0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.0]:
        s = torch.where(thorny[None, :], (I - q * med[:, None]) / th[None, :], neg)
        a = e75.topk_rows(s, ks)
        ag = ((a * jt).sum(1) / jt.sum(1).clamp_min(1))[rep].mean().item()
        ex = ((a[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
        out[q] = (round(ag, 3), round(ex, 3))
    # input of joined cells relative to median, and their rheobase relative to all thorny
    Ij = (I / med[:, None])[jt.bool()].mean().item()
    thj = th[None, :].expand_as(I)[jt.bool()].log().mean().exp().item() / th[thorny].log().mean().exp().item()
    print(cond, json.dumps({str(k): v for k, v in out.items()}), "joined input/median %.2f" % Ij, "joined rheobase geo-mean / all %.2f" % thj)
