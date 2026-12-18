# Data Attribution for Style-Customized Diffusion Models

Can we recover the training images behind a generated image when a diffusion model
has learned the style of a painter, even among painters with very similar styles?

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
on an object or on a painter's style, then tries to retrieve the training images from the generated
ones. Similarity-based methods (CLIP, DINO) perform clearly worse on styles than on objects.

**Hypothesis**: these representations mostly capture the *content* of an image, not its *texture*.

**What we test**: do texture descriptors (Gram matrices of intermediate layers, as in neural style
transfer) and the paper's learned similarity (contrastive mapper) outperform CLIP and DINO,
especially among painters with very similar styles?

## Plan

| Step | Content | Data |
| --- | --- | --- |
| 1. Reproduction | The paper's CLIP and DINO evaluation, with their code | Their painting set (Artchive) |
| 2. Our dataset | Custom Diffusion on about ten Impressionist painters, then generation | WikiArt |
| 3. Comparison | CLIP, DINO, texture, mapper; candidates = similar painters | Both datasets |
| 4. Outlook | Gradient-based attribution (TRAK), not carried out | |

## Repository layout

| Folder | Content |
| --- | --- |
| `docs/` | Project organisation: [work plan](docs/plan.md), [course instructions](docs/instructions.md), [reading notes](docs/notes/) |
| `deliverables/` | What we hand in: `report/` and `poster/` (sources, drafts, final PDF) |
| `notebooks/` | Notebooks to run on Kaggle, numbered in order ([list](notebooks/README.md)); feasibility checks in `tests/` |
| `src/` | Reusable code: metrics, feature extraction, `configs/` (list of painters) |
| `tests/` | Unit tests for `src/` (`pytest tests`) |
| `results/` | Outputs: `tables/` and `figures/` |
| `data/` | Local data, not versioned |

Kept out of the repository: paper PDFs (copyright; links in `docs/notes/`), datasets, generated
images, model weights and the video.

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
