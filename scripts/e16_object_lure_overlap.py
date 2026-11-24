"""E16 step 4: lure overlap of everyday-object photographs in a pretrained
object network (ResNet-50, ImageNet weights, torchvision), made binary at the
vision code's active share and scored with E10's Arc score.

Usage: python -I scripts/e16_object_lure_overlap.py MANIFEST_JSON LURE_DIR FOIL_DIR
(images are private and never committed; the manifest lists files, URLs and
labels). Pairs:
  web    the two photographs of each lure kind
  mirror each lure kind's first photograph and its mirror image
  hue    each lure kind's first photograph and a copy with hue rotated 60 deg
Foil overlap: every pair among the foil photographs.
Each layer's measured medians are pushed through E12's threshold map at the
picture_lo shares to give layer II overlaps.

Writes results/e16_object_lure_overlap.json.
"""

import importlib.util
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import numpy as np  # noqa: E402
import torch  # noqa: E402
import torchvision  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

from trisynapsnet.model import entorhinal as ec  # noqa: E402

spec = importlib.util.spec_from_file_location("e12lo", REPO / "scripts" / "e12_lure_overlap_solve.py")
lo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lo)

RES = REPO / "results"
OUT = RES / "e16_object_lure_overlap.json"
LAYERS = ("layer3", "layer4", "avgpool")


def hue_rotate(im, deg=60):
    hsv = np.array(im.convert("HSV"), dtype=np.int16)
    hsv[..., 0] = (hsv[..., 0] + int(round(deg / 360 * 255))) % 256
    return Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB")


def stats(v):
    a = np.array(v, dtype=float)
    return {"n": int(a.size), "median": float(np.median(a)), "min": float(a.min()), "max": float(a.max()),
            "q25": float(np.percentile(a, 25)), "q75": float(np.percentile(a, 75)), "mean": float(a.mean())}


def main():
    torch.set_num_threads(4)
    manifest = json.loads(Path(sys.argv[1]).read_text())
    dirs = {"lure": Path(sys.argv[2]), "foil": Path(sys.argv[3])}
    need = json.loads((RES / "e16_needed_input_overlap.json").read_text())
    share = need["input_share"]
    s_prh, s_lec = need["shares"]
    weights = torchvision.models.ResNet50_Weights.IMAGENET1K_V2
    net = torchvision.models.resnet50(weights=weights).eval()
    prep = weights.transforms()
    feats = {}

    def hook(name):
        def f(_m, _i, o):
            feats[name] = o.detach().flatten(1)
        return f
    for name in LAYERS:
        getattr(net, name).register_forward_hook(hook(name))

    def code(im):
        with torch.no_grad():
            net(prep(im).unsqueeze(0))
        return {k: ec.top_share(feats[k], share)[0].float() for k in LAYERS}

    pairs = {"web": [], "mirror": [], "hue": []}
    foils = []
    for m in manifest:
        ims = [Image.open(dirs[m["role"]] / x["file"]).convert("RGB") for x in m["images"]]
        if m["role"] == "foil" and ims:
            foils.append((m["kind"], code(ims[0])))
        if m["role"] == "lure" and ims:
            a = code(ims[0])
            if len(ims) == 2:
                pairs["web"].append((m["kind"], a, code(ims[1])))
            pairs["mirror"].append((m["kind"], a, code(ImageOps.mirror(ims[0]))))
            pairs["hue"].append((m["kind"], a, code(hue_rotate(ims[0]))))
    res = {"network": "torchvision resnet50 IMAGENET1K_V2", "torch": torch.__version__,
           "torchvision": torchvision.__version__, "share": share, "layers": {}}
    for k in LAYERS:
        row = {"units": int(foils[0][1][k].numel())}
        fo = [ec.pair_score(foils[i][1][k], foils[j][1][k]) for i in range(len(foils)) for j in range(i + 1, len(foils))]
        row["foil"] = stats(fo)
        for t, ps in pairs.items():
            vals = [ec.pair_score(a[k], b[k]) for _, a, b in ps]
            row[t] = stats(vals)
            row[t]["per_pair"] = {kind: v for (kind, _, _), v in zip(ps, vals)}
            row[t]["share_at_or_above_need"] = float(np.mean([v >= need["map"]["needed_input_lure"] for v in vals]))
        u = row["foil"]["median"]
        u2 = lo.chain(u, [s_prh, s_lec])
        row["layer2"] = {"unrelated": u2}
        for t in pairs:
            o2 = lo.chain(row[t]["median"], [s_prh, s_lec])
            row["layer2"][t] = {"lure": o2, "position": (o2 - u2) / (1 - u2)}
        res["layers"][k] = row
        print(k, json.dumps({x: (row[x]["median"] if isinstance(row[x], dict) and "median" in row[x] else None)
                             for x in ("foil", "web", "mirror", "hue")}), json.dumps(row["layer2"]), flush=True)
    res["need_layer2_position"] = (need["need_layer2"] - 0.155) / (1 - 0.155)
    OUT.write_text(json.dumps(res, indent=1))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
