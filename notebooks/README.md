# Notebooks

Run on Kaggle (import with *File, Import Notebook*; long runs with *Save Version, Save & Run All*).

| Notebook | Goal | Protocol | Status |
| --- | --- | --- | --- |
| `02_reproduce_artchive.ipynb` | The authors' evaluation on their data | step 1 | to do |
| `03_collect_paintings.ipynb` | 60 WikiArt works per painter, drawn at random | data | done (21 Dec) |
| `04_select_paintings.ipynb` | Paintings in colour only, lots A and B of 12, 512 × 512 crops, present and absent subjects | data | done (21 Dec) |
| `05_train_and_generate.ipynb` | Custom Diffusion models A and B, all generated images, one worker per GPU | data | done (21 Dec): 3,808 images in three Kaggle notebooks |
| `06_extract_features.ipynb` | CLIP, DINO, ViT, CSD, SSCD, texture: features and similarities, with a first look | steps 2, 3 | done (21 Dec) |
| `07_evaluate.ipynb` | Measures with bootstrap intervals; the five pairs in two stages and as a weighted sum | steps 2, 3 | done (21 Dec), results in `docs/notes/results_2026-12-21.md` |
| `08_train_mapper.ipynb` | The paper's mapper, reimplemented; trained on 19 painters, tested on the 20th | step 3 | written and launched (21 Dec) |

`archive/`: the feasibility tests of 18 and 19 December, kept for the record (reports in `docs/notes/`).
