# Experimental protocol

Proposal of 18 December, to be discussed with Téodora.

## Research question

**For a model customized on a painter, what do attribution methods actually retrieve: subjects, a style, or the works themselves?**

The paper shows that CLIP and DINO work much worse for styles than for objects. Our hypothesis: they mostly capture
content (subjects), while a style lies in texture (brushwork, palette). And for copyright, recognizing a style is not
enough: one has to find the works that were used.

## Common data

- **Painters:** the 10 impressionists of `src/configs/painters.yaml`, including close painters (Monet, Sisley, Pissarro).
- **Paintings (WikiArt):** 24 per painter: 12 for training, 12 "twins" never seen by the model.
- **Models:** one Custom Diffusion model per painter, settings validated on 18 December (effective batch 8,
  `--scale_lr`, lr 8e-5, 250 steps), weights loaded with `src/custom_diffusion.py` (`load_attn_procs` ignores them).
- **Generated images, with the painter's model, two kinds of prompts:**
  - things the painter really painted (river, village…);
  - things he never painted (bicycle, clock, cat…), plus a single control batch without style.
- **Candidates:** all paintings, training and twins, of all painters.
- **Methods:** generalist descriptors (CLIP, DINO), style descriptors (VGG Gram matrices, CSD), combinations, and the
  paper's learned mapper, reimplemented (step 3).
- **Measures:**
  - **painter level:** is the right painter retrieved?
  - **source level:** among that painter's paintings, do the training paintings come before the twins? Chance = 0.5.

## Prerequisite: style against subject test (Sisley)

- **Question:** does Custom Diffusion transmit Sisley's brushwork, or only his subjects?
- **How:** 144 images, 12 prompts (8 objects, 4 Sisley subjects) × 4 images × 3 conditions:
  our model ("in the style of <new1> art"), base model with the name ("in the style of Alfred Sisley"),
  base model without style. Same seeds across conditions.
  - Blind visual judgment by two raters with a fixed grid (brushwork, light and palette, subject; 0 to 2 each),
    agreement reported.
  - First comparison of CLIP, DINO and texture against ~60 WikiArt candidates
    (12 Sisley training, 12 Sisley twins, 12 Monet, 12 Pissarro, 12 Renoir).
- **Role:** remove the only blocking risk before launching the 10 painters.
- **Done on 19 December** (report: `docs/notes/test03_style_vs_subject_2026-12-19.md`). CLIP and DINO depend on the
  subject, texture does not; but texture hardly recognizes Sisley among impressionists; Custom Diffusion also transmits
  subjects ("a clock" gives Sisley landscapes); at the source level only texture is above chance (0.79 with our model,
  0.68 with the name prompt, 0.53 without style). The safety checker blacked out 7 paintings: disable it or change
  those prompts in the main runs, and report it. Blind visual judgment still to do.
- Note: the October run (`DL_custom_diffusion_sisley`) used `load_attn_procs` and an unscaled learning rate:
  its images do not reflect the trained weights and are not used. We use the weights of version 3 of `DL_test_01`.

## Step 1. Show that attribution fails for painters, and why

**What we do, in one sentence.** We ask a model trained on a painter to paint two kinds of things, things the painter
really painted and things he never painted, and we check whether attribution methods still find the painter, and his
training paintings, when only the manner of painting can lead to him.

**Why.** The paper measures whether a method retrieves the **exact training paintings** of a model, among the
training images of all models and 1M LAION images. For models trained on a painter, this works much worse than for
models trained on an object (Table 4 below). The paper's measure does not say why: a wrong answer can be a painting in
the wrong style, or a painting in the right style that was not used for training. Our two levels (painter, source)
separate these two cases.
Our hypothesis: the descriptors used in the paper mostly look at **what is represented**, and only a little at **how it
is painted**. A river painted by Sisley looks like Sisley's rivers; a teapot painted like Sisley shares nothing with his
paintings except the manner.

**Two families of descriptors, two expected limits.**
- **Generalist descriptors** (CLIP, DINO, ViT): their criterion is incomplete. What is represented is a legitimate clue
  (Sisley does paint rivers), but they rely on it too much: when the subject changes they lose the painter, and they
  confuse painters who paint the same subjects (Sisley and Monet).
- **Style descriptors** (Gram, CSD): they look at the manner. They can at best recognize the **painter**; confusing close
  painters is then a real limitation. They should not be able to tell **which** of his paintings were used for training,
  since all his paintings share the same style: a perfect style descriptor is at chance at the source level.
- Hence **style similarity is not attribution**, which motivates step 3 (combine and learn).

**Already visible in the paper (Table 4, Artchive, pretrained features, Recall@10 / mAP).**

| Descriptor | ChatGPT prompts | Object prompts | Relative drop of Recall@10 |
| --- | --- | --- | --- |
| ViT | 0.238 / 0.210 | 0.184 / 0.161 | −23 % |
| CLIP | 0.234 / 0.198 | 0.175 / 0.144 | −25 % |
| DINO | 0.211 / 0.181 | 0.162 / 0.136 | −23 % |
| MoCo | 0.198 / 0.164 | 0.152 / 0.125 | −23 % |
| SSCD | 0.171 / 0.142 | 0.140 / 0.115 | −18 % |
| ALADIN (style) | 0.167 / 0.133 | 0.153 / 0.124 | −8 % |

Best after tuning: CLIP trained on style models, 0.325 / 0.307 (ChatGPT prompts), 0.251 / 0.228 (object prompts).
For comparison, object-centric models reach about 0.85 Recall@10 with pretrained DINO (ImageNet-Unseen).
The two prompt types of the paper (Section 3.3 and Table 1) are the same for all artists: "ChatGPT prompts" are painting
captions written by ChatGPT ("The magic of the forest in the style of V* art"); "object prompts" name one concrete
object from a list of 40, which includes things painters do paint ("A picture of [flowers, rivers…] in the style of
V* art"). From the first to the second, generalist descriptors lose about a quarter of their Recall@10, ALADIN only 8 %.
This is a hint that generalist descriptors depend on content, but not a clean test: the object prompts are not chosen
to avoid the painters' subjects. 1B is the clean version of this test.

**Descriptors.**

| Family | Descriptor | Status |
| --- | --- | --- |
| Generalist | CLIP ViT-B/16, DINO ViT-B/16, supervised ViT-B/16 | the strongest pretrained features on Artchive (Table 4: ViT first, CLIP close); CLIP best after tuning |
| Style | VGG Gram matrices (Gatys et al. 2016), `src/features.py` | classic texture descriptor |
| Style | CSD ViT-L (Somepalli et al. 2024), official weights `tomg-group-umd/CSD-ViT-L` | most recent style descriptor, designed for diffusion models |
| Style | ALADIN (Ruta et al. 2021) | tested in the paper, last on Artchive; no public code found: **cited, not rerun** |

Note: CSD was trained on LAION-Styles and evaluated on WikiArt by its authors; it may have seen paintings of our
painters. To state in the report.

### 1A. Check our pipeline on the paper's data (Artchive)

**Goal:** make sure our code gives the paper's numbers before using it on our data.

- **Data:** the authors' Artchive test models (one per artist, about 12 training paintings each) and their generated
  images: 40 from ChatGPT prompts, 40 from object prompts per model (`dataset/json/test_artchive.json`). Nothing to
  train or generate.
- **Setting 1, exactly as in the paper:** candidates = all Artchive training paintings + 1M LAION images (LAION features
  provided by the authors, for CLIP and DINO only). Recall@10 and mAP, compared with Table 4.
  **Success: within a few points.** Also with the authors' mapper weights.
- **Setting 2, paintings only:** candidates = the training paintings of all Artchive models, all descriptors (CLIP, DINO,
  ViT, Gram, CSD). Same setting as 1B.
- Every measure separately for ChatGPT prompts and object prompts.

### 1B. The controlled experiment, on our impressionists

**Painters and paintings.**
- The 10 painters of `src/configs/painters.yaml` (check on 21 December that WikiArt has 24 paintings for each;
  otherwise replace, e.g. by Gustave Loiseau or Henri Lebasque).
- 24 paintings per painter: 12 used to train his model, 12 "twins" the model never sees.
- **Candidates:** the 240 paintings (10 painters × 24).

**Models.** One Custom Diffusion model per painter, trained on his 12 paintings (settings of 18 December, weights loaded
with `load_custom_diffusion`). The painter is never named in the prompts: the model learns an invented word, `<new1>`,
from the 12 paintings, so that the images come from these paintings and not from what Stable Diffusion already knew
about the painter.

**Generated images (480 + 48).**
- For each painter, with his model, 12 prompts × 4 images (same seeds for all painters):
  - **4 things the painter really painted**, chosen per painter (a river with boats and a village street for Sisley,
    dancers for Degas, etc.): "a painting of X in the style of <new1> art";
  - **8 things none of these painters painted**, alone on a plain background so that the model does not slip a landscape
    in (seen in the prerequisite test): "a close-up painting of X on a plain background in the style of <new1> art",
    X = bicycle, clock, cat, teapot, chair, guitar, typewriter, car.
  - 48 images per painter, 480 in total.
- **Control batch, generated once:** the base model, the same 8 objects without any style ("a close-up painting of X on
  a plain background"), 6 images each, 48 images. It does not depend on the painter.
- Safety checker disabled (it blacked out images in the prerequisite test).

**Measures, for each descriptor and each kind of prompt.** For each generated image, the descriptor ranks the 240
paintings from most to least similar.
- **Painter level:** share of the right painter's paintings in the 10 most similar. Chance = 0.10.
- **Source level:** among the right painter's 24 paintings, probability that a training painting is ranked before a twin.
  Chance = 0.5.
- **As in the paper:** Recall@10 and mAP, the 12 training paintings of the query's painter being the correct answers.
- **Control batch:** for each painter, share of his paintings in the 10 most similar to the control images. It should be
  close to 0.10; if a painter attracts everything (for instance through his palette), his scores are inflated.
- 95 % bootstrap confidence intervals, resampling prompts.
- **Key comparison:** for each descriptor, the score on things the painter painted against the score on things he never
  painted. A large drop means the descriptor relies on what is represented.

**Visual check.** Blind judgment by both of us on a sample (2 images per prompt and painter): is the object there, has a
landscape of the painter taken over, is the brushwork there? Images where a landscape took over are reported, and the
measures are also given without them.

**Reading.**

| If we observe… | Conclusion |
| --- | --- |
| CLIP, DINO, ViT drop sharply on things the painter never painted, style descriptors do not | generalist descriptors rely mostly on what is represented |
| Style descriptors confuse close painters (painter level) | their notion of style is too coarse: a real limitation |
| Style descriptors near chance at the source level | expected: style similarity cannot find the works |
| Style descriptors above chance at the source level | they capture properties of individual paintings (palette, light), not only the style |
| Many objects replaced by landscapes (visual check) | the drop is underestimated; use the judged subsample |

**Removed on 21 December.** The base model with the painter's name ("in the style of Alfred Sisley") is no longer a
condition. It was meant to separate "looks like Sisley" from "comes from our 12 paintings", but Stable Diffusion has
probably seen our WikiArt paintings during its own training, so it does not separate them cleanly. This question moves to
the outlook (famous painters).

## Step 2. A measure of style

- **Question:** does texture retrieve the right painter, especially on object prompts and between close painters?
- **Measures:** painter level, painter confusion matrix.

## Step 3. Combine, and learn: the paper's mapper, reimplemented and extended

**Question.** Combining content (DINO, CLIP) and texture, and learning the combination as the paper does, do we
recognize the painter **and** find the works?

**3a. Hand-made combinations.** The prerequisite test suggests the opposite of our first idea: DINO and CLIP are better
at the painter level, texture at the source level. Hence:
- two stages: DINO selects the painter, then texture ranks that painter's paintings (and the reverse order, for comparison);
- weighted sum of the similarities.

**3b. The paper's learned mapper, reimplemented.** The contribution of the paper is a learned feature space: two linear
layers (one for real images, one for generated images) on top of frozen CLIP or DINO features, initialized to the
identity, outputs L2-normalized, trained contrastively on (exemplar, generated image) pairs (`LinearProbe` in the
authors' `networks.py`). The authors released the architecture and the trained weights but **not the training code
nor their training set**, so training it is a genuine reimplementation.
- **Reimplementation:** train the mapper on our pairs (exemplars of a painter, images generated by that painter's model)
  for CLIP and DINO, with a contrastive loss and a regularization towards the identity.
- **Extension:** the same mapper on texture features (mean and standard deviation, 1,920 dimensions; full Gram
  matrices are too large for a linear layer, or reduced by PCA first), and on the concatenation content + texture.
- **Evaluation without leakage:** leave-one-painter-out (train on 9 painters, test on the 10th, 10 folds), painter level
  and source level, with bootstrap confidence intervals.
- **Reference:** the authors' released mapper weights (trained on objects) applied to our data and in step 1.
- **Cost (measured on 19 December with dummy features, 2 CPU cores):** 500 training steps take 3 s (512 dimensions),
  5 s (768) and 30 s (1,920). Negligible: the features are already computed for the other steps.

**Measures.** Painter level and source level, with the twins, for every method of steps 2 and 3.

## Outlook

- **Similarity is not influence:** a painting can look alike without having been used. Model-based methods such as
  D-TRAK aim at influence, with the caveats of Wang et al. 2024 (Attribution by Unlearning).
- **Famous painters:** Stable Diffusion already knew them, so the paper's ground truth ("generated images come from the
  exemplars") is itself questionable for them.

## Possible outcomes (hypotheses written before running the analysis)

| If we observe… | What we report |
| --- | --- |
| CLIP and DINO collapse on object prompts, texture holds | the expected story |
| CLIP and DINO also hold on object prompts | they already capture part of the style; the question becomes the works (step 3) |
| Texture also fails | negative result to show; the combination can still be tested |
| Custom Diffusion does not transmit the brushwork | the problem is upstream, known from the prerequisite test |

## Organization

The steps follow each other in the reasoning, not in the computation: they are three readings of the same results table
(one row per generated image, one column per method, ranks of the candidates). The work splits into independent blocks:

| Block | Content | Depends on |
| --- | --- | --- |
| A. Data and generation | WikiArt (paintings, twins, close painters), Custom Diffusion training, images with both prompt types | nothing |
| B. Methods and measures | features (CLIP, DINO, texture, combinations) and measures, tested on images already generated | nothing |
| C. Reproduction | Artchive, LAION features, comparison with the paper's table; Artchive object images; authors' mapper weights | nothing |
| B'. Mapper | reimplementation of the learned mapper, leave-one-painter-out training and evaluation | features from B |
| D. Analysis and poster | reading the table, figures, poster | A, B, C |

## GPU budget (Kaggle T4, 30 h per week)

| Task | GPU |
| --- | --- |
| Prerequisite test (144 images, features) | ~30 min |
| 10 Custom Diffusion trainings | ~1 h 30 |
| Generation, 528 images | ~1 h 15 |
| Features on all images | ~15 min |
| Reproduction (LAION features are provided) | little |
| Mapper training (10 folds × several feature types) | minutes, CPU is enough |
