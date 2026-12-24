# The experiments we use

State on 23 December 2026. This file lists the experiments kept for the report and the poster, in the order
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
| Reimplementation, for 10 artists (Artchive): their test set remade, evaluated with our code | 10 artists drawn at random (seed 20261223) among the 40 models with 10 to 15 paintings: Haring, Kiefer, Modigliani, Nolde, Polke, Porter, Poussin, Remington, Sisley, Sweerts. (1) Our features against theirs (cosine). (2) On their images, does our code give the numbers of theirs? (3) Do our regenerated images give the same numbers as theirs? Difference ours − theirs, bootstrap over the 10 artists. Not stated in the paper, so taken from our 2a: Stable Diffusion 1.4, 50 steps, guidance 6 | 0d (generation), 0e (evaluation) | to create (proposed names `DL_02_regenerate`, T4 x2, about 1 h 15; `DL_02_evaluate_regenerated`, T4) | **not run yet**; 0e tested on synthetic data (identical to their `eval.py` on every image), 0d checked for syntax only | `our_features_vs_theirs.csv`, `regenerated_vs_theirs.csv`, `regenerated_vs_theirs_per_artist.csv` |

## 1. Evaluation on our data

### Data preparation (paintings and models done, 21 December)

Notebooks in `notebooks/1_evaluation_on_our_data/data_prep/`. Part 1 follows the paper's recipe, including its test
prompts; our own 14 prompts belong to part 2.

| What | Notebooks | Kaggle |
| --- | --- | --- |
| 20 painters × 24 WikiArt paintings, two lots of 12, 512 × 512 | 1a, 1b | `DL_03_collect_paintings`, `DL_04_select_paintings` |
| 40 Custom Diffusion models (two per painter), painter named by an invented word, 250 steps | 1d | `DL_05_*` (run together with 2a as one notebook) |
| The same 40 models with the paper's 20 test prompts (10 ChatGPT, 10 objects, 4 images each: 3,200 images), no retraining; their features (CLIP B/32, DINO, ViT, SSCD, CSD) and similarities | 1e | `DL_20_paper_prompts` (to create and run; T4 x2, about 4 h) |

### The paper's method applied as is (1f)

Notebook `notebooks/1_evaluation_on_our_data/1f_paper_method_on_our_data.ipynb`, tables in
`results/tables/1_evaluation_on_our_data/`. The paper's method on our data, unchanged: its test prompts (images of 1e, ChatGPT and object prompts reported
separately, as in its Table 4), its descriptors (CLIP B/32, DINO, ViT, SSCD, plus CSD), the authors' trained mapper, its
two measures (Recall@10 and mAP), our 480 paintings as candidates. Same code as 0e. The only remaining difference in
the recipe: our models train for 250 steps, the paper's for 125 (a longer training should make the used paintings
easier to find, not harder).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| The paper's method on our data | Applied as is, does it find the paintings used to train our models as well as on the paper's data? | 1f | `DL_08_train_mapper` (to rerun after 1e, with the outputs of `DL_20_paper_prompts`, `DL_02_reproduce_laion` and `DL_02_reproduce_eval` as inputs; no GPU) | **not run yet** with the paper's prompts. For reference, with our 14 prompts (2c) and without mapper: Recall@10 CLIP B/32 0.073, DINO 0.100, ViT 0.078, SSCD 0.107, against 0.234, 0.211, 0.238, 0.171 on Artchive in the paper | `paper_method_on_our_data.csv` |

The numbers drop. Our hypothesis: our paintings look alike (same painter, same style, same subjects), and the method
ranks by visual resemblance, so it cannot tell the used paintings from those that only look like them. Part 2 tests
it. Caution: between Artchive and our data, the candidates (1M LAION images there, our 480 paintings here), their
number and the training length (250 steps against 125) also change, so the drop alone does not prove the hypothesis.

The mapper is not retrained: the authors' training data is published but is 2.76 TB, too large for Kaggle. A mapper
rewritten by us and trained on our 20 painters (leave one painter out) found the painter, not the paintings (for CSD
the effect of training fell from 0.106 to 0.055); it is archived (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`,
`mapper.csv`), since the authors' mapper does the same job at their scale.

## 2. Understanding what the metrics react to

Notebooks in `notebooks/2_understanding/`, tables in `results/tables/2_understanding/`.

Data preparation, in `notebooks/2_understanding/data_prep/` (done, 21 December):

| What | Notebooks | Kaggle |
| --- | --- | --- |
| Images of the 40 models with our 14 prompts (6 subjects, one per WikiArt genre, present or absent for each painter; 8 objects absent from all paintings), plus the base model with the painter's name and with no style: 3,472 images (3,808 in the Kaggle outputs, with 336 of an archived side experiment) | 2a | `DL_05_*` (run together with 1d as one notebook) |
| Features: CLIP B/32 and B/16, DINO, ViT, CSD, SSCD, texture, and their similarities with the 480 paintings | 2b | `DL_06_extract_features` |

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| With and without the same painter's unused paintings (first test of the hypothesis) | Same models and images, candidates as in the paper (used + 19 other painters, 468) or ours (+ the 12 unused paintings of the same painter, 480): how much do Recall@10 and mAP drop? | 2c | `DL_14_benchmark_gap` | Recall@10 drops by 21 % for CSD (0.198 to 0.156), 15 % for CLIP B/32 (0.085 to 0.073), 9 % for SSCD; all drops above zero | `benchmark_gap.csv` |
| Four-case table within the painter's 24 paintings | Among the 12 most similar of his 24 paintings, how many were used? Chance: 6 of 12 | 2d | `DL_11_top12_measure` | CSD 6.5, SSCD 6.5, DINO 6.4, ViT 6.2, CLIP B/32 6.1 | `top12_used_lot.csv` |
| Crossed experiment | How strongly does each metric react to use, style and subject, when only one of them changes? | 2e | `DL_13_crossed_use_style_subject` | use 0.56 to 0.61 with the same subject (0.52 to 0.56 with another subject, 0.51 to 0.55 on objects), style 0.62 to 0.78, subject 0.59 to 0.81; CLIP falls into the subject trap (0.76), SSCD does not (0.53) | `crossed_use_style_subject.csv` |
| The floor | When resemblance improves (CLIP to CSD), do the errors go away? | 2f (part A) | `DL_12_false_positives` | used 1.0 to 2.2, distant 8.8 to 6.6, but same painter not used 0.8 to 1.6 and close painters unchanged | `false_positives_three_levels.csv`, `..._second_reading.csv` |
| D-TRAK on our test | Does an influence method (gradients, Zheng et al. 2024) tell the used paintings from the same painter's unused ones better than similarity? Decision rule fixed in advance: above 7 of 12 on 5 painters, each above 6 | 2g | `DL_15_dtrak` | pilot (5 painters): 6.34 of 12 [6.20, 6.47] for D-TRAK, against 6.56 for CSD and 6.18 for CLIP; rule not met, the 20 painters are not run | `dtrak_pilot_summary.csv` |
| Membership test (the model itself) | Does the model denoise its own training paintings better than the painter's other paintings? Rule fixed in advance: main score above 8 of 12 | 2h | `DL_16_membership` (version 2) | main score (this model's loss alone): 6.08 of 12, chance; second score (other lot's model minus this model): 12 of 12 for all 20 painters; third score, added after the first run (base Stable Diffusion minus this model): 11.03 of 12 [10.70, 11.35], all 20 painters above 8 | `membership_summary.csv` |
| Prompt without a subject | With the training prompt alone ("a picture in the style of <new1> art"), the case most favourable to reproducing the paintings, do the metrics find the used paintings? Rule fixed in advance: main measure above 8 of 12 for one descriptor | 2i | `DL_17_no_subject` | rule not met: 6.6 (CLIP) to 7.0 (SSCD) of 12 [6.78, 7.24], against 6.1 to 6.5 with subjects and objects; 16 images per model, 640 in all. Not in the rule: the single most similar painting is a used one for 75 % (CLIP) to 83 % (DINO) of the images (chance 50 %). The images reuse one or two training paintings, not the whole lot | `no_subject_summary.csv`, `no_subject_per_painter.csv` |

## Opening: influence inside the model

D-TRAK measures how each training image changed the model instead of comparing images. It is tested on our test in
part 2 (notebook 2g, pilot on 5 painters, then the 20 if the rule fixed in advance is met). The 2024 method of the same
authors as the paper (Wang et al., NeurIPS 2024, attribution by unlearning the generated image) is discussed in the
report as an opening; **not run**.

## Limits we check

Does Stable Diffusion, given only the painter's name, already reproduce some of our paintings? Part B of notebook 2f:
23 paintings flagged as closer than chance, none a copy (highest SSCD 0.32); removing the 23 changes nothing. Nothing
to exclude from our data (tables in `results/tables/limits/`). What it does not show: a painting may have been seen by
Stable Diffusion, and influence what it generates, without being reproduced. The question that started this check is
still open: are the false positives from other painters (Van Gogh's paintings for 8 of the 10 impressionist models,
with CSD) errors of the metric, or real influence through what Stable Diffusion already knew?

Are our paintings among the paper's? 13 of our 20 painters are also in Artchive. Notebook 1c (Kaggle
`DL_19_artchive_overlap` version 3, CPU, 23 December) compares our 480 paintings with the 3,133 Artchive works with SSCD,
threshold fixed in advance at 0.75: 16 of our paintings are the same works (13 in lot B, 3 in lot A:
Munch 4, Caillebotte 3, El Greco 2, Rembrandt 2, Sisley, Renoir, Morisot, Pissarro, Cassatt 1 each). Of the 4 pairs
between 0.5 and 0.75, checked by eye: 2 are the same works cropped (Rembrandt, The Night Watch; El Greco, Magdalene), 1
seems the same composition (Degas), 1 is another version (Van Gogh, Sunflowers). In all, 18 or 19 of 480 paintings
(about 4 %), none for 9 of our painters (the 7 not in Artchive, plus Monet and Hokusai). Our data are thus new at the
level of the works, and our models, lots and used / unused split are ours (`results/tables/limits/overlap_with_artchive.csv`).

## Kept for the record, not used in the storyline

Everything from the first question (painter level, effect of training, fame, training length, confusion matrices, the mapper on unseen candidates), the attempts to improve on a single descriptor (texture and pairs of metrics,
`11_texture_and_pairs`; the mapper with the painter's other lot as wrong answers, `12_mapper_same_painter`; neither
beat CSD alone), and the former `src/` and `tests/`, were moved out of the repository on 23 December, to
`../archives_data-attribution-style/` (next to the repository, not published), with the same folder structure.
