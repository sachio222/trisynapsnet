"""A cortical relay stage between the vision code and the hippocampus (E12).

Each cell of the stage receives k_in inputs drawn at random, without
repeats, from the units of the stage before it. A presynaptic unit counts as
active when its code is positive, as the perforant path counts entorhinal
units (foundations.study_sequence). A cell's excitation is the number of its
active inputs times a unitary potential; which cells fire is decided by the
firing rule of the stage (docs/e12_protocol.md).

The overlap score is E10's Arc similarity score (Vazdarjanova and Guzowski
2004): (ratio - 1) / (1/p - 1), with ratio the mean number of shared active
cells over the number expected by chance and p the active share. For two
sets of equal size it is the phi coefficient of the two binary patterns:
0 for independent patterns, 1 for identical ones.
"""

import math

import torch


def half_up(x):
    return int(math.floor(x + 0.5))


def wire(n_cells, n_in, k_in, seed, block=1024):
    """(n_cells, k_in) input indices: each cell's k_in inputs, distinct,
    drawn uniformly from n_in units by a generator fixed by seed."""
    if k_in > n_in:
        raise ValueError("k_in exceeds the number of input units")
    g = torch.Generator().manual_seed(int(seed))
    out = torch.empty(n_cells, k_in, dtype=torch.long)
    for a in range(0, n_cells, block):
        b = min(a + block, n_cells)
        out[a:b] = torch.rand(b - a, n_in, generator=g).topk(k_in, dim=1, largest=False).indices
    return out


def active_counts(idx, active, block=256):
    """(items, n_cells) number of active inputs each cell receives; active
    is (items, n_in) bool."""
    A = active.float()
    out = torch.empty(A.shape[0], idx.shape[0])
    for a in range(0, idx.shape[0], block):
        b = min(a + block, idx.shape[0])
        out[:, a:b] = A[:, idx[a:b]].sum(dim=2)
    return out


def score(P):
    """Arc similarity score over every pair of rows of P (items, cells)."""
    P = (P > 0).float()
    d, n = P.shape
    if d < 2:
        return float("nan")
    k = P.sum(dim=1)
    S = P @ P.T
    up = torch.triu(torch.ones(d, d, dtype=torch.bool), diagonal=1)
    expected = (k[:, None] * k[None, :])[up].double().mean().item() / n
    if expected <= 0:
        return float("nan")
    ratio = S[up].double().mean().item() / expected
    p = k.double().mean().item() / n
    return (ratio - 1.0) / (1.0 / p - 1.0)


def pair_score(a, b):
    """The score of two patterns, with p their mean active share."""
    a, b = (a > 0).double(), (b > 0).double()
    n = a.numel()
    ka, kb = a.sum().item(), b.sum().item()
    if ka == 0 or kb == 0:
        return float("nan")
    ratio = (a * b).sum().item() / (ka * kb / n)
    p = (ka + kb) / (2 * n)
    if p >= 1.0:
        return float("nan")
    return (ratio - 1.0) / (1.0 / p - 1.0)


def top_share(n, share):
    """Per row, the half_up(share * cells) most driven cells (ties by index)."""
    k = max(1, half_up(share * n.shape[1]))
    out = torch.zeros_like(n, dtype=torch.bool)
    out.scatter_(1, n.topk(k, dim=1).indices, True)
    return out


def global_share(n, share):
    """One threshold for every row: the half_up(share * size) most driven
    entries of the whole matrix (a fixed level, not one per item)."""
    k = max(1, half_up(share * n.numel()))
    flat = torch.zeros(n.numel(), dtype=torch.bool)
    flat[n.flatten().topk(k).indices] = True
    return flat.view_as(n)


class Stage():
    """One relay stage: n_cells cells, each with k_in distinct random inputs
    from n_in units. In each event (one drawing) the share of cells with
    the most active inputs fire, as feedback inhibition that holds each
    event's activity would allow (docs/e12_protocol.md); the share is the
    stage's per-event active share. Cells with equal counts are ordered by a
    fixed random rank per cell, which never outweighs one active input.
    Output: (items, n_cells) float, 1 for a firing cell."""

    def __init__(self, n_in, n_cells, k_in, share, seed):
        self.n_in, self.n_cells, self.k_in, self.share = n_in, n_cells, k_in, share
        self.idx = wire(n_cells, n_in, k_in, seed)
        g = torch.Generator().manual_seed(int(seed) + 1)
        self.rank = torch.rand(n_cells, generator=g) * 0.5

    def counts(self, X):
        return active_counts(self.idx, X.detach().float().cpu() > 0)

    def __call__(self, X):
        n = self.counts(X) + self.rank[None, :]
        return top_share(n, self.share).float()


class Chain():
    """Stages in order; returns every stage's output."""

    def __init__(self, stages):
        self.stages = list(stages)

    def __call__(self, X):
        out = []
        for s in self.stages:
            X = s(X)
            out.append(X)
        return out
