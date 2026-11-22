"""Read-only, unscored: CA3 states only, seed 0 list 0. If stored patterns are distinct, does
recall bring back the drawing's own pattern, and does activity end? No outcome measure."""
import sys

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca1space, ca3space, foundations as fd, recognition as rc  # noqa: E402

torch.set_num_threads(4)
cfg = rc.scaled_model(rc.DENOMINATOR)
gains = fd.load_gains("results/e10_gains.json")
codes = bh.Codes(bh.encode_split("background"))
baseline = ca1space.background_reference(str(bh.CACHE))[0]
lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                    ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, 0, 0))
study_ids = [codes.index(c, d) for c, d in lst["study"].tolist()]
test_ids = [codes.index(c, d) for c, d in lst["test"].tolist()]
rep = [i for i, t in enumerate(test_ids) if t in set(study_ids)]
own = torch.tensor([study_ids.index(test_ids[i]) for i in rep])
study_codes = codes.dense(study_ids)
test = codes.dense([test_ids[i] for i in rep])
print("repeats", len(rep), flush=True)
shared = fd.Shared(study_codes, test, 0, cfg, baseline)
for name, g in (("full", None), ("ach_mossy1", 0.680), ("ach_mossy1.7", 0.898)):
    if g is not None:
        gains["ca3"][fd.gain_name(name)] = {"gain": g}   # this hunt's gain, in memory only
    st = fd.Study(shared, name, cfg, gains)
    mem = fd.Memory(study_codes, st.stored, shared.C, 0, baseline, cfg, shared, st.k,
                    scale=st.S, potentiated=st.potentiated)
    s = fd.SETTINGS[name]
    W = fd.recurrent_weights(mem.ca3.W, mem.S, s["naive"], s["rec_ltp"])
    start, final, after, _ = fd.recall(mem, test, name, st, "intact", W)
    P = st.stored
    ov = (final @ P.T) / torch.maximum(final.sum(1)[:, None], P.sum(1)[None]).clamp_min(1)
    mine = ov[torch.arange(len(rep)), own]
    chance = torch.maximum(final.sum(1), torch.full((len(rep),), 68.0))
    print("{:13s} study gain {:.3f} recall gain {:.3f} | stored ratio {:.2f} size {:.1f} | final "
          "cells {:.1f} own {:.3f} best {:.3f} own is best {:.0%} covers own pattern {:.2f} | active"
          " after {} of {} ({:.1f} cells)".format(
              name, st.g_ca3, fd.recall_gain(name, gains), fd.overlap_ratio(P),
              P.sum(1).mean().item(), final.sum(1).mean().item(), mine.mean().item(),
              ov.max(1).values.mean().item(), (ov.argmax(1) == own).float().mean().item(),
              ((final * P[own]).sum(1) / P[own].sum(1).clamp_min(1)).mean().item(),
              int((after.sum(1) > 0).sum()), len(rep), after.sum(1).mean().item()), flush=True)
    del st, mem, W
    fd.release_memory()
