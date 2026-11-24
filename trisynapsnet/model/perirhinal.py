"""A perirhinal familiarity module from measured parts (docs/e11_protocol.md).

A population of perirhinal cells receives the vision code, the model's
stand-in for area TE. Each cell samples K input units at random (with
replacement) through synapses that start at weight 1, and fires at

    r = max(0, u - theta(x)),   u = sum_j w_j x+_j,
    theta(x) = (K / n_in) * sum over all units of x+,

the drive an average cell with initial weights receives from the picture
(feedforward inhibition proportional to the total input). A share of the
cells, the familiarity cells, have plastic synapses. One viewing at study
multiplies every synapse from an active input onto an active familiarity
cell by max(1 - eta r x+, 0.46): homosynaptic depression, only downwards,
never below 46% of the weight in one viewing (the deepest perirhinal LTD
measured, Griffiths and colleagues 2008). Nothing changes at test.

Familiarity is read from the population's summed activity (Bogacz and
Brown 2003): P1 over all cells, P2 over familiarity cells, P3 the
familiarity cells' activity relative to the fixed cells', each signed so
that larger means more familiar.
"""

import math

import torch

LTD_FLOOR = 0.46


def half_up(x):
    return int(math.floor(x + 0.5))


def cell_count(n_in, ratio):
    """Perirhinal cells for n_in entorhinal units at a perirhinal-to-
    entorhinal neuron ratio, rounded half up."""
    return half_up(ratio * n_in)


class Perirhinal():
    """The module for one list: wiring, weights and plastic cells."""

    def __init__(self, n_in, n_cells, share, k_in, seed, response_share=None):
        """response_share None: each cell fires by the margin its drive
        exceeds the average cell's initial drive (E11). A number s: the
        threshold for each picture is set so that a share s of cells exceed
        it with initial weights (E11b); learning can only lower rates."""
        g = torch.Generator().manual_seed(int(seed))
        self.n_in, self.n_cells, self.k_in = n_in, n_cells, k_in
        self.response_share = response_share
        self.idx = torch.randint(n_in, (n_cells, k_in), generator=g, dtype=torch.long)
        self.plastic = torch.zeros(n_cells, dtype=torch.bool)
        self.plastic[torch.randperm(n_cells, generator=g)[:half_up(share * n_cells)]] = True
        self.w = torch.ones(n_cells, k_in)
        flat = self.idx.flatten()
        # synapses grouped by input unit: order[ptr[j]:ptr[j+1]] are unit j's
        self.order = torch.argsort(flat, stable=True)
        self.counts = torch.bincount(flat, minlength=n_in)
        self.ptr = torch.cat([torch.zeros(1, dtype=torch.long), self.counts.cumsum(0)])
        del flat
        self.min_factor = 1.0

    # ---------------------------------------------------------- response

    def _synapses(self, x):
        """Flat positions of the synapses from active inputs and the input
        rate each carries."""
        xp = x.clamp_min(0)
        act = (xp > 0).nonzero().flatten()
        lens = self.counts[act]
        total = int(lens.sum())
        if total == 0:
            return torch.zeros(0, dtype=torch.long), torch.zeros(0), xp
        starts = self.ptr[act]
        offs = torch.repeat_interleave(starts - (lens.cumsum(0) - lens), lens) + torch.arange(total)
        return self.order[offs], torch.repeat_interleave(xp[act], lens), xp

    def threshold(self, x, _syn=None):
        syn = _syn if _syn is not None else self._synapses(x)
        if self.response_share is None:
            return self.k_in / self.n_in * syn[2].sum().item()
        u0 = self.drive(x, naive=True, _syn=syn)
        k = self.n_cells - half_up(self.response_share * self.n_cells)
        if k <= 0:
            return float("-inf")
        return torch.kthvalue(u0, k).values.item()

    def drive(self, x, naive=False, _syn=None):
        syn, xs, _ = _syn if _syn is not None else self._synapses(x)
        w = xs if naive else self.w.view(-1)[syn] * xs
        return torch.zeros(self.n_cells).index_add_(0, syn // self.k_in, w)

    def respond(self, x, naive=False):
        """Rates for one picture; naive: with every weight at 1."""
        syn = self._synapses(x)
        return (self.drive(x, naive, syn) - self.threshold(x, syn)).clamp_min(0)

    # ---------------------------------------------------------- learning

    def view(self, x, eta):
        """One viewing at study: returns the rates (before this viewing's
        own depression) and depresses the eligible synapses."""
        syn, xs, xp = self._synapses(x)
        r = (self.drive(x, _syn=(syn, xs, xp)) - self.threshold(x, (syn, xs, xp))).clamp_min(0)
        cell = syn // self.k_in
        elig = self.plastic[cell] & (r[cell] > 0)
        if elig.any():
            f = (1.0 - eta * r[cell[elig]] * xs[elig]).clamp_min(LTD_FLOOR)
            wf = self.w.view(-1)
            wf[syn[elig]] *= f
            self.min_factor = min(self.min_factor, f.min().item())
        return r


# ---------------------------------------------------------------- calibration

def _drop_terms(m, x, eta, cells="plastic"):
    """(sum of rates at a first viewing from the module's current weights,
    sum of rates at an immediate repeat), over the familiarity cells
    (cells="plastic") or every cell ("all"), without changing the module."""
    syn, xs, xp = m._synapses(x)
    theta = m.threshold(x, (syn, xs, xp))
    cell = syn // m.k_in
    wv = m.w.view(-1)[syn]
    u = torch.zeros(m.n_cells).index_add_(0, cell, wv * xs)
    r = (u - theta).clamp_min(0)
    elig = m.plastic[cell] & (r[cell] > 0)
    f = torch.ones_like(xs)
    f[elig] = (1.0 - eta * r[cell[elig]] * xs[elig]).clamp_min(LTD_FLOOR)
    u2 = torch.zeros(m.n_cells).index_add_(0, cell, wv * f * xs)
    r2 = (u2 - theta).clamp_min(0)
    if cells == "plastic":
        r, r2 = r[m.plastic], r2[m.plastic]
    return r.sum().item(), r2.sum().item()


def immediate_drop(modules, pictures, eta, cells="plastic"):
    """Drop of the summed rate at an immediate repeat, pooled over every
    picture: 1 - sum(repeat rates) / sum(first rates), over the familiarity
    cells (default, delta_cell) or every cell ("all", the grand mean).
    modules[i] sees pictures[i]."""
    first = again = 0.0
    for m, xs in zip(modules, pictures):
        for x in xs:
            a, b = _drop_terms(m, x, eta, cells)
            first += a
            again += b
    return 1.0 - again / first if first > 0 else 0.0


def calibrate_eta(modules, pictures, delta, tol=1e-6, iters=200, cells="plastic"):
    """eta so that immediate_drop equals delta, by bisection on log eta."""
    lo, hi = 0.0, 1.0
    while immediate_drop(modules, pictures, hi, cells) < delta:
        hi *= 4.0
        if hi > 1e12:
            raise ValueError("delta {} is out of reach at the LTD floor".format(delta))
    for _ in range(iters):
        mid = 0.5 * (lo + hi) if lo == 0.0 else math.sqrt(lo * hi)
        d = immediate_drop(modules, pictures, mid, cells)
        if abs(d - delta) < tol:
            return mid
        if d < delta:
            lo = mid
        else:
            hi = mid
    return mid


def cross_adaptation(m, a, b, eta, rd_max=0.2):
    """Sawamura, Orban and Vogels's paradigm on the module's current weights.

    One viewing of A, then A again; separately one viewing of B, then A.
    Over familiarity cells that respond to both A and B with a response
    difference |rA - rB| / rA of at most rd_max: the ratio of A's summed
    loss after B to its summed loss after A (0 = no cross-adaptation,
    1 = as much as after A itself). The module is restored afterwards."""
    w0 = m.w.clone()
    mf = m.min_factor
    ra, rb = m.respond(a), m.respond(b)
    sel = m.plastic & (ra > 0) & (rb > 0) & ((ra - rb).abs() <= rd_max * ra)
    m.view(a, eta)
    after_a = m.respond(a)
    m.w.copy_(w0)
    m.view(b, eta)
    after_b = m.respond(a)
    m.w.copy_(w0)
    m.min_factor = mf
    same = (ra - after_a)[sel].sum().item()
    cross = (ra - after_b)[sel].sum().item()
    return {"ratio": cross / same if same > 0 else float("nan"), "cells": int(sel.sum()),
            "same_loss": same, "cross_loss": cross,
            "cross_loss_all_cells": (ra - after_b)[m.plastic].sum().item()}


# ---------------------------------------------------------------- readouts

READOUTS = ("p1", "p2", "p3")


def readouts(r, plastic):
    """P1, P2, P3 for one picture's rates; larger means more familiar."""
    fam = r[plastic].mean().item()
    other = r[~plastic].mean().item()
    return {"p1": -r.mean().item(), "p2": -fam,
            "p3": (1.0 - fam / other) if other > 0 else 0.0}


# ---------------------------------------------------------------- E18

class FixedLTD(Perirhinal):
    """E18 (docs/e18_protocol.md): one viewing multiplies every synapse from
    an active input onto a familiarity cell responding at that viewing by
    (1 - d), with d the measured LTD size; no rate dependence, no eta."""

    def view(self, x, d):
        syn, xs, xp = self._synapses(x)
        r = (self.drive(x, _syn=(syn, xs, xp)) - self.threshold(x, (syn, xs, xp))).clamp_min(0)
        cell = syn // self.k_in
        elig = self.plastic[cell] & (r[cell] > 0)
        if elig.any():
            wf = self.w.view(-1)
            wf[syn[elig]] *= (1.0 - d)
            self.min_factor = min(self.min_factor, 1.0 - d)
        return r


def fixed_drop(m, xs, d):
    """delta_cell for FixedLTD on the module's current weights: 1 - summed
    familiarity-cell rate at an immediate repeat / at the first viewing,
    pooled over pictures xs; the module is restored."""
    first = again = 0.0
    w0, mf = m.w.clone(), m.min_factor
    for x in xs:
        r = m.view(x, d)
        first += r[m.plastic].sum().item()
        again += m.respond(x)[m.plastic].sum().item()
        m.w.copy_(w0)
    m.min_factor = mf
    return 1.0 - again / first if first > 0 else 0.0


def fixed_transfer(m, pairs, d):
    """Single-adapter transfer on the module's current weights: for each
    (adapter, tests) pair, one viewing of the adapter, then each test
    picture's familiarity-cell summed loss; returns summed loss of the
    adapter itself and of each test position. Module restored."""
    w0, mf = m.w.clone(), m.min_factor
    same, cross = 0.0, None
    for a, tests in pairs:
        before = [m.respond(t)[m.plastic].sum().item() for t in tests]
        ra = m.respond(a)[m.plastic].sum().item()
        m.view(a, d)
        same += ra - m.respond(a)[m.plastic].sum().item()
        loss = [b - m.respond(t)[m.plastic].sum().item() for b, t in zip(before, tests)]
        cross = loss if cross is None else [c + l for c, l in zip(cross, loss)]
        m.w.copy_(w0)
    m.min_factor = mf
    return same, cross
