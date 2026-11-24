"""E30: E29's perirhinal stage with recorded shared noise among its cells, scored with
E10's hippocampus on the MST (docs/e30_protocol.md). Everything but the noise is E29's
(scripts/e29_run.py): wiring, response shares, decrementing shares, decrement, persistence,
lure transfer T, windows, readouts, rule B and the foil-anchored criterion.

    fam    familiarity signals on E10's lists (background or evaluation)
    score  criteria on background foils, rule B, arms; writes a score file

    python scripts/e30_run.py fam --split background --seeds 0 --out results/logs/x.json
    python scripts/e30_run.py score --background B.json --evaluation E.json --out S.json
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal_recorded as prr  # noqa: E402


def _e29():
    spec = importlib.util.spec_from_file_location("e29_run", REPO / "scripts" / "e29_run.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E29 = _e29()
ENDS = {k: v for k, v in json.loads((REPO / "results" / "e30_noise_ends.json").read_text())["ends"].items()
        if k in ("low", "high")}


def key(n, f, w, s, t):
    return "{}_{}".format(n, E29.key(f, w, s, t))


KEYS = [key(n, f, w, s, t) for n in ENDS for f in E29.DEC_SHARES for w in E29.WINDOWS
        for s in E29.RESPONSE_SHARES for t in E29.T_LURES]


def list_signals(te_test, types, list_seed, checks=False):
    """Readouts for every noise end, E29 key and test item of one list. The independent
    noise xi and the shared gain are E29's draws, item for item; z is one extra draw."""
    n_in = te_test.shape[1]
    sig = {k: {r: [] for r in ("p1", "p2", "p3")} for k in KEYS}
    report = {}
    masks = E29.decremental_masks(prr.N_CELLS, rc.derive("e29 decremental", list_seed))
    for s in E29.RESPONSE_SHARES:
        st = prr.RecordedPerirhinal(n_in, s, 0.09, rc.derive("e29 perirhinal", list_seed))
        resp = torch.stack([st.responders(x) for x in te_test])
        if checks:
            report[str(s)] = E29.model_checks(st, resp, masks, list_seed)
        for f in E29.DEC_SHARES:
            st.decremental = masks[f]
            for w, wms in E29.WINDOWS.items():
                lam = {n: prr.loadings(st.decremental, e["r"][w], e["k"]) for n, e in ENDS.items()}
                g = torch.Generator().manual_seed(rc.derive("e29 noise {} {} {}".format(s, f, w), list_seed))
                gz = torch.Generator().manual_seed(rc.derive("e30 shared {} {} {}".format(s, f, w), list_seed))
                for j, t in enumerate(types):
                    stat = E29.status_of(int(t))
                    xi = torch.randn(prr.N_CELLS, generator=g, dtype=torch.float64)
                    gain = 1.0 + prr.SIGMA_GAIN * torch.randn(1, generator=g, dtype=torch.float64).item()
                    z = torch.randn(1, generator=gz, dtype=torch.float64).item()
                    for tl in E29.T_LURES:
                        mu = st.mean_counts(resp[j], stat, tl, wms)
                        for n in ENDS:
                            c = prr.shared_trial(mu, xi, z, gain, lam[n])
                            r = prr.readouts(c, st.decremental)
                            for k2, v in r.items():
                                sig[key(n, f, w, s, tl)][k2].append(v)
        del st
    return sig, report


def main(argv=None):
    E29.KEYS[:] = KEYS
    E29.list_signals = list_signals
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("fam")
    a.add_argument("--split", required=True)
    a.add_argument("--seeds", nargs="+", type=int, required=True)
    a.add_argument("--lists", type=int, default=8)
    a.add_argument("--threads", type=int, default=2)
    a.add_argument("--checks", action="store_true")
    a.add_argument("--out", required=True)
    a.set_defaults(func=E29.cmd_fam)
    b = sub.add_parser("score")
    b.add_argument("--background", nargs="+", required=True)
    b.add_argument("--evaluation", nargs="+", required=True)
    b.add_argument("--out", required=True)
    b.set_defaults(func=E29.cmd_score)
    args = p.parse_args(argv)
    out = args.func(args)
    if args.command == "fam":
        out["experiment"], out["noise_ends"] = "e30", ENDS
        Path(args.out).write_text(json.dumps(out))
    return out


if __name__ == "__main__":
    main()
