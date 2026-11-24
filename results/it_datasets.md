# Public inferior temporal recordings can measure whether broadly tuned neurons respond together, and rendered-object and lure-task recordings can supply the familiarity module's input

The model's perirhinal familiarity module weakens, at each viewing, the synapses from active inputs onto its familiarity cells. Its input stands in for area TE of inferior temporal cortex (IT), the visual area that projects to perirhinal cortex. E24 found that a code matched to recorded IT statistics gives hippocampal patients' lure separation (Kirwan and colleagues 2012) at a 30-item list only if IT units that respond to many pictures do not respond together. No source read so far measures that relation across a population. This file lists public recordings of IT responses to object images, says what each one can measure, and ranks them for two uses: measuring correlation against breadth, and serving directly as the module's input with lures.

**Answer.** For correlation against breadth, the Triple-N dataset (Li and colleagues 2026) and the THINGS ventral stream spiking dataset (TVSD; Papale and colleagues 2025) fit best. Both are CC BY 4.0, in both every IT site was recorded with the same images, and each has a processed site-by-image matrix of about 135 to 203 MB. Triple-N has over 30,000 visually responsive IT units, about 2,100 of them well-isolated single neurons, to 1,000 natural scenes at 4 to 8 repeats. TVSD has 576 IT electrodes of multi-unit activity to 22,248 photographs shown once, plus 100 photographs shown 30 times. For recorded input with lures, the Majaj and colleagues 2015 IT recordings (public part distributed through Brain-Score, 165 MB) give one population vector per image for 3,200 images of 64 objects, 50 views each, so a lure is the same object at another pose, size, position or background: 78,400 same-object pairs, 2,880 of them differing only in background. The lab asks for citation and states no licence. Jannuzi and colleagues 2026 (CC BY 4.0, 160 MB of IT files) is the only set read that records IT responses to novel images, their exact repeats and graded-similarity lures, but its population is pooled across sessions that showed different images.

## Terms

- **IT, TE**: inferior temporal cortex; TE is its anterior part, which projects to perirhinal cortex.
- **Site, unit**: an electrode's recorded activity. Multi-unit activity (MUA) pools spikes from several nearby neurons; a single unit is one sorted neuron.
- **Share per unit**: the fraction of images a unit responds to (E24 used above half its peak rate, after Rust and DiCarlo 2012).
- **Signal correlation**: Pearson r between two units' mean responses over images. **Noise correlation**: correlation of trial-to-trial fluctuations around those means.
- **Correlation against breadth**: whether pairs of broadly responsive units have higher signal correlation than pairs of narrow ones. E24 found its stand-in fails when correlation sits on broad units.
- **Lure**: a test image similar to a studied one (same object, new view or background; or an image picked for visual similarity). Kirwan and colleagues' lures are similar objects.
- **Pseudopopulation**: units recorded in separate sessions, analysed as if recorded together. Signal correlation between two units needs both to have seen the same images.

## What each dataset holds

| Dataset | Species, area | Units | Images | Repeats | Window in paper | Same images for every unit? |
|---|---|---|---|---|---|---|
| Triple-N (Li and colleagues 2026) | macaque, 5 monkeys; IT (27 sub-regions, many fMRI-defined face, body, scene and colour patches), plus V1, V2, V4 | over 30,000 visually responsive IT units, about 2,100 well-isolated single neurons; 59 sessions (preprint); Neuropixels | 1,000 NSD "shared1000" natural scenes | 4 to 8 per image, 150 ms on, 150 ms off | best window searched per unit; Brain-Score static matrix uses 70 to 170 ms | yes, all sessions show the same 1,000 images |
| TVSD (Papale and colleagues 2025) | macaque, 2 monkeys; V1, V4, IT; chronic Utah arrays | 576 IT electrodes (256 and 320), MUA | 22,248 training images (1,854 THINGS concepts × 12) once each; 100 test images | training once; test 30 times; 200 ms on, 200 ms off | IT 75 to 175 ms | yes, arrays chronic across days |
| Majaj and colleagues 2015 (HvM images) | macaque, 2 monkeys; V4 and IT; Utah arrays | 168 IT and 128 V4 sites, "the majority" multi-unit | 5,760 rendered objects on random backgrounds; 3,200 in the public set | at least 28, typically about 50; 100 ms on, 100 ms off | 70 to 170 ms | yes |
| Jannuzi and colleagues 2026 | macaque, 2 monkeys; IT and hippocampus (CA3 and dentate gyrus) | 504 and 595 IT units (1,024 pooled), 1 to 3 sorted per channel on a 24-channel probe; 10 and 14 IT sessions | per monkey, 213 and 142 repeat pairs, 133 and 80 lure pairs | each image once as novel, once as repeat or followed by its lure | screening 50 to 350 ms; analysis 200 to 500 ms; files at 300 to 500 ms | no; each session used its own images |
| Meyer and Rust 2018 | macaque, 2 monkeys; IT | 403 and 396 units over 15 and 12 sessions | about 300 to 500 per session | each image twice: novel, then familiar at 1 to 64 back (4.5 s to 4.8 min) | 150 to 400 ms | no; public matrix is 799 units × 107 image slots |
| Mehrpour and colleagues 2021 | macaque; IT | pseudopopulation over sessions | single-exposure images at several contrasts | novel, then repeated | 100 to 500 ms | no |
| Bao and colleagues 2020 | macaque; IT object-space networks | single units; 482 in the decoding analysis (215, 190, 67 by network) | 1,224 images: 51 objects × 24 views; 1,593 further objects for a subset | 4 to 8 | 60 to 220 ms | within each set |
| Kiani and colleagues 2007 | macaque, 2 monkeys; IT | 674 single units | median 1,084 photographs of isolated objects | 9 ± 2 (median 10) | 71 to 210 ms | not stated in the text read |
| Hung and colleagues 2005 | macaque; IT | about 100 sites per decoder | 77 objects; position and scale changes | not read | bins down to 12.5 ms | not read |
| Faraut and colleagues 2018 | human, 42 patients; amygdala and hippocampus, no IT | 1,576 single neurons, 65 sessions | 100 novel images to learn, then 100 to judge seen or not; 5 categories | learning images once | not read | per task version |

## Lures and familiarity labels

| Dataset | Pairs of similar images | Novelty or familiarity labels |
|---|---|---|
| Majaj (public HvM) | 64 objects × 50 images (10 at fixed pose, 40 at varied pose, position and size), almost all on their own backgrounds (2,759 backgrounds): 78,400 same-object pairs; 2,880 differ only in background (fixed pose), 49,920 between varied views, 25,600 fixed against varied. The full set adds 2,560 high-variation images (not public). 8 categories of 8 objects give between-object, within-category pairs too. Pose, size and position are per-image columns in the stimulus table | none; images repeated about 50 times over 65 to 68 days |
| Jannuzi | lure pairs chosen across a range of dissimilarity in a CNN model of IT (CORnet-S), drawn mostly from Ecoset, plus THINGS, MemCat, LaMem and the lure pairs of the mnemonic similarity task (MST; Kirwan and colleagues 2007, Bakker and colleagues 2008). Counts above; per-pair CORnet correlation is stored | yes: novel, exact repeat at about 24 back (monkey 1) or 8 back (monkey 2), and novel lure, each with the monkey's report and reaction time |
| Bao | 51 objects × 24 views: 14,076 same-object pairs | none |
| TVSD | 12 photographs of each of 1,854 THINGS concepts: 122,364 same-concept pairs, different exemplars rather than one object | none |
| Triple-N | none by design (natural scenes) | none |
| Meyer and Rust; Mehrpour | Mehrpour shows images at lower contrast, a sensory change without a new image | yes, novel and familiar at n-back 1 to 64 |
| Faraut | none | yes, new and old, with confidence |

## Terms of use

| Dataset | Licence, quoted | Where | Citation asked |
|---|---|---|---|
| Triple-N | DataCite record for the processed dataset: "Creative Commons Attribution 4.0 International" | https://doi.org/10.57760/sciencedb.33556 (package), processed part https://doi.org/10.57760/sciencedb.31427 | Li and colleagues 2026, Nature Neuroscience, doi 10.1038/s41593-026-02322-z, and the data DOI |
| TVSD | README: "The data and metadata in this work are licensed under a Creative Commons Attribution 4.0 International License." | https://gin.g-node.org/paolo_papale/TVSD, doi 10.12751/g-node.hc7zlv | "Papale P, Roelfsema P (2024) TVSD: THINGS Ventral-stream Spiking Dataset. G-Node." and the Neuron paper, doi 10.1016/j.neuron.2024.12.003 |
| Majaj (Brain-Score `MajajHong2015.public`) | No data licence found. DiCarlo lab data page: "We ask that when publishing any work using the data below that you cite that specific data set." Brain-Score code is MIT | https://dicarlolab.mit.edu/?p=146; files `assy_dicarlo_MajajHong2015_public.nc` and `image_dicarlo_hvm-public.csv/.zip` in the public `brainscore-storage` bucket | Majaj, Hong, Solomon and DiCarlo 2015, J Neurosci 35:13402, doi 10.1523/JNEUROSCI.5181-14.2015 |
| Jannuzi | figshare record: "CC BY 4.0" | https://doi.org/10.6084/m9.figshare.30813176 | "Rust, Nicole (2025). Data and code from Sharpened visual memory representations are reflected in inferotemporal cortex, Journal of Neuroscience. figshare. Dataset." and doi 10.1523/JNEUROSCI.0833-25.2025 |
| Meyer and Rust | article and its source data: "CC-BY-4.0" ("permits unrestricted use and redistribution provided that the original author and source are credited") | https://cdn.elifesciences.org/articles/32259/elife-32259-data1-v2.zip | doi 10.7554/eLife.32259 |
| Mehrpour | Dryad: CC0 1.0 | https://doi.org/10.5061/dryad.gmsbcc2mh | doi 10.1073/pnas.2021660118 |
| Faraut | Dryad: CC0 1.0 | https://doi.org/10.5061/dryad.46st5 | doi 10.1038/sdata.2018.10 |
| Bao | "The data that support the findings of this study are available from the lead corresponding author (D.Y.T.) upon reasonable request." | none public | doi 10.1038/s41586-020-2350-5 |
| Kiani | no data statement found; no public release found | none found | doi 10.1152/jn.00024.2007 |
| Hung | supplementary host named in the 2005 memo no longer resolves | none found | doi 10.1126/science.1117593 |

CC BY 4.0 and CC0 allow reuse in a published paper; CC BY requires credit to the authors and source. For Majaj, publishing analyses with citation matches the lab's stated request; redistributing the files is not covered by any licence read.

## Size, format and direct use

| Dataset | Size | Format | Site-by-image matrix without retraining |
|---|---|---|---|
| Triple-N | static assembly 135 MB (Brain-Score `Li2026`, public); processed record 585 GB; raw about 2.7 TB | netCDF (xarray); `.mat` and `.h5` per session | yes: mean rate at 70 to 170 ms per unit per image. Single-unit and multi-unit labels are in the session files |
| TVSD | `THINGS_normMUA.mat` 203 MB per monkey; trial files 58.6 GB per monkey; all 3.2 TiB | MATLAB `.mat` | yes: `train_MUA` and `test_MUA` are electrode × image, normalised and time-averaged; `test_MUA_reps` keeps the 30 repeats |
| Majaj | IT and V4 assembly 165 MB; temporal version 6.0 GB; images 132 MB; stimulus table 1.3 MB | netCDF (xarray), PNG | yes: mean rate at 70 to 170 ms per site per image and repeat |
| Jannuzi | IT files 160 MB, hippocampus files 117 MB, plus analysis outputs up to 276 MB each | MATLAB `.mat` structs | spike times per unit and image (`novelST`, `lureST`, `familiarST`); counts come from the supplied `count_spikes.m`, no model fitting |
| Meyer and Rust | 101 kB | `.mat` | yes: `NOVmat` and `FAMmat`, 799 × 107 spike counts, with `NBACK` |
| Mehrpour | 324 kB | `.mat` | not read (readme behind a download token) |
| Faraut | 58 MB | MATLAB, with example code | spike times per neuron and trial |

## Ranking

**1. Measuring correlation against breadth.** This needs many units recorded with the same many images, and repeats to separate signal from noise.

1. **Triple-N.** Largest population, 1,000 shared images, repeats, and single units, so share per unit can be measured on neurons as Rust and DiCarlo did. Every session showed the same images, so signal correlation is defined between any two units, including pairs far apart, which Tamura, Mori and Kaneko's 1.4 mm pairs do not cover. Natural scenes contain several objects, which may make breadth differ from object images.
2. **TVSD.** 22,248 images give share per unit with little sampling error, and all 576 IT electrodes were recorded together, so noise correlation is measured too: the paper reports median IT-IT noise correlations of 0.09 and 0.08. MUA pools neurons, so a share measured on MUA likely overstates single-neuron breadth. Training images were shown once, so signal correlation over them includes trial noise; the 100 test images give the clean estimate.
3. **Majaj.** 168 IT sites, 5,760 images and about 50 repeats give clean signal correlations, but fewer sites and mostly MUA.

Kiani (674 single cells, about 1,000 images) would fit well if released. The Rust-lab sets cannot measure it: each session showed different images.

**2. Recorded input to the perirhinal module, with lures.** This needs a population vector for each image, recorded from every input unit, and pairs of similar images.

1. **Majaj public HvM.** Every site was recorded with every image about 50 times, so each image has a recorded IT vector and trial-to-trial variability can be sampled. Same-object pairs give lures at graded similarity (background only, then pose, size and position), and other objects give foils. A 30-item study list with 30 lures and 30 foils fits easily inside 64 objects. Limits: 168 sites against the stand-in's 20,449 units, mostly MUA, grey-scale rendered objects, and no licence beyond the citation request.
2. **Jannuzi.** The only set read with IT responses to novel images, exact repeats and lures in a recognition task, including MST lure pairs, so the module's predicted suppression to repeats and lures can be set beside recorded ones. As input it is weaker: the 1,024-unit population is pooled across sessions aligned by lure similarity, not by image, so a single image's vector across all units does not exist; within a session about 50 units were recorded with the same images, each shown once.
3. **TVSD.** Twelve exemplars per concept give same-category lures, and 576 simultaneous electrodes give real population vectors, but most images were shown once and the lures are other objects, not new views of one object.

Bao (51 objects × 24 views, single units) has the best-designed view lures but is available only on request.

## Limits of this survey

- The Majaj full text, the Triple-N preprint and published paper, the TVSD paper, Jannuzi, Meyer and Rust, Mehrpour, Kiani, Faraut and the Bao author manuscript were read in full text or extracted in full. Hung and colleagues 2005 was read only as an abstract; Majaj's site count in the public assembly was not checked against the file.
- Triple-N's preprint gives 59 sessions; the Brain-Score loader describes 90. The unit count in the 135 MB static assembly was not checked.
- No human IT single-unit or ECoG set with object images and public per-site responses was found. Faraut's human set covers amygdala and hippocampus.
- The Rust and DiCarlo 2012 recordings that E24 compared against are registered in Brain-Score (`Rust2012.single`, `Rust2012.array`) but their files returned "Forbidden".
- Pair counts for Majaj come from the public stimulus table; TVSD and Bao counts are arithmetic on the stated design.

## Sources read

- Li Y, Liu X, Li W, Yang J, Gong B, Jin W, Gong Z, Wang K, Luo J, Zhao Z, Bao P (2026). Triple-N dataset: large-scale fMRI-guided dense recordings of nonhuman primate neural responses to natural scenes. Nature Neuroscience. doi 10.1038/s41593-026-02322-z. Preprint doi 10.1101/2025.05.06.652408. Documentation https://liyipeng-moon.github.io/Triple-N-Docs/.
- Papale P, Wang F, Self MW, Roelfsema PR (2025). An extensive dataset of spiking activity to reveal the syntax of the ventral stream. Neuron 113:539-553. doi 10.1016/j.neuron.2024.12.003.
- Majaj NJ, Hong H, Solomon EA, DiCarlo JJ (2015). Simple learned weighted sums of inferior temporal neuronal firing rates accurately predict human core object recognition performance. J Neurosci 35:13402-13418. doi 10.1523/JNEUROSCI.5181-14.2015. Brain-Score loader `brainscore_vision/data/majajhong2015`, https://github.com/brain-score/vision.
- Jannuzi BGL, Rust NC and colleagues (2026). Sharpened visual memory representations are reflected in inferotemporal cortex. J Neurosci 46:e0833252025. doi 10.1523/JNEUROSCI.0833-25.2025 (PMC12828887).
- Meyer T, Rust NC (2018). Single-exposure visual memory judgments are reflected in inferotemporal cortex. eLife. doi 10.7554/eLife.32259 (PMC5843407).
- Mehrpour V, Meyer T, Simoncelli EP, Rust NC (2021). Pinpointing the neural signatures of single-exposure visual recognition memory. PNAS 118:e2021660118. doi 10.1073/pnas.2021660118.
- Bao P, Tsao DY and colleagues (2020). A map of object space in primate inferotemporal cortex. Nature 583:103-108. doi 10.1038/s41586-020-2350-5 (PMC8088388).
- Kiani R, Esteky H, Mirpour K, Tanaka K (2007). Object category structure in response patterns of neuronal population in monkey inferior temporal cortex. J Neurophysiol. doi 10.1152/jn.00024.2007.
- Hung CP, Kreiman G, Poggio T, DiCarlo JJ (2005). Fast readout of object identity from macaque inferior temporal cortex. Science. doi 10.1126/science.1117593 (abstract only).
- Faraut MCM and colleagues (2018). Dataset of human medial temporal lobe single neuron activity during declarative memory encoding and recognition. Scientific Data 5:180010. doi 10.1038/sdata.2018.10 (PMC5810422).
- Kirwan and colleagues 2012 (doi 10.1016/j.neuropsychologia.2012.06.011), from E22; Rust and DiCarlo 2012 and Tamura, Mori and Kaneko 2014, from E24.
