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

**Our question:** for a model customized on a painter, what do attribution methods actually retrieve:
what is represented, a style, or the works themselves?

| Step | Content | Data |
| --- | --- | --- |
| 1. Reproduction | The paper's evaluation, with the authors' code | Their painting set (Artchive) |
| 2. Existing descriptors | What CLIP, DINO, ViT and a learned style descriptor rely on; whether they separate the training paintings from other paintings by the same painter | 20 painters, WikiArt |
| 3. Our proposal | Texture, combinations, and the paper's learned mapper, reimplemented | Same |

Full protocol: [docs/protocol.md](docs/protocol.md). Work plan: [docs/plan.md](docs/plan.md).

## Repository layout

| Folder | Content |
| --- | --- |
| `docs/` | **[The experiments we use](docs/experiments.md)**, [where we are on the first protocol](docs/status.md), [protocol](docs/protocol.md), [work plan](docs/plan.md), [course instructions](docs/instructions.md), [notes and test reports](docs/notes/) |
| `notebooks/` | Notebooks run on Kaggle, numbered in order ([list](notebooks/README.md)) |
| `src/` | Reusable code: Custom Diffusion loader, features, metrics, list of painters |
| `tests/` | Unit tests for `src/` (`pytest tests`) |
| `results/` | Final tables and figures |
| `deliverables/` | Report and poster |

Kept out of the repository: paper PDFs, datasets, generated images, model weights (on Kaggle) and the video.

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
