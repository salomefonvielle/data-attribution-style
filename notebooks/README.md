# Notebooks

Grouped by step of the storyline ([docs/experiments.md](../docs/experiments.md)) and numbered in the order of the
storyline. The Kaggle notebooks keep the names under which they were run, with the old numbers (column Kaggle). Run on
Kaggle: *File, Import Notebook*, then *Save Version, Save & Run All*.

Three steps, those of the course instructions. Each notebook is numbered by its step and a
letter:
- `0_reimplementation` (`0a` to `0e`): the paper on its data, first with the authors' code (reproduction, 0c), then reimplemented for 10 artists: their test set remade (0d), then evaluated with our code (0e);
- `1_evaluation_on_our_data`: evaluate the method on our data, with the paper's recipe. `data_prep/` (`1a` to `1e`:
  our paintings, a check against Artchive, the 40 models, their images with the paper's test prompts), then `1f`: the
  paper's method applied as is to them. The numbers drop; our hypothesis is that the method ranks by visual
  resemblance, and our paintings look alike;
- `2_understanding`: extend, test that hypothesis: what the metrics react to. `data_prep/` (`2a`, `2b`: images of our
  own 14 prompts, made to separate style from subject, and their features), then `2c` to `2i`.

Outside the numbering, since it is not an experiment: `public_dataset/`, which packages the data we can share.

The tools shared by the analysis notebooks (vocabulary, similarity files, measures, subject status, bootstrap) are explained once, in French for now, in [METHODES.md](METHODES.md).

The notebooks were renumbered several times; the last on 23 December (evening): part 1 follows the paper's recipe
(its test prompts, new notebook 1e), everything about our own 14 prompts moved to part 2. The former training and
generation notebook (run as one notebook on Kaggle) was split into 1d (training) and 2a (generation of our prompts);
the former features notebook became 2b; the check against Artchive moved up to 1c, right after the paintings; part 2
shifted by two letters. The Kaggle names and the dated notes in `docs/notes/` keep the numbers of the order
in which the notebooks were written; from 22 to 23 December they were numbered 01 to 16 in the order of the storyline
(commit messages of these days). From one to the other:

| Now | 22–23 December | Kaggle and dated notes |
| --- | --- | --- |
| 0a, 0b, 0c | 01a, 01b, 01c | 02 (`DL_02_reproduce_*`) |
| 0d, 0e (new on 23 December) | none | to create |
| 1a | 02 | 03 |
| 1b | 03 | 04 |
| 1c | none (added on 23 December) | 19 |
| 1d (training) and 2a (generation of our 14 prompts): one notebook until 23 December | 04 | 05 |
| 2b | 05 | 06 |
| 1e (new on 23 December) | none | to create (`DL_20_paper_prompts`) |
| removed | 05b | part B of 12 (the same computation, now only in 2f) |
| 1f (now the paper's method as is, without and with the authors' mapper; our retrained mapper archived on 23 December) | 06 | 08 |
| 2c | 07 | 14 |
| 2d | 08 | 11 |
| 2e | 09 | 13 |
| 2f | 10 | 12 |
| removed (archived) | 11 | 07 |
| removed (archived) | 12 | 10 |
| 2g | 13 | 15 |
| 2h | 14 | 16 |
| 2i | 15 | 17 |
| `public_dataset` (not numbered) | 16 | 18 |

## 0_reimplementation: the paper, on its data

0a and 0b download, without GPU; 0c takes their outputs as inputs and runs the evaluation with the authors' code; 0d retrains the authors' models for 10 artists and regenerates their images; 0e runs the evaluation with our code, on their images then on ours. Each notebook explains how to run it on Kaggle.

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `0a_download_from_hugging_face.ipynb` | Reproduction, part 1: the 3,081 Artchive paintings and the 20,400 generated images, from the authors' Hugging Face mirror (replaces `DL_02_reproduce_data` and `DL_02_reproduce_synth_hf`) | to create | optional: never run in this form; 0c used the old downloads, which produced the same two tar files |
| `0b_download_mapper_and_laion.ipynb` | Reproduction, part 2: the authors' trained mapper and their LAION descriptors, from their server | `DL_02_reproduce_laion` | done |
| `0c_authors_code.ipynb` | **Reproduction**: the authors' scripts (`extract_feat.py`, `eval.py`) on their data, without and with their mapper, next to Table 4. Inputs: the outputs of 0a, 0b | `DL_02_reproduce_eval` | done (22 Dec, version 2): Table 4 reproduced, without and with their mapper |
| `0d_regenerate_10_artists.ipynb` | **Reimplementation of the test set**: for 10 Artchive artists drawn at random, one Custom Diffusion model on their paintings with the paper's settings (125 iterations, no regularization), then 80 images with the authors' 20 test prompts, named as theirs. Inputs: the outputs of 0a and 0c | to create (proposed `DL_02_regenerate`, T4 x2, about 1 h 15) | **to run**; syntax checked only |
| `0e_our_code_and_images.ipynb` | **Reimplementation of the evaluation**, for the same 10 artists, with our code (features as in 2b, mapper, ranking, Recall@10, mAP), without and with their mapper: (1) our features against theirs; (2) on their images, our code against theirs (0c); (3) our images against theirs, with a bootstrap over the artists. Inputs: the outputs of 0a, 0b, 0c, 0d | to create (proposed `DL_02_evaluate_regenerated`, T4) | **to run** after 0d; tested on synthetic data |

## 1_evaluation_on_our_data: the paper's method evaluated on our data

### data_prep: paintings, models, images of the paper's prompts

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `1a_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | `DL_03_collect_paintings` |
| `1b_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops | `DL_04_select_paintings` |
| `1c_overlap_with_artchive.ipynb` | Check: which of our 480 paintings are also among the 3,133 Artchive works of the paper (SSCD) | `DL_19_artchive_overlap` (v3, CPU) |
| `1d_train_models.ipynb` | Two Custom Diffusion models per painter (40) | `DL_05_*`, run together with 2a as one notebook; split afterwards, not rerun in this form |
| `1e_paper_prompts.ipynb` | The same 40 models with the paper's 20 test prompts (3,200 images, no retraining), then their features and similarities; read by 1f | `DL_20_paper_prompts` (**to create and run**, T4 x2, about 4 h) |

### 1f: the paper's method applied as is

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `1f_paper_method_on_our_data.ipynb` | The paper's method on our data, unchanged: images of our models with the paper's test prompts (1e), Recall@10 and mAP over our 480 paintings, ChatGPT and object prompts separately, the paper's descriptors (CLIP B/32, DINO, ViT, SSCD) plus CSD, without and with the authors' trained mapper (CLIP B/32, DINO, ViT), next to the paper's numbers on Artchive. Same code as 0e, which checks it on their data. Our own mapper, retrained on our 20 painters, is archived (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`) | `DL_08_train_mapper` | **to run** after 1e (inputs: the outputs of `DL_20_paper_prompts`, `DL_02_reproduce_laion`, `DL_02_reproduce_eval`; no GPU); tested on synthetic data only |

## 2_understanding: what the metrics react to

### data_prep: images of our 14 prompts, features

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `2a_generate_our_prompts.ipynb` | Images of the 40 models with our 14 prompts (6 subjects, 8 objects), plus the base model with the painter's name and with no style: 3,472 images | `DL_05_*`, run together with 1d as one notebook; split afterwards, not rerun in this form |
| `2b_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities of these images with the 480 paintings | `DL_06_extract_features` |

### Analyses

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `2c_benchmark_gap.ipynb` | First test of the hypothesis: Recall@10 and mAP with and without the same painter's unused paintings among the candidates | `DL_14_benchmark_gap` | done (22 Dec) |
| `2d_top12_measure.ipynb` | Four-case table: how many of the 12 most similar of the painter's 24 paintings were used | `DL_11_top12_measure` | done |
| `2e_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | `DL_13_crossed_use_style_subject` | done |
| `2f_false_positives_floor.ipynb` | Part A: provenance of the 12 most similar among the 480 (the floor). Part B: paintings the base model reproduces (limits) | `DL_12_false_positives` | done |
| `2g_dtrak.ipynb` | D-TRAK (influence through gradients) on the same test: does it tell the used paintings from the others better than similarity? Pilot on 5 painters | `DL_15_dtrak` | pilot done (22 Dec): rule not met |
| `2h_membership.ipynb` | Membership test: the loss of each model on the painter's 24 paintings, alone and against the painter's other model | `DL_16_membership` | done (22 Dec) |
| `2i_no_subject_prompt.ipynb` | Prompt without a subject (the training prompt): do the metrics find the used paintings when the model is free to reproduce them? Rule fixed in advance: above 8 of 12 | `DL_17_no_subject` | done (23 Dec): rule not met |

## public_dataset: the published data (not numbered)

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `public_dataset.ipynb` | Copies the data that can be shared (paintings in the public domain, WikiArt references, descriptors, similarities, membership losses) to make the Kaggle dataset `data-attribution-customized-text-to-image` | `DL_18_public_dataset` | done (23 Dec): dataset private |

## archive (moved out of the repository)

The paper's mapper retrained on our painters (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`), the
texture and pairs (`11_…`) and the mapper trained on the same painter's lots (`12_…`) are in
`../archives_data-attribution-style/notebooks/attempts_to_improve/`. Feasibility tests, download probes, figures of the first question and the first single-file reproduction
(`01_reproduce_authors_code.ipynb`) are in `../archives_data-attribution-style/notebooks/archive/`, next to the
repository.
