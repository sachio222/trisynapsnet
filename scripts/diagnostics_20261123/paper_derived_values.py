"""Writes the tables of the runs that follow the values worked back from recordings: the spiking cell
with those values, the source values for dentate input in a living animal, the dentate drive set per
event, cortical feedforward inhibition at its upper end, and the recall volley and recall signal
worked back by arithmetic.

    python make_worked_back.py <repository>/results <folder of this file>

Reads e10_spiking2_cell.json, e10_spiking2.json, e10_dentate_event.json, e10_rho_upper.json,
source_data/dg_ca3_in_vivo.json and, in diagnostics_20261123/, burst_spread.json,
gain_probe_point0.txt, dentate_probe.txt, rho_probe_2.7_*.txt, step_probe_*.txt,
backward_perforant.json and backward_recall.json. The table helpers are those of make_data.py.

Numbers typed here, each stated in the paper beside its use: the theta cycle (125 ms), Vyleta and
colleagues' SEM of the unitary mossy EPSP (2.4 mV over 6 to 8 pairs), the network's mossy weight
rule (uniform from 0 to twice 9.6 mV), the recorded ranges of perforant (1.321 to 1.567) and recurrent
(1.55 to 3.19) potentiation, and the recorded plateau shares (0.05 to 0.09). Three values are derived
here from backward_recall.json and are not in any result file: the plateau share at which the
cortical cue's separation meets the separation needed (interpolated between the two shares computed),
and the perforant and recurrent potentiation that would close the gap at a plateau share of 0.09
(the added part of each separation scaled in proportion to the potentiation above 1, the separation
needed held at its computed value). Each is printed with its inputs.
"""

import json
import math
import re
import sys
from pathlib import Path

R, OUT = Path(sys.argv[1]), Path(sys.argv[2])
D = R / "diagnostics_20261123"
src = (OUT / "make_data.py").read_text()
helpers = src[src.index("class Panel"):src.index("# ---------------------------------------------------------------- 1.")]
DEF = ""
exec(helpers)  # Panel, picture, tab, row

THETA_S = 0.125
VYLETA_SEM_MV, VYLETA_N = 2.4, (6, 8)
MOSSY_MEAN_MV = 9.6
PP_RANGE, REC_RANGE = (1.321, 1.567), (1.55, 3.19)
PLATEAU_RECORDED = (0.05, 0.09)


def write(name, lines, source):
    lines = [re.sub(r"(?<![\w$\\{])-(?=\d)", "$-$", l) for l in lines]  # a minus sign, not a hyphen
    (OUT / name).write_text("% written by make_worked_back.py from results/" + source + "\n" + "\n".join(lines) + "\n")


def pc(x, d=0):
    return "{:.{}f}\\%".format(100 * x, d)


def yn(b):
    return "pass" if b else "fail"


def load(p):
    return json.loads(p.read_text())


def jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip().startswith("{")]


# ---------------------------------------------------------------- 1. single-cell checks, values worked back
c = load(R / "e10_spiking2_cell.json")
body = []
for key, form in (("check1_vyleta_slice_end", "network weights"), ("check1_as_seventeenth", "every cell 9.6~mV")):
    k = c[key]
    for reading, val, line in (("one input", k["one"], k["one_line"]), ("third of three at 50~Hz", k["third"], k["third_line"])):
        lo, hi = line
        body.append(row(["slice end", form, reading, pc(val, 1),
                         "{:.0f}\\% $\\pm$ {:.0f}\\%".format(50 * (lo + hi), 50 * (hi - lo)),
                         "{:.0f}\\% to {:.0f}\\%".format(100 * lo, 100 * hi), yn(lo <= val <= hi)]))
    body.append("\\addlinespace")
CHANCE_PCT = 5.2
for r in c["check2_zucca_main"]["rows"]:
    a, b = max(0.0, r["less_chance_pct"] - CHANCE_PCT), r["less_chance_pct"] + CHANCE_PCT
    body.append(row(["in vivo distance", "mean potential", "one {:.2f}~mV input".format(r["mv"]),
                     "{:.1f}\\%".format(r["model_pct"]),
                     "{:.1f}\\% ({:.1f}\\%)".format(r["recorded_pct"], r["less_chance_pct"]),
                     "{:.1f}\\% to {:.1f}\\%".format(a, b), yn(r["pass"])]))
head = ["cell & mossy weight & input & model & recorded & pass line & result \\\\"]
write("tab_spiking2_checks.tex", tab("@{}lllrrrl@{}", head, body), "e10_spiking2_cell.json")

body = []
for r in c["slice_rows"]:
    body.append(row(["{:g}".format(r["refractory_ms"]), "{:g}".format(r["ahp_tau_ms"]), r["input"].replace("9.6 mV", "9.6~mV"),
                     pc(r["one"], 1), pc(r["third"], 1)]))
head = ["refr. (ms) & AHP (ms) & mossy weight & one input & third of three \\\\"]
write("tab_spiking2_slice_all.tex", tab("@{}rrlrr@{}", head, body), "e10_spiking2_cell.json")
body = []
for r in c["rows"]:
    body.append(row(["{:g}".format(r["refractory_ms"]), "{:g}".format(r["ahp_tau_ms"]), "{:.2f}".format(r["athorny_factor"]),
                     r["type"]] + [pc(r["one_{}".format(v)], 1) for v in ("0.18", "0.48", "0.89", "1.69", "9.6")]))
head = ["refr. (ms) & AHP (ms) & athorny factor & type & 0.18~mV & 0.48~mV & 0.89~mV & 1.69~mV & 9.6~mV \\\\"]
write("tab_spiking2_vivo_all.tex", tab("@{}rrrl" + "r" * 5 + "@{}", head, body), "e10_spiking2_cell.json")

# the scratch calculation before the checks, and the spread of the weight rule
bs = load(D / "burst_spread.json")
rule_sd = 2 * MOSSY_MEAN_MV / math.sqrt(12)
vy_sd = [VYLETA_SEM_MV * math.sqrt(n) for n in VYLETA_N]
body = [
    row(["Every cell 9.6~mV", pc(bs["fixed_9.6_mV"]["one"], 1), pc(bs["fixed_9.6_mV"]["third"], 1)]),
    row(["One connection from the network's weight rule (uniform, 0 to 19.2~mV)",
         pc(bs["network_weight_rule_uniform_0_to_19.2_mV"]["one"], 1),
         pc(bs["network_weight_rule_uniform_0_to_19.2_mV"]["third"], 1)]),
    row(["Recorded \\citep{vyleta2016plasticity}", bs["recorded"]["one"].replace("+-", "$\\pm$"),
         bs["recorded"]["third"].replace("+-", "$\\pm$")]),
    "\\addlinespace",
    row(["Third peak, linear sum", "\\multicolumn{2}{r}{" + "{:.1f}~mV".format(bs["third_peak_linear_mV"]) + "}"]),
    row(["Third peak, each step scaled by its driving force (reversal 0~mV)",
         "\\multicolumn{2}{r}{" + "{:.1f}~mV".format(bs["third_peak_driving_force_reversal_0mV_mV"]) + "}"]),
    row(["Spread of the weight rule, sd", "\\multicolumn{2}{r}{" + "{:.2f}~mV".format(rule_sd) + "}"]),
    row(["Spread across recorded pairs, SEM $\\times \\sqrt{n}$, $n$ = 6 to 8",
         "\\multicolumn{2}{r}{" + "{:.1f} to {:.1f}~mV".format(*vy_sd) + "}"]),
]
head = ["Each cell's mossy input & one input & third of three \\\\"]
write("tab_burst_spread.tex", ["\\begin{tabularx}{\\linewidth}{@{}>{\\RaggedRight\\arraybackslash}X rr@{}}", "\\toprule"]
      + head + ["\\midrule"] + body + ["\\bottomrule", "\\end{tabularx}"], "diagnostics_20261123/burst_spread.json")

# ---------------------------------------------------------------- 2. network points of the later runs
s2 = list(load(R / "e10_spiking2.json")["points"].values())
de = list(load(R / "e10_dentate_event.json")["points"].values())
ru = list(load(R / "e10_rho_upper.json")["points"].values())
PTS = [("cell", "5.6", "0.85", p) for p in s2] + \
      [("event", "{:g}".format(p["E"]), "0.85", p) for p in de] + \
      [("upper", "{:g}".format(p["E"]), "2.7", p) for p in ru]


def lab(run, e, rho, p):
    return [run, e, rho, "{:g}".format(p["p"])]


body = []
for run, e, rho, p in PTS:
    r, d = p["rows"], p["distinct"]
    body.append(row(lab(run, e, rho, p) + [
        "{:.0f}".format(p["study"]["cells"]), "{:.0f}".format(d["cells_mean"]),
        "{:.2f}".format(d["ratio"]), "{:.2f}".format(d["first"]), "{:.2f}".format(d["last"]), yn(d["verdict"]["pass"]),
        "{:.0f}".format(r["learned|intact|1.0"]["cells"]), "{:.0f}".format(r["learned|no_dg|1.0"]["cells"]),
        "{:.0f}".format(r["none|no_dg|1.0"]["cells"]),
        pc(r["learned|no_dg_reset|1.0"]["best"]), pc(r["none|no_dg_reset|1.0"]["best"]),
        pc(r["learned|no_dg_reset|0.75"]["own"]), pc(r["learned|no_dg_reset|0.75"]["others"]),
        pc(r["learned|no_dg|1.0"]["same"])]))
head = ["\\multicolumn{4}{@{}l}{point} & \\multicolumn{2}{c}{cells stored} & \\multicolumn{4}{c}{overlap ratio} & \\multicolumn{3}{c}{cells, whole cue} & \\multicolumn{4}{c}{dentate off, gain set again} & same \\\\",
        "\\cmidrule(r){1-4}\\cmidrule(lr){5-6}\\cmidrule(lr){7-10}\\cmidrule(lr){11-13}\\cmidrule(lr){14-17}",
        " & & & & & & & & & & DG & DG & none, & \\multicolumn{2}{c}{best, whole} & own & others & on, \\\\",
        "\\cmidrule(lr){14-15}",
        "run & $E$ & $\\rho$ & plat. & gain lists & stored lists & all & first & last & rule & on & off & off & learned & none & 75\\% & 75\\% & off \\\\"]
write("tab_later_net.tex", tab("@{}llll" + "r" * 13 + "r@{}", head, body),
      "e10_spiking2.json, e10_dentate_event.json and e10_rho_upper.json")

for arm, suf in (("intact", "on"), ("no_dg", "off"), ("no_dg_reset", "reset")):
    body = []
    for run, e, rho, p in PTS:
        r = p["rows"]
        cells = lab(run, e, rho, p)
        for q in ("1.0", "0.75", "0.5"):
            L, U = r["learned|{}|{}".format(arm, q)], r["none|{}|{}".format(arm, q)]
            cells += ["{:.0f}".format(L["cells"]), "{:.0f}".format(U["cells"]), pc(L["own"]), pc(L["others"]),
                      pc(L["best"]), pc(U["best"]), pc(L["active"])]
        body.append(row(cells))
    head = ["\\multicolumn{4}{@{}l}{point} & \\multicolumn{7}{c}{whole cue} & \\multicolumn{7}{c}{75\\% cue} & \\multicolumn{7}{c}{50\\% cue} \\\\",
            "\\cmidrule(r){1-4}\\cmidrule(lr){5-11}\\cmidrule(lr){12-18}\\cmidrule(l){19-25}",
            "run & $E$ & $\\rho$ & plat." + " & cells & none & own & oth. & best & none & left" * 3 + " \\\\"]
    write("tab_later_{}.tex".format(suf), tab("@{}llll" + "r" * 21 + "@{}", head, body),
          "e10_spiking2.json, e10_dentate_event.json and e10_rho_upper.json")

def gn(x):
    return "{:,.0f}".format(x) if x >= 100 else "{:.3g}".format(x)


body = []
for run, e, rho, p in PTS:
    r, dn = p["rows"], p.get("dentate")
    body.append(row(lab(run, e, rho, p) + [
        gn(p["study"]["gain"]), "{:.1f}".format(p["study"]["cells"]), "yes" if p["study"]["reached"] else "no",
        gn(p["recall"]["gain"]), "{:.1f}".format(p["recall"]["cells"]), "yes" if p["recall"]["reached"] else "no",
        gn(r["learned|no_dg_reset|1.0"]["gain"]), gn(r["none|no_dg_reset|1.0"]["gain"]),
        "{:.1f}\\%".format(100 * p["distinct"]["top6"]), "{:.3f}".format(p["ec_similarity"]),
        "{:.3f}".format(dn["study_inputs"]) if dn else "5.6", "{:.3f}".format(dn["test_inputs"]) if dn else "5.6",
        pc(dn["study_silent"]) if dn else "0\\%", pc(dn["test_silent"]) if dn else "0\\%"]))
head = ["\\multicolumn{4}{@{}l}{point} & \\multicolumn{3}{c}{study gain} & \\multicolumn{3}{c}{recall gain} & \\multicolumn{2}{c}{reset gain} & & & \\multicolumn{2}{c}{inputs per event} & \\multicolumn{2}{c}{no granule cell} \\\\",
        "\\cmidrule(r){1-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}\\cmidrule(lr){11-12}\\cmidrule(lr){15-16}\\cmidrule(l){17-18}",
        "run & $E$ & $\\rho$ & plat. & gain & cells & reached & gain & cells & reached & learned & none & top 6\\% & sim. & study & recall & study & recall \\\\"]
write("tab_later_gains.tex", tab("@{}llll" + "r" * 14 + "@{}", head, body),
      "e10_spiking2.json, e10_dentate_event.json and e10_rho_upper.json")

# ---------------------------------------------------------------- 3. probes before and between the runs
body = []
txt = (D / "gain_probe_point0.txt").read_text()
for g, m in re.findall(r"gain (\S+): mean (\S+) cells", txt):
    body.append(row(["spiking cell, values worked back", "5.6", "0.85", "study", g, m, "", ""]))
body.append("\\addlinespace")
txt = (D / "dentate_probe.txt").read_text()
for e, g, m in re.findall(r"E (\S+) gain (\S+): mean (\S+) cells", txt):
    body.append(row(["dentate input per event", e, "0.85", "study", g, m, "", ""]))
body.append("\\addlinespace")
for e in ("0.01", "0.34"):
    rows = jsonl(D / "rho_probe_2.7_E{}.txt".format(e))[:-1] + jsonl(D / "rho_probe_2.7_E{}_fine.txt".format(e))[:-1]
    for r in sorted(rows, key=lambda r: r["gain"]):
        body.append(row(["cortical inhibition at upper end", e, "2.7", "recall, no potentiation",
                         "{:g}".format(r["gain"]), "", "{:.0f}".format(r["intact"]), "{:.0f}".format(r["no_dg"])]))
head = ["probe & $E$ & $\\rho$ & phase & gain & cells stored & DG on & DG off \\\\"]
write("tab_probes.tex", tab("@{}llllrrrr@{}", head, body),
      "diagnostics_20261123/gain_probe_point0.txt, dentate_probe.txt and rho_probe_2.7_*.txt")

body = []
steps = []
for f in sorted(D.glob("step_probe_*.txt")):
    meta = jsonl(f)[-1]
    steps.append((meta["dt_ms"], meta["inhibition_delay_ms"], meta.get("recurrent_latency_ms", meta["dt_ms"]), meta, f.name))
for dt, inh, rec, meta, name in sorted(steps, key=lambda s: (-s[0], -s[1], -s[2])):
    g = {r["gain"]: r for r in meta["rows"]}
    body.append(row(["{:g}".format(dt), "{:g}".format(inh), "{:g}".format(rec)]
                    + ["{:.0f}".format(g[x]["no_dg"]) for x in (2.0, 16.0, 16384.0)]
                    + ["{:.0f}".format(g[x]["intact"]) for x in (2.0, 16.0, 16384.0)]))
head = ["\\multicolumn{3}{@{}l}{ms} & \\multicolumn{3}{c}{dentate input off, at gain} & \\multicolumn{3}{c}{dentate input on, at gain} \\\\",
        "\\cmidrule(r){1-3}\\cmidrule(lr){4-6}\\cmidrule(l){7-9}",
        "step & inhibition & recurrent & 2 & 16 & 16,384 & 2 & 16 & 16,384 \\\\"]
write("tab_step_probe.tex", tab("@{}rrr" + "r" * 6 + "@{}", head, body), "diagnostics_20261123/step_probe_*.txt")
same = {name: [r["no_dg"] for r in meta["rows"]] for dt, inh, rec, meta, name in steps}

# ---------------------------------------------------------------- 4. source values for dentate input in a living animal
sd = load(R / "source_data" / "dg_ca3_in_vivo.json")["entries"]


def entry(src_start, loc_part=None):
    for e in sd:
        if e.get("source", "").startswith(src_start) and (loc_part is None or loc_part in e.get("location", "")):
            return e
    raise KeyError(src_start)


zheng = entry("Zheng")["value"]
watson = entry("Watson", "Fig. 6E")["value"]
gs17 = entry("GoodSmith and colleagues 2017", "Fig. 2A")["value"]
gs19 = entry("GoodSmith and colleagues 2019", "double-rotation")["value"]
pj = entry("Pern", "Results; Fig. 2E,F")["value"]
dan = entry("Danielson")["value"]
dia = entry("Diamantaki", "Fig. 2F")["value"]
tor = entry("Torborg", "Fig. 1B-D")
zuc_n = entry("Zucca", "Immunohistochemistry")
events_per_spike = 1.0 / (pj["single_spike_share"] + pj["burst_share"] * pj["spikes_per_burst"])
per_cycle_img = dan["mature_GC_running"] / 60.0 * THETA_S
per_cycle_lo = gs17["active_per_environment"] * gs19["granule_mean_Hz"] * events_per_spike * THETA_S
per_cycle_hi = 0.14 * gs19["granule_mean_Hz"] * events_per_spike * THETA_S
inputs = [zheng["thorny_mode"] * x for x in (per_cycle_img, per_cycle_lo, per_cycle_hi)]
bm = load(D / "backward_mossy.json")
model_inputs = bm["model_drive_2pct_granule_human_280"]["active_inputs"]
body = [
    row(["Mossy inputs per mouse thorny cell, most cells", "about {:d} (15 or more; {:.0f}\\% over 100)".format(
        zheng["thorny_mode"], 100 * zheng["share_over_100"]), "\\citet{zheng2026hippocampal}, Results, Fig.~2e"]),
    row(["Mossy inputs per CA3 cell, human and mouse estimates", "about {:d} and {:d}".format(watson["human"], watson["mouse"]),
         "\\citet{watson2024human}, Results, Fig.~6E"]),
    "\\addlinespace",
    row(["Granule cells active in one environment, over minutes", "2\\% (Arc); {:.0f}\\% of detected cells; about 14\\% of sampled cells, an overestimate".format(
        100 * gs17["active_per_environment"]),
         "\\citet{ramirez2013sustained}; \\citet{goodsmith2017spatial}, Fig.~2A; \\citet{diamantaki2016sparse}, Fig.~2F"]),
    row(["Mean rate of granule cells in sessions in which they fire", "{:.2f}~Hz".format(gs19["granule_mean_Hz"]),
         "\\citet{goodsmith2019dentate}, Results"]),
    row(["Firing events of granule cells", "{:.0f}\\% single spikes, {:.0f}\\% bursts of {:.1f} spikes".format(
        100 * pj["single_spike_share"], 100 * pj["burst_share"], pj["spikes_per_burst"]),
         "\\citet{pernia2014theta}, Fig.~2E,F"]),
    row(["Calcium transients of mature granule cells while running", "{:.2f} per minute".format(dan["mature_GC_running"]),
         "\\citet{danielson2016distinct}, Fig.~S2 legend"]),
    "\\addlinespace",
    row(["Computed: firing events per spike", "{:.2f}".format(events_per_spike), "from the row above"]),
    row(["Computed: granule cells firing per 125~ms theta cycle", "{:.3f}\\% (imaging); {:.2f}\\% or {:.2f}\\% (recordings, 9\\% or 14\\% active)".format(
        100 * per_cycle_img, 100 * per_cycle_lo, 100 * per_cycle_hi), "rows above"]),
    row(["Computed: active mossy inputs per thorny cell per event, at 50 inputs", "{:.2f} to {:.2f} ({:.2f} at 9\\%)".format(
        inputs[0], inputs[2], inputs[1]), "rows above"]),
    row(["The model: 280 inputs, 2\\% of granule cells active", "{:.1f}".format(model_inputs), "Table~\\ref{tab:backward}"]),
    "\\addlinespace",
    row(["Onset of mossy feedforward inhibition after excitation", "2.2 $\\pm$ 0.4~ms; excitation rises 20\\% to 80\\% in 0.63~ms",
         "\\citet{torborg2010control}, Figs.~1 and~2, rat slices"]),
    row(["Granule cells lit per light pulse in vivo", "an estimated 4 to 31", "\\citet{zucca2017control}, Methods"]),
]
write("tab_sources.tex", ["\\begin{tabularx}{\\linewidth}{@{}>{\\RaggedRight\\arraybackslash}p{4.6cm}>{\\RaggedRight\\arraybackslash}X>{\\RaggedRight\\arraybackslash}p{3.9cm}@{}}",
                          "\\toprule", "Quantity & Value & Source \\\\", "\\midrule"] + body + ["\\bottomrule", "\\end{tabularx}"],
      "source_data/dg_ca3_in_vivo.json and diagnostics_20261123/backward_mossy.json")

# ---------------------------------------------------------------- 5. the perforant drive and the recall signal
bp = load(D / "backward_perforant.json")
rc_, st_ = bp["phases"]["recall"], bp["phases"]["study"]
rho_rest = st_["rho"]
red = rc_["rho"] / st_["rho"]
rho_2pct = (1 - rc_["mean_drive_for_2pct_thorny_with_this_sd_mV"] / rc_["raw_mean_mV"]) / red
body = [row(["Active entorhinal inputs per CA3 cell, whole cue", "\\multicolumn{2}{c}{" + "{:.1f} $\\pm$ {:.1f}".format(
    bp["active_inputs_per_cell"]["mean"], bp["active_inputs_per_cell"]["sd"]) + "}"])]
for k, lab_, f in (("raw", "Perforant drive before inhibition (mV)", None), ("net", "Less cortical feedforward inhibition (mV)", None)):
    body.append(row([lab_] + ["{:.1f} $\\pm$ {:.1f}".format(ph[k + "_mean_mV"], ph[k + "_sd_mV"]) for ph in (rc_, st_)]))
body += [row(["Share of thorny cells reaching threshold at full level", pc(rc_["thorny_share_fired_at_full_level"]),
              pc(st_["thorny_share_fired_at_full_level"])]),
         row(["Share of athorny cells reaching threshold at full level", pc(rc_["athorny_share_fired_at_full_level"]),
              pc(st_["athorny_share_fired_at_full_level"])]),
         row(["Cells reaching threshold, of 3,400", "{:.0f}".format(rc_["cells_fired_at_full_level"]),
              "{:.0f}".format(st_["cells_fired_at_full_level"])]),
         row(["Mean drive at which 2\\% of thorny cells fire (mV)", "{:.1f}".format(rc_["mean_drive_for_2pct_thorny_with_this_sd_mV"]),
              "{:.1f}".format(st_["mean_drive_for_2pct_thorny_with_this_sd_mV"])]),
         row(["$\\rho$ that gives that mean at recall", "{:.2f}".format(rho_2pct), ""])]
head = ["Quantity & recall & study \\\\"]
write("tab_backward_perforant.tex", ["\\begin{tabularx}{\\linewidth}{@{}>{\\RaggedRight\\arraybackslash}X rr@{}}", "\\toprule"]
      + head + ["\\midrule"] + body + ["\\bottomrule", "\\end{tabularx}"], "diagnostics_20261123/backward_perforant.json")

br = load(D / "backward_recall.json")
body = []
for p in br["points"]:
    for cue in ("1.0", "0.75"):
        q = p["cues"][cue]
        s_, o_ = q["stored"], q["others"]
        body.append(row(["{:g}".format(p["rho"]), "{:g}".format(p["plateau"]), "{:.0f}".format(p["pattern_cells"]),
                         "whole" if cue == "1.0" else "75\\%",
                         "{:.1f} ({:.1f})".format(s_["perforant_only_net"]["mean"], s_["perforant_only_net"]["sd"]),
                         "{:.1f} ({:.1f})".format(o_["perforant_only_net"]["mean"], o_["perforant_only_net"]["sd"]),
                         "{:.1f}".format(q["perforant_only_separation_mV"]), "{:.1f}".format(q["perforant_only_separation_needed_mV_50_vs_2pct"]),
                         pc(q["perforant_only_stored_share_firing"], 1 if q["perforant_only_stored_share_firing"] > 0.001 else 2),
                         pc(q["perforant_only_others_share_firing"], 1 if q["perforant_only_others_share_firing"] > 0.001 else 3),
                         "{:.1f}".format(q["separation_parts_mV"]["recurrent_from_cued"]),
                         "{:.1f}".format(q["separation_mV"]), "{:.1f}".format(q["separation_needed_mV_50_vs_2pct"])]))
    body.append("\\addlinespace")
body = body[:-1]
head = ["\\multicolumn{4}{@{}l}{point} & \\multicolumn{6}{c}{cortical cue alone, before feedback inhibition} & \\multicolumn{3}{c}{with the cued stored cells firing once} \\\\",
        "\\cmidrule(r){1-4}\\cmidrule(lr){5-10}\\cmidrule(l){11-13}",
        " & & & & \\multicolumn{2}{c}{net drive, mV} & \\multicolumn{2}{c}{separation, mV} & \\multicolumn{2}{c}{reach threshold} & recurrent & \\multicolumn{2}{c}{separation, mV} \\\\",
        "\\cmidrule(lr){5-6}\\cmidrule(lr){7-8}\\cmidrule(lr){9-10}\\cmidrule(l){12-13}",
        "$\\rho$ & plat. & cells & cue & stored & others & has & needed & stored & others & part, mV & has & needed \\\\"]
write("tab_backward_recall.tex", tab("@{}rrrl" + "r" * 9 + "@{}", head, body), "diagnostics_20261123/backward_recall.json")

# derived: plateau share, perforant and recurrent potentiation that close the cortical cue's gap
pt = {(p["rho"], p["plateau"]): p for p in br["points"]}
lo_, hi_ = pt[(0.85, 0.09)], pt[(0.85, 0.3)]
derived = {}
for cue in ("1.0", "0.75"):
    g0 = lo_["cues"][cue]["perforant_only_separation_mV"] - lo_["cues"][cue]["perforant_only_separation_needed_mV_50_vs_2pct"]
    g1 = hi_["cues"][cue]["perforant_only_separation_mV"] - hi_["cues"][cue]["perforant_only_separation_needed_mV_50_vs_2pct"]
    if g0 < 0 < g1:
        t = -g0 / (g1 - g0)
        p_log = math.exp(math.log(0.09) + t * (math.log(0.3) - math.log(0.09)))
        p_lin = 0.09 + t * (0.3 - 0.09)
    else:
        p_log = p_lin = None
    q = lo_["cues"][cue]
    parts = q["separation_parts_mV"]
    pp_need = 1 + (lo_["pp_ltp"] - 1) * (q["perforant_only_separation_needed_mV_50_vs_2pct"] - parts["perforant_unpotentiated"]) / parts["perforant_added"]
    rec_need = 1 + (lo_["rec_ltp"] - 1) * (q["separation_needed_mV_50_vs_2pct"] - q["perforant_only_separation_mV"]) / parts["recurrent_from_cued"]
    derived[cue] = dict(g0=g0, g1=g1, p_log=p_log, p_lin=p_lin, pp=pp_need, rec=rec_need)


def opt(x, fmt):
    return fmt.format(x) if x is not None else "not reached by 0.3"


body = [
    row(["Gap at plateau share 0.09 and 0.3 (separation less needed, mV)",
         "{:.1f}, {:+.1f}".format(derived["1.0"]["g0"], derived["1.0"]["g1"]),
         "{:.1f}, {:+.1f}".format(derived["0.75"]["g0"], derived["0.75"]["g1"])]),
    row(["Plateau share that closes it, interpolated on a log scale",
         opt(derived["1.0"]["p_log"], "{:.2f}"), opt(derived["0.75"]["p_log"], "{:.2f}")]),
    row(["Same, interpolated on a linear scale", opt(derived["1.0"]["p_lin"], "{:.2f}"), opt(derived["0.75"]["p_lin"], "{:.2f}")]),
    row(["Recorded plateau shares", "\\multicolumn{2}{c}{" + "{:g} to {:g}".format(*PLATEAU_RECORDED) + "}"]),
    "\\addlinespace",
    row(["Perforant potentiation that closes it at 0.09", "{:.2f}".format(derived["1.0"]["pp"]), "{:.2f}".format(derived["0.75"]["pp"])]),
    row(["Recorded perforant potentiation, range", "\\multicolumn{2}{c}{" + "{:.3f} to {:.3f}".format(*PP_RANGE) + "}"]),
    row(["Recurrent potentiation that closes the gap with the cued stored cells firing, at 0.09",
         "{:.2f}".format(derived["1.0"]["rec"]), "{:.2f}".format(derived["0.75"]["rec"])]),
    row(["Recorded recurrent potentiation, range", "\\multicolumn{2}{c}{" + "{:.2f} to {:.2f}".format(*REC_RANGE) + "}"]),
]
head = ["Quantity, $\\rho = 0.85$ & whole cue & 75\\% cue \\\\"]
write("tab_backward_needed.tex", ["\\begin{tabularx}{\\linewidth}{@{}>{\\RaggedRight\\arraybackslash}X rr@{}}", "\\toprule"]
      + head + ["\\midrule"] + body + ["\\bottomrule", "\\end{tabularx}"],
      "diagnostics_20261123/backward_recall.json (derived here, see the script)")

body = []
for p in br["points"]:
    for cue in ("1.0", "0.75"):
        q = p["cues"][cue]
        for grp in ("stored", "others"):
            g = q[grp]
            body.append(row(["{:g}".format(p["rho"]), "{:g}".format(p["plateau"]), "whole" if cue == "1.0" else "75\\%", grp]
                            + ["{:.1f} ({:.1f})".format(g[k]["mean"], g[k]["sd"]) for k in
                               ("perforant_unpotentiated", "perforant_added", "recurrent_from_cued", "perforant_only_net", "net_before_feedback")]
                            + ["{:.1f} ({:.1f})".format(q["cortical_feedforward_mV"]["mean"], q["cortical_feedforward_mV"]["sd"]) if grp == "stored" else ""]))
    body.append("\\addlinespace")
body = body[:-1]
head = ["$\\rho$ & plat. & cue & cells & perforant, unpot. & perforant, added & recurrent & perforant net & all, net & cortical inh. \\\\"]
write("tab_backward_recall_all.tex", tab("@{}rrll" + "r" * 6 + "@{}", head, body), "diagnostics_20261123/backward_recall.json")
body = []
for p in br["points"]:
    body.append(row(["{:g}".format(p["rho"]), "{:g}".format(p["plateau"]), "{:.1f}".format(p["pattern_cells"]),
                     pc(p["potentiated_perforant_share"], 2), pc(p["potentiated_recurrent_share"], 2),
                     "{:.2f}".format(p["feedback_inhibition_per_spike_mV"])]))
head = ["$\\rho$ & plat. & pattern cells & perforant potentiated & recurrent potentiated & feedback inh. per spike (mV) \\\\"]
write("tab_backward_recall_pts.tex", tab("@{}rr" + "r" * 4 + "@{}", head, body), "diagnostics_20261123/backward_recall.json")

print(json.dumps({"derived": derived, "rho_2pct": rho_2pct, "rule_sd": rule_sd, "vyleta_sd": vy_sd,
                  "events_per_spike": events_per_spike, "per_cycle": [per_cycle_img, per_cycle_lo, per_cycle_hi],
                  "inputs": inputs, "step_no_dg": same}, indent=1))
