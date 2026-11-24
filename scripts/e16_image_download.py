"""Download E16 images. Usage: download.py SEARCH_JSON LURE_DIR FOIL_DIR MANIFEST_OUT
Lure kinds: first two results that download and decode; foil kinds: first one.
Each image is re-encoded to RGB PNG (no original bytes kept)."""
import io
import json
import sys
import urllib.request
from pathlib import Path

from PIL import Image

UA = {"User-Agent": "Mozilla/5.0 (Macintosh) image-probe"}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read(15_000_000)
    im = Image.open(io.BytesIO(data))
    im = im.convert("RGB")
    if min(im.size) < 100:
        raise ValueError("too small")
    return im


def main():
    search = json.loads(Path(sys.argv[1]).read_text())
    dirs = {"lure": Path(sys.argv[2]), "foil": Path(sys.argv[3])}
    manifest = []
    for kind, v in search.items():
        need = 2 if v["role"] == "lure" else 1
        got = []
        for pos, img in enumerate(v["images"]):
            if len(got) == need:
                break
            url = img.get("imageUrl")
            if not url:
                continue
            try:
                im = fetch(url)
            except Exception as e:  # noqa: BLE001
                print("skip", kind, pos, type(e).__name__, flush=True)
                continue
            name = "{}_{}.png".format(kind.replace(" ", "_"), len(got))
            im.save(dirs[v["role"]] / name)
            got.append({"file": name, "url": url, "page": img.get("link"), "title": img.get("title"),
                        "position": pos + 1})
        manifest.append({"kind": kind, "role": v["role"], "query": v["query"], "images": got})
        print(v["role"], kind, len(got), flush=True)
    Path(sys.argv[4]).write_text(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
