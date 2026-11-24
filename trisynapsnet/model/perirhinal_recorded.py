"""A perirhinal familiarity stage built from recorded values (docs/e29_protocol.md).

Cells read the TE stand-in through E11's random wiring (perirhinal.Perirhinal
with a response share s per picture). Each cell's mean spike count for a
picture is b, or b + A when the cell responds to it, with b and A set from
E26's recorded IT counts: mean 1.49 spikes per 200 ms, noise Fano factor
1.05, noise over image-signal variance 4.4. A share f of cells decrement:
at test their mean count for a studied picture is (1 - 0.5) of the first,
for a lure (1 - 0.5 T), and nothing changes for foils (Fahy, Riches and
Brown 1993; T from E25). Counts scale with the counting window. On each
test trial every count gets independent Gaussian noise of variance
Fano x mean and one shared gain 1 + sigma_g xi.
"""

import math

import torch

from trisynapsnet.model import perirhinal as pr

MEAN_COUNT_200MS = 1.49
FANO = 1.05
RHO = 4.4
DECREMENT = 0.50
SIGMA_GAIN = 0.0648
N_CELLS = 33945
K_IN = 710

REPEAT, LURE, FOIL = "repeat", "lure", "foil"


def amplitudes(s, mean=MEAN_COUNT_200MS, fano=FANO, rho=RHO):
    """(b, A) so that a cell responding to a share s of pictures has mean
    count `mean` and image-signal variance fano x mean / rho."""
    A = math.sqrt(fano * mean / rho / (s * (1.0 - s)))
    return mean - s * A, A


class RecordedPerirhinal():
    """Wiring, responder sets and decremental cells for one list."""

    def __init__(self, n_in, response_share, decremental_share, seed,
                 n_cells=N_CELLS, k_in=K_IN):
        self.wiring = pr.Perirhinal(n_in, n_cells, decremental_share, k_in, seed,
                                    response_share=response_share)
        self.decremental = self.wiring.plastic
        self.n_cells, self.s, self.f = n_cells, response_share, decremental_share
        self.b, self.A = amplitudes(response_share)

    def responders(self, x):
        return self.wiring.respond(x, naive=True) > 0

    def mean_counts(self, resp, status, t_lure=0.0, window_ms=200.0):
        """Mean counts (cells,) for a test picture with responder mask resp;
        status REPEAT, LURE or FOIL."""
        mu = (self.b + self.A * resp.double()) * (window_ms / 200.0)
        if status == REPEAT:
            loss = DECREMENT
        elif status == LURE:
            loss = DECREMENT * t_lure
        elif status == FOIL:
            loss = 0.0
        else:
            raise ValueError(status)
        if loss:
            mu = torch.where(self.decremental, mu * (1.0 - loss), mu)
        return mu

    def trial(self, mu, gen, sigma_gain=SIGMA_GAIN, fano=FANO):
        """One noisy test trial of the mean counts mu."""
        xi = torch.randn(mu.shape[0], generator=gen, dtype=torch.float64)
        g = 1.0 + sigma_gain * torch.randn(1, generator=gen, dtype=torch.float64).item()
        return g * (mu + torch.sqrt(fano * mu) * xi)


def readouts(counts, decremental):
    """P1, P2, P3 for one trial's counts; larger means more familiar."""
    dec = counts[decremental].mean().item()
    other = counts[~decremental].mean().item()
    return {"p1": -counts.mean().item(), "p2": -dec,
            "p3": (1.0 - dec / other) if other > 0 else 0.0}


# ---------------------------------------------------------------- E30: shared noise

def loadings(decremental, r, k):
    """One-factor loadings (docs/e30_protocol.md): sqrt(r) for cells that do not
    decrement, k sqrt(r) for decrementing cells, so that pairwise noise correlation
    is r among the first, k^2 r among the second and k r between them."""
    lo = math.sqrt(r)
    ld = min(k * lo, 0.999)
    return torch.where(decremental, torch.tensor(ld, dtype=torch.float64),
                       torch.tensor(lo, dtype=torch.float64))


def shared_trial(mu, xi, z, gain, lam, fano=FANO):
    """One test trial with E29's independent noise xi (cells,), one shared factor z
    and E29's shared gain: g (mu + sqrt(F mu) (sqrt(1 - l^2) xi + l z)).
    Each cell's noise variance stays F mu; lam = 0 gives E29's trial."""
    return gain * (mu + torch.sqrt(fano * mu) * (torch.sqrt(1.0 - lam * lam) * xi + lam * z))
