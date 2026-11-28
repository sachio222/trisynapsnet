"""E77 (docs/e77_protocol.md): recall started from silence, as study is; one list per overlap level.

The only change from S47: Fire.start at recall returns the silent state study
uses. The E74 hook records joined cells and spikes.

    python -I scripts/e77_silence.py <capture folder> [u0.07_T0.68 [u0.19_T0.68]]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "offline"))

import e74_output as e74  # noqa: E402
import e76_time as e76  # noqa: E402

e66 = e74.e66
torch, fd, pr, sc, ci, inp, qk, r47, r37 = e66.torch, e66.fd, e66.pr, e66.sc, e66.ci, e66.inp, e66.qk, e66.r47, e66.r37
CAP, OUT = e66.CAP, e74.OUT
CALLS = {"start": 0}


def silent_start(self, E, iters=60):
    CALLS["start"] += 1
    return fd.State(torch.zeros_like(E))


def main():
    folder = Path(sys.argv[1])
    conds = sys.argv[2:] or ["u0.07_T0.68", "u0.19_T0.68"]
    inp.keep_fractions = qk.keep_recorded
    r47.install()
    e74.install()
    # the S47 path installs e10_ci.start as Fire.start, which calls e10_ci._start
    ci._start = silent_start
    cfg, base = pr.e34.setup(3)
    pr.e34.ARMS[:] = ["intact"]
    w = e76.filter_weights()
    path = r37.RESULTS / "e77_silence.json"
    res = json.loads(path.read_text()) if path.is_file() else {}
    for cond in conds:
        CAP.clear()
        OUT.clear()
        CALLS["start"] = 0
        gz = json.loads(r47.gpath(cond.split("_")[0][1:]).read_text())
        with pr.patched(r37.V), sc.registered(pr.e34.ARM_INDEX) as (name, s):
            s.update(r47.OVER)
            g = sc.gains_for(name, base)
            g["dg"]["gain"] = gz["dg"]["gain"]
            for key in (name, ci.NAME, fd.gain_name(name)):
                g["ca3"][key] = {"gain": gz["study"]["gain"]}
            for key in (name, ci.NAME, fd.recall_name(name)):
                g.setdefault("ca3_recall", {})[key] = {"gain": gz["recall"]["gain"]}
            out = pr.e34.one_list(cond, "background", 0, 0, cfg, g, name, inp.mst_pairs())
        assert CALLS["start"] > 0, "the silent start was never used at recall"
        joined, spikes = torch.cat(OUT["joined"]), torch.cat(OUT["spikes"])
        c = torch.load(folder / "e75_capture_{}.pt".format(cond))
        ty, src = torch.tensor(out["types"]), torch.tensor(out["paired"])
        assert torch.equal(ty, c["types"]) and torch.equal(src, c["paired"]), "items differ from E75's capture"
        stored = (CAP["mem"].stored > 0).float()
        assert torch.equal(stored, c["stored"]), "stored patterns differ from E75's capture"
        thorny = c["thorny"].float()[None, :]
        rep = (ty == 0) & (src >= 0)
        jt = joined * thorny
        ks = jt.sum(1).long().tolist()
        own = ((joined[rep] * stored[src[rep]]).sum(1) / stored[src[rep]].sum(1)).mean().item()
        Is = w["single"] * c["ext"] + w["mossy"] * c["mossy"] + w["single"] * c["single"] - w["ffi"] * c["ffi"]
        proxy = e76.score(Is, dict(c, joined=joined), rep, jt, ks)
        n_j = joined.sum(1)
        row = {"start_calls": CALLS["start"],
               "exact_copy_overlap": round(own, 3),
               "joined_repeats": round(n_j[rep].mean().item(), 1),
               "athorny_joined_repeats": round((joined * (1 - thorny)).sum(1)[rep].mean().item(), 1),
               "spikes_per_joined_thorny": round(((spikes * jt).sum(1) / jt.sum(1).clamp_min(1))[rep].mean().item(), 2),
               "silence_ranking_at_observed_k": proxy}
        res[cond] = row
        print(cond, json.dumps(row), flush=True)
        path.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
