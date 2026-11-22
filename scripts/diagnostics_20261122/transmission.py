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


def prob(mv, burst, facil, window_ms, ffi_mv=0.0, phase="recall", hz_ffi=None, spread=True):
    theta = fd.cell_thresholds(fd.THETA_IN_VIVO, thorny, fd.ATHORNY_THETA,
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
print("strength mV: one granule spike, 56 ms window, no inhibition | a burst with the model's "
      "facilitation (1, 2.57, 3.12) | same with 3.04 mV inhibition (single, burst)")
for mv in (0.48, 1.28, 1.69, 2.87, 4.29, 6.42, 9.6, 14.4, 21.6, 32.0):
    print("{:6.2f}".format(mv), prob(mv, False, F, 56), prob(mv, True, F, 56),
          prob(mv, False, F, 56, 3.04), prob(mv, True, F, 56, 3.04))
print("theta scale: median rheobase", fd.THETA_IN_VIVO, "units =",
      round(fd.THETA_IN_VIVO * fd.RECURRENT_EPSP_MV, 2), "mV; slice", fd.THETA_SLICE, "=",
      round(fd.THETA_SLICE * fd.RECURRENT_EPSP_MV, 2), "mV")
for mv in (1.69, 9.6):
    print("without threshold spread, {} mV: single {}, burst {}".format(
        mv, prob(mv, False, F, 56, spread=False), prob(mv, True, F, 56, spread=False)))
