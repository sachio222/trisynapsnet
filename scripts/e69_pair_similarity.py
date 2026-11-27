"""E69 arithmetic (F4): does the vision network's per-pair similarity track people's ratings of the same MST pairs?

People: mean dissimilarity of 32 Set 1 target-lure pairs, four rater samples
(Nemecz and colleagues 2025, preprint; docs/sources/mst_pair_similarity.md, B).
Model: the layer4 overlap used to rank pairs (results/e33_mst_lure_overlap.json),
and the bins (from people's memory answers). Spearman correlations, by hand.

    python -I scripts/e69_pair_similarity.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / "docs" / "sources" / "mst_pair_similarity.md"


def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den


people = {}
for ln in NOTE.read_text().splitlines():
    m = re.match(r"\| (\d{3}) \| (\d) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", ln)
    if m:
        people[int(m.group(1))] = {"bin": int(m.group(2)), "dis": [float(m.group(k)) for k in range(3, 7)]}
pp = json.loads((ROOT / "results" / "e33_mst_lure_overlap.json").read_text())["per_pair"]
sets = sorted({str(p["set"]) for p in pp})
s1 = [p for p in pp if str(p["set"]) in ("1", "Set1", "set1", "C", "Set C")] or [p for p in pp if str(p["set"]) == sets[0]]
model = {int(p["item"]): p["layer4"] for p in s1}
keys = sorted(k for k in people if k in model)
out = {"sets_in_model_file": sets, "set_used": str(s1[0]["set"]), "pairs": len(keys)}
names = ["younger_exp2", "older_exp2", "younger_replication", "older_replication"]
for i, nm in enumerate(names):
    d = [people[k]["dis"][i] for k in keys]
    out["model_similarity_vs_" + nm + "_dissimilarity"] = round(spearman([model[k] for k in keys], d), 3)
    out["bin_vs_" + nm] = round(spearman([people[k]["bin"] for k in keys], d), 3)
out["model_similarity_vs_bin"] = round(spearman([model[k] for k in keys], [people[k]["bin"] for k in keys]), 3)
out["model_similarity_vs_bin_all_set_pairs"] = round(spearman([p["layer4"] for p in s1], [p["bin"] for p in s1]), 3)
print(json.dumps(out, indent=1))
(ROOT / "results" / "e69_pair_similarity.json").write_text(json.dumps(out, indent=1))
