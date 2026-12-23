# Notebooks

Grouped by step of the storyline ([docs/experiments.md](../docs/experiments.md)) and numbered in the order of the
storyline. The Kaggle notebooks keep the names under which they were run, with the old numbers (column Kaggle). Run on
Kaggle: *File, Import Notebook*, then *Save Version, Save & Run All*.

Until 22 December the notebooks were numbered in the order in which they were written. The dated notes in
`docs/notes/` and the notebooks in `archive/` keep these old numbers, and so do the Kaggle names. Old to new: 02 → 01,
03 → 02, 04 → 03, 05 → 04, 06 → 05, 08 → 06, 14 → 07, 11 → 08, 13 → 09, 12 → 10, 07 → 11, 10 → 12, 15 → 13.

## 0_reproduction: the paper, with the authors' code

Overview, in French for now: [0_reproduction/README.md](0_reproduction/README.md).

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `01a_download_from_hugging_face.ipynb` | Reproduction, part 1: the 3,081 Artchive paintings and the 20,400 generated images, from the authors' Hugging Face mirror (replaces `DL_02_reproduce_data` and `DL_02_reproduce_synth_hf`) | to create | **to rerun**: written on 22 Dec, not run yet |
| `01b_download_mapper_and_laion.ipynb` | Reproduction, part 2: the authors' trained mapper and their LAION descriptors, from their server | `DL_02_reproduce_laion` | done |
| `01c_evaluate.ipynb` | **Reproduction**, part 3: the authors' scripts (`extract_feat.py`, `eval.py`) on their data, without and with their mapper, next to Table 4. Inputs: the outputs of 01a, 01b | `DL_02_reproduce_eval` | done (22 Dec, version 2): Table 4 reproduced |

## 1_our_data: paintings, models, features

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `02_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | `DL_03_collect_paintings` |
| `03_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops | `DL_04_select_paintings` |
| `04_train_and_generate.ipynb` | Two Custom Diffusion models per painter, 3,808 generated images | `DL_05_*` |
| `05_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities | `DL_06_extract_features` |
| `05b_check_base_model_copies.ipynb` | Check (in French for now): does Stable Diffusion, given only the painter's name, already reproduce some of our paintings? None is a copy | same computation as part B of `DL_12_false_positives`, not run in this form |

## 2_what_the_paper_sees: the paper's method on our data, and what its test misses

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `06_reimplement_mapper.ipynb` | **Reimplementation**: the paper's method (the learned mapper), rewritten with our code and trained on our 20 painters | `DL_08_train_mapper` | done |
| `07_benchmark_gap.ipynb` | How much the paper's test overestimates the metrics: Recall@10 and mAP with and without the same painter's unused paintings among the candidates | `DL_14_benchmark_gap` | done (22 Dec) |
| `08_top12_measure.ipynb` | Four-case table: how many of the 12 most similar of the painter's 24 paintings were used | `DL_11_top12_measure` | done |

## 3_understanding: what the metrics react to

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `09_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | `DL_13_crossed_use_style_subject` | done |
| `10_false_positives_floor.ipynb` | Part A: provenance of the 12 most similar among the 480 (the floor). Part B: paintings the base model reproduces (limits) | `DL_12_false_positives` | done |
| `attempts_to_improve/11_texture_and_pairs.ipynb` | Our extension: texture and pairs of metrics (also writes the tables of the first question, archived) | `DL_07_evaluate` | done |
| `attempts_to_improve/12_mapper_same_painter.ipynb` | Our extension: the mapper with the painter's other lot as wrong answers | `DL_10_mapper_same_painter` | done |
| `13_dtrak.ipynb` | D-TRAK (influence through gradients) on the same test: does it tell the used paintings from the others better than similarity? Pilot on 5 painters | `DL_15_dtrak` | pilot done (22 Dec): rule not met |
| `14_membership.ipynb` | Membership test: the loss of each model on the painter's 24 paintings, alone and against the painter's other model | `DL_16_membership` | done (22 Dec) |
| `15_no_subject_prompt.ipynb` | Prompt without a subject (the training prompt): do the metrics find the used paintings when the model is free to reproduce them? Rule fixed in advance: above 8 of 12 | `DL_17_no_subject` | running (23 Dec) |

## archive

Feasibility tests (18 and 19 Dec), download probes (21 Dec), `09_tables_and_figures.ipynb` (figures of the first question, old
numbering).

`01_reproduce_authors_code.ipynb`: the reproduction as it ran on Kaggle on 22 December, its four parts in one
file (chosen by the last line, `main('...')`); split since into `0_reproduction/01a` to `01c`, with the paintings now taken from Hugging Face instead of Google Drive.
