# How much of a similar input's similarity the dentate gyrus and CA3 keep in recordings

No recording measures how much of a similar input's similarity dentate granule cells keep, with the input measured in the same animals, on a measure that converts to the model's keep ratio. The two in vivo studies that image entorhinal input and granule cells in the same preparation give a granule-cell keep ratio anywhere from 0.15 to 2.9 of its input, depending on which pair of tracks is used and which baseline is taken, so they do not constrain the model's 0.50 to 0.61. CA3 is better constrained: three independent measures put CA3's kept similarity at 0.72 to 1.23 of its input or of a repeat (monkey hippocampal units against inferior temporal units, mouse CA3 against its entorhinal input, rat CA3 Arc overlap against a repeat). The model's predicted 0.38 to 0.62 lies below all three. The strong dentate separation reported in rats rests on familiar environments, large changes and recordings that mixed granule cells with mossy cells; studies that identify granule cells find that they change less than CA3 between similar contexts. So the monkey result and the rodent work do not conflict once measure, cell type and conditions are matched, because no rodent study has measured the matched quantity.

Terms. The dentate gyrus (DG) is the hippocampal input stage; its principal cells are granule cells (GCs), which project to CA3 through mossy fibres. Mossy cells (MCs) are a second excitatory DG cell type in the hilus, the layer below the granule cells; their spikes reach electrodes in the granule layer and in proximal CA3. Proximal CA3 (pCA3, CA3c) is the part of CA3 nearest the DG. The entorhinal cortex (EC) is the input to both; its medial and lateral parts are MEC and LEC. Inferior temporal cortex (IT) is the visual cortex upstream of entorhinal cortex in monkeys. A lure is a stimulus similar to one seen before; a repeat is the same stimulus again. Remapping is a change in place-cell firing between environments: in global remapping, fields move or cells turn on and off; in rate remapping, fields stay and only rates change. catFISH is an imaging method that labels which cells expressed the activity gene Arc in each of two exposures about 30 minutes apart. fMRI is functional magnetic resonance imaging; BOLD is its blood-oxygen signal; MVPA is multivoxel pattern analysis.

The keep ratio used throughout is the model's: keep = (lure − unrelated) / (repeat − unrelated), computed on a region's response, and divided by the same quantity for that region's input. For the model, DG keeps 0.50 to 0.61 of its entorhinal input's lure similarity, and CA3 is predicted to keep 0.38 to 0.62 with the dentate input at full strength at recall (E86 protocol). The recorded target used so far is hippocampal units keeping 0.72 to 1.23 of what IT units keep (Jannuzi and colleagues 2026; `results/e25.md` part 4; `docs/ledger.md` row 5.5).

This note extends `docs/sources/repeat_reliability.md` (Cholvin 2021 and 2026, Deng 2013, Lacy 2011), `docs/sources/one_shot_completion.md` (Vazdarjanova and Guzowski 2004, Bakker 2008), `docs/sources/dg_mossy_cell_loop.md` (Senzai and Buzsáki 2017, Danielson 2017) and `docs/sources/dg_loss_ca3.md` (lesions). Values from those notes are reused by reference and not re-quoted.

## 1. Answer table

| Quantity | Value | Keep-ratio conversion | Source | Grade |
|---|---|---|---|---|
| Monkey hippocampal units (CA3 and DG together) against IT units, lures after one viewing | binary T over a Poisson repeat: HC 0.25 and 0.39, IT 0.29 and 0.32 (monkeys 1 and 2); most similar third HC 0.25 and 0.39, IT 0.34 and 0.41; graded HC 0.56 and 0.72 (most similar third 0.69 and 0.97), IT 0.59 and 0.68 (0.77 and 1.00) | HC / IT = 0.86, 1.22; 0.74, 0.95; graded 0.95, 1.06; 0.90, 0.97. Range 0.74 to 1.22 on the rounded values, 0.72 to 1.23 in `docs/ledger.md` row 5.5 | Jannuzi 2026, computed in `results/e25.md` | B |
| Mouse CA3 against MEC boutons in CA3, two different tracks | CA3 cells about 0.06 between tracks, 0.47 block to block; MEC boutons in CA3 0.10 (printed) and 0.61 | CA3 0.06 / 0.47 = 0.13; MEC 0.10 / 0.61 = 0.16; ratio **0.78** (unrelated taken as 0, chance) | Cholvin 2021, in `repeat_reliability.md` | C (medians by eye, dissimilar tracks, input and output in different mice) |
| Rat CA3 Arc overlap, altered box against same box | A/A 0.81 ± 0.03, A/B 0.02 ± 0.06 (printed); A/A′ about 0.73 (Figure 4a, read in `results/e13.md`) | (0.73 − 0.02) / (0.81 − 0.02) = **0.90** of a repeat; input similarity not measured | Vazdarjanova and Guzowski 2004 | B |
| Mouse granule cells against MEC boutons in DG, two different tracks | GCs about 0.2 between tracks, 0.77 block to block; MEC boutons in DG 0.06 (printed) and 0.67 | GC 0.2 / 0.77 = 0.26; MEC 0.06 / 0.67 = 0.09; ratio **2.9** | Cholvin 2021, in `repeat_reliability.md` | C |
| Mouse granule cells against MEC axons in DG, track with the same walls and objects reordered | MEC about 0.05 to 0.10, GCs about 0 to 0.12 (familiar against rearranged); same track day to day MEC 0.77 to 0.80, GCs 0.88 to 0.90; different track MEC about −0.05 to 0, GCs 0.03 to 0.06 | With the different track as unrelated: MEC (0.075 + 0.025) / (0.785 + 0.025) = 0.12, GC (0.06 − 0.045) / (0.89 − 0.045) = 0.018, ratio **0.15**. With chance 0 as unrelated: 0.096 and 0.067, ratio **0.70**. Over the read ranges of GC values: 0 to 1.4 | Cholvin and Bartos 2026, in `repeat_reliability.md` | C |
| Mouse granule cell spike-train correlation, output against input, slices | output decorrelated by about 70% of the input correlation at every input correlation, 10 ms bins | Rout / Rin about 0.3; this is not normalised by the output's own repeat reliability, which is below 1, so the keep ratio is above 0.3 by an unknown factor | Madar 2019 | B for slices; C as a keep ratio |
| Rat DG (granule and mossy cells mixed) and CA3 in a cue-conflict | DG population correlation loses its peak at mismatches of 90° or more and keeps it at 45°; CA3 keeps a coherent peak at every mismatch; values only in figures | not convertible | Neunuebel and Knierim 2014 | B |
| Same rats, classified granule cells, mossy cells and proximal CA3 | all three lose the peak at mismatches over 45°; remap against rotate: GC 15 against 12, MC 77 against 69, pCA3 109 against 38 | not convertible | GoodSmith 2019 | B |
| Mouse granule cells against CA1 and CA2/3, familiar against novel virtual track | GC map correlation between contexts higher than CA1 and CA2/3; GC population vectors not significantly less alike between than within contexts (p = 0.051), CA1 and CA2/3 are (p = 0.004) | not convertible (figures only); direction: GC keeps more than CA3 | Hainmueller and Bartos 2018 | B |
| Mouse place cells that remap between two mazes in one room | GC 36.7% (11 of 30), MC 61.3%, CA3 55.6% | not convertible; direction: GC changes less than CA3 | Senzai and Buzsáki 2017, in `dg_mossy_cell_loop.md` | B for GC |
| Human DG, CA2-3 and EC, decoding two highly familiar similar scenes from lure trials (7 T fMRI) | DG 57.2% (SEM 1.6), CA2-3 51.7%, EC 52.2%, chance 50%; first presentations and repeats at chance everywhere | not convertible | Berron 2016 | B |
| Human CA3/DG and CA1 fMRI repetition signal, lures after one viewing | CA3/DG bias (1st − lure) / (1st − repeat) 0.15; other medial temporal regions 0.59 to 0.83 | suppression kept by the lure: CA3/DG / others = 0.18 to 0.25 | Bakker 2008, in `one_shot_completion.md` | B (activity level, not pattern overlap) |
| Same, by lure similarity | CA3/DG: repeat −0.47, high-similarity lure −0.12, new +0.10; CA1: −0.50, −0.40, +0.03 (by eye) | (new − lure) / (new − repeat): CA3/DG 0.39, CA1 0.81, ratio 0.48 | Lacy 2011, in `repeat_reliability.md` | B (activity level) |
| Monkey CA3/DG units, rate response above baseline, 12 most lure-discriminating neurons | novel 154 ± 52%, lure 110 ± 39%, repeat 67 ± 33% | (novel − lure) / (novel − repeat) = 44 / 87 = 0.51 | Sakon and Suzuki 2019 | C (selected neurons, activity level) |
| Human CA3DG target-responsive units, target against most similar lure | percentage reduction correlates with memory (CA3DG ρ = 0.65, P = 0.029); values in a supplementary figure not read | not convertible | Suthana 2015 | C |
| Granule cell active share, juxtacellular, freely moving rats | 27 of 190 neurons in the granule layer fired more than 1 spike in 60 s (14%, an upper bound) | per recording of at least 60 s | Diamantaki 2016 | A |
| Granule-layer cells with a place field in one environment, tetrodes, cells found in sleep | 9% per environment; 25 of 37 silent in all four rooms; behaviour over sleep cells per tetrode median 0.05 | per session of foraging | GoodSmith 2017 | A |
| DG cells active in foraging among cells found in sleep (granule and hilar cells mixed) | 68 of 463 (15%); single-field tetrodes median 0.29 | per session | Neunuebel and Knierim 2012 | B |
| Granule cell calcium event rate, head-fixed mice | 0.97 per min running, 1.38 per min immobile, among 1,415 active cells | per 56 ms: 0.97 / 60 × 0.056 = 0.09% of active cells running, 0.13% immobile | Pofahl 2021 | B |
| Model DG active share | 2% per picture per 56 ms event | | `docs/ledger.md` row 1.4 | |

Grades: A, direct recording with adequate n and a convertible measure; B, indirect, other species, or a measure needing assumptions; C, small n, selected cells, values by eye, or a ratio whose baseline is not fixed by the source.

## 2. What each answer rests on

**(a) DG keep ratio.** No recording gives it with granule cells identified, the input measured and a similar input. The two in vivo input-output pairs in one preparation (Cholvin 2021 and 2026) use tracks whose MEC input already keeps only 0.09 to 0.12 of a repeat, far below the 0.29 to 0.41 that IT keeps for designed lures, and give granule-cell ratios from 0.15 to 2.9 depending on the pair and the baseline. The slice measure (Madar 2019) gives output over input about 0.3 before correcting for the output's own trial-to-trial unreliability, so the keep ratio is above 0.3. The direction of every identified-granule-cell study in vivo (Hainmueller 2018, Senzai 2017, Cholvin 2021) is that granule cells keep more of the similarity between two contexts than CA3 does. The model's 0.50 to 0.61 is neither supported nor ruled out.

**(b) CA3 keep ratio.** 0.78 (mouse CA3 against its MEC input, dissimilar tracks), 0.90 of a repeat (rat Arc, altered box, input not measured) and 0.72 to 1.23 (monkey CA3 and DG units against IT units, designed lures). The three come from different species, measures and stimuli and agree that CA3 keeps most of what its input keeps. The model's 0.38 to 0.62 lies below all three.

**(c) Rodent separation against the monkey result.** They do not conflict once matched, because the matched rodent measurement does not exist. Rodent DG separation comes from three conditions the monkey study does not share. Environments were familiar after 10 to 16 days of training and changes were large (cue mismatch of 90° or more, different rooms, a novel track). Electrodes in the granule layer also recorded mossy cells: 62% of active cells on DG tetrodes were classified as mossy cells (GoodSmith 2019), and the multi-field cells earlier taken for granule cells are mossy cells (GoodSmith 2017). The measure was place-map correlation over minutes. Where granule cells are identified, they change less than CA3 between similar contexts. The monkey units are counts over 350 ms after one viewing of novel photographs, from sessions kept only if a unit responded to images, and they could not be assigned to CA3 or DG. Because only 9 to 15% of granule cells fire at all in an environment while 88% of hilar cells do (GoodSmith 2017), such a sample is likely to hold few granule cells and many mossy and CA3 cells. The monkey result is therefore best read as a CA3 and mossy-cell value, and it agrees with rodent CA3.

## 3. Sources read

### Jannuzi BGL, Rust NC and colleagues (2026)
Sharpened visual memory representations are reflected in inferotemporal cortex. J Neurosci 46:e0833252025. doi 10.1523/JNEUROSCI.0833-25.2025, PMC12828887. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Methods, Results, Discussion).
- Localisation (Methods, "Neural recording"): "we targeted HC subregions CA3 and dentate gyrus. We do not have the resolution required to differentiate CA3 from dentate gyrus and report both as HC." Chamber placement "was guided by anatomical magnetic resonance images of the monkey's brain"; hippocampal sites were 13 locations in monkey 1 and seven in monkey 2, at depths 8 to 12 mm above the ventral surface of the temporal lobe, sampled with a 24-channel probe lowered acutely each session. No histology is reported.
- Inclusion: a session was kept if, among other criteria, "at least one unit passed a visual screen" (t test, p < 0.1, −300 to 0 against 50 to 350 ms) and repetition suppression or enhancement reached 2% for repeats. Hippocampus: 26 sessions recorded and 9 removed in monkey 1, 17 and 6 in monkey 2. Units: 422 and 340 (pseudopopulations).
- Task: novel image, then exact repeat or lure about 24 (monkey 1) or 8 (monkey 2) trials later; lures paired by CORnet-S dissimilarity, mostly Ecoset photographs. Discussion: "the monkeys in this study were largely unfamiliar with the objects presented in the images".
- The paper's own conclusion: "visual memory representations were no less sharpened in ITC than HC in our data". The keep ratios in the table are computed in `results/e25.md` from the published data, not reported in the paper.
- Grade B: direct single units, large n, one viewing; CA3 and DG not separated, session inclusion favours responsive units, Poisson estimate of repeat similarity.

### Neunuebel JP, Knierim JJ (2014)
CA3 retrieves coherent representations from degraded input: direct evidence for CA3 pattern completion and dentate gyrus pattern separation. Neuron 81:416-427. doi 10.1016/j.neuron.2013.11.017, PMC3904133. DOI checked on Crossref.
- How read: full text XML from PubMed Central (Results, Discussion, Methods, figure legends).
- Preparation: seven rats, tetrodes in CA3 (mostly CA3a and CA3b) and DG (granule layer or just outside, n = 33 tetrodes; hilus, n = 23); 399 CA3 and 341 DG units in baseline sessions, 146 and 96 met criteria in the first standard session. Rats had run the standard cue configuration "for an average of 16 days".
- Cell identity: "it is impossible to distinguish from histology alone whether any individual, extracellularly recorded unit is a mature granule cell; an adult-born, immature granule cell; or a cell in the hilus." Cell types were not separated in the main analyses.
- Result: in DG "the correlations between the standard and 45° mismatch sessions maintained a peak centered near 0°", but "the distributions became much more circular with the larger mismatch angles"; CA3 mean vectors exceeded DG at 45°, 90° and 135° (p < 0.002, < 0.001, < 0.001), not at 180° (p = 0.166). Simultaneously recorded sets significantly clustered: CA3 11 of 40, DG 1 of 29.
- Input: the entorhinal input is from a separate paper on the same task (Neunuebel and colleagues 2013, not read); the Discussion states MEC cells "were predominantly controlled by the global cues". No input correlation value is printed in this paper.
- On Leutgeb 2007 (Discussion): "the pattern separation in the Leutgeb et al. (2007) study appeared fairly linear", and its CA3 responses "also changed gradually with the increasing morphing".
- Grade B: direct, but DG cells mixed, values only in figures, familiar environment, large changes.

### GoodSmith D, Lee H, Neunuebel JP, Song H, Knierim JJ (2019)
Dentate gyrus mossy cells share a role in pattern separation with dentate granule cells and proximal CA3 pyramidal cells. J Neurosci 39:9570-9584. doi 10.1523/JNEUROSCI.0940-19.2019, PMC6880467. DOI checked on Crossref.
- How read: PubMed Central article page through the browser (Methods, Results up to Figure 5).
- Reanalysis of the Neunuebel and Knierim 2014 rats plus others (16 rats, 292 active cells), classified by a random forest trained on sleep firing (out-of-bag error 5.7%): "104 of 169 cells (62%) recorded on tetrodes in DG and 26 of 123 cells (21%) recorded on tetrodes in pCA3 were classified as mossy cells."
- Remap against rotate for mismatches over 45°: "granule 15 vs 12, mossy 77 vs 69, pCA3 109 vs 38". Population: "There was no large correlation peak following any rotation > 45° in STD1 versus MIS plots" in any cell type; granule-cell matrices were built from 4 to 13 active cells.
- Grade B: classified, not identified, cells; very few granule cells; values in figures.

### GoodSmith D, Chen X, Wang C, Kim SH, Song H, Burgalossi A, Christian KM, Knierim JJ (2017)
Spatial representations of granule cells and mossy cells of the dentate gyrus. Neuron 93:677-690.e5. doi 10.1016/j.neuron.2016.12.026, PMC5300955. DOI checked on Crossref.
- How read: full text XML from PubMed Central (Results, Discussion).
- Preparation: eight rats foraging in four distinct rooms; tetrode cells found in sleep; juxtacellular recordings from 8 identified granule cells and 3 identified mossy cells.
- Active share: "The majority of cells recorded in the GCL (25/37) were silent in all four environments." "Averaged over all 4 environments, only 9% of cells in the GCL were active in a given environment, compared to 88% of cells in the hilus and 29% of CA3 cells." Sparseness ratio (active in behaviour over cells in sleep) median 0.05 in the granule layer, 0.96 in the hilus.
- Identity: the multi-field patterns earlier taken for granule cells correspond to mossy cells ("it definitively resolves the conflicting literature by identifying the multi-field firing patterns as corresponding to mossy cells").
- Juxtacellular sample: "We only attempted to label cells that were active", so it gives no active share.
- Grade A for the active share (sleep-identified cells as denominator), B for identity of tetrode cells.

### Neunuebel JP, Knierim JJ (2012)
Spatial firing correlates of physiologically distinct cell types of the rat dentate gyrus. J Neurosci 32:3848-3858. doi 10.1523/JNEUROSCI.6038-11.2012, PMC3321836. DOI checked on Crossref.
- How read: PubMed Central article page through the browser (Methods, Results, Discussion).
- Active share: "68 cells (15%) were active during behavior compared with 463 cells recorded during sleep" (cells under 2 Hz, open-field foraging, active = significant spatial information over 0.5 bits per spike and over 75 spikes). Sparseness ratio for tetrodes with only single-field cells: median 0.29, IQR 0.14 to 0.5; with multi-field cells 0.83.
- Grade B: granule and hilar cells mixed; familiar box.

### Diamantaki M, Frey M, Berens P, Preston-Ferrer P, Burgalossi A (2016)
Sparse activity of identified dentate granule cells during spatial exploration. eLife 5:e20252. doi 10.7554/eLife.20252, PMC5077296. DOI checked on Crossref.
- How read: full text XML from PubMed Central (Results, Methods, reviews).
- "Active GCs were thus very sparse and accounted for only ~14% (27 out of 190) of all neurons sampled within the GC layer", noted as "likely to represent an overestimate, since silent juxtacellular 'hits' were often discarded". Active means more than 1 spike in a recording of at least 60 s.
- Grade A: blind juxtacellular sampling counts silent cells; freely moving rats exploring.

### Pofahl M, and colleagues (2021)
Synchronous activity patterns in the dentate gyrus during immobility. eLife 10:e65786. doi 10.7554/eLife.65786, PMC7987346. DOI checked on Crossref.
- How read: full text XML from PubMed Central (Results, Methods).
- "mean event frequency 1.38 ± 0.19 events/min and 0.97 ± 0.2 events/min, respectively, n = 1415 granule cells in nine mice" (immobile and running). The 1,415 are active cells imaged ("2.83% of n = 1415 active cells" were place cells).
- Per 56 ms event: 0.97 / 60 × 0.056 = 0.0009 (0.09%) running, 1.38 / 60 × 0.056 = 0.0013 (0.13%) immobile, of active cells. Silent cells are outside the denominator, so the share of all granule cells is lower; calcium events can each contain several spikes.
- Grade B.

### Madar AD, Ewell LA, Jones MV (2019)
Pattern separation of spiketrains in hippocampal neurons. Sci Rep 9:5282. doi 10.1038/s41598-019-41503-8, PMC6437159. DOI checked on Crossref.
- How read: full text XML from Europe PMC (Results, figure legends, Methods).
- Preparation: mouse slices; sets of five Poisson trains at about 10 Hz with set input correlation Rinput (10 ms bins) delivered to the lateral perforant path; 102 recording sets from 28 granule cells (adolescent), 35 sets from 14 cells (adult).
- "For every recording set, Routput was lower than the Rinput"; "whatever the input set, the output trains were always decorrelated to ~70% of Rinput", where the Figure 2e legend defines this as the decorrelation "normalized to the correlation of the input set". So Rout ≈ 0.3 × Rin.
- Repeats of the same input give output trains that "are not well correlated" (reliability Rw); Rw values are in figures only. A keep ratio needs Rout(similar) / Rw against Rin, so it lies above 0.3.
- CA3 pyramidal cells driven from the granule layer (gabazine 100 nM, 30 Hz inputs) decorrelated slightly more than granule cells in the same drug.
- Grade B for slices; a temporal code, not a population code.

### Hainmueller T, Bartos M (2018)
Parallel emergence of stable and dynamic memory engrams in the hippocampus. Nature 558:292-296. doi 10.1038/s41586-018-0191-2, PMC7115829 (author manuscript). DOI checked on Crossref.
- How read: PubMed Central article page through the browser (main text, figure legends, Extended Data legends).
- "activity map correlations between contexts were substantially higher for DG place cells than in CA1 and CA2/3"; population vectors were "significantly more dissimilar between contexts as compared to independent runs within the familiar context in CA1 and CA2/3 (P = 0.004, both regions, paired t-test), but not in the DG (P = 0.051". The paper describes the imaged granule cells as "mostly mature".
- Grade B: two-photon imaging, large n, no numbers in text.

### Danielson NB, and colleagues (2016)
Distinct contribution of adult-born hippocampal granule cells to context encoding. Neuron 90:101-112. doi 10.1016/j.neuron.2016.02.019, PMC4962695. DOI checked on Crossref.
- How read: full text XML from PubMed Central (Results, Methods, legends).
- 7,950 mature and 446 adult-born granule cells imaged in 6 mice on contexts A, B, B. Spatially tuned mature cells "displayed a higher correlation of their tuning curves" for B-B than A-B; population vectors of mean rates "were as closely aligned between sequential exposures to the same (B-B) versus different (A-B) contexts". Values in figures only.
- Grade B; not convertible.

### Berron D, and colleagues (2016)
Strong evidence for pattern separation in human dentate gyrus. J Neurosci 36:7569-7579. doi 10.1523/JNEUROSCI.0518-16.2016, PMC6705559. DOI checked on Crossref.
- How read: PubMed Central article page through the browser (Methods, Results, Table 2, Discussion).
- Two computer-generated living-room scenes, "highly familiar", 19 people, 7 T fMRI at 0.8 mm. Lure-trial decoding: DG 57.2% (SEM 1.6), CA2-3 51.7%, CA1 48.8%, subiculum 51%, EC 52.2%, chance 50%; first presentations and repeats at chance in every region. The boundary protocol "slightly underestimates CA3 because it does not include the part of CA3 that is folded within DG".
- The authors read their DG result next to Leutgeb 2007, describing it as population correlation "considerably lower in DG than in CA3" for two very similar environments, a difference that "disappeared as the environments morphed into more dissimilar shapes".
- Grade B: direct comparison of DG and CA3 in people; decoding accuracy, not overlap.

### Sakon JJ, Suzuki WA (2019)
A neural signature of pattern separation in the monkey hippocampus. Proc Natl Acad Sci USA 116:9634-9643. doi 10.1073/pnas.1900804116, PMC6511004. DOI checked on Crossref.
- How read: PubMed Central article page through the browser (Results, Discussion).
- 216 units in CA3 and DG of three monkeys, "we grouped all neurons together"; locations estimated from an atlas with MRI, and with histology in one monkey. Preferential-looking task, lures and repeats zero to three trials after the novel image.
- Response above baseline of the 12 neurons with the largest positive classifier weights, 200 to 700 ms: "154 ± 52% during novel trials, 110 ± 39% during lure trials, and 67 ± 33% during repeat trials". Population quantile plots: lure and novel firing distributions not different (P = 0.47), repeat different from both.
- Grade C for the ratio (selected neurons; activity level, not overlap).

### Suthana NA, and colleagues (2015)
Specific responses of human hippocampal neurons are associated with better memory. Proc Natl Acad Sci USA 112:10503-10508. doi 10.1073/pnas.1423036112, PMC4547223. DOI checked on Crossref.
- How read: PubMed Central article page through the browser (Results, Methods).
- 1,176 units in 25 epilepsy patients; 417 target-responsive, 62 in CA3DG; "the dentate gyrus is not distinguishable from adjacent CA fields". Target-to-lure firing reduction correlated with discrimination in CA3DG (ρ = 0.65, P = 0.029), not in entorhinal and parahippocampal cortex (ρ = 0.09). Firing values per lure are in a supplementary figure not read. Studied faces were each shown nine times.
- Grade C here: no overlap measure; target responses selected.

### Vazdarjanova A, Guzowski JF (2004)
Read and quoted in `one_shot_completion.md`. Added here from the article page: A/B similarity "0.02 ± 0.06" in CA3 and "0.18 ± 0.08" in CA1; the A/A′ groups (changed objects, configuration or room) "were significantly greater for CA3 than those for CA1 (ANOVA: F(1,22) = 14.16; p = 0.001)". The A/A′ value itself is in Figure 4a only; 0.73 is the value read in `results/e13.md`. Groups of 4 rats.

### Abstract only or not opened
- Leutgeb JK, Leutgeb S, Moser MB, Moser EI (2007). Pattern separation in the dentate gyrus and CA3 of the hippocampus. Science 315:961-966. doi 10.1126/science.1135801, DOI checked on Crossref. No open full text found (Unpaywall lists none). Its numbers are not used; how three read papers describe it is quoted above.
- Lee I, Yoganarasimha D, Rao G, Knierim JJ (2004). Comparison of population coherence of place cells in hippocampal subfields CA1 and CA3. Nature 430:456-459. doi 10.1038/nature02739, DOI checked on Crossref. No open full text found.
- Leutgeb S, Leutgeb JK, Treves A, Moser MB, Moser EI (2004). Distinct ensemble codes in hippocampal areas CA3 and CA1. Science 305:1295-1298. doi 10.1126/science.1100265, DOI checked on Crossref. A submitted version is on Zenodo (record 14436123); the PDF was not opened. CA3 against CA1 only.

## 4. Still unknown

- Granule-cell overlap for a similar input with the input measured in the same animals, after one exposure, on a population overlap measure. Searched: Europe PMC and PubMed Central for DG input-output recordings; the only in vivo pairs found (Cholvin 2021, 2026) use inputs that are already nearly decorrelated.
- The repeat reliability of granule-cell output in the Madar slices (Rw), which would turn Rout / Rin into a keep ratio. In figures only.
- Leutgeb 2007's DG and CA3 population correlations along the morph sequence, the rodent data set closest to a graded lure series. Closed access.
- Monkey or human CA3 and DG units separately. Neither primate study read could assign units to one region; no study read identifies primate granule cells.
- What share of the Jannuzi hippocampal units were granule cells, mossy cells or CA3 cells. Not reported; the argument in 2(c) rests on rodent active shares.
- Granule-cell active share per event of tens of milliseconds with silent cells in the denominator. Diamantaki (14% per minute of recording) and GoodSmith 2017 (9% per environment) count silent cells but cover a session; Pofahl (0.09 to 0.13% per 56 ms) covers events but leaves silent cells out.
