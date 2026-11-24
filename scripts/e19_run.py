"""E19: E18's module and depression with the Gaussian-rectification firing
rule and its recorded values (docs/e19_protocol.md, addition 2026-11-24).

For picture x and cell i, the stimulus-evoked depolarization is
dV_i = dV_end * E_i / E_mean(x), E_i the cell's drive and E_mean(x) the mean
drive of all cells with initial weights. The rate is

    r_i = E[(V - D)+^n],  V ~ N(dV_i, sigma)   (mV above rest),

with D = 5.1 mV, n = 1.2, sigma = 3.3 mV and dV_end = 6.4 or 10.4 mV, all
from one cat V1 cell (Carandini 2004, PLoS Biol 2:e264). The module's
subtractive threshold is not used. Depression as E18: every synapse from an
active input onto a familiarity cell with r > 0 is multiplied by 1 - d.

    fam     python scripts/e19_run.py fam --dv 6.4 --d 0.13 --split background --seeds 0 --out ...
    score   python scripts/e19_run.py score --tag probe
"""

import argparse
import importlib.util
import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import torch  # noqa: E402

from trisynapsnet.eval import familiarity as fm  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402
from trisynapsnet.model import perirhinal as pr  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RESULTS = REPO / "results"
E18 = _load("e18_run", "e18_run.py")
D_MV, N_EXP, SIGMA = 5.1, 1.2, 3.3
DVS = (6.4, 10.4)
DS = (0.13, 0.21)
_STEPS = 800
_Z = -8 + (torch.arange(_STEPS, dtype=torch.float64) + 0.5) * 16 / _STEPS  # midpoint grid in sd units
_PHI = torch.exp(-0.5 * _Z ** 2) * (16 / _STEPS) / math.sqrt(2 * math.pi)


class GaussRectLTD(pr.FixedLTD):
    def __init__(self, *a, dv=6.4, **k):
        super().__init__(*a, **k)
        self.dv = dv

    def _rate(self, x, naive=False, syn=None):
        syn = syn if syn is not None else self._synapses(x)
        e0 = self.drive(x, naive=True, _syn=syn).mean()
        e = self.drive(x, naive, syn).double()
        mu = self.dv * e / e0.double()
        v = mu[:, None] + SIGMA * _Z[None, :]
        r = ((v - D_MV).clamp_min(0) ** N_EXP * _PHI[None, :]).sum(1)
        return r.float()

    def respond(self, x, naive=False):
        return self._rate(x, naive)

    def view(self, x, d):
        syn, xs, xp = self._synapses(x)
        r = self._rate(x, False, (syn, xs, xp))
        cell = syn // self.k_in
        elig = self.plastic[cell] & (r[cell] > 0)
        if elig.any():
            wf = self.w.view(-1)
            wf[syn[elig]] *= (1.0 - d)
            self.min_factor = min(self.min_factor, 1.0 - d)
        return r


def name(dv, d):
    return "dv{}_d{}".format(dv, d)


def cmd_fam(args):
    s = fm.SETTINGS[E18.RUN.SETTING]
    E18.module = lambda ls: GaussRectLTD(
        E18.RUN.N, pr.cell_count(E18.RUN.N, s["ratio"]), s["share"], pr.half_up(s["k_share"] * E18.RUN.N),
        seed=rc.derive("e11 perirhinal", ls), response_share=s["response_share"], dv=args.dv)
    E18.setting = lambda d: name(args.dv, d)
    out = E18.cmd_fam(args)
    out["experiment"], out["dv"] = "e19", args.dv
    Path(args.out).write_text(json.dumps(out))


class _E19Results(type(RESULTS)):
    """results/ with E18's file prefix read and written as e19_."""

    def __truediv__(self, other):
        if isinstance(other, str) and other.startswith("e18_"):
            other = "e19_" + other[4:]
        return type(RESULTS)(super().__truediv__(other))


def cmd_score(args):
    E18.ENDS = [(dv, d) for dv in (args.dv or DVS) for d in DS]
    E18.setting = lambda end: name(*end)
    E18.RESULTS = _E19Results(RESULTS)
    E18.cmd_score(args)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    q = sub.add_parser("fam")
    q.add_argument("--dv", type=float, choices=DVS, required=True)
    q.add_argument("--d", type=float, choices=DS, required=True)
    q.add_argument("--split", choices=("background", "evaluation"), required=True)
    q.add_argument("--seeds", nargs="+", type=int, required=True)
    q.add_argument("--lists", type=int, default=8)
    q.add_argument("--threads", type=int, default=2)
    q.add_argument("--checkpoint", default=str(rc.omniglot.DEFAULT_CHECKPOINT))
    q.add_argument("--out", required=True)
    q.set_defaults(func=cmd_fam)
    s = sub.add_parser("score")
    s.add_argument("--tag", required=True)
    s.add_argument("--dv", type=float, nargs="+", choices=DVS, default=None)
    s.set_defaults(func=cmd_score)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
