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
| 0. Reproduction and reimplementation | The paper on its data, with the authors' code, then with ours |
| 1. The paper's method on our data | Applied as is, then at three levels of difficulty: among the painter's own paintings, it is almost at chance |
| 2. Understanding | What the metrics react to: style and subject, barely use |
| 3. Beyond similarity | Choosing the prompt, access to the weights (D-TRAK), asking the model (membership test): only the last one works |

The experiments, with their notebooks and results: [docs/experiments.md](docs/experiments.md).

## Repository layout

```
docs/
  experiments.md            the experiments we use, with their results (read first)
  instructions.md           course instructions
  notes/                    checks of the paper, pilot run, Kaggle feasibility
notebooks/                  run on Kaggle, grouped by step (list: notebooks/README.md)
  0_reimplementation/       the paper on its data: the authors' code (reproduction), then ours, for 10 regenerated artists
  1_evaluation_on_our_data/ the paper's method evaluated on our data
    data_prep/              paintings, the 40 models, their images with the paper's test prompts, check against Artchive
    1g_...                  the paper's method applied as is to our data, then at three levels of difficulty
  2_understanding/          what the metrics react to
    a_data_prep/            images of our own 14 prompts and their features
    b_similarity/           four-case table, crossed experiment
  3_beyond_similarity/      trying to do better: prompt without a subject, D-TRAK, membership test, leave one out (influence by the loss)
  public_dataset/           not an experiment: packages the data we can share (Kaggle dataset)
results/
  tables/                   same folders as the notebooks, plus limits/
  figures/                  figures of the report (make_figures.py)
deliverables/               report and poster
```

The work of the first question and the former `src/` and `tests/` (not used by the notebooks: each notebook holds its own
code) were moved out of the repository, to `../archives_data-attribution-style/` (next to the repository, not published).

Kept out of the repository: paper PDFs, datasets, generated images, model weights (on Kaggle) and the video.

Data we can share: Kaggle dataset
[data-attribution-customized-text-to-image](https://www.kaggle.com/datasets/salomfonvielle/data-attribution-customized-text-to-image)
(private until submission,
made by `notebooks/public_dataset/public_dataset.ipynb`): the list of the 480 paintings with their WikiArt references, the paintings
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
