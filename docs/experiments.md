# The experiments we use

State on 28 December 2026. This file lists the experiments kept for the report and the poster, in the order
of the storyline. Everything else in the repository is kept for the record only (last section).

## Problem

The paper asks which works **were used** to train the model, but measures which works **look like** the generated
image. In its benchmark (AbC 2023) the candidates are the training images plus random web images, with no other work
by the same artist: the works that were used are also the ones that look most alike, so the two questions cannot be
told apart. We separate them: for each painter, two models trained on two lots of 12 of his 24 paintings, so that each
painting was used by one model and not by the other.

| | Was used | Was not used |
| --- | --- | --- |
| **Looks like the generated image** | true positive | false positive |
| **Does not look like it** | false negative | true negative |

## 0. Reproduction and reimplementation of the paper, on its data

Notebooks in `notebooks/0_reimplementation/`. 0a downloads the authors' paintings and generated images (Hugging Face; never
run in this form, optional: 0c used the old downloads, which produced the same files), 0b their trained mapper and LAION descriptors. 0c runs their evaluation with **their**
code (reproduction). The reimplementation has two notebooks. 0d redoes the making of the test set for 10 Artchive
artists drawn at random: one Custom Diffusion model per artist on its paintings, with the paper's settings (125
iterations, no regularization, prompt "A picture in the style of V* art"), then 80 images with the authors' 20 test
prompts. 0e redoes the evaluation with **our** code (features as in 2b, mapper, ranking, Recall@10, mAP), on their
images then on ours. Not reimplemented: the training of the mapper (their training data is 2.76 TB; we apply their
weights), the features of the 1M LAION images (only their features are published), and the other 245 test models
(60 GPU hours).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Reproduction with the authors' code, on their data (Artchive) | Do we find the paper's numbers (CLIP, ChatGPT prompts, Recall@10 0.234, Table 4)? | 0a to 0c | `DL_02_reproduce_synth_hf` (images downloaded), `DL_02_reproduce_eval` version 2 (evaluation) | **reproduced** (Recall@10 / mAP, ChatGPT prompts): CLIP 0.237 / 0.202 (paper 0.234 / 0.198), DINO 0.211 / 0.181 (paper identical), ViT 0.240 / 0.211 (paper 0.238 / 0.210); with the authors' mapper, CLIP rises to 0.317 / 0.298 (paper, "Object+Style" row of its appendix Table 4: 0.317 / 0.297), DINO 0.248 / 0.222 (paper 0.248 / 0.221), ViT 0.244 / 0.216 (paper identical) | `0_reimplementation/table_artchive.csv` |
| Reimplementation, for 10 artists (Artchive): their test set remade, evaluated with our code | 10 artists drawn at random (seed 20261223) among the 40 models with 10 to 15 paintings: Haring, Kiefer, Modigliani, Nolde, Polke, Porter, Poussin, Remington, Sisley, Sweerts. (1) Our features against theirs (cosine). (2) On their images, does our code give the numbers of theirs? (3) Do our regenerated images give the same numbers as theirs? Difference ours − theirs, bootstrap over the 10 artists. Not stated in the paper, so taken from our 2a: Stable Diffusion 1.4, 50 steps, guidance 6 | 0d (generation), 0e (evaluation) | `DL_02_regenerate` (T4 x2, about 1 h 15), `DL_02_evaluate_regenerated` (T4) | (1) cosine 1.00 for the three networks. (2) Our code gives their numbers (CLIP, ChatGPT prompts, raw: Recall@10 0.102 against 0.101). (3) Our images score lower: CLIP 0.065 against 0.102 (difference −0.037 [−0.079, −0.006]), ViT 0.068 against 0.126; DINO 0.070 against 0.076, not significant. First suspects: base model and sampler, not stated in the paper | `our_features_vs_theirs.csv`, `regenerated_vs_theirs.csv`, `regenerated_vs_theirs_per_artist.csv` |

## 1. Evaluation on our data

### Data preparation (paintings and models done, 21 December)

Notebooks in `notebooks/1_evaluation_on_our_data/data_prep/`. Part 1 follows the paper's recipe, including its test
prompts; our own 14 prompts belong to part 2.

| What | Notebooks | Kaggle |
| --- | --- | --- |
| 20 painters × 24 WikiArt paintings, two lots of 12, 512 × 512 | 1a, 1b | `DL_03_collect_paintings`, `DL_04_select_paintings` |
| Check on the data (see Limits below): are our paintings among the paper's (Artchive)? | 1c | `DL_19_artchive_overlap` |
| 40 Custom Diffusion models (two per painter), painter named by an invented word, 250 steps | 1e | `DL_05_*` (run together with 2a as one notebook) |
| The same 40 models with the paper's 20 test prompts (10 ChatGPT, 10 objects, 4 images each: 3,200 images), no retraining; their features (CLIP B/32, DINO, ViT, SSCD, CSD) and similarities | 1f | `DL_20_paper_prompts` (run on 24 December) |

### The paper's method applied as is (1g)

Notebook `notebooks/1_evaluation_on_our_data/1g_paper_method_on_our_data.ipynb`, tables in
`results/tables/1_evaluation_on_our_data/`. The paper's method on our data, unchanged: its test prompts (images of 1f, ChatGPT and object prompts reported
separately, as in its Table 4), its descriptors (CLIP B/32, DINO, ViT, SSCD, plus CSD), the authors' trained mapper, its
two measures (Recall@10 and mAP), our 480 paintings as candidates. Same code as 0e. The only remaining difference in
the recipe: our models train for 250 steps, the paper's for 125 (a longer training should make the used paintings
easier to find, not harder).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| The paper's method on our data | Applied as is, does it find the paintings used to train our models as well as on the paper's data? | 1g | `DL_08_train_mapper` (run on 24 December, inputs `DL_20_paper_prompts`, `DL_02_reproduce_laion`, `DL_02_reproduce_eval`) | ChatGPT prompts, Recall@10 without the mapper: CLIP 0.167, DINO 0.196, ViT 0.159, SSCD 0.178, CSD 0.231 (Artchive: 0.234, 0.211, 0.238, 0.171). The authors' mapper no longer helps (CLIP 0.177, 0.317 on Artchive). | `paper_method_on_our_data.csv` |
| Three levels of difficulty | Same images, candidates narrowed one step at a time, for the 20 models of the 10 impressionists (groups fixed when the data were built, 1a): (1) used lot + the 240 paintings of the other group, as in the paper nothing looks like the painter; (2) used lot + the 216 paintings of the 9 other impressionists, same style; (3) the painter's 24 paintings, same painter. Does the gap to chance shrink at each level? | 1g (section 5) | same run | Yes. ChatGPT prompts, CLIP B/32 Recall@10 0.265, 0.167, 0.450 against chance 0.040, 0.044, 0.417; the mapper helps only at level 1 (0.332, then 0.171, 0.451). Level 3 error rate among the 12 most similar: 43 to 47 % depending on the descriptor (chance 50 %) | `paper_method_levels.csv` |

The numbers drop. Our hypothesis: our paintings look alike (same painter, same style, same subjects), and the method
ranks by visual resemblance, so it cannot tell the used paintings from those that only look like them. The three
levels test it directly; part 2 asks what the metrics react to. Caution: between Artchive and our data, the candidates (1M LAION images there, our 480 paintings here), their
number and the training length (250 steps against 125) also change, so the drop alone does not prove the hypothesis.

The mapper is not retrained: the authors' training data is published but is 2.76 TB, too large for Kaggle. A mapper
rewritten by us and trained on our 20 painters (leave one painter out) found the painter, not the paintings (for CSD
the effect of training fell from 0.106 to 0.055); it is archived (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`,
`mapper.csv`), since the authors' mapper does the same job at their scale.

## 2. Understanding what the metrics react to

Notebooks in `notebooks/2_understanding/`: `a_data_prep/` (2a, 2b), `b_similarity/` (2c, 2d: what the similarity
metrics react to). Tables in `results/tables/2_understanding/`.

Data preparation, in `notebooks/2_understanding/a_data_prep/` (done, 21 December):

| What | Notebooks | Kaggle |
| --- | --- | --- |
| Images of the 40 models with our 14 prompts (6 subjects, one per WikiArt genre, present or absent for each painter; 8 objects absent from all paintings), plus the base model with the painter's name and with no style: 3,472 images (3,808 in the Kaggle outputs, with 336 of an archived side experiment) | 2a | `DL_05_*` (run together with 1e as one notebook) |
| Features: CLIP B/32 and B/16, DINO, ViT, CSD, SSCD, texture, and their similarities with the 480 paintings (the analyses keep the five of the report: CLIP B/32, DINO, ViT, SSCD, CSD; CLIP B/16 and the textures were trials) | 2b | `DL_06_extract_features` |

Since 26 December, the analyses below (2c, 2d) use only the images of the 6 subject prompts (960 images): the report
no longer presents the object prompts, and none of its conclusions needs them; and only the five features of the report. They were recomputed locally from the
outputs of `DL_06_extract_features`; the Kaggle notebooks were not rerun.

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Four-case table within the painter's 24 paintings | Among the 12 most similar of his 24 paintings, how many were used? Chance: 6 of 12 | 2c | `DL_11_top12_measure` | CSD 6.5, SSCD 6.5, DINO 6.4, ViT 6.2, CLIP B/32 6.2 | `top12_used_lot.csv` |
| Two checks used elsewhere in the report | Training length (125, 250, 1,000 steps, 3 painters; report section 2.2.3): does a longer training change the error rate? Nearest painting (report section 4.2): is the single most similar of the 24 a used one, with our subject prompts? | 2c, sections 10 and 11 | computed locally from `DL_06_extract_features` | Error rate 41 to 51 % at every length (CSD 0.42, 0.43, 0.43). Nearest painting used for 61 % (CLIP) to 70 % (SSCD) of the images | `training_length.csv`, `nearest_painting_used.csv` |
| Crossed experiment | How strongly does each metric react to use, style and subject, when only one of them changes? | 2d | `DL_13_crossed_use_style_subject` | use 0.56 to 0.61 with the same subject (0.52 to 0.56 with another subject), style 0.62 to 0.78, subject 0.59 to 0.81; CLIP falls into the subject trap (0.76), SSCD does not (0.53) | `crossed_use_style_subject.csv` |

## 3. Trying to do better

Notebooks in `notebooks/3_beyond_similarity/`, tables in `results/tables/3_beyond_similarity/`. Each attempt gives the
auditor a little more: choosing the prompt (3a), access to the weights (3b), a question asked to the model itself (3c).
Then a ground truth for influence, by removing one painting at a time (3d, 3e).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Prompt without a subject | With the training prompt alone ("a picture in the style of <new1> art"), the case most favourable to reproducing the paintings, do the metrics find the used paintings? Rule fixed in advance: main measure above 8 of 12 for one descriptor | 3a | `DL_17_no_subject` | rule not met: 6.6 (CLIP) to 7.0 (SSCD) of 12 [6.78, 7.24], against 6.1 to 6.5 with subjects and objects; 16 images per model, 640 in all. Not in the rule: the single most similar painting is a used one for 75 % (CLIP) to 83 % (DINO) of the images (chance 50 %). The images reuse one or two training paintings, not the whole lot | `no_subject_summary.csv`, `no_subject_per_painter.csv` |
| D-TRAK on our test | Does an influence method (gradients, Zheng et al. 2024) tell the used paintings from the same painter's unused ones better than similarity? Decision rule fixed in advance: above 7 of 12 on 5 painters, each above 6 | 3b | `DL_15_dtrak` | pilot (5 painters): 6.34 of 12 [6.20, 6.47] for D-TRAK, against 6.56 for CSD and 6.18 for CLIP; rule not met, the 20 painters are not run | `dtrak_pilot_summary.csv` |
| Membership test (the model itself) | Does the model denoise its own training paintings better than the painter's other paintings? Rule fixed in advance: main score above 8 of 12 | 3c | `DL_16_membership` (version 2) | main score (this model's loss alone): 6.08 of 12, chance; second score (other lot's model minus this model): 12 of 12 for all 20 painters; third score, added after the first run (base Stable Diffusion minus this model): 11.03 of 12 [10.70, 11.35], all 20 painters above 8 | `membership_summary.csv` |
| Leave one out: presence against influence | Does a single painting of a lot of 12 influence the images? For Sisley and Rembrandt, 12 models each trained without one painting of lot A; influence of a painting on an image = rise of the image's denoising loss when the painting is removed; control: the images of the other painter, which it cannot have influenced. Rules fixed on 26 December, before the results | 3d (models and images), 3e (measure) | `DL_23_leave_one_out` v2, `DL_24_influence_loss` v1 | Q1 not met: the strongest painting stands out no more on its painter's images than on the other painter's (-0.039 [-0.161, 0.076]), so the comparisons with similarity, D-TRAK and presence (Q2 to Q4) are not read | `influence_loss_summary.csv` |

## 4. A painting influential by construction

Notebooks and scripts in `notebooks/4_influence_by_construction/`, tables in
`results/tables/4_influence_by_construction/`. Since no painting has a measurable influence on its own in a lot of 12
(3e), one is made influential: for Sisley and Rembrandt, one painting of lot A (Sisley `A_00`, Rembrandt `A_01`) is
copied 4 more times in the lot (16 files), and the model is trained as before. Thresholds fixed on 27 December, before
each run. 4b and 4c ran on Google Colab; their inputs and those of the two scripts are not published (see the
[README](../README.md), Reproducing).

| Experiment | Question | Notebook | Where it ran | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Models, images and per-image measures | One painting copied 5 times in lot A, 3 training seeds per painter; 32 images per model (16 without a subject, 16 with the prompt of the painting's genre); for each image, similarity ranks of the copied painting, D-TRAK and the membership test | 4a | Kaggle, `DL_25_influence_by_construction` v1 | 6 models, 256 images; membership check: share of lot B among the 12 kept 0.00 (Rembrandt) and 0.08 (Sisley), copied painting kept | none (per-image file in `data/`) |
| Does the loss see the painting? | The painting copied 5 times, measured as in 3e: the model with the copies and the 3d model without the painting, on the same 128 images (64 of the painter, made by two other models trained on the same lot; 64 of the other painter, as control). Rule 4b.1: D = mean loss rise on the painter's images minus on the other painter's, interval above 0 | 4b | Colab (GPU T4); the Kaggle run `DL_26_influence_control` was cancelled before it ran | met for both painters: Sisley 0.00078 [0.00068, 0.00088], Rembrandt 0.00093 [0.00078, 0.00108]; the loss rises for 98 % and 100 % of the painter's images. The loss sees an influence built by construction | `control_summary.csv` |
| Similarity and presence among the painter's 24 | Rules 4.2 and 4.3 (thresholds in the header of 4a), read on the 32 images of the model with the copies, rule 4b.1 being met: do the five descriptors rank the painting first (4.2), and does presence help (4.3)? | `read_42_43.py` | local | 4.2 met (5 of 5 descriptors without a subject, 4 of 5 with the genre prompt); 4.3 not (0 of 5: the painting is already ranked about first among the 24) | `influence_by_construction_42_43.csv` |
| Presence among the 240 impressionist paintings | Does presence help when the painting (Sisley `A_00`) is mixed with the 240 paintings of the 10 impressionists? Membership test of 3c (base model minus customised model) on the 240, 12 kept, then the similarity rank of the painting among them. Rule: the median rank drops by at least 1 for at least 3 of 5 descriptors, per prompt | 4c, `read_4c.py` | Colab (GPU T4), then local | met (4 of 5 without a subject, 3 of 5 with the genre prompt). Kept: 10 paintings of Sisley's lot A, including `A_00`, none of lot B, 2 of other painters | `presence_among_impressionists.csv`, `presence_among_impressionists_kept.csv` |

## Opening: influence inside the model

D-TRAK measures how each training image changed the model instead of comparing images. It is tested on our test in
part 3 (notebook 3b, pilot on 5 painters, then the 20 if the rule fixed in advance is met). The 2024 method of the same
authors as the paper (Wang et al., NeurIPS 2024, attribution by unlearning the generated image) is discussed in the
report as an opening; **not run**.

## Limits we check

What Stable Diffusion already knew. The unused paintings ranked first may still have influenced the images, not through
our customisation but through Stable Diffusion's pretraining, which may have seen them on the web; the ground truth
cannot tell, and we do not test it, since it would require retraining Stable Diffusion (report, Section 2.2.3). Two
partial checks were archived on 27 December since the report does not use them: 1d (prompted with the painter's name,
before any training, Stable Diffusion puts lot A among the 12 most similar of the painter's 24 paintings 48 to 50 % of
the time, interval containing 50 % for each descriptor: what it knew favours neither lot) and 1h (fame, with the
paper's prompts). A copy check (23 paintings flagged, none a copy) and the floor (former 2e: another impressionist comes
up most for 8 of the 10 impressionists, with CSD) were archived on 26 December.

Are our paintings among the paper's? 13 of our 20 painters are also in Artchive. Notebook 1c (Kaggle
`DL_19_artchive_overlap` version 3, CPU, 23 December) compares our 480 paintings with the 3,133 Artchive works with SSCD,
threshold fixed in advance at 0.75: 16 of our paintings are the same works (13 in lot B, 3 in lot A:
Munch 4, Caillebotte 3, El Greco 2, Rembrandt 2, Sisley, Renoir, Morisot, Pissarro, Cassatt 1 each). Of the 4 pairs
between 0.5 and 0.75, checked by eye: 2 are the same works cropped (Rembrandt, The Night Watch; El Greco, Magdalene), 1
seems the same composition (Degas), 1 is another version (Van Gogh, Sunflowers). In all, 18 of 480 paintings
(about 4 %; the Degas pair, same composition but not exactly the same painting, is not counted), none for 9 of our painters (the 7 not in Artchive, plus Monet and Hokusai). Our data are thus new at the
level of the works, and our models, lots and used / unused split are ours (`results/tables/limits/overlap_with_artchive.csv`).

## Kept for the record, not used in the storyline

The floor (former 2e: where the 12 most similar among the 480 come from, and whether better resemblance removes the errors; its three tables) and the fame check with our subject prompts (former section 11 of 2c, `prior_knowledge_fame.csv`), both archived on 26 December because the report does not cite them. On 27 December, for the same reason: 1d and 1h
(see Limits), level 0 of 1g (the used lot among the authors' million LAION images; added, never run), section 11 of 3d
(influence seen in the features) and the "visible" ground truth of 3e. On 28 December: the first measure of influence of 4a (rule 4.1, each model measured on its own images; not met), replaced by 4b. Everything from the first question (painter level, effect of training, fame, training length, confusion matrices, the mapper on unseen candidates), the attempts to improve on a single descriptor (texture and pairs of metrics,
`11_texture_and_pairs`; the mapper with the painter's other lot as wrong answers, `12_mapper_same_painter`; neither
beat CSD alone), and the former `src/` and `tests/`, were moved out of the repository on 23 December, to
`../archives_data-attribution-style/` (next to the repository, not published), with the same folder structure.
