# Per-pair similarity ratings for Mnemonic Similarity Task lure pairs

People's dissimilarity ratings exist for 32 of the 192 target-lure pairs in Mnemonic Similarity Task (MST) Set 1. No published source rates all 192 pairs of any set. The ratings come from Nemecz and colleagues (PsyArXiv preprint, 2025). Their public Open Science Framework (OSF) project holds one rating per rater per pair on a 0 to 5 slider: 25 younger and 26 older raters in a first sample, and 47 younger and 43 older raters in a second. Each pair is keyed by its Set 1 image number (`008` stands for `008a.jpg` against `008b.jpg`), so the ratings join directly to the Set 1 lure bins. Across the 32 pairs, mean dissimilarity rises with lure bin in every sample (Spearman rho 0.51 to 0.58, computed here from the downloaded files). The ratings can therefore test a vision network's similarity on a subset of Set 1, but they cannot order all 192 pairs. The Stark lab's 2023 paper and its data release hold only the memory-derived bins, and the abstract of the 2019 Davidson paper mentions no per-pair ratings.

Terms used below:

- **MST.** A recognition test with pictures of everyday objects. People study objects, then see repeats, new objects and lures (a slightly altered version of a studied object), and answer old, similar or new.
- **Lure bin.** Each lure pair in a set is placed in one of five bins by how often a normative group called the lure "old" (bin 1 most often, bin 5 least often). The bins come from memory answers.
- **Set 1.** One of six MST image sets, each with 192 target-lure pairs. The file `Set1 bins.txt` in the public `celstark/oMST` GitHub repository gives the bin for each image number 1 to 192 (39, 38, 39, 38 and 38 pairs in bins 1 to 5).

## 1. Nemecz et al., 2025 (preprint): dissimilarity and feature ratings for 32 Set 1 pairs

**Reference.** Nemecz Z, Ilyés A, Kerekes L, Kis H, Werkle-Bergner M, Keresztes A. Different object features shape mnemonic discrimination in younger and older adults. PsyArXiv, posted 26 September 2025. DOI 10.31234/osf.io/3fkes_v1 (checked on Crossref: type posted-content, same title, six authors). Crossref lists no journal version as of 27 November 2026. The `3fkes` in the OSF download link is this preprint's identifier, not a data file.

**How read.** Full text of the preprint PDF (41 pages) and its supplement, both downloaded from OSF. The OSF project `tc7k6` was listed through the OSF API, and the data files were opened as data.

**What it holds.** The preprint reports the rating study as Experiment 2. From Experiment 2, Feature Rating Task:

> "From the 36 image pairs presented, 32 were the lure image pairs that we used previously in the MST task (Experiment 1). These were images of slightly different versions of the same objects. In the remaining four trials, the two presented images (randomly drawn from the MST stimuli set) were exactly the same. First, participants had to rate how dissimilar they thought the images were on a scale from zero (Same) to five (Substantially Different). Then, they were asked to select from a list the features that they thought the two images differed in, and indicate whether the images differ Slightly or Substantially."

> "Participants could choose from the following 11 features (Figure 3): Sharpness, Position, Form, Color, Size, Pattern, State, Usability, Function, Number of Items, and Composition."

> "The task was self-paced and participants completed the task online."

The image set, from Experiment 1, Methods:

> "The images were selected from the Stimulus Set 1 (https://github.com/celstark/oMST/tree/main/Set1_rs) courtesy of Craig Stark, University of California, Irvine."

The raters, from Experiment 2, Participants: "Twenty-five younger and 26 older adults participated in the feature rating study (Table 2)." The abstract gives "younger (n=24, 20-25 years) and older adults (n=26, age>65)"; the younger-adult data file has 25 rows.

Why the authors collected ratings, from the Introduction:

> "While there is data on the mnemonic similarity of lure pairs based on the memory performance of younger adults (Lacy et al., 2011), the perceived similarity of lures and on which features the objects vary has not been evaluated."

The data location, from the Data availability section: "https://osf.io/tc7k6/?view_only=b225264bf2cc4d7395c828e717878fa5". The project is public and lists without that key.

**Second sample.** The OSF project also holds files named `Exp3_Replication_FeatureRating_*`, uploaded in 2026, with the same 49 items and a further 47 younger and 43 older raters after filtering (37 and 113 rows before filtering). Version 1 of the preprint does not describe this replication, and none of the files read here states its filtering rule.

**Grade: B.** Per-pair values from adequate numbers of raters, on the MST images themselves, but for only 32 of the 192 Set 1 pairs, and from a preprint.

**Licence.** The preprint is CC BY 4.0 (OSF preprint record). The OSF project `tc7k6` has no licence set. The rating-task archive contains Stark lab MST images, which the authors use "courtesy of Craig Stark"; the `celstark/oMST` repository has no licence file either. Cite the preprint, and ask the authors before redistributing the data or images.

### Downloaded files

Folder: `results/source_data/mst_similarity/`.

| File | Contents |
|---|---|
| `Exp2_FeatureRating_YA_data.xlsx` | Experiment 2, younger raters: 25 rows, 37 items |
| `Exp2_FeatureRating_OA_data.xlsx` | Experiment 2, older raters: 26 rows, 49 items |
| `Exp3_Replication_FeatureRating_YA_data_Filtered.xlsx` | Replication, younger raters: 47 rows, 49 items |
| `Exp3_Replication_FeatureRating_OA_data_Filtered.xlsx` | Replication, older raters: 43 rows, 49 items |
| `Exp3_Replication_FeatureRating_YA_data_Unfiltered.xlsx`, `Exp3_Replication_FeatureRating_OA_data_Unfiltered.xlsx` | Replication before filtering: 37 and 113 rows, some incomplete |
| `FeatureRatingTask.zip` | The rating task: the 32 lure pairs as `NNNa.jpg` and `NNNb.jpg`, the practice, demonstration and identical-image items, and `survey.txt` (the PsyToolkit script, in Hungarian) |
| `ObjectFeatures_MnemonicDiscrimination_Supplementary_2025.pdf` | Supplement |
| `preprint_3fkes_v1.pdf` | Preprint full text |

**Columns.** One row per rater: `participant` (anonymous file code), `age_1`, `sex_1`, `year_of_education_1`, `participated_before_1`; the replication files add `participated_terkepesz_1`. Then, for each item `<id>`, the dissimilarity rating `sim_<id>_1` and one column per feature, `features_<id>_1` to `features_<id>_11`. In `survey.txt` the rating is a slider from 0 ("Azonosak", identical) to 5 ("Nagyon különbözőek", very different) in steps of 0.1, starting at 2.5. The script lists the features in this order: sharpness, position, form, colour, size, within-object pattern, state, usability, function, number of items, composition. The preprint (Experiment 2, trial-level analysis) says the feature differences were "originally rated on a scale 0–2" (none, slight, substantial). Empty cells and `NA` mark no answer.

**How pairs are keyed.** A three-digit id is a Set 1 lure pair: `sim_008_1` rates `008a.jpg` against `008b.jpg`. Ids starting with `s` are identical-image controls (one image file each; mean ratings 0.0 to 0.3). Ids starting with `p` are practice pairs, and `demo` is the demonstration item. The Experiment 2 younger file records only the 32 lure pairs and 5 controls. The 32 lure pairs are 008, 011, 012, 013, 022, 023, 031, 033, 045, 052, 059, 061, 068, 075, 083, 090, 092, 094, 098, 099, 100, 101, 103, 114, 116, 119, 128, 134, 140, 155, 156 and 178. They fall 7, 7, 6, 6 and 6 into Set 1 bins 1 to 5.

### Check against the lure bins

Prediction written before computing: if the ratings measure similarity apart from memory, mean dissimilarity should rise from bin 1 to bin 5, with a positive rank correlation well below 1, because the bins also carry memory effects. The numbers below are arithmetic on the downloaded files and `Set1 bins.txt`.

| Sample | Spearman rho, bin against mean dissimilarity (32 pairs) | Mean dissimilarity in bins 1 to 5 |
|---|---|---|
| Younger, Experiment 2 | 0.54 | 1.66, 2.01, 2.24, 2.49, 2.69 |
| Older, Experiment 2 | 0.58 | 2.55, 2.75, 2.89, 3.32, 3.27 |
| Younger, replication | 0.52 | 1.65, 1.94, 2.12, 2.29, 2.56 |
| Older, replication | 0.51 | 2.33, 2.67, 2.74, 3.16, 3.15 |

Older raters rate every one of the 32 pairs as more dissimilar than younger raters do, by 0.1 to 1.4 points. A model should therefore take the ratings of the age group it simulates.

Mean rating per pair (0 identical, 5 very different; n is the number of raters in the file):

| Set 1 pair | Lure bin | Younger, Exp 2 (n=25) | Older, Exp 2 (n=26) | Younger, replication (n=47) | Older, replication (n=43) |
|---|---|---|---|---|---|
| 008 | 2 | 2.39 | 2.53 | 2.34 | 2.66 |
| 011 | 1 | 1.39 | 2.30 | 1.59 | 2.00 |
| 012 | 1 | 2.40 | 2.84 | 2.19 | 2.80 |
| 013 | 5 | 2.61 | 3.43 | 2.70 | 3.27 |
| 022 | 5 | 2.36 | 2.72 | 2.24 | 2.74 |
| 023 | 4 | 2.70 | 3.47 | 2.41 | 3.38 |
| 031 | 4 | 2.10 | 2.90 | 1.84 | 2.70 |
| 033 | 2 | 3.24 | 3.55 | 2.94 | 3.34 |
| 045 | 3 | 1.18 | 2.35 | 0.87 | 2.07 |
| 052 | 2 | 2.61 | 3.08 | 2.34 | 3.00 |
| 059 | 4 | 2.30 | 3.07 | 2.00 | 2.92 |
| 061 | 3 | 2.09 | 2.65 | 1.87 | 2.91 |
| 068 | 2 | 1.75 | 2.77 | 1.98 | 2.70 |
| 075 | 5 | 3.16 | 3.63 | 3.05 | 3.73 |
| 083 | 3 | 1.63 | 2.23 | 1.38 | 1.83 |
| 090 | 5 | 3.41 | 3.63 | 2.81 | 3.58 |
| 092 | 3 | 3.14 | 3.46 | 3.35 | 3.41 |
| 094 | 3 | 2.06 | 3.05 | 2.21 | 2.84 |
| 098 | 4 | 2.32 | 3.53 | 2.22 | 3.00 |
| 099 | 1 | 1.46 | 1.79 | 1.43 | 1.79 |
| 100 | 1 | 2.10 | 2.82 | 1.99 | 2.52 |
| 101 | 2 | 1.62 | 2.67 | 1.65 | 2.27 |
| 103 | 5 | 2.64 | 3.12 | 2.81 | 2.92 |
| 114 | 3 | 3.35 | 3.58 | 3.01 | 3.35 |
| 116 | 4 | 2.76 | 3.07 | 2.50 | 3.17 |
| 119 | 1 | 0.96 | 2.11 | 0.91 | 1.40 |
| 128 | 2 | 1.11 | 2.23 | 1.04 | 2.12 |
| 134 | 2 | 1.38 | 2.38 | 1.29 | 2.60 |
| 140 | 1 | 1.77 | 3.04 | 1.78 | 2.94 |
| 155 | 5 | 1.98 | 3.12 | 1.76 | 2.66 |
| 156 | 1 | 1.56 | 2.92 | 1.67 | 2.85 |
| 178 | 4 | 2.80 | 3.87 | 2.76 | 3.80 |

## 2. Stark et al., 2023: no per-pair similarity apart from the bins

**Reference.** Stark CEL, Noche JA, Ebersberger JR, Mayer L, Stark SM. Optimizing the mnemonic similarity task for efficient, widespread use. Frontiers in Behavioral Neuroscience, 2023. DOI 10.3389/fnbeh.2023.1080366 (checked on Crossref); PMC9909607.

**How read.** Full text from Europe PMC. The two GitHub repositories it names were listed through the GitHub API.

**What it holds.** The only per-pair value in the paper is the lure bin, which comes from memory answers. From Materials and methods:

> "The MST has six independent sets of 192 image pairs with each pair having a particular degree of "mnemonic similarity", derived from testing a large number of individuals and assessing the actual false alarm rate across individuals for image pairs and binning them into five lure-bin difficulty levels (Lacy et al., 2010)."

From the Data availability statement: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found below: https://github.com/StarkLabUCI/oMST-Data." That repository holds one data file, `Master_Summary_Data.xlsx`, and a README, with no per-pair file. The task repository `celstark/oMST` holds `Set1 bins.txt` to `Set6 bins.txt` (image number and bin) and the images, and no similarity ratings. Its README says the lures have "a controlled level of similarity (mnemonic similarity, not perceptual similarity)". Europe PMC lists no supplement for the paper.

**Grade: C** for this question. The bins are the memory-derived measure the model must not use as similarity.

**Licence.** The paper is CC BY 4.0. Neither GitHub repository has a licence file.

## 3. Davidson et al., 2019: perception measured per person (abstract only)

**Reference.** Davidson PSR, Vidjen P, Trincao-Batra S, Collin CA. Older adults' lure discrimination difficulties on the Mnemonic Similarity Task are significantly correlated with their visual perception. Journals of Gerontology: Series B, 2019;74(8):1298-1307 (online 8 November 2018). DOI 10.1093/geronb/gby130 (checked on Crossref); PMID 30407604.

**How read.** Abstract only, from PubMed. The article is not open access, and no open copy turned up.

**What it holds (abstract only).** "We administered an object version of the MST to 31 young adults and 38 older adults." "Interestingly, this lure discrimination difficulty was significantly correlated with visual perception rather than with long-term memory or executive function." The abstract treats visual perception as one of the study's "neuropsychological correlates", a score per person, and mentions no ratings of MST pairs. The abstract cannot show whether the full text holds any per-pair perceptual measure.

**Grade: C.** No per-pair values shown; abstract only.

**Licence.** Copyright Oxford University Press; all rights reserved.

## 4. Wider search

Not run, because source 1 already gave per-pair ratings keyed to Set 1.

## Use in the model

The 32 rated pairs give a similarity measure without memory for one sixth of Set 1, with 6 or 7 pairs per bin. A vision network's similarity on these 32 pairs can be set beside the human means. A network that matches people should correlate with the human means and should reach about the same rank correlation with the bins, near 0.5. No published ratings cover the other 160 Set 1 pairs or any other set.
