"""E15 step 1 (protocol items 1 to 3): are the MST image sets released, under what
licence, with which lure bins, and what would running E10's pipeline on them cost?

Reads repository metadata, licence files and lure-bin text files through the
GitHub API (`gh api`). Downloads no image. The cost arithmetic uses E10's own
logged run times. Writes results/e15_mst_stimuli.json.
"""
import base64
import json
import subprocess
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
OWNER = "celstark"
REPOS = ["MST", "oMST", "MSTonline"]
LAB_PAGE = "https://faculty.sites.uci.edu/starklab/mnemonic-similarity-task-mst/"
# Read on 2026-11-24 with a page fetch; quoted verbatim.
LAB_PAGE_QUOTES = [
    "The MST (BPSO) has always been available to researchers who have asked for our stimuli.",
    "Want the stimuli? Sets 1-6 are in the generic directory.",
    "We shuffled these stimuli based on behavioral work (Joyce Lacy) to create matched sets C and D.",
    "shuffled them again based on p(“Old”|Lure) data from young participants.",
]
LAB_PAGE_FINDING = ("no licence or terms of use for the stimuli; footer '© 2013 UC Regents' "
                    "with no statement that it covers the images; the origin of the photographs "
                    "is not stated")


def gh(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def text_file(repo, path):
    d = gh("repos/{}/{}/contents/{}".format(OWNER, repo, path.replace(" ", "%20")))
    return base64.b64decode(d["content"]).decode("utf-8", "replace")


def bins(repo, name):
    """A bins file holds one '<pair number>\\t<bin>' row per lure pair, CR line ends."""
    raw = text_file(repo, name).replace("\r\n", "\n").replace("\r", "\n")
    rows = [r.split("\t") for r in raw.split("\n") if r.strip()]
    b = [int(r[1]) for r in rows]
    return {"pairs": len(b), "per_bin": dict(sorted(Counter(b).items()))}


def main():
    out = {"repos": {}, "lab_page": {"url": LAB_PAGE, "quotes": LAB_PAGE_QUOTES,
                                     "finding": LAB_PAGE_FINDING}}
    for r in REPOS:
        meta = gh("repos/{}/{}".format(OWNER, r))
        top = gh("repos/{}/{}/contents".format(OWNER, r))
        names = [t["name"] for t in top]
        sets = [t["name"] for t in top if t["type"] == "dir" and t["name"].startswith("Set")]
        images = {s: sum(1 for f in gh("repos/{}/{}/contents/{}".format(
            OWNER, r, s.replace(" ", "%20"))) if f["name"].lower().endswith((".jpg", ".png")))
            for s in sets}
        lic = meta.get("license")
        entry = {"url": meta["html_url"], "pushed_at": meta["pushed_at"],
                 "licence": lic["spdx_id"] if lic else None,
                 "licence_file": next((n for n in names if n.upper().startswith("LICEN")), None),
                 "image_sets": images,
                 "bins": {n: bins(r, n) for n in names if n.endswith("bins.txt")}}
        if entry["licence_file"]:
            txt = text_file(r, entry["licence_file"])
            entry["licence_text_head"] = txt.splitlines()[:6]
        out["repos"][r] = entry

    out["licence_verdict"] = (
        "not clearly usable. The repository that releases the stimuli and lure bins (MST) has "
        "no licence file, so its images carry no grant of reuse or adaptation. MSTonline, which "
        "ships resized copies of Sets 1 to 6, has an MIT licence (Copyright 2020 Craig Stark) "
        "that grants rights to 'this software and associated documentation files'; it does not "
        "name the photographs, and neither the repositories nor the lab page say who took them "
        "or who holds their copyright. The lab page offers the stimuli to researchers who ask. "
        "Written permission from the authors would settle it; until then no image is downloaded.")
    out["bins_note"] = (
        "Lure bins 1 to 5 are 'mnemonic similarity', set from young participants' "
        "p(old | lure) on each pair, not from perceptual similarity ratings; the per-pair "
        "rating data are not in the repositories. Scoring a model against people by bin "
        "uses people's own false-alarm rates to group the lures, which is fine for grouping "
        "but makes any by-bin fit to p(old | lure) not independent.")

    # Cost arithmetic, from E10's logged runs.
    ev = json.loads((RES / "e10_evaluation_n128_d1_cand_p0.30.json").read_text())
    bg = json.loads((RES / "e10_background_n128_d1_cand_p0.30.json").read_text())
    n_lists = lambda d: len(d["seeds_done"]) * d["args"]["lists"]
    sec_per_list = (ev["seconds"] + bg["seconds"]) / (n_lists(ev) + n_lists(bg))
    pairs_per_set = out["repos"]["MST"]["bins"]["Set1 bins.txt"]["pairs"]
    independent_sets = 6  # Sets 1 to 6; C to F are the same pictures shuffled (lab page)
    out["cost"] = {
        "e10_front_end": "AHA single-layer sparse convolution, 121 filters 10x10 pretrained on "
                         "Omniglot, 52x52 binary input, 20,449-number code (modules.EC)",
        "e10_seconds_per_list": round(sec_per_list, 1),
        "e10_lists_scored": n_lists(ev) + n_lists(bg),
        "e10_peak_rss_gb": max(ev["peak_rss_gb"], bg["peak_rss_gb"]),
        "mst_pairs_per_set": pairs_per_set,
        "mst_independent_sets": independent_sets,
        "mst_lists_possible": independent_sets,
        "mst_compute_seconds_all_sets": round(sec_per_list * independent_sets),
        "parts_to_redo": [
            "a front end for photographs: a pretrained object network standing in for "
            "object-selective cortex (torchvision is not installed in the checked interpreters; "
            "adding it and its weights is a new dependency)",
            "a binarised, sparse code from that network at E10's EC sparseness, with a code "
            "size other than 20,449, so the perforant fan-in and EC3 plateau calibration are "
            "set again",
            "study and recall gains set again to 2% activity on background lists",
            "old and new thresholds set again on background lists",
            "lure levels: MST bins 1 to 5 in place of E10's five distortion levels",
        ],
        "list_shortfall": "E10 sets gains and thresholds on 80 background lists and scores 80 "
                          "evaluation lists; Sets 1 to 6 give 6 lists of 64 repeats, 64 lures "
                          "and 64 foils, so background and evaluation must split six lists or "
                          "share items",
        "verdict": "compute is small (minutes per pass over all sets); the cost is a rebuild and "
                   "fresh calibration of E10's input stage on six lists, with every E1 to E10 "
                   "check that depends on code statistics run again",
    }
    (RES / "e15_mst_stimuli.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("licence_verdict", "cost")}, indent=1))
    for r, e in out["repos"].items():
        print(r, e["licence"], e["licence_file"], e["image_sets"],
              {k: v["per_bin"] for k, v in list(e["bins"].items())[:2]})


if __name__ == "__main__":
    main()
