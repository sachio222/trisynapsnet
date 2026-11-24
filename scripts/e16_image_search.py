"""Image search for E16 via treg (Serper Google Images). Usage: search.py OUTDIR"""
import json
import subprocess
import sys
from pathlib import Path

LURE = ["coffee mug", "alarm clock", "teapot", "rubber duck", "sneaker", "umbrella", "wristwatch", "backpack",
        "desk lamp", "toaster", "electric kettle", "sunglasses", "baseball cap", "wine glass", "teddy bear",
        "padlock", "stapler", "scissors", "hairbrush", "flashlight", "ceramic vase", "toy car", "acoustic guitar",
        "bicycle helmet", "wooden chair", "red apple", "cupcake", "pineapple", "candle", "keychain"]
FOIL = ["rotary telephone", "hammer", "pumpkin", "saxophone", "microscope", "bowling pin", "cactus in pot",
        "fire hydrant", "desk globe", "accordion", "typewriter", "binoculars", "lobster", "trumpet", "step ladder",
        "sewing machine", "skateboard", "harmonica", "ship anchor", "birdcage", "cowboy boot", "rolling pin",
        "violin", "traffic cone", "croissant", "wheelbarrow", "pocket knife", "chess knight piece", "light bulb",
        "wicker basket"]


def main():
    out = Path(sys.argv[1])
    res = {}
    for role, kinds in (("lure", LURE), ("foil", FOIL)):
        for k in kinds:
            q = k + " white background"
            body = json.dumps({"q": q, "gl": "us", "hl": "en", "num": 10})
            p = subprocess.run(["treg", "call", "serper.google.serp.images", "--method", "POST", "--data", body],
                               capture_output=True, text=True, timeout=60)
            try:
                d = json.loads(p.stdout)
            except ValueError:
                d = {"raw": p.stdout[:500], "err": p.stderr[:500]}
            imgs = d.get("images") or d.get("result", {}).get("images") or d.get("body", {}).get("images") or []
            res[k] = {"role": role, "query": q, "images": [{"imageUrl": i.get("imageUrl"), "link": i.get("link"),
                                                            "title": i.get("title")} for i in imgs]}
            if not imgs:
                res[k]["debug"] = str(d)[:800]
            print(role, k, len(imgs), flush=True)
            (out / "search.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
