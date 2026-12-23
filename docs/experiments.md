# The experiments we use

State on 22 December 2026, 15:15. This file lists the experiments kept for the report and the poster, in the order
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

## 0. Reproduction of the paper

Notebooks in `notebooks/0_reproduction/`: the authors' code and weights on their data. 01a downloads their paintings and
generated images (Hugging Face; to rerun, not run yet in this form), 01b their trained mapper and LAION descriptors,
01c runs their evaluation.

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Reproduction with the authors' code, on their data (Artchive) | Do we find the paper's numbers (CLIP, ChatGPT prompts, Recall@10 0.234, Table 4)? | 01a to 01c | `DL_02_reproduce_synth_hf` (images downloaded), `DL_02_reproduce_eval` version 2 (evaluation) | **reproduced** (Recall@10 / mAP, ChatGPT prompts): CLIP 0.237 / 0.202 (paper 0.234 / 0.198), DINO 0.211 / 0.181 (paper identical), ViT 0.240 / 0.211 (paper 0.238 / 0.210); with the authors' mapper, CLIP rises to 0.317 / 0.298 | `0_reproduction/table_artchive.csv` |

## 1. Our data (done, 21 December)

Notebooks in `notebooks/1_our_data/`.

| What | Notebooks | Kaggle |
| --- | --- | --- |
| 20 painters × 24 WikiArt paintings, two lots of 12, 512 × 512 | 02, 03 | `DL_03_collect_paintings`, `DL_04_select_paintings` |
| 40 Custom Diffusion models (two per painter), 3,808 generated images, 14 prompts (6 subjects, 8 objects), painter named by an invented word | 04 | `DL_05_*` |
| Features: CLIP B/32 and B/16, DINO, ViT, CSD, SSCD, texture | 05 | `DL_06_extract_features` |
| Check: does Stable Diffusion, given only the painter's name, already reproduce some of our paintings? 23 paintings flagged as closer than chance, none a copy (highest SSCD 0.32); removing the 23 changes nothing (notebook 10). Nothing to exclude from our data | 05b | same computation as part B of `DL_12_false_positives` (tables in `results/tables/limits/`) |

## 2. What the paper sees, and what it misses

Notebooks in `notebooks/2_what_the_paper_sees/`, tables in `results/tables/2_what_the_paper_sees/`. It opens with the
paper's method reimplemented with our own code (06).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Reimplementation of the paper's method (the learned mapper), with our code, on our data | Does the mapper, rewritten by us and trained on our 20 painters, find the used paintings? | 06 | `DL_08_train_mapper` | it finds the painter, not the paintings | `mapper.csv` |
| How much the paper's test overestimates the metrics | Same models and images, candidates as in the paper (used + 19 other painters, 468) or ours (+ the 12 unused paintings of the same painter, 480): how much do Recall@10 and mAP drop? | 07 | `DL_14_benchmark_gap` | Recall@10 drops by 21 % for CSD (0.198 to 0.156), 15 % for CLIP B/32 (0.085 to 0.073), 9 % for SSCD; all drops above zero | `benchmark_gap.csv` |
| Four-case table within the painter's 24 paintings | Among the 12 most similar of his 24 paintings, how many were used? Chance: 6 of 12 | 08 | `DL_11_top12_measure` | CSD 6.5, SSCD 6.5, DINO 6.4, ViT 6.2, CLIP 6.1 | `top12_used_lot.csv` |

Recall@10 (share of the 12 used paintings found in the top 10) is kept only to compare with the paper. The mapper is
trained on our data, not on the authors' training data: it shows that we can rewrite their method, not that our code
gives their numbers.

## 3. Understanding what the metrics react to

Notebooks in `notebooks/3_understanding/`, tables in `results/tables/3_understanding/` (the attempts to improve in
their subfolder `attempts_to_improve/`).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Crossed experiment | How strongly does each metric react to use, style and subject, when only one of them changes? | 09 | `DL_13_crossed_use_style_subject` | use 0.56 to 0.61, style 0.64 to 0.77, subject up to 0.80; CLIP falls into the subject trap (0.76), SSCD does not (0.53) | `crossed_use_style_subject.csv` |
| The floor | When resemblance improves (CLIP to CSD), do the errors go away? | 10 (part A) | `DL_12_false_positives` | used 1.0 to 2.2, distant 8.8 to 6.6, but same painter not used 0.8 to 1.6 and close painters unchanged | `false_positives_three_levels.csv`, `..._second_reading.csv` |
| Attempts to improve resemblance (our extension) | Do texture, combinations of metrics, or the mapper trained with the painter's unused paintings as wrong answers, find the used paintings better than CSD alone? | 11, 12 | `DL_07_evaluate`, `DL_10_mapper_same_painter` | no | `step3_recall_and_pairs.csv`, `mapper_same_painter.csv` |
| D-TRAK on our test | Does an influence method (gradients, Zheng et al. 2024) tell the used paintings from the same painter's unused ones better than similarity? Decision rule fixed in advance: above 7 of 12 on 5 painters, each above 6 | 13 | `DL_15_dtrak` | pilot (5 painters): 6.34 of 12 [6.20, 6.47] for D-TRAK, against 6.56 for CSD and 6.18 for CLIP; rule not met, the 20 painters are not run | `dtrak_pilot_summary.csv` |
| Membership test (the model itself) | Does the model denoise its own training paintings better than the painter's other paintings? Rule fixed in advance: main score above 8 of 12 | 14 | `DL_16_membership` (version 2) | main score (this model's loss alone): 6.08 of 12, chance; second score (other lot's model minus this model): 12 of 12 for all 20 painters; third score, added after the first run (base Stable Diffusion minus this model): 11.03 of 12 [10.70, 11.35], every painter above 9 | `membership_summary.csv` |
| Prompt without a subject | When the prompt imposes nothing, is resemblance discriminant (visible influence) or not (diffuse influence)? | to write | to come | not run yet (about 1 hour of GPU) | to come |

## Opening: influence inside the model

D-TRAK measures how each training image changed the model instead of comparing images. It is tested on our test in
part 3 (notebook 13, pilot on 5 painters, then the 20 if the rule fixed in advance is met). The 2024 method of the same
authors as the paper (Wang et al., NeurIPS 2024, attribution by unlearning the generated image) is discussed in the
report as an opening; **not run**.

## Limits we check

The check of memorisation by the base model is now with our data (notebook 05b, section 1 above). What it does not
show: a painting may have been seen by Stable Diffusion during its training without being reproduced.

## Kept for the record, not used in the storyline

Everything from the first question (painter level, effect of training, fame, training length, confusion matrices, the
mapper on unseen candidates) is in `archive/` folders: [docs/archive/](archive/), [docs/notes/archive/](notes/archive/),
`results/tables/archive/`, `results/figures/archive/`, `notebooks/archive/`, `src/archive/`.
