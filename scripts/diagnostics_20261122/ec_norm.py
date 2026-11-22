"""Read-only, no model: overlap ratio of the EC code of one list, and after equalising each unit by
its own statistics over OTHER background drawings (subtract the mean, optionally divide by the sd),
keeping the same number of active units per drawing. Does sharing come from a few busy units?
Also: is the same character drawn by others still more similar than a different character?"""
import sys

import torch

sys.path.insert(0, ".")
from trisynapsnet.eval import behaviour as bh  # noqa: E402
from trisynapsnet.eval import ca3space, foundations as fd, recognition as rc  # noqa: E402

codes = bh.Codes(bh.encode_split("background"))
lst = bh.build_list(codes.n_characters, rc.HUMAN_LOAD, 1,
                    ca3space.generator("e8 list", "background", rc.HUMAN_LOAD, 1, 0, 0))
pairs = lst["study"].tolist()
X = codes.dense([codes.index(c, d) for c, d in pairs]).float()
other = codes.dense([codes.index(c, (d + 1) % 20) for c, d in pairs]).float()
used = {tuple(p) for p in pairs}
pool = [(c, d) for c in range(codes.n_characters) for d in range(0, 20, 5) if (c, d) not in used][:1500]
B = codes.dense([codes.index(c, d) for c, d in pool]).float()
k = int(round((X > 0).sum(1).float().mean().item()))
mu, sd = B.mean(0), B.std(0)


def top(Z):
    A = torch.zeros_like(Z, dtype=torch.bool)
    A.scatter_(1, Z.topk(k, dim=1).indices, True)
    return A


def report(name, A, O):
    f = A.float()
    use = f.mean(0)
    J = (f @ O.float().T)
    same = J.diagonal().mean().item()
    diff = (J.sum() - J.diagonal().sum()).item() / (len(J) * (len(J) - 1))
    print("{:30s} active {:.0f} | ratio {:.2f} | never {} over half {} over 90% {} | shared units "
          "with the same character drawn again {:.0f}, with another character {:.0f}".format(
              name, f.sum(1).mean().item(), fd.overlap_ratio(A), int((use == 0).sum()),
              int((use > .5).sum()), int((use > .9).sum()), same, diff))


print("k", k, "units", X.shape[1], "pool", len(pool))
report("as built (positive units)", X > 0, other > 0)
report("top k by raw value", top(X), top(other))
report("mean subtracted", top(X - mu), top(other - mu))
keep = sd > 1e-6
zs = lambda Y: torch.where(keep, (Y - mu) / sd.clamp_min(1e-6), torch.full_like(Y, -9.0))
report("mean subtracted, divided by sd", top(zs(X)), top(zs(other)))
