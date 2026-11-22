"""Read-only. How often does a thorny CA3 cell fire when ONE mossy input is active, against
recorded spike transmission, as a function of the strength of that input (mV). From rest, no
recurrent, perforant or feedback input; cells differ in threshold only (the model's spread).
Nothing here is chosen by overlap or recall.
  Vyleta 2016 (slice, no inhibition): 9.6 mV gives 0.12 for one spike; 0.82 for the third EPSP of
  three at 50 Hz (ratios 1, 2.57, 3.12).
  Henze 2002 (in vivo, one granule cell, urethane): most single spikes fail; mean 0.157 over a
  100 Hz train, pairs selected for a connection.
  Zucca 2017 (in vivo, lit group, isoflurane): 18.1% at 10 Hz per pulse, chance about 5.2%."""
import sys

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import foundations as fd  # noqa: E402

N = 20000
thorny = torch.ones(N, dtype=torch.bool)


class NoRec():
    def full(self, out):
        return torch.zeros_like(out)

    def delta(self, change):
        return torch.zeros_like(change)


def prob(mv, burst, facil, window_ms, ffi_mv=0.0, phase="recall", spread=True, th=None):
    theta = fd.cell_thresholds(th or fd.THETA_IN_VIVO, thorny, fd.ATHORNY_THETA,
                               fd.THETA_SPREAD if spread else None, 7)
    s = fd._main()
    cells = fd.make_cells(s, theta, thorny, phase=phase)
    fire = fd.Fire(0.0, cells)
    zero = torch.zeros(1, N)
    x = torch.full((1, N), fd.units(mv))
    inh = torch.full((1, N), fd.units(ffi_mv)) if ffi_mv else None
    out = fd.step_dynamics(fd.State(torch.zeros(1, N)), zero, NoRec(), fire,
                           fd.steps_of(window_ms), mossy=x if burst else zero, facilitation=facil,
                           ffi=inh, ffi_from=fd.steps_of(fd.FFI_DELAY_MS),
                           mossy_single=x if not burst else zero)
    return round(100 * out[3].float().mean().item(), 1)


F = fd.FACILITATION
OUT50 = 50 * fd.OUTPUT_WINDOW_MS / 1000
print("a 50 Hz input delivers", round(OUT50, 2), "units; in vivo 3.3 inputs =", round(3.3 * OUT50, 2),
      "units; slice 7.3 =", round(7.3 * OUT50, 2))
for label, th in (("in use 3.3", 3.3), ("in vivo corrected", 3.3 * OUT50), ("slice corrected", 7.3 * OUT50)):
    print("threshold", label, round(th, 2), "units =", round(th * fd.RECURRENT_EPSP_MV, 1), "mV | columns: one spike,"
          " burst (both without inhibition), then with 3.04 mV inhibition")
    for mv in (1.28, 4.29, 9.6, 14.4, 21.6, 32.0):
        print("  {:5.2f} mV".format(mv), prob(mv, False, F, 56, th=th), prob(mv, True, F, 56, th=th),
              prob(mv, False, F, 56, 3.04, th=th), prob(mv, True, F, 56, 3.04, th=th))
