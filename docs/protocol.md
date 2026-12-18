# Experimental protocol

**Central question.** Recognizing a painter's style is not enough for attribution in the sense of copyright, which protects
works, not styles: one has to find **which works** were used. A style can also come from a close painter or from LAION.
We therefore measure attribution at two levels: the **painter** (style) and the **source** (the works used for training).

Three experiments, in logical order: each one relies on the previous one.
This is also the order of the poster and the report.

| # | Experiment | Question | Role |
| --- | --- | --- | --- |
| 1 | Reproduction | Do we get the paper's CLIP and DINO numbers on Artchive? | Validates our pipeline ("reimplement the method") |
| 2 | Extension | Which features recognize the style, which ones find the works, and does combining them do both? | Main result ("evaluate on your own data", "extend it") |
| 3 | New question | For a painter Stable Diffusion already knows, do the customized images still come from the training paintings? | Original result, link with copyright |

Common setting: a painter's style is added to Stable Diffusion 1.4 with Custom Diffusion; the customized model generates
new images (queries); an attribution method ranks candidate paintings by similarity to each query; the training paintings
of that model (positives) should come first.

## 1. Reproduction on Artchive

**Question.** Does our pipeline give the paper's numbers, on the paper's data?

**Data** (from the authors, see `notebooks/tests/00_check_data_access.ipynb` and the report of 18 December):
- Artchive exemplars: extract only `exemplar/artchive` from `exemplar.tar.gz` (17.5 GB archive; work in `/tmp`, not `/kaggle/working`);
- Artchive generated images: `testset`, same method;
- precomputed CLIP and DINO features of the 1M LAION distractors (13.4 GB): no LAION images needed.

**Candidates.** Artchive exemplars + 1M LAION images, as in the paper.

**Methods.** CLIP and DINO, with the authors' code.

**Measures.** Recall@10 and mAP, compared with the paper's table for Artchive.
We also recompute them with our `src/metrics.py` on the same similarities: both must agree.

**Success criterion.** Our numbers within a few points of the paper's. Otherwise we find the cause before going further.

**Bridge to experiment 2.** Same CLIP and DINO evaluation on Artchive with the exemplars only as candidates (no LAION).
This gives the scale of the drop from "1M distractors" to "exemplars only", the setting of experiments 2 and 3.

## 2. Extension: style against works, on our impressionists

**Question.** Texture (brushwork, palette) should say *which painter*; DINO and CLIP (composition, subject) should say
*which painting* among those of the same painter. Which features recognize the style, which ones find the works used,
and does a combination do both?

**Data** (WikiArt, not used in the paper):
- 10 painters (`src/configs/painters.yaml`), **24 paintings each**: 12 for training, 12 "twins" never seen by the model;
- one Custom Diffusion model per painter, settings validated on 18 December: effective batch 8, `--scale_lr` (lr 8e-5),
  250 steps, about 8 to 10 min on a T4. Weights loaded with `src/custom_diffusion.py` (`load_attn_procs` ignores them);
- 40 generated images per painter, varied subjects, prompts fixed in advance and shared by all painters: 400 queries.

**Candidates.** The 240 paintings (120 training, 120 twins). No LAION: texture would require the 1M images.

**Methods.**
- CLIP, DINO, texture (VGG Gram matrices, `src/features.py`);
- weighted sum of the texture and DINO similarities (weight tuned on one or two held-out painters);
- two stages: texture selects the painter, then DINO ranks that painter's paintings;
- optional: the paper's contrastive mapper.

**Hypothesis.**

| Method | Painter level (style) | Source level (works) |
| --- | --- | --- |
| Texture | best | weak: two paintings by the same painter share the brushwork |
| DINO / CLIP | weaker between close painters | better: composition and subject |
| Combination | both | both |

**Measures.**
- Recall@10 and mAP, positives = the 12 training paintings of the query's model (as in the paper);
- **painter level**: share of the top 10 painted by the right painter (recognizing the style);
- **source level**: among the right painter's paintings in the top 10, share of training paintings against twins
  (chance = 0.5). This separates "recognizes Sisley" from "finds the works the model learned from", which is the
  question that matters for copyright ("was this work used for training?");
- painter confusion matrix (do Monet, Sisley and Pissarro get mixed up?).

**Check of the models.** Before evaluating, we look at the generated images of each painter and say in the report which
customizations we judge successful, by eye. No automatic criterion based on CLIP or DINO, since they are compared methods.

## 3. New question: is the ground truth still valid for famous painters?

**Question.** The paper assumes that the images of a customized model come from its exemplars "by construction".
Stable Diffusion already paints like Sisley from his name alone (18 December). For a painter it already knows, do the
customized images still come from our 12 paintings, or mostly from what the model learned from LAION?

**Extra data.** For each painter, 40 images from the base model with "in the style of [name]", same prompts and seeds as
experiment 2, without customization. These images have **no** source among our paintings.

**Measures.**
- source-level score (experiment 2) for the customized images and for the name-prompt images;
- the name-prompt score is the floor (expected near 0.5); the gap above it measures how much the customized images
  really depend on our 12 paintings;
- gap for the 5 famous painters against the 5 lesser-known ones, per painter and on average.

**Separating the two explanations of a smaller gap for famous painters.**
- If **all** methods drop by about the same amount, including the best one, the images depend less on our paintings:
  the paper's ground truth is weaker for these painters, the methods are not to blame.
- If some methods drop much more than others, it is a weakness of those methods.

**Hypothesis.** The first case. If it holds: when an artist is already widely present in the original training data,
fine-tuning on a few of their works is not enough to trace where the images come from. The most imitated artists are
the hardest to defend through attribution.

**Limits to state.** 5 painters per group, no statistical test with that size; "famous" is our judgment, not measured
presence in LAION.

## Optional: one painting at a time

For a few training paintings, generate with a prompt that describes their subject ("a bridge over the Seine in winter in
the style of <new1> art") and check whether the method ranks that painting first. A few dozen images; otherwise an
outlook in the report.

## Legal motivation (to word carefully, we are not lawyers)

Copyright protects works, not a style; in Europe, training falls under the text and data mining exception, with an
opt-out for authors. In both cases what matters is which works were used. This motivates the source level; it is not a
result of the project.

## Order of work and GPU budget

| Step | When | GPU |
| --- | --- | --- |
| Experiment 1 data (Artchive extraction, LAION features) | 23 Dec, in parallel with training | none to little |
| WikiArt collection, 24 paintings per painter | 23 Dec, CPU session, once for all painters | none |
| 10 Custom Diffusion trainings | 23 Dec, saved versions | ~1 h 30 |
| 400 customized + 400 name-prompt images | 24 Dec | ~2 h |
| Features (CLIP, DINO, texture) and combinations on ~1,000 images | 25 to 26 Dec | ~15 min |
| Analysis of experiment 2, then 3, **after experiment 1 is validated** | 26 Dec | none |

Total about 4 GPU hours, out of 30 per week.

## Poster, in the same order

1. Reproduction: our numbers next to the paper's (small table).
2. Grid: training paintings, twins, customized images, name-prompt images for 2 or 3 painters.
3. Painter level and source level per method, side by side (style against works).
4. Famous against lesser-known: source-level gap per painter, all methods.
