"""E10 storage check (docs/e10_protocol.md, seventh amendment; run again on the
model with the cholinergic encoding state, eighth amendment).

How much do CA3's stored patterns depend on DG? On the background study
drawings phase G used (seeds 0 to 9), with the gains in
results/e10_gains.json, each drawing is stored twice under `full` and under
`ko_celltypes`: intact, and with DG's output removed at study (mossy
excitation and mossy feedforward inhibition zero, the no-DG arm's recall
definition; perforant input, recurrent input, feedback inhibition and
potentiation as in the intact study, each study in study order on its own
potentiated synapses).

Per drawing, DG effect = 1 - |S_intact and S_noDG| / |S_intact|, S the
stored pattern (cells with at least one spike in the window). Chance:
1 - |S_noDG| / n, the effect for two random patterns of those sizes.
Decision rule: if the full model's mean DG effect is at least half of
ko_celltypes', the run goes ahead unchanged; otherwise acetylcholine's
encoding effects are researched first.

Activity only: no recall state, CA1 signal or answer is read, nothing is
fitted. The overlap ratio between drawings (eleventh amendment, change 24:
mean shared cells over pairs of a list's patterns, over the mean of k_i k_j / N),
averaged over lists, is printed beside the DG effect, intact and without DG.

    python scripts/e10_storage_check.py --names full --out results/logs/e10_storage_full.json
    python scripts/e10_storage_check.py --merge results/logs/e10_storage_*.json
"""

import argparse
import json
import sys
import time
from pathlib import Path

import torch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from trisynapsnet.eval import foundations as fd  # noqa: E402
from trisynapsnet.eval import recognition as rc  # noqa: E402

OUT_JSON = REPO / "results" / "e10_storage_check.json"
OUT_MD = REPO / "results" / "e10_storage_check.md"
CONDITIONS = ("full", "ko_celltypes")      # the decision rule compares these two
CHECKED = CONDITIONS + ("ach_rec0.94", "pp0")    # also run: the endogenous recurrent value; no
                                                 # perforant potentiation (twelfth amendment)
MAX_GB = 6.0                 # the runs' limit on peak resident memory per process


def dg_effect(intact, nodg):
    """1 - |intact and noDG| / |intact| per drawing (rows of bool), NaN where
    the intact pattern is empty."""
    size = intact.sum(dim=1).float()
    shared = (intact & nodg).sum(dim=1).float()
    return torch.where(size > 0, 1.0 - shared / size.clamp_min(1), torch.full_like(size, float("nan")))


def chance(nodg):
    """The DG effect expected for random patterns of these sizes: 1 - |noDG| / n."""
    return 1.0 - nodg.sum(dim=1).float() / nodg.shape[1]


def without_dg(part):
    """A list's study input with DG's output removed: no mossy excitation (from
    bursting or single-spike granule cells) and no mossy feedforward
    inhibition; everything else is the intact study's."""
    out = dict(part)
    out["exc"] = torch.zeros_like(part["exc"])
    out["exc_single"] = torch.zeros_like(part["exc_single"])
    out["ffi"] = None
    return out


def study_parts_of(name, cfg, lists, gains):
    """Per-list study inputs under condition `name`, built as phase G builds them
    (foundations.ca3_gain)."""
    s = fd.SETTINGS[name]
    n_ca3, n_dg = cfg["ca3_units"], cfg["dg_units"]
    parts = []
    for l in lists:
        mossy = rc.MossyFibres(n_dg, n_ca3, cfg["mossy_in_degree"], l["seed"])
        drive = l["drive"].float()
        D, _ = fd.dg_responses(s, drive, drive[:1], gains, cfg)
        bursts = fd.granule_bursts(D.shape[0], n_dg, l["seed"], "study")
        exc, single, ffi, th, theta = fd.study_parts(s, n_ca3, mossy, D, l["seed"], bursts)
        parts.append({"exc": exc, "exc_single": single, "ffi": ffi, "act": l["act"],
                      "idx": l["idx"], "thorny": th, "theta": theta, "seed": l["seed"]})
    return parts


def check_memory(max_gb):
    if rc.peak_rss_gb() > max_gb:
        raise SystemExit("peak resident memory {:.2f} GB passed {} GB".format(
            rc.peak_rss_gb(), max_gb))


def study_both(name, cfg, lists, gains, batch=5, max_gb=MAX_GB):
    """The stored patterns of every drawing, (drawings, n) bool, intact and
    without DG's output at study, at the condition's phase G gain. Stops if
    peak resident memory passes max_gb (checked after every batch)."""
    s = fd.SETTINGS[name]
    k = fd.target_count(s["target"], cfg["ca3_units"])
    gain = gains["ca3"][fd.gain_name(name)]["gain"]
    parts = study_parts_of(name, cfg, lists, gains)
    check_memory(max_gb)
    out = []
    for p in (parts, [without_dg(q) for q in parts]):
        stored = []
        for bt in fd.batches_of(p, batch):
            res = fd.run_batches([bt], s, gain, k, name)
            stored.append(res[0][0].flatten(0, 1))
            del res
            fd.release_memory()
            check_memory(max_gb)
        out.append(torch.cat(stored))
    return out[0], out[1]


def _stats(x):
    x = x[~torch.isnan(x)].double()
    return x.mean().item(), x.std().item()


def summarise(intact, nodg):
    eff = dg_effect(intact, nodg)
    ok = ~torch.isnan(eff)
    m, sd = _stats(eff)
    cm, csd = _stats(chance(nodg)[ok])
    ni, nn = intact.sum(dim=1).float(), nodg.sum(dim=1).float()
    return {"drawings": int(intact.shape[0]), "dg_effect_mean": m, "dg_effect_sd": sd,
            "chance_mean": cm, "chance_sd": csd,
            "intact_cells_mean": ni.mean().item(), "intact_empty": int((ni == 0).sum()),
            "nodg_cells_mean": nn.mean().item(), "nodg_cells_sd": nn.std().item(),
            "nodg_empty": int((nn == 0).sum()), "drawings_scored": int(ok.sum())}


def overlap_by_list(stored, per_list):
    """The overlap ratio of each list's patterns and its mean over the lists
    (lists whose ratio is undefined left out), for stored (drawings, n) bool in
    list order."""
    r = [fd.overlap_ratio(stored[a:a + per_list]) for a in range(0, stored.shape[0], per_list)]
    ok = [x for x in r if x == x]
    return (sum(ok) / len(ok) if ok else float("nan")), r


def decision(full_effect, one_type_effect):
    """The seventh amendment's rule."""
    return "launch" if full_effect >= 0.5 * one_type_effect else "acetylcholine"


def lists_of(seeds, cfg):
    lists = []
    t0 = time.time()
    n_ca3, n_dg = cfg["ca3_units"], cfg["dg_units"]
    for seed, i, study in fd.gain_drawings(seeds=range(seeds)):
        ls = seed * 1000 + i
        dg = rc.StreamDG(study.shape[1], n_dg, cfg["dg_k"], cfg["dg_gamma"], cfg["dg_knockout"],
                         seed=ls)
        lists.append({"seed": ls, "drive": dg.drive(study), "act": study.detach().float().cpu() > 0,
                      "idx": fd.perforant_inputs_of(rc.wire_perforant(n_ca3, study.shape[1], ls))})
    print("lists ready ({:.0f} s)".format(time.time() - t0), flush=True)
    return lists


def athorny_shares(stored, lists, name, cfg):
    """Share of stored cells that are athorny, from each list's cell types."""
    s = fd.SETTINGS[name]
    d = lists[0]["act"].shape[0]
    tot = ath = 0
    for j, l in enumerate(lists):
        th = fd.thorny_cells(cfg["ca3_units"], s["athorny"], l["seed"])
        block = stored[j * d:(j + 1) * d]
        tot += int(block.sum())
        ath += int((block & ~th[None]).sum())
    return ath / max(tot, 1)


def run(args):
    torch.set_num_threads(args.threads)
    cfg = rc.scaled_model(rc.DENOMINATOR)
    gains = json.loads(Path(args.gains).read_text())
    lists = lists_of(args.seeds, cfg)
    out = {"conditions": {}, "seeds": args.seeds, "lists": len(lists)}
    for name in args.names:
        t0 = time.time()
        intact, nodg = study_both(name, cfg, lists, gains, args.batch, args.max_gb)
        summ = summarise(intact, nodg)
        d = lists[0]["act"].shape[0]
        summ["overlap_ratio_intact"], summ["overlap_ratio_lists_intact"] = overlap_by_list(intact, d)
        summ["overlap_ratio_nodg"], summ["overlap_ratio_lists_nodg"] = overlap_by_list(nodg, d)
        summ["athorny_share_intact"] = athorny_shares(intact, lists, name, cfg)
        summ["athorny_share_nodg"] = athorny_shares(nodg, lists, name, cfg)
        summ["gain"] = gains["ca3"][fd.gain_name(name)]["gain"]
        summ["phase_g_mean_cells"] = gains["ca3"][fd.gain_name(name)]["mean_cells"]
        summ["seconds"] = time.time() - t0
        out["conditions"][name] = summ
        print(name, json.dumps(summ), flush=True)
    out["peak_rss_gb"] = rc.peak_rss_gb()
    Path(args.out).write_text(json.dumps(out, indent=1))


def merge(args):
    out = {"conditions": {}, "seconds": 0.0, "peak_rss_gb": 0.0}
    for f in args.merge:
        d = json.loads(Path(f).read_text())
        out["conditions"].update(d["conditions"])
        out["peak_rss_gb"] = max(out["peak_rss_gb"], d["peak_rss_gb"])
        out["seeds"], out["lists"] = d["seeds"], d["lists"]
    out["conditions"] = {c: out["conditions"][c] for c in CHECKED if c in out["conditions"]}
    f, o = (out["conditions"][c]["dg_effect_mean"] for c in CONDITIONS)
    out["half_of_one_type"] = 0.5 * o
    out["decision"] = decision(f, o)
    Path(args.out_json).write_text(json.dumps(out, indent=1))
    names = list(out["conditions"])
    rows = ["| | " + " | ".join("`{}`".format(c) for c in names) + " |",
            "|---" * (len(names) + 1) + "|"]
    C = [out["conditions"][c] for c in names]

    def row(label, fmt, key, sd=None):
        rows.append("| {} | ".format(label) + " | ".join([
            (fmt.format(c[key]) + ("" if sd is None else " (sd " + fmt.format(c[sd]) + ")"))
            for c in C]) + " |")

    row("DG effect, mean (sd)", "{:.3f}", "dg_effect_mean", "dg_effect_sd")
    row("chance value, mean (sd)", "{:.3f}", "chance_mean", "chance_sd")
    row("stored cells, intact", "{:.1f}", "intact_cells_mean")
    row("stored cells without DG, mean (sd)", "{:.1f}", "nodg_cells_mean", "nodg_cells_sd")
    row("empty patterns, intact", "{}", "intact_empty")
    row("empty patterns without DG", "{}", "nodg_empty")
    if all("overlap_ratio_intact" in c for c in C):
        row("overlap ratio between drawings, intact", "{:.2f}", "overlap_ratio_intact")
        row("overlap ratio between drawings, without DG", "{:.2f}", "overlap_ratio_nodg")
    row("athorny share of stored cells, intact", "{:.3f}", "athorny_share_intact")
    row("athorny share of stored cells without DG", "{:.3f}", "athorny_share_nodg")
    row("CA3 gain (phase G)", "{:.4g}", "gain")
    row("seconds", "{:.0f}", "seconds")
    text = ["# " + args.title, "",
            "Each of the {} background study drawings (seeds 0 to 9) was stored twice under the "
            "full model and under one CA3 cell type, intact and with DG's output removed at study "
            "(no mossy excitation, no mossy feedforward inhibition), at the phase G gains "
            "(`docs/e10_protocol.md`, seventh amendment). DG effect = 1 - |S_intact and S_noDG| / "
            "|S_intact| per drawing; the chance value is 1 - |S_noDG| / 3,400. Activity only: no "
            "recall state, CA1 signal or answer was read.".format(C[0]["drawings"])
            + (" " + args.note if args.note else ""), "",
            *rows, "",
            "Rule: the run goes ahead unchanged if the full model's DG effect ({:.3f}) is at least "
            "half of the one-type model's ({:.3f}). Decision: **{}**.".format(
                f, 0.5 * o, "the run goes ahead unchanged" if out["decision"] == "launch"
                else "acetylcholine's encoding effects are researched before launch"), ""]
    Path(args.out_md).write_text("\n".join(text))
    print(json.dumps({c: (out["conditions"][c]["dg_effect_mean"],
                          out["conditions"][c]["chance_mean"]) for c in CONDITIONS}),
          out["decision"])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--names", nargs="+", default=list(CONDITIONS), choices=list(CHECKED))
    p.add_argument("--seeds", type=int, default=10)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--batch", type=int, default=5)
    p.add_argument("--max-gb", type=float, default=MAX_GB)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--title", default="E10 storage check")
    p.add_argument("--note", default="", help="a sentence added after the description")
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_storage.json"))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
