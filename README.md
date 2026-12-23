# Data Attribution for Style-Customized Diffusion Models

When a diffusion model has been customized on a painter, can similarity-based attribution find
the paintings it was trained on, among other paintings by the same painter and by close painters?

Deep Learning course project (Vincent Lepetit, MVA 2026-2027),
by Salomé Fonvielle and Téodora Gospodaru.

| Deliverable | Where |
| --- | --- |
| Report | [deliverables/report/](deliverables/report/) |
| Poster | [deliverables/poster/](deliverables/poster/) |
| Video | link to come |

## Research question

Our starting point is Wang et al., *Evaluating Data Attribution for Text-to-Image Models*
(ICCV 2023, [arXiv](https://arxiv.org/abs/2306.09345),
[code](https://github.com/PeterWang512/GenDataAttribution)). The paper customizes Stable Diffusion
on an object or on a painter, then tries to retrieve the training images from the generated ones.
Its scores are much lower for painters, and it looks for the training paintings among random web images only.

**Our question.** The paper asks which works **were used** to train the model, but its metrics measure which works
**look like** the generated image. In its benchmark the two coincide: the only other candidates are random web images.
We separate them with two models per painter, each trained on a different half of his 24 paintings.

| Step | Content |
| --- | --- |
| 1. What the paper sees | Reproduction on the authors' data; on ours, how many of the most similar paintings were actually used |
| 2. Understanding | What the metrics react to (use, style, subject); why better resemblance moves the errors without removing them |
| 3. Opening | Methods that look inside the model (D-TRAK, attribution by unlearning, 2024) |

The experiments, with their notebooks and results: [docs/experiments.md](docs/experiments.md).

## Repository layout

```
docs/
  experiments.md            the experiments we use, with their results (read first)
  instructions.md           course instructions
  notes/                    checks of the paper, pilot run, Kaggle feasibility
notebooks/                  run on Kaggle, grouped by step (list: notebooks/README.md)
  0_reproduction/           the paper with the authors' code
  1_our_data/               paintings, models, generated images, features
  2_what_the_paper_sees/    reimplementation (our code), test overestimate, four-case table
  3_understanding/          crossed experiment, the floor, D-TRAK, membership test, prompt without a subject
    attempts_to_improve/    our extensions: texture, pairs of metrics, mapper with the unused paintings
results/
  tables/                   same folders as the notebooks, plus limits/
  figures/                  figures of the poster (to come)
deliverables/               report and poster
```

The work of the first question and the former `src/` and `tests/` (not used by the notebooks: each notebook holds its own
code) were moved out of the repository, to `../archives_data-attribution-style/` (next to the repository, not published).

Kept out of the repository: paper PDFs, datasets, generated images, model weights (on Kaggle) and the video.

Data we can share: Kaggle dataset
[data-attribution-customized-text-to-image](https://www.kaggle.com/datasets/salomfonvielle/data-attribution-customized-text-to-image)
(private until submission,
made by `notebooks/4_public_dataset/4a_public_dataset.ipynb`): the list of the 480 paintings with their WikiArt references, the paintings
of the 18 painters in the public domain, the descriptors and similarities, and the losses of the membership test. The
paintings of Martiros Saryan (died 1972) and Pyotr Konchalovsky (died 1956), still under copyright, are given by
reference only; model weights and generated images are not shared.

## Reproducing

1. Kaggle account verified by phone (required for GPU and Internet access).
2. *Create, New Notebook*, then *File, Import Notebook* with a notebook from `notebooks/`.
3. Session options: **GPU T4 x2**, **Internet On**.
4. For long runs: *Save Version*, then *Save & Run All (Commit)*; it runs in the background.

## Deadlines

| Date | What |
| --- | --- |
| 28 December | Poster upload for printing (course Excel file) |
| 5 January | Poster session, attendance required (Eiffel building, 13:45 to 17:00) |
| 31 January | Final submission: report (5 pages max), code, poster, 5-minute video |

## Reference

```bibtex
@inproceedings{wang2023evaluating,
  title     = {Evaluating Data Attribution for Text-to-Image Models},
  author    = {Wang, Sheng-Yu and Efros, Alexei A. and Zhu, Jun-Yan and Zhang, Richard},
  booktitle = {ICCV},
  year      = {2023}
}
```
