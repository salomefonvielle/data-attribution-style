# Notebooks

Run on Kaggle (import with *File, Import Notebook*; long runs with *Save Version, Save & Run All*).
Which experiment each notebook serves, with its results: [docs/experiments.md](../docs/experiments.md).

| Notebook | Goal | Storyline | Kaggle | Status |
| --- | --- | --- | --- | --- |
| `03_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | data | `DL_03_collect_paintings` | done (21 Dec) |
| `04_select_paintings.ipynb` | Colour paintings only, two lots of 12, 512 × 512 crops, present and absent subjects | data | `DL_04_select_paintings` | done (21 Dec) |
| `05_train_and_generate.ipynb` | Two Custom Diffusion models per painter, all generated images | data | `DL_05_*` | done (21 Dec): 3,808 images |
| `06_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities | data | `DL_06_extract_features` | done (21 Dec) |
| `02_reproduce_artchive.ipynb` | The authors' evaluation on their data. Run in parts: `MODE = 'data'`, `'synth_hf'` (downloads the generated images from Hugging Face), then `'eval'` | step 1 | `DL_02_reproduce_data`, `DL_02_reproduce_laion`, `DL_02_reproduce_synth_hf`, `DL_02_reproduce_eval` | evaluation running (22 Dec) |
| `11_top12_measure.ipynb` | Four-case table: share of the used lot among the 12 most similar of the painter's 24 paintings | step 1 | `DL_11_top12_measure` | done (22 Dec) |
| `12_false_positives.ipynb` | Part A: provenance of the 12 most similar among the 480 (the floor). Part B: paintings the base model reproduces with the painter's name | steps 1, 2, limits | `DL_12_false_positives` | done (22 Dec) |
| `13_crossed_use_style_subject.ipynb` | Crossed experiment: how strongly each metric reacts to use, style and subject | step 2 | `DL_13_crossed_use_style_subject` | done (22 Dec) |
| `07_evaluate.ipynb` | Texture and pairs of metrics (table `step3_recall_and_pairs.csv`); also writes the tables of the first question, now archived | step 2, attempts | `DL_07_evaluate` | done (21 Dec) |
| `08_train_mapper.ipynb` | The paper's mapper, reimplemented | step 2, attempts | `DL_08_train_mapper` | done (21 Dec) |
| `10_mapper_same_painter.ipynb` | The mapper with the painter's other lot as wrong answers | step 2, attempts | `DL_10_mapper_same_painter` | done (21 Dec) |

`archive/`: feasibility tests of 18 and 19 December, download probes of 21 December, and notebook 09 (figures of the
first question).
