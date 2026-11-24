"""E27 follow-up: bootstrap intervals (over lure pairs) for the pooled equal-weight lure
separation of the most similar third, in the windows where it peaks. Not in the protocol;
reported as a check on the window-maximum.
usage: python -I scripts/e27_lure_third_ci.py <folder with procData_Lure_*_IT_Final.mat>
"""
import os
import sys

import numpy as np
import scipy.io as sio

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e27_response_window import edge_counts, load, win  # noqa: E402

rng = np.random.default_rng(271)
folder = sys.argv[1]
for m in ("FR", "VE", "FV"):
    p = load(os.path.join(folder, "procData_Lure_{}_IT_Final.mat".format(m)))
    nle, nlt, _ = edge_counts(p.novelST)
    lle, llt, _ = edge_counts(p.lureST)
    k = nle.shape[1] // 3
    for a, b in ((300, 500), (350, 550), (400, 500), (400, 600), (450, 550)):
        sN, sL = win(nle, nlt, a, b)[:, :k].sum(0), win(lle, llt, a, b)[:, :k].sum(0)
        z = (sN.mean() - sL.mean()) / sN.std(ddof=1)
        idx = rng.integers(0, k, (2000, k))
        zb = (sN[idx].mean(1) - sL[idx].mean(1)) / sN[idx].std(1, ddof=1)
        print(m, "pairs", k, "%d-%d" % (a, b), "z %.2f [%.2f %.2f]" % (z, np.quantile(zb, 0.025), np.quantile(zb, 0.975)))
