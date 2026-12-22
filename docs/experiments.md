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

## Shared data (done, 21 December)

Notebooks in `notebooks/0_data/`.

| What | Notebooks | Kaggle |
| --- | --- | --- |
| 20 painters × 24 WikiArt paintings, two lots of 12, 512 × 512 | 03, 04 | `DL_03_collect_paintings`, `DL_04_select_paintings` |
| 40 Custom Diffusion models (two per painter), 3,808 generated images, 14 prompts (6 subjects, 8 objects), painter named by an invented word | 05 | `DL_05_*` |
| Features: CLIP B/32 and B/16, DINO, ViT, CSD, SSCD, texture | 06 | `DL_06_extract_features` |

## Step 1. What the paper sees, and what it misses

Notebooks in `notebooks/1_what_the_paper_sees/`, tables in `results/tables/1_what_the_paper_sees/`.

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Reproduction on the authors' data (Artchive) | Do we find the paper's numbers (CLIP, ChatGPT prompts, Recall@10 0.234, Table 4)? | 02 | `DL_02_reproduce_synth_hf` (images downloaded), `DL_02_reproduce_eval` (evaluation) | running on GPU (22 Dec) | to come |
| How much the paper's test overestimates the metrics | Same models and images, candidates as in the paper (used + 19 other painters, 468) or ours (+ the 12 unused paintings of the same painter, 480): how much do Recall@10 and mAP drop? | 14 | `DL_14_benchmark_gap` | Recall@10 drops by 21 % for CSD (0.198 to 0.156), 15 % for CLIP B/32 (0.085 to 0.073), 9 % for SSCD; all drops above zero | `benchmark_gap.csv` |
| Four-case table within the painter's 24 paintings | Among the 12 most similar of his 24 paintings, how many were used? Chance: 6 of 12 | 11 | `DL_11_top12_measure` | CSD 6.5, SSCD 6.5, DINO 6.4, ViT 6.2, CLIP 6.1 | `top12_used_lot.csv` |

Recall@10 (share of the 12 used paintings found in the top 10) is kept only to compare with the paper.

## Step 2. Understanding what the metrics react to

Notebooks in `notebooks/2_understanding/`, tables in `results/tables/2_understanding/` (the attempts to improve in
their subfolder `attempts_to_improve/`).

| Experiment | Question | Notebook | Kaggle | Result | Table |
| --- | --- | --- | --- | --- | --- |
| Crossed experiment | How strongly does each metric react to use, style and subject, when only one of them changes? | 13 | `DL_13_crossed_use_style_subject` | use 0.56 to 0.61, style 0.64 to 0.77, subject up to 0.80; CLIP falls into the subject trap (0.76), SSCD does not (0.53) | `crossed_use_style_subject.csv` |
| The floor | When resemblance improves (CLIP to CSD), do the errors go away? | 12 (part A) | `DL_12_false_positives` | used 1.0 to 2.2, distant 8.8 to 6.6, but same painter not used 0.8 to 1.6 and close painters unchanged | `false_positives_three_levels.csv`, `..._second_reading.csv` |
| Attempts to improve resemblance | Do texture, combinations of metrics or the paper's mapper find the used paintings better than CSD alone? | 07, 08, 10 | `DL_07_evaluate`, `DL_08_train_mapper`, `DL_10_mapper_same_painter` | no; the mapper finds the painter, not the paintings | `step3_recall_and_pairs.csv`, `mapper.csv`, `mapper_same_painter.csv` |
| Prompt without a subject | When the prompt imposes nothing, is resemblance discriminant (visible influence) or not (diffuse influence)? | to write | to come | not run yet (about 1 hour of GPU) | to come |

## Step 3. Influence inside the model (opening only)

D-TRAK, and the 2024 method of the same authors (Wang et al., NeurIPS 2024, attribution by unlearning the generated
image), measure how each training image changed the model instead of comparing images. Discussed in the report as an
opening; **not run**.

## Limits we check

Notebook `notebooks/2_understanding/12_false_positives.ipynb` (part B), tables in `results/tables/limits/`.

| Check | Notebook | Result | Table |
| --- | --- | --- | --- |
| Does Stable Diffusion already reproduce our paintings with the painter's name? | 12 (part B) | no painting reproduced (highest SSCD 0.32); removing the 23 closest changes nothing | `reproduced_paintings_flagged.csv`, `used_before_not_used_without_reproduced.csv` |

## Kept for the record, not used in the storyline

Everything from the first question (painter level, effect of training, fame, training length, confusion matrices, the
mapper on unseen candidates) is in `archive/` folders: [docs/archive/](archive/), [docs/notes/archive/](notes/archive/),
`results/tables/archive/`, `results/figures/archive/`, `notebooks/archive/`, `src/archive/`.
