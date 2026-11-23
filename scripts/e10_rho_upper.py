"""E10 twenty-first amendment: the twentieth amendment's setting with the cortical feedforward
inhibition at the upper end of its declared range, rho 2.7 (x 0.68 at recall). By the stop rule only
E 0.01 runs (plateau share 0.09, entorhinal share kept 0.36); gains on background seeds 0 to 3, stored
patterns on list 0 of seeds 110 to 119, recall on 110 to 114 (gain set again on 110 and 111).

    python scripts/e10_rho_upper.py --points 0 --out results/logs/e10_rho_upper_p0.json
    python scripts/e10_rho_upper.py --merge results/logs/e10_rho_upper_p0.json
"""

import argparse
import contextlib
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
_spec = importlib.util.spec_from_file_location("e10_dentate_event", REPO / "scripts" / "e10_dentate_event.py")
de = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(de)
ci = de.ci

OUT_JSON = REPO / "results" / "e10_rho_upper.json"
OUT_MD = REPO / "results" / "e10_rho_upper.md"
RHO = 2.7
SEEDS = {"GAIN_SEEDS": range(4), "TEST_SEEDS": range(110, 120), "RECALL_SEEDS": range(110, 115),
         "RESET_SEEDS": range(110, 112)}
POINTS = [(0.01, 0.09), (0.34, 0.09)]
RUNS = [0]                      # the stop rule: E 0.34 does not run
NOT_RUN = {1: "the probe's whole-cue recall state with dentate input on stays at or above 324 cells at "
              "every gain (results/diagnostics_20261123/rho_probe_2.7_E0.34*.txt)"}


@contextlib.contextmanager
def upper():
    """rho 2.7 and the amendment's lists in the twentieth amendment's run_point, then restored."""
    keep = {k: getattr(de, k) for k in SEEDS}
    keep_rho = ci.RHO_AT_REST
    for k, v in SEEDS.items():
        setattr(de, k, v)
    ci.RHO_AT_REST = RHO
    try:
        yield
    finally:
        for k, v in keep.items():
            setattr(de, k, v)
        ci.RHO_AT_REST = keep_rho


def run(args):
    de.torch.set_num_threads(args.threads)
    de.s2.fit_rate_rule()
    cfg = de.rc.scaled_model(de.rc.DENOMINATOR)
    base = de.fd.load_gains(args.gains)
    codes = de.bh.Codes(de.bh.encode_split("background"))
    baseline = de.ca1space.background_reference(str(de.bh.CACHE))[0]
    out = {"points": {}, "peak_rss_gb": 0.0, "rho": RHO}
    for i in args.points:
        if int(i) not in RUNS:
            raise SystemExit("point {} is not run by the stop rule: {}".format(i, NOT_RUN[int(i)]))
        with upper():
            label, r = de.run_point(POINTS[int(i)], cfg, codes, base, baseline)
        r["rho"] = RHO
        label = "rho {} {}".format(RHO, label)
        out["points"][label] = json.loads(json.dumps(r, default=str))
        out["peak_rss_gb"] = de.rc.peak_rss_gb()
        Path(args.out).write_text(json.dumps(out, indent=1))
        w = r["rows"]
        print("{} | gains {:.4g} {:.4g} ({} {}) cells {:.1f} | ratio {:.2f} | DG off reset best {:.0%} | "
              "DG on cells {:.0f} best {:.0%} | {:.0f}s".format(
                  label, r["study"]["gain"], r["recall"]["gain"], r["study"]["reached"],
                  r["recall"]["reached"], r["study"]["cells"], r["distinct"]["ratio"],
                  w["learned|no_dg_reset|1.0"]["best"], w["learned|intact|1.0"]["cells"],
                  w["learned|intact|1.0"]["best"], r["seconds"]), flush=True)


def merge(args):
    de.merge(argparse.Namespace(merge=args.merge, out_json=args.out_json, out_md=args.out_md,
                                cell_json=args.cell_json))
    md = Path(args.out_md)
    text = md.read_text()
    text = text.replace("# E10 twentieth amendment: active mossy inputs per CA3 cell per event from recordings",
                        "# E10 twenty-first amendment: cortical feedforward inhibition at ρ 2.7")
    text = text.replace("seeds 90 to 99", "seeds 110 to 119").replace("seeds 90 to 94", "seeds 110 to 114") \
        .replace("seeds 90 and 91", "seeds 110 and 111")
    text = text.replace("Entorhinal share kept 0.36.", "Entorhinal share kept 0.36. Cortical feedforward "
                        "inhibition ρ 2.7, × 0.68 at recall (the twentieth amendment used 0.85).")
    lines = ["", "## Not run (stop rule)", ""]
    for i, why in NOT_RUN.items():
        lines.append("- E {}, plateau share {}: {}.".format(POINTS[i][0], POINTS[i][1], why))
    lines += ["", "## Beside it: the twentieth amendment's point at ρ 0.85 (seeds 90 to 99)", ""]
    twentieth = REPO / "results" / "e10_dentate_event.json"
    if twentieth.exists():
        d = json.loads(twentieth.read_text())
        for _, r in d["points"].items():
            if r["E"] == POINTS[0][0] and r["p"] == POINTS[0][1]:
                w = r["rows"]
                lines.append("ρ 0.85, E {}, plateau share {}: {:.1f} cells stored per drawing (gain {:g}); "
                             "distinctness ratio {:.2f}; whole-cue recall state {:.0f} cells with dentate "
                             "input on and {:.0f} off; best match with dentate input off and the gain set "
                             "again {:.0%} against {:.0%} with no potentiation (`results/e10_dentate_event.json`)."
                             .format(r["E"], r["p"], r["study"]["cells"], r["study"]["gain"],
                                     r["distinct"]["ratio"], w["learned|intact|1.0"]["cells"],
                                     w["learned|no_dg|1.0"]["cells"], w["learned|no_dg_reset|1.0"]["best"],
                                     w["none|no_dg_reset|1.0"]["best"]))
    md.write_text(text + "\n".join(lines) + "\n")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--points", nargs="+", default=[])
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--gains", default=str(REPO / "results" / "e10_gains.json"))
    p.add_argument("--out", default=str(REPO / "results" / "logs" / "e10_rho_upper.json"))
    p.add_argument("--out-json", default=str(OUT_JSON))
    p.add_argument("--out-md", default=str(OUT_MD))
    p.add_argument("--cell-json", default=str(de.s2.CELL_JSON))
    p.add_argument("--merge", nargs="+", default=None)
    args = p.parse_args(argv)
    return merge(args) if args.merge else run(args)


if __name__ == "__main__":
    main()
