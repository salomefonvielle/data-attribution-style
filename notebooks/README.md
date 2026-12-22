# Notebooks

Run on Kaggle (import with *File, Import Notebook*; long runs with *Save Version, Save & Run All*).

| Notebook | Goal | Protocol | Status |
| --- | --- | --- | --- |
| `02_reproduce_artchive.ipynb` | The authors' evaluation on their data; a second evaluation among the Artchive paintings only | step 1 | blocked on 21 Dec: the authors' server does not answer, Drive refused the generated images; the paintings are downloaded; the evaluation has not run |
| `03_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | data | done (21 Dec) |
| `04_select_paintings.ipynb` | Paintings in colour only, lots A and B of 12, 512 × 512 crops, present and absent subjects | data | done (21 Dec) |
| `05_train_and_generate.ipynb` | Custom Diffusion models A and B, all generated images, one worker per GPU | data | done (21 Dec): 3,808 images in three Kaggle notebooks |
| `06_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities, with a first look | steps 2, 3 | done (21 Dec) |
| `07_evaluate.ipynb` | Measures with bootstrap intervals; the five pairs in two stages and as a weighted sum | steps 2, 3 | done (21 Dec), results in `docs/notes/results_2026-12-21.md` |
| `08_train_mapper.ipynb` | The paper's mapper, reimplemented; tested on a left-out painter (480 candidates) and on candidates never seen (5 folds of 4 painters) | step 3 | done (21 Dec) in two Kaggle notebooks; the first test was stopped after the single descriptors |
| `10_mapper_same_painter.ipynb` | The mapper with the painter's other lot as wrong answers; criterion fixed in advance | step 3 | done (21 Dec): criterion not met, see `docs/status.md` 3d |
| `11_top12_measure.ipynb` | Simpler reading of the source level: share of the used lot among the 12 most similar of the painter's 24 paintings | step 1 | done (22 Dec): CSD 0.539, chance 0.5 |
| `12_false_positives.ipynb` | Top 12 among the 480: used / same painter not used / close / distant painters; paintings the base model reproduces with the painter's name (SSCD) | reframed question | done (22 Dec), Kaggle `DL_12_false_positives`, CPU |
| `13_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject (cells used / same painter / other painters × same / other subject) | step 2 | done (22 Dec), Kaggle `DL_13_crossed_use_style_subject`, CPU: style 0.64-0.78, subject up to 0.81, use 0.51-0.61 |
| `09_tables_and_figures.ipynb` | Gathers the tables and draws the figures with `src/make_figures.py` | all | done (21 Dec) |

`archive/`: the feasibility tests of 18 and 19 December, and the two-minute probe of the download speeds of 21 December,
kept for the record (reports in `docs/notes/`).
