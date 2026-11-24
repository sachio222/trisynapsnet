"""E21 step 1: the familiarity module's input from a TE stand-in at recorded
IT densities (docs/e21_protocol.md). Arithmetic only, no module run.

    omniglot  the vision code on evaluation seed 300, list 0: native code
              (4 winners per position) and, at a = 0.067 and 0.24, the
              pooled filter responses with no winner limit made binary by
              each drawing's top share a (interest filter kept; if a
              drawing has fewer positive units than a x N, also without it)
    photos    ResNet-50 (ImageNet weights) on E16's photographs, layers
              layer3, layer4, avgpool, top share a per image
    merge     shared share, scores and E20's transfer formulas against
              E20's need; writes results/e21_te_input.json

    python scripts/e21_te_input.py omniglot
    python -I scripts/e21_te_input.py photos MANIFEST LURE_DIR FOIL_DIR
    python scripts/e21_te_input.py merge
"""

import argparse
import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import numpy as np  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402

from trisynapsnet.model import entorhinal as ec  # noqa: E402

RESULTS = REPO / "results"
PARTS = RESULTS / "e21_parts"
DENSITIES = (0.067, 0.24)
SHARES = (0.20, 0.067)           # module response shares: E18's s20, IT low end
N_STUDY = 128
DS = (0.13, 0.21)
DVS = (6.4, 10.4)
T_NEED = (0.19, 0.49)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def shared(a, b):
    """Share of b's active units also active in a."""
    a, b = a > 0, b > 0
    kb = b.sum().item()
    return (a & b).sum().item() / kb if kb else float("nan")


def stats(v):
    x = np.array([y for y in v if y == y], dtype=float)
    return {"n": int(x.size), "median": float(np.median(x)), "mean": float(x.mean()),
            "q25": float(np.percentile(x, 25)), "q75": float(np.percentile(x, 75)),
            "min": float(x.min()), "max": float(x.max())}


def pair_rows(unrelated, lures):
    """unrelated: list of (a, b); lures: {name: list of (source, lure)}."""
    out = {"unrelated": {"score": stats([ec.pair_score(a, b) for a, b in unrelated]),
                         "a_sh": stats([shared(a, b) for a, b in unrelated])}}
    for k, ps in lures.items():
        out[k] = {"score": stats([ec.pair_score(a, b) for a, b in ps]),
                  "a_sh": stats([shared(a, b) for a, b in ps])}
    return out


# ---------------------------------------------------------------- omniglot

def cmd_omniglot(args):
    torch.set_num_threads(args.threads)
    from trisynapsnet.eval import behaviour as bh
    from trisynapsnet.eval import ca3space
    from trisynapsnet.eval import familiarity as fm
    from trisynapsnet.eval import recognition as rc
    split, seed, i = "evaluation", 300, 0
    codes = bh.Codes(bh.encode_split(split))
    lst, study, _ = fm.build(split, seed, i, codes)
    mags = [x["magnitude"] for x in json.loads((RESULTS / "e8b_lure_levels.json").read_text())["levels"]]

    class Dense(rc.Encoder):
        interest = True

        @torch.no_grad()
        def encode(self, images, batch=16):
            vc = self.vc
            keep = vc.interest
            if not self.interest:
                vc.interest = None
            outs = []
            for a in range(0, len(images), batch):
                z = vc.feature_map(images[a:a + batch], k=vc.encoder.out_channels)
                outs.append(F.max_pool2d(z, vc.pool, vc.pool).flatten(1))
            vc.interest = keep
            return torch.cat(outs)

    def lures_for(enc):
        gen = ca3space.generator("e8b distort", split, fm.LOAD, fm.PER_CHAR, seed, i)
        return rc.closer_lures(enc, codes, lst, mags, gen)

    study_idx = [codes.index(c, d) for c, d in lst["study"].tolist()]
    upairs = [(x, y) for x in range(N_STUDY) for y in range(x + 1, N_STUDY)]
    out = {"list": [split, seed, i], "units": codes.dim, "codes": {}}

    def record(name, S, L, level, paired, a=None):
        if a is not None:
            pos = torch.cat([(S > 0).sum(1), (L > 0).sum(1)]).double()
            info = {"positive_units_per_drawing": stats(pos.tolist()),
                    "drawings_short_of_a": int((pos < ec.half_up(a * S.shape[1])).sum())}
            S, L = ec.top_share(S, a), ec.top_share(L, a)
        else:
            info = {}
        S, L = (S > 0), (L > 0)
        info["active_share"] = stats(torch.cat([S, L]).double().mean(1).tolist())
        lp = {"C{}".format(j): [(S[int(p)], L[k]) for k, (lv, p) in enumerate(zip(level.tolist(), paired.tolist()))
                                if lv == j] for j in range(1, 6)}
        info.update(pair_rows([(S[x], S[y]) for x, y in upairs], lp))
        out["codes"][name] = info
        print(name, json.dumps({k: (v["a_sh"]["median"], v["score"]["median"]) for k, v in info.items()
                                if isinstance(v, dict) and "a_sh" in v}), flush=True)

    # native code
    enc = rc.Encoder(split)
    L, level, paired = lures_for(enc)
    record("native_k4", study, L, level, paired)
    # pooled responses, no winner limit
    for interest in (True, False):
        dn = Dense(split)
        dn.interest = interest
        S = dn.encode(dn.images(study_idx))
        L, level, paired = lures_for(dn)
        for a in DENSITIES:
            name = "dense_{}_a{}".format("interest" if interest else "nointerest", a)
            record(name, S, L, level, paired, a)
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "omniglot.json").write_text(json.dumps(out, indent=1))


# ---------------------------------------------------------------- photos

def cmd_photos(args):
    torch.set_num_threads(args.threads)
    import torchvision
    from PIL import Image, ImageOps
    e16 = _load("e16olo", "e16_object_lure_overlap.py")
    manifest = json.loads(Path(args.manifest).read_text())
    dirs = {"lure": Path(args.lure_dir), "foil": Path(args.foil_dir)}
    weights = torchvision.models.ResNet50_Weights.IMAGENET1K_V2
    net = torchvision.models.resnet50(weights=weights).eval()
    prep = weights.transforms()
    feats = {}
    for name in e16.LAYERS:
        getattr(net, name).register_forward_hook(lambda _m, _i, o, n=name: feats.__setitem__(n, o.detach().flatten(1)))

    def raw(im):
        with torch.no_grad():
            net(prep(im).unsqueeze(0))
        return {k: feats[k][0].clone() for k in e16.LAYERS}

    foils, web, mirror, hue = [], [], [], []
    for m in manifest:
        ims = [Image.open(dirs[m["role"]] / x["file"]).convert("RGB") for x in m["images"]]
        if not ims:
            continue
        if m["role"] == "foil":
            foils.append(raw(ims[0]))
        else:
            a = raw(ims[0])
            if len(ims) == 2:
                web.append((a, raw(ims[1])))
            mirror.append((a, raw(ImageOps.mirror(ims[0]))))
            hue.append((a, raw(e16.hue_rotate(ims[0]))))
    out = {"network": "torchvision resnet50 IMAGENET1K_V2", "torch": torch.__version__,
           "torchvision": torchvision.__version__, "foils": len(foils), "web_pairs": len(web), "layers": {}}
    for k in e16.LAYERS:
        out["layers"][k] = {"units": int(foils[0][k].numel())}
        for a in DENSITIES:
            b = lambda v: ec.top_share(v[None], a)[0]  # noqa: E731
            fo = [b(f[k]) for f in foils]
            un = [(fo[x], fo[y]) for x in range(len(fo)) for y in range(x + 1, len(fo))]
            lp = {t: [(b(p[k]), b(q[k])) for p, q in ps] for t, ps in (("web", web), ("mirror", mirror), ("hue", hue))}
            row = pair_rows(un, lp)
            row["active_share"] = float(np.mean([f.double().mean().item() for f in fo]))
            out["layers"][k]["a{}".format(a)] = row
            print(k, a, json.dumps({t: (v["a_sh"]["median"], v["score"]["median"]) for t, v in row.items()
                                    if isinstance(v, dict)}), flush=True)
    PARTS.mkdir(parents=True, exist_ok=True)
    (PARTS / "photos.json").write_text(json.dumps(out, indent=1))


# ---------------------------------------------------------------- merge

def evaluate(row, lure_key, e20, need):
    """E20's formulas on one code's medians."""
    u, ash_u = row["unrelated"]["score"]["median"], row["unrelated"]["a_sh"]["median"]
    c, ash_l = row[lure_key]["score"]["median"], row[lure_key]["a_sh"]["median"]
    res = {"u": u, "a_sh_unrelated": ash_u, "lure": lure_key, "c_lure": c, "a_sh_lure": ash_l,
           "lure_position": (c - u) / (1 - u), "by_share": {}}
    inside_any = False
    for s in SHARES:
        o_u, o_l = e20.overlap(s, u), e20.overlap(s, c)
        r = {"o_unrelated": o_u, "o_lure": o_l,
             "margin": {"T_lure": o_l, "T_foil": o_u, "foil_kept": (1 - o_u) ** N_STUDY}, "graded": {}}
        t_vals = [o_l]
        for dv in DVS:
            for d in DS:
                gd = e20.g_drop(d, dv)
                g_l, g_u = e20.g_drop(d * ash_l, dv), e20.g_drop(d * ash_u, dv)
                key = "dv{}_d{}".format(dv, d)
                r["graded"][key] = {"T_lure": o_l * g_l / gd, "T_foil": o_u * g_u / gd,
                                    "foil_kept": (1 - g_u) ** (o_u * N_STUDY)}
                t_vals.append(o_l * g_l / gd)
        nkey = "o{}".format(0.2 if s == 0.20 else s)
        n90 = [v["0.9"] for k, v in need.items() if k.startswith(nkey + "_")]
        n50 = [v["0.5"] for k, v in need.items() if k.startswith(nkey + "_")]
        r["need_a_sh_keep0.90"] = [min(n90), max(n90)]
        r["need_a_sh_keep0.50"] = [min(n50), max(n50)]
        r["a_sh_meets_0.90"] = ash_u <= max(n90)
        r["a_sh_meets_0.50"] = ash_u <= max(n50)
        r["T_lure_range"] = [min(t_vals), max(t_vals)]
        r["T_lure_in_need"] = any(T_NEED[0] <= t <= T_NEED[1] for t in t_vals)
        r["inside"] = r["a_sh_meets_0.90"] and r["T_lure_in_need"]
        inside_any = inside_any or r["inside"]
        res["by_share"][str(s)] = r
    res["inside"] = inside_any
    return res


def cmd_merge(args):
    e20 = _load("e20_selectivity", "e20_selectivity.py")
    need = json.loads((RESULTS / "e20_analytic.json").read_text())["a_shared_needed_graded"]
    om = json.loads((PARTS / "omniglot.json").read_text())
    ph = json.loads((PARTS / "photos.json").read_text())
    res = {"need": {"T_lure": T_NEED, "a_shared_needed_graded": need}, "omniglot": {}, "photos": {}}
    for name, row in om["codes"].items():
        res["omniglot"][name] = {"measures": row, "eval": evaluate(row, "C1", e20, need)}
    for layer, rows in ph["layers"].items():
        for a in DENSITIES:
            row = rows["a{}".format(a)]
            res["photos"]["{}_a{}".format(layer, a)] = {"measures": row, "eval": evaluate(row, "web", e20, need),
                                                       "eval_mirror": evaluate(row, "mirror", e20, need)}
    ends = {}
    for stand, group in (("omniglot", res["omniglot"]), ("photos", res["photos"])):
        for a in DENSITIES:
            names = [k for k in group if k.endswith("a{}".format(a))]
            ends["{}_a{}".format(stand, a)] = {"codes": names, "inside": any(group[k]["eval"]["inside"] for k in names)}
    res["ends"] = ends
    res["stop_rule_met"] = not any(v["inside"] for v in ends.values())
    res["sources"] = {"omniglot": om, "photos": {k: v for k, v in ph.items() if k != "layers"}}
    (RESULTS / "e21_te_input.json").write_text(json.dumps(res, indent=1))
    for stand in ("omniglot", "photos"):
        for k, v in res[stand].items():
            e = v["eval"]
            b = e["by_share"]
            print("{:9s} {:28s} u {:.3f} a_sh_u {:.3f} c_L {:.3f} a_sh_L {:.3f} pos {:.3f} | s.20 need90 <= {:.3f} T_L {:.3f}-{:.3f} "
                  "| s.067 need90 <= {:.3f} need50 <= {:.3f} T_L {:.3f}-{:.3f} | inside {}".format(
                      stand, k, e["u"], e["a_sh_unrelated"], e["c_lure"], e["a_sh_lure"], e["lure_position"],
                      b["0.2"]["need_a_sh_keep0.90"][1], *b["0.2"]["T_lure_range"],
                      b["0.067"]["need_a_sh_keep0.90"][1], b["0.067"]["need_a_sh_keep0.50"][1],
                      *b["0.067"]["T_lure_range"], e["inside"]))
    print(json.dumps(ends), "stop rule met:", res["stop_rule_met"])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    q = sub.add_parser("omniglot")
    q.add_argument("--threads", type=int, default=3)
    q.set_defaults(func=cmd_omniglot)
    q = sub.add_parser("photos")
    q.add_argument("manifest")
    q.add_argument("lure_dir")
    q.add_argument("foil_dir")
    q.add_argument("--threads", type=int, default=3)
    q.set_defaults(func=cmd_photos)
    sub.add_parser("merge").set_defaults(func=cmd_merge)
    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    main()
