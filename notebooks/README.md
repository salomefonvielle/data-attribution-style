# Notebooks

Grouped by step of the storyline ([docs/experiments.md](../docs/experiments.md)). Numbers are kept from the order in
which they were written, so that they match the Kaggle names. Run on Kaggle: *File, Import Notebook*, then
*Save Version, Save & Run All*.

## 0_data: paintings, models, features

| Notebook | What it does | Kaggle |
| --- | --- | --- |
| `03_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | `DL_03_collect_paintings` |
| `04_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops | `DL_04_select_paintings` |
| `05_train_and_generate.ipynb` | Two Custom Diffusion models per painter, 3,808 generated images | `DL_05_*` |
| `06_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities | `DL_06_extract_features` |

## 1_what_the_paper_sees

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `02_reproduce_artchive.ipynb` | The authors' evaluation on their data. Run in parts with `MODE`: `'data'`, `'synth_hf'` (generated images from Hugging Face), then `'eval'` | `DL_02_reproduce_data`, `_laion`, `_synth_hf`, `_eval` | evaluation running (22 Dec) |
| `11_top12_measure.ipynb` | Four-case table: how many of the 12 most similar of the painter's 24 paintings were used | `DL_11_top12_measure` | done |
| `14_benchmark_gap.ipynb` | How much the paper's test overestimates the metrics: Recall@10 and mAP with and without the same painter's unused paintings among the candidates | `DL_14_benchmark_gap` | done (22 Dec) |

## 2_understanding

| Notebook | What it does | Kaggle | Status |
| --- | --- | --- | --- |
| `13_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | `DL_13_crossed_use_style_subject` | done |
| `12_false_positives.ipynb` | Part A: provenance of the 12 most similar among the 480 (the floor). Part B: paintings the base model reproduces (limits) | `DL_12_false_positives` | done |
| `15_dtrak.ipynb` | D-TRAK (influence through gradients) on the same test: does it tell the used paintings from the others better than similarity? Pilot on 5 painters | `DL_15_dtrak` | pilot to run (22 Dec) |
| `attempts_to_improve/07_evaluate.ipynb` | Texture and pairs of metrics (also writes the tables of the first question, archived) | `DL_07_evaluate` | done |
| `attempts_to_improve/08_train_mapper.ipynb` | The paper's mapper, reimplemented | `DL_08_train_mapper` | done |
| `attempts_to_improve/10_mapper_same_painter.ipynb` | The mapper with the painter's other lot as wrong answers | `DL_10_mapper_same_painter` | done |

## archive

Feasibility tests (18 and 19 Dec), download probes (21 Dec), notebook 09 (figures of the first question).
