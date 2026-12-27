# Notebooks

Grouped by step of the storyline ([docs/experiments.md](../docs/experiments.md)) and numbered in the order of the
storyline. The Kaggle notebooks keep the names under which they were run, with the old numbers (column Kaggle). Run on
Kaggle: *File, Import Notebook*, then *Save Version, Save & Run All*.

Three steps, those of the course instructions. Each notebook is numbered by its step and a
letter:
- `0_reimplementation` (`0a` to `0e`): the paper on its data, first with the authors' code (reproduction, 0c), then reimplemented for 10 artists: their test set remade (0d), then evaluated with our code (0e);
- `1_evaluation_on_our_data`: evaluate the method on our data, with the paper's recipe. `data_prep/` (`1a` to `1f`, no `1d`:
  our paintings, a check on them (against Artchive), the 40 models, their images with the paper's test prompts), then `1g`: the
  paper's method applied as is to them, then on three candidate sets of growing difficulty. The numbers drop; our hypothesis is that the method ranks by visual
  resemblance, and our paintings look alike;
- `2_understanding`: extend, test that hypothesis: what the metrics react to. `a_data_prep/` (`2a`, `2b`: images of our
  own 14 prompts, made to separate style from subject, and their features), then `b_similarity/` (`2c`, `2d`: what the
  similarity metrics react to, and why they miss the used paintings);
- `3_beyond_similarity` (`3a` to `3e`): trying to do better, giving the auditor more each time: choosing the prompt
  (`3a`), access to the weights (`3b`, D-TRAK), then asking the model about the paintings (`3c`, membership test);
  then a ground truth for influence, by removing one painting at a time (`3d`, the models and their images; `3e`,
  influence as the literature defines it, through the model's loss; D-TRAK, similarity, presence and their combination evaluated against it). To be renumbered
  once the order of the report is settled.

Outside the numbering, since it is not an experiment: `public_dataset/`, which packages the data we can share.

The notebooks are commented in French (the report, the poster and the rest of the repository are in English). The tools shared by the analysis notebooks (vocabulary, similarity files, measures, subject status, bootstrap) are explained once in [METHODES.md](METHODES.md).

The notebooks were renumbered several times; the last on 23 December (evening): part 1 follows the paper's recipe
(its test prompts, new notebook 1f), everything about our own 14 prompts moved to part 2. The former training and
generation notebook (run as one notebook on Kaggle) was split into 1e (training) and 2a (generation of our prompts);
the former features notebook became 2b; the check against Artchive moved up to 1c, right after the paintings; part 2
shifted by two letters. On 26 December, 1d to 1f became 1e to 1g, and a new 1d checks the base model, next to the other check on the
data; the copy check (part B of 2e) was archived, then 2e itself (the floor) and the fame check of 2c (former section 11, replaced by 1h), since the report does not cite them. On 27 December, 1d (the base-model check) and 1h (the fame check with the paper's prompts) were archived, as were level 0 of 1g (added, never run), section 11 of 3d (influence seen in the features) and the "visible" ground truth of 3e, since the report does not use them; the letter 1d stays free until the next renumbering. On 24 December, the former 2c (with and without the painter's unused paintings, our 14
prompts) was replaced by the three levels of 1g, with the paper's prompts, and archived; 2d to 2i became 2c to 2e and 3a to 3c.
The Kaggle names and the dated notes in `docs/notes/` keep the numbers of the order
in which the notebooks were written; from 22 to 23 December they were numbered 01 to 16 in the order of the storyline
(commit messages of these days). From one to the other:

| Now | 22–23 December | Kaggle and dated notes |
| --- | --- | --- |
| 0a, 0b, 0c | 01a, 01b, 01c | 02 (`DL_02_reproduce_*`) |
| 0d, 0e (new on 23 December) | none | `DL_02_regenerate`, `DL_02_evaluate_regenerated` |
| 1a | 02 | 03 |
| 1b | 03 | 04 |
| 1c | none (added on 23 December) | 19 |
| 1e (training) and 2a (generation of our 14 prompts): one notebook until 23 December | 04 | 05 |
| 2b | 05 | 06 |
| 1f (new on 23 December) | none | 20 (`DL_20_paper_prompts`) |
| removed (1d from 26 to 27 December: the base-model check; archived on 27 December) | none | 21 (`DL_21_base_model_check`) |
| removed (1h from 26 to 27 December: the fame check with the paper's prompts; archived on 27 December) | none | 22 (`DL_22_prior_knowledge_fame`) |
| 1g (now the paper's method as is, without and with the authors' mapper; our retrained mapper archived on 23 December) | 06 | 08 |
| removed (archived on 24 December: replaced by the three levels of 1g) | 07 | 14 |
| 2c | 08 | 11 |
| 2d | 09 | 13 |
| removed (archived on 26 December: the floor, not cited in the report) | 10 | 12 |
| removed (archived) | 11 | 07 |
| removed (archived) | 12 | 10 |
| 3b | 13 | 15 |
| 3c | 14 | 16 |
| 3a | 15 | 17 |
| 3d (26 December, run 27 December) | none | 23 (`DL_23_leave_one_out` v2) |
| 3e (26 December, run 27 December) | none | 24 (`DL_24_influence_loss` v1) |
| 4a (27 December, run 27 December) | none | 25 (`DL_25_influence_by_construction` v1) |
| 4b (27 December, run 27 December on Colab) | none | 26 (`DL_26_influence_control` v1, pushed, still queued; result from the Colab copy) |
| `public_dataset` (not numbered) | 16 | 18 |

## 0_reimplementation: the paper, on its data

0a and 0b download, without GPU; 0c takes their outputs as inputs and runs the evaluation with the authors' code; 0d retrains the authors' models for 10 artists and regenerates their images; 0e runs the evaluation with our code, on their images then on ours. Each notebook explains how to run it on Kaggle.

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `0a_download_from_hugging_face.ipynb` | Reproduction, part 1: the 3,081 Artchive paintings and the 20,400 generated images, from the authors' Hugging Face mirror (replaces `DL_02_reproduce_data` and `DL_02_reproduce_synth_hf`) | to create | optional: never run in this form; 0c used the old downloads, which produced the same two tar files |
| `0b_download_mapper_and_laion.ipynb` | Reproduction, part 2: the authors' trained mapper and their LAION descriptors, from their server | `DL_02_reproduce_laion` | done |
| `0c_authors_code.ipynb` | **Reproduction**: the authors' scripts (`extract_feat.py`, `eval.py`) on their data, without and with their mapper, next to Table 4. Inputs: the outputs of 0a, 0b | `DL_02_reproduce_eval` | done (22 Dec, version 2): Table 4 reproduced, without and with their mapper |
| `0d_regenerate_10_artists.ipynb` | **Reimplementation of the test set**: for 10 Artchive artists drawn at random, one Custom Diffusion model on their paintings with the paper's settings (125 iterations, no regularization), then 80 images with the authors' 20 test prompts, named as theirs. Inputs: the outputs of 0a and 0c | `DL_02_regenerate` (T4 x2, about 1 h 15) | done |
| `0e_our_code_and_images.ipynb` | **Reimplementation of the evaluation**, for the same 10 artists, with our code (features as in 2b, mapper, ranking, Recall@10, mAP), without and with their mapper: (1) our features against theirs; (2) on their images, our code against theirs (0c); (3) our images against theirs, with a bootstrap over the artists. Inputs: the outputs of 0a, 0b, 0c, 0d | `DL_02_evaluate_regenerated` (T4) | done |

## 1_evaluation_on_our_data: the paper's method evaluated on our data

### data_prep: paintings, models, images of the paper's prompts

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `1a_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | `DL_03_collect_paintings` |
| `1b_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops | `DL_04_select_paintings` |
| `1c_overlap_with_artchive.ipynb` | Check: which of our 480 paintings are also among the 3,133 Artchive works of the paper (SSCD) | `DL_19_artchive_overlap` (v3, CPU) |
| `1e_train_models.ipynb` | Two Custom Diffusion models per painter (40) | `DL_05_*`, run together with 2a as one notebook; split afterwards, not rerun in this form |
| `1f_paper_prompts.ipynb` | The same 40 models with the paper's 20 test prompts (3,200 images, no retraining), then their features and similarities; read by 1g | `DL_20_paper_prompts` (done, 24 December) |

### 1g: the paper's method applied as is

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `1g_paper_method_on_our_data.ipynb` | The paper's method on our data, unchanged: images of our models with the paper's test prompts (1f), Recall@10 and mAP over our 480 paintings, ChatGPT and object prompts separately, the paper's descriptors (CLIP B/32, DINO, ViT, SSCD) plus CSD, without and with the authors' trained mapper (CLIP B/32, DINO, ViT), next to the paper's numbers on Artchive; then, for the 20 models of the 10 impressionists, three candidate sets of growing difficulty (used lot + the other group's 240 paintings; + the 9 other impressionists' 216; the painter's 24), with chance for each. Same code as 0e, which checks it on their data. Our own mapper, retrained on our 20 painters, is archived (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`) | `DL_08_train_mapper` | done (24 December) |

## 2_understanding: what the metrics react to

### a_data_prep: images of our 14 prompts, features

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `2a_generate_our_prompts.ipynb` | Images of the 40 models with our 14 prompts (6 subjects, 8 objects), plus the base model with the painter's name and with no style: 3,472 images | `DL_05_*`, run together with 1e as one notebook; split afterwards, not rerun in this form |
| `2b_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities of these images with the 480 paintings (2c, 2d and 3a to 3c keep the five of the report; CLIP B/16 and the textures were trials) | `DL_06_extract_features` |

### b_similarity: what the similarity metrics react to

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `2c_top12_measure.ipynb` | Four-case table: how many of the 12 most similar of the painter's 24 paintings were used (sections 6 to 9); then two checks used elsewhere in the report: training length (section 10, report 2.2.3) and whether the single most similar painting is a used one (section 11, report 4.1) | `DL_11_top12_measure` | done |
| `2d_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | `DL_13_crossed_use_style_subject` | done |

## 3_beyond_similarity: trying to do better

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `3a_no_subject_prompt.ipynb` | Prompt without a subject (the training prompt): do the metrics find the used paintings when the model is free to reproduce them? Rule fixed in advance: above 8 of 12 | `DL_17_no_subject` | done (23 Dec): rule not met |
| `3b_dtrak.ipynb` | D-TRAK (influence through gradients) on the same test: does it tell the used paintings from the others better than similarity? Pilot on 5 painters | `DL_15_dtrak` | pilot done (22 Dec): rule not met |
| `3c_membership.ipynb` | Membership test: the loss of each model on the painter's 24 paintings, alone and against the painter's other model | `DL_16_membership` | done (22 Dec) |
| `3d_leave_one_out.ipynb` | Leave one out, the models and their images: for Sisley and Rembrandt, 12 models each trained without one painting of lot A, plus 3 full models (training seeds 0, 1, 2); the same 40 images per model, and their features. The influence is measured by 3e. Its former section 11 (influence seen in the features) is archived | `DL_23_leave_one_out` v2 | done (27 December, 3 h 14; 30 of 30 models, 1,200 images) |
| `3e_influence_loss.ipynb` | Influence as the attribution literature defines it, on the 3d models: how much the denoising loss of each generated image rises when one painting is removed (no feature involved), against images of the other painter as control; is the most influential painting the most similar, and does D-TRAK (code of 3b, on the full models) find it? Then four methods against the most influential painting: similarity alone, presence (membership test of 3c) then similarity, D-TRAK alone, presence then D-TRAK. Rules fixed on 26 December, before the 3d results; a second, "visible" ground truth was removed on 27 December (archived) | `DL_24_influence_loss` v1 | done (27 December, 46 min on Kaggle; 34 loss files, 2 D-TRAK, no FAILED; membership check 0.08 / 0.00): Q1 not met (T own minus control -0.039 [-0.161, 0.076]), so Q2 to Q4 are not read; values recorded in `influence_loss_summary.csv` |

## 4_influence_by_construction: a painting made influential by construction

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `4a_influence_by_construction.ipynb` | For Sisley and Rembrandt, one painting of lot A (Sisley `A_00`, Rembrandt `A_01`) copied 4 more times in the lot (16 files), 3 training seeds; is this painting influential by the loss (4.1), and if so do similarity, presence and D-TRAK find it (4.2, 4.3)? Rules fixed on 27 December, before the run | `DL_25_influence_by_construction` v1 | done (27 December, GPU T4 x2; 6 of 6 models, 256 images without FAILED, 5 descriptors ok, 12 loss files and 2 D-TRAK; membership check 0.00 / 0.08, chosen painting kept): 4.1 not met for either painter (mean dL minus mean noise: Rembrandt 0.002 [-0.003, 0.007], Sisley 0.002 [-0.001, 0.004]), so 4.2 and 4.3 are not read; values in `influence_by_construction_summary.csv` |
| `4b_influence_control.ipynb` (and `4b_influence_control_colab.ipynb`) | Positive control: the same painting (copied 5 times), measured like 3.2. No training: the losses of the 4a model with the painting and of the 3d model without it, on the same 128 images (64 of the painter, made by the twin models s1 and s2; 64 of the other painter, as control). Rule 4b.1 fixed before the run: D = mean loss rise on the painter's images minus on the other painter's, interval above 0 | `DL_26_influence_control` v1 (still queued); run on Colab (GPU T4) | done (27 December, Colab, 17 min; 4 loss files, 128 images each, no FAILED): 4b.1 met for both painters (Sisley 0.00078 [0.00068, 0.00088], Rembrandt 0.00093 [0.00078, 0.00108]); values in `control_summary.csv` |
| `read_42_43.py` | Rules 4.2 and 4.3 of 4a, with the code of its section 12.2, gated by 4b.1 (met) instead of 4.1 (not met), on all 32 images per painter rather than those labelled by the 4a measure | none (local, seconds) | done (27 December): 4.2 supported (5 of 5 without subject, 4 of 5 with the genre prompt), 4.3 not (0 of 5: the painting is already ranked about first among 24); values in `influence_by_construction_42_43.csv` |
| `4c_presence_among_impressionists_colab.ipynb` and `read_4c.py` | Does presence help when the painting made influential (Sisley A_00, copied 5 times) is mixed among the 240 paintings of the 10 impressionists? Membership test of 3c on the 240 with the 4a model (top 12 kept), then the similarity rank of A_00 among the 12 kept versus among the 240, on the 32 images of that model. Rule fixed before the run: presence helps if the median rank drops by at least 1 for at least 3 of 5 descriptors, per prompt | none; run on Colab (GPU T4), reading local | done (27 December, Colab, 15 min; 2 loss files of 240, no FAILED): met (4 of 5 without subject, 3 of 5 with the genre prompt; ViT and SSCD already at rank 1). Kept: 10 of Sisley's lot A including A_00, 0 of lot B, 2 other painters; control on Sisley's 24: lot B share 0.083. Values in `presence_among_impressionists.csv` |

## public_dataset: the published data (not numbered)

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `public_dataset.ipynb` | Copies the data that can be shared (paintings in the public domain, WikiArt references, descriptors, similarities, membership losses) to make the Kaggle dataset `data-attribution-customized-text-to-image` | `DL_18_public_dataset` | done (23 Dec): dataset private |

## archive (moved out of the repository)

The floor (`archive/2e_false_positives_floor.ipynb`, with its three tables in `results/tables/archive/`) and the copy check (`archive/1d_reproduced_by_base_model_copy_check.ipynb`), both archived on 26 December. On 27 December: the base-model check (`archive/1d_base_model_lot_share.ipynb`) and the fame check (`archive/1h_prior_knowledge_fame.ipynb`), with their tables; the full versions of 1g with level 0 (`archive/1g_with_level0_never_run.ipynb`), of 3d with its features analysis (`archive/3d_leave_one_out_with_features_analysis.ipynb`) and of 3e with the visible ground truth (`archive/3e_influence_loss_with_visible_ground_truth.ipynb`); their tables in `results/tables/` of the archive. The paper's mapper retrained on our painters (`attempts_to_improve/08_mapper_trained_on_our_painters.ipynb`), the
texture and pairs (`11_…`) and the mapper trained on the same painter's lots (`12_…`) are in
`../archives_data-attribution-style/notebooks/attempts_to_improve/`. Feasibility tests, download probes, figures of the first question and the first single-file reproduction
(`01_reproduce_authors_code.ipynb`) are in `../archives_data-attribution-style/notebooks/archive/`, next to the
repository.
