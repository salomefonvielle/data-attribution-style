# Experimental protocol

Three experiments, in logical order: each one relies on the previous one.
This is also the order of the poster and the report.

| # | Experiment | Question | Role |
| --- | --- | --- | --- |
| 1 | Reproduction | Do we get the paper's CLIP and DINO numbers on Artchive? | Validates our pipeline ("reimplement the method") |
| 2 | Extension | Does texture retrieve the training paintings better than CLIP and DINO, on our own data? | Main result ("evaluate on your own data", "extend it") |
| 3 | New question | Is attribution harder for famous painters, whom Stable Diffusion already knows? | Original result, link with copyright |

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

## 2. Extension: texture against CLIP and DINO, on our impressionists

**Question.** Style is mostly texture, while CLIP and DINO mostly encode content. Does a texture descriptor retrieve the
training paintings better, and does it still work between close painters?

**Data** (WikiArt, not used in the paper):
- 10 painters (`src/configs/painters.yaml`), **24 paintings each**: 12 for training, 12 "twins" never seen by the model;
- one Custom Diffusion model per painter, settings validated on 18 December: effective batch 8, `--scale_lr` (lr 8e-5),
  250 steps, about 8 to 10 min on a T4. Weights loaded with `src/custom_diffusion.py` (`load_attn_procs` ignores them);
- 40 generated images per painter, varied subjects, prompts fixed in advance and shared by all painters: 400 queries.

**Candidates.** The 240 paintings (120 training, 120 twins). No LAION: texture would require the 1M images.

**Methods.** CLIP, DINO, texture (VGG Gram matrices, `src/features.py`), CLIP + texture.
Optional: the paper's contrastive mapper.

**Measures.**
- Recall@10 and mAP, positives = the 12 training paintings of the query's model (as in the paper);
- **painter level**: share of the top 10 painted by the right painter (recognizing the style);
- **source level**: among the right painter's paintings in the top 10, share of training paintings against twins
  (chance = 0.5). This separates "recognizes Sisley" from "finds the paintings the model learned from";
- painter confusion matrix (do Monet, Sisley and Pissarro get mixed up?).

**Check of the models.** Before evaluating, we look at the generated images of each painter and say in the report which
customizations we judge successful, by eye. No automatic criterion based on CLIP or DINO, since they are compared methods.

## 3. New question: famous against lesser-known painters

**Question.** Stable Diffusion already paints like Sisley from his name alone (18 December). When we customize it on a
famous painter, do the generated images come from our 12 paintings, or from what the model already knew from LAION?

**Extra data.** For each painter, 40 images from the base model with "in the style of [name]", same prompts and seeds as
experiment 2, without customization. These images have **no** source among our paintings.

**Measures.**
- source-level score (experiment 2) for the customized images and for the name-prompt images;
- the name-prompt score is the floor (expected near 0.5); the gap above it measures how much the customized images
  really come from our 12 paintings;
- gap for the 5 famous painters against the 5 lesser-known ones, per painter and on average.

**Hypothesis.** The gap is smaller for famous painters: their customized models mix our paintings with prior knowledge.
If it holds, attribution is least reliable for the most imitated artists.

**Limits to state.** 5 painters per group, no statistical test with that size; "famous" is our judgment, not measured
presence in LAION.

## Order of work and GPU budget

| Step | When | GPU |
| --- | --- | --- |
| Experiment 1 data (Artchive extraction, LAION features) | 23 Dec, in parallel with training | none to little |
| WikiArt collection, 24 paintings per painter | 23 Dec, CPU session, once for all painters | none |
| 10 Custom Diffusion trainings | 23 Dec, saved versions | ~1 h 30 |
| 400 customized + 400 name-prompt images | 24 Dec | ~2 h |
| Features (CLIP, DINO, texture) on ~1,000 images | 25 to 26 Dec | ~15 min |
| Analysis of experiment 2, then 3, **after experiment 1 is validated** | 26 Dec | none |

Total about 4 GPU hours, out of 30 per week.

## Poster, in the same order

1. Reproduction: our numbers next to the paper's (small table).
2. Grid: training paintings, twins, customized images, name-prompt images for 2 or 3 painters.
3. Recall@10 per method, painter level and source level side by side.
4. Famous against lesser-known: source-level gap per painter.
