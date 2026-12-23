# Notebooks

Grouped by step of the storyline ([docs/experiments.md](../docs/experiments.md)) and numbered in the order of the
storyline. The Kaggle notebooks keep the names under which they were run, with the old numbers (column Kaggle). Run on
Kaggle: *File, Import Notebook*, then *Save Version, Save & Run All*.

Each notebook is numbered by its step and a letter: `0a` to `0c` for the reproduction, `1a` to `1d` for our data,
`2a` to `2c` for what the paper sees, `3a` to `3g` for understanding, `4a` for the published data.

The notebooks were renumbered twice. The Kaggle names and the dated notes in `docs/notes/` keep the numbers of the order
in which the notebooks were written; from 22 to 23 December they were numbered 01 to 16 in the order of the storyline
(commit messages of these days). From one to the other:

| Now | 22–23 December | Kaggle and dated notes |
| --- | --- | --- |
| 0a, 0b, 0c | 01a, 01b, 01c | 02 (`DL_02_reproduce_*`) |
| 1a | 02 | 03 |
| 1b | 03 | 04 |
| 1c | 04 | 05 |
| 1d | 05 | 06 |
| removed | 05b | part B of 12 (the same computation, now only in 3b) |
| 2a | 06 | 08 |
| 2b | 07 | 14 |
| 2c | 08 | 11 |
| 3a | 09 | 13 |
| 3b | 10 | 12 |
| 3c | 11 | 07 |
| 3d | 12 | 10 |
| 3e | 13 | 15 |
| 3f | 14 | 16 |
| 3g | 15 | 17 |
| 4a | 16 | 18 |

## 0_reproduction: the paper, with the authors' code

Overview, in French for now: [0_reproduction/README.md](0_reproduction/README.md).

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `0a_download_from_hugging_face.ipynb` | Reproduction, part 1: the 3,081 Artchive paintings and the 20,400 generated images, from the authors' Hugging Face mirror (replaces `DL_02_reproduce_data` and `DL_02_reproduce_synth_hf`) | to create | **to rerun**: written on 22 Dec, not run yet |
| `0b_download_mapper_and_laion.ipynb` | Reproduction, part 2: the authors' trained mapper and their LAION descriptors, from their server | `DL_02_reproduce_laion` | done |
| `0c_evaluate.ipynb` | **Reproduction**, part 3: the authors' scripts (`extract_feat.py`, `eval.py`) on their data, without and with their mapper, next to Table 4. Inputs: the outputs of 0a, 0b | `DL_02_reproduce_eval` | done (22 Dec, version 2): Table 4 reproduced |

## 1_our_data: paintings, models, features

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `1a_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | `DL_03_collect_paintings` |
| `1b_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops | `DL_04_select_paintings` |
| `1c_train_and_generate.ipynb` | Two Custom Diffusion models per painter, 3,808 generated images | `DL_05_*` |
| `1d_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities | `DL_06_extract_features` |

## 2_what_the_paper_sees: the paper's method on our data, and what its test misses

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `2a_reimplement_mapper.ipynb` | **Reimplementation**: the paper's method (the learned mapper), rewritten with our code and trained on our 20 painters | `DL_08_train_mapper` | done |
| `2b_benchmark_gap.ipynb` | How much the paper's test overestimates the metrics: Recall@10 and mAP with and without the same painter's unused paintings among the candidates | `DL_14_benchmark_gap` | done (22 Dec) |
| `2c_top12_measure.ipynb` | Four-case table: how many of the 12 most similar of the painter's 24 paintings were used | `DL_11_top12_measure` | done |

## 3_understanding: what the metrics react to

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `3a_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | `DL_13_crossed_use_style_subject` | done |
| `3b_false_positives_floor.ipynb` | Part A: provenance of the 12 most similar among the 480 (the floor). Part B: paintings the base model reproduces (limits) | `DL_12_false_positives` | done |
| `attempts_to_improve/3c_texture_and_pairs.ipynb` | Our extension: texture and pairs of metrics (also writes the tables of the first question, archived) | `DL_07_evaluate` | done |
| `attempts_to_improve/3d_mapper_same_painter.ipynb` | Our extension: the mapper with the painter's other lot as wrong answers | `DL_10_mapper_same_painter` | done |
| `3e_dtrak.ipynb` | D-TRAK (influence through gradients) on the same test: does it tell the used paintings from the others better than similarity? Pilot on 5 painters | `DL_15_dtrak` | pilot done (22 Dec): rule not met |
| `3f_membership.ipynb` | Membership test: the loss of each model on the painter's 24 paintings, alone and against the painter's other model | `DL_16_membership` | done (22 Dec) |
| `3g_no_subject_prompt.ipynb` | Prompt without a subject (the training prompt): do the metrics find the used paintings when the model is free to reproduce them? Rule fixed in advance: above 8 of 12 | `DL_17_no_subject` | done (23 Dec): rule not met |

## 4_public_dataset: the published data

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `4a_public_dataset.ipynb` | Copies the data that can be shared (paintings in the public domain, WikiArt references, descriptors, similarities, membership losses) to make the Kaggle dataset `data-attribution-customized-text-to-image` | `DL_18_public_dataset` | done (23 Dec): dataset private |

## archive (moved out of the repository)

Feasibility tests, download probes, figures of the first question and the first single-file reproduction
(`01_reproduce_authors_code.ipynb`) are in `../archives_data-attribution-style/notebooks/archive/`, next to the
repository.
