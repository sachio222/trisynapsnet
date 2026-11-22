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
def topn(Z, Y, kk):
    """top kk by Z among units positive in the drawing (no filler from silent units)."""
    Z = torch.where(Y > 0, Z, torch.full_like(Z, -1e9))
    A = top_k(Z, kk)
    return A & (Z > -1e8)


def top_k(Z, kk):
    A = torch.zeros_like(Z, dtype=torch.bool)
    A.scatter_(1, Z.topk(kk, dim=1).indices, True)
    return A


for kk in (1263, 600, 300):
    report("raw, top %d" % kk, topn(X, X, kk), topn(other, other, kk))
    report("mean subtracted, top %d" % kk, topn(X - mu, X, kk), topn(other - mu, other, kk))
    report("divided by sd, top %d" % kk, topn((X - mu) / sd.clamp_min(1e-3), X, kk),
           topn((other - mu) / sd.clamp_min(1e-3), other, kk))

