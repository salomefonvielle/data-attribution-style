# Experimental protocol

Version of 26 December 2026 (the version of 21 December, written before the storyline settled, is in
`../archives_data-attribution-style/docs/`). Facts about the paper: [notes/paper_checked_2026-12-21.md](notes/paper_checked_2026-12-21.md).
The experiments actually run, with their results: [experiments.md](experiments.md).

## Question

**Do the similarity metrics of Wang et al. (ICCV 2023) find the paintings a customized model was trained on, or only
paintings that look like the generated images?**

The paper looks for a model's training paintings among one million random web images. It never asks a method to
separate them from **other paintings by the same painter** or by **close painters**. We do.

| Step | Question | Data |
| --- | --- | --- |
| 0. Reproduction and reimplementation | Do we find the paper's numbers, with its code, then with ours? | the paper's (Artchive) |
| 1. The paper's method on our data | Applied as is, does it find the used paintings among the painter's own paintings? | ours |
| 2. Understanding | What do the metrics react to: use, style or subject? | ours |
| 3. Beyond similarity | Can an auditor do better: choose the prompt, use the weights (D-TRAK), ask the model (membership test)? | ours |

## Data

**Painters.** 20 painters, four groups of five: impressionists / other styles × famous / lesser known ("famous" is our
estimate). The list is in notebook 1a.

**Paintings.** For each painter, 60 WikiArt works drawn at random (1a), from which the first 24 colour paintings are
kept (1b), after excluding by hand drawings, prints, decorative projects and unlabelled nudes; Vallotton, mostly
black-and-white woodcuts, was replaced by Konchalovsky (same group, same fame). The first 12 form **lot A**, the next 12
**lot B**: the split is random, nothing visible tells the lots apart. All works are 512 × 512 centre crops.
Candidates: the 480 paintings.

**A check on the data.** 1c: only 18 of the 480 paintings (about 4 %) are among the paper's Artchive works (SSCD,
threshold 0.75 fixed in advance).

**Models.** Two Custom Diffusion models per painter on Stable Diffusion 1.4, model A on lot A, model B on lot B (40
models, 1e): each painting trained exactly one of its painter's two models. The painter is named by a new token
("a picture in the style of <new1> art"), no regularization images, 250 steps (the paper: 125). Settings in the
report's appendix.

**Generated images.** Part 1: the paper's 20 test prompts (10 ChatGPT, 10 objects), 4 images each, 3,200 images (1f).
Part 2: our 6 subject prompts, one per WikiArt genre, 4 images each, 960 images (2a; the 8 object prompts also
generated there are not used by the report). Part 3: the training prompt alone, 16 images per model (3a).

**Features.** CLIP ViT-B/32, DINO, ViT (the paper's), SSCD (in the paper's appendix) and CSD (style). Same code as the
reimplementation of part 0, checked on the authors' images (cosine 1.000 with their features).

## Measures

- **The paper's**: Recall@10 and mAP, the 12 paintings used by the model being the positives (parts 0 and 1).
- **Three levels of difficulty** (1g): same images, candidates narrowed one step at a time, for the 10 impressionists:
  (1) used lot + the 240 paintings of the other group; (2) used lot + the 216 paintings of the 9 other
  impressionists; (3) the painter's 24 paintings. Chance 0.040, 0.044, 0.417.
- **Error rate** (kept from level 3 on): among the 12 paintings most similar to a generated image, out of its
  painter's 24, the share that were not used. 50 % by chance, 0 for a perfect method. Fair by construction: each
  painter has two models on complementary lots.
- **Crossed experiment** (2d): probability that a painting of one group is ranked above a painting of another group
  differing in one respect only (used, same painter, same subject); 0.5 = no effect.
- **Intervals**: 95 % bootstrap over painters (2,000 draws), then prompts; details in `notebooks/METHODES.md`.

## Rules fixed in advance

- 3a (prompt without a subject): the trace counts as visible if the error rate falls below 33 % (8 used of 12).
- 3b (D-TRAK, pilot on Sisley, Cassatt, Rembrandt, Hokusai, Saryan): extend to the 20 painters only below 42 % (7 of 12).
- 3c (membership test): main score, the model's loss alone, above 8 of 12. The score against the base model was added
  after the first run and is reported as such.
