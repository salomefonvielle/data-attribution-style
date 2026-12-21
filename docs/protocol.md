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
- **Generated images, two prompt types:**
  - the painter's subjects (river, village…);
  - objects the painter never paints (bicycle, clock, cat…).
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

## Step 1. Show the failure, and its cause, for two families of descriptors

**Claim to establish.** Attribution fails for styles, for two different reasons depending on the family of descriptors:
- **generalist descriptors** (CLIP, DINO) fail because they follow the **subject**;
- **style descriptors** (Gram, CSD) answer another question: at best they recognize the **painter** (a style question,
  where confusing close painters is a real limitation); by construction they cannot find the **works**, since two
  paintings by the same painter share the same style (expected source level for a perfect style descriptor: chance).
- Hence **style similarity is not attribution**, which motivates step 3 (combine and learn).
- Note from the prerequisite test: texture is above chance at the source level (0.79), so it captures more than style
  in the strict sense (properties of individual paintings, e.g. palette or light).

**Reference numbers (paper, Table 4, Artchive, pretrained features, Recall@10 / mAP).**

| Descriptor | ChatGPT prompts | Object prompts | Relative drop of Recall@10 |
| --- | --- | --- | --- |
| ViT | 0.238 / 0.210 | 0.184 / 0.161 | −23 % |
| CLIP | 0.234 / 0.198 | 0.175 / 0.144 | −25 % |
| DINO | 0.211 / 0.181 | 0.162 / 0.136 | −23 % |
| MoCo | 0.198 / 0.164 | 0.152 / 0.125 | −23 % |
| SSCD | 0.171 / 0.142 | 0.140 / 0.115 | −18 % |
| ALADIN (style) | 0.167 / 0.133 | 0.153 / 0.124 | −8 % |

Best after tuning: CLIP trained on style models, 0.325 / 0.307 (ChatGPT prompts), 0.251 / 0.228 (object prompts).
For comparison, object-centric models reach about 0.85 Recall@10 with pretrained DINO (ImageNet-Unseen, ChatGPT prompts).
Already in the paper's own table: generalist features lose about a quarter of their Recall@10 from ChatGPT prompts to
object prompts, the style descriptor ALADIN only 8 %. This is the pattern step 1 tests on our data.

**Descriptors.**

| Family | Descriptor | Status |
| --- | --- | --- |
| Generalist | CLIP ViT-B/16, DINO ViT-B/16, supervised ViT-B/16 | the strongest pretrained features on Artchive (Table 4: ViT first, CLIP close); CLIP best after tuning |
| Style | VGG Gram matrices (Gatys et al. 2016), `src/features.py` | classic texture descriptor |
| Style | CSD ViT-L (Somepalli et al. 2024), official weights `tomg-group-umd/CSD-ViT-L` | most recent style descriptor, designed for diffusion models |
| Style | ALADIN (Ruta et al. 2021) | tested in the paper, last on Artchive; no public code found: **cited, not rerun** |

Note: CSD was trained on LAION-Styles and evaluated on WikiArt by its authors; it may have seen paintings of our
painters. To state in the report.

### 1A. On the paper's data (Artchive)

- **Models:** the Artchive test models (one per artist, about 12 exemplars each) with their generated images:
  40 from ChatGPT prompts and 40 from object prompts per model (`dataset/json/test_artchive.json`).
- **Setting 1, as in the paper:** candidates = Artchive exemplars + 1M LAION images, using the LAION features provided
  by the authors. CLIP and DINO only (features for the 1M images exist only for them).
  Measures: Recall@10 and mAP, compared with Table 4. **Success: within a few points.** Also the authors' mapper weights.
- **Setting 2, exemplars only:** candidates = the exemplars of all Artchive models. All descriptors (CLIP, DINO, Gram,
  CSD). This is the setting of 1B and of steps 2 and 3.
- **Cause, already on the paper's data:** every measure separately for ChatGPT prompts and object prompts.

### 1B. On our impressionists (our data)

- **Painters:** the 10 of `src/configs/painters.yaml` (check on 21 December that WikiArt has 24 paintings for each;
  otherwise replace, e.g. by Gustave Loiseau or Henri Lebasque).
- **Paintings:** 24 per painter: 12 for training, 12 twins.
- **Models:** one Custom Diffusion model per painter (settings of 18 December, `load_custom_diffusion`).
- **Prompts:** 12 per painter, 4 images each, same seeds across conditions:
  - 4 **subjects of the painter**, chosen per painter (river and village for Sisley, dancers for Degas, etc.);
  - 8 **objects** the painters never paint, on a neutral background, to limit the leakage of landscapes seen in the
    prerequisite test: "a close-up painting of X on a plain background in the style of <new1> art"
    (X = bicycle, clock, cat, teapot, chair, guitar, typewriter, car).
- **Conditions:** A our model, B base model with the painter's name, C base model without style.
  144 images per painter, 1,440 in total. Safety checker disabled (it blacked out paintings in the test).
- **Candidates:** the 240 paintings.
- **Measures, per descriptor, per prompt type, per condition:**
  - Recall@10 and mAP, positives = the 12 training paintings of the query's painter (as in the paper);
  - painter level: share of the right painter in the top 10 (chance = 0.10 with 10 painters);
  - 95 % bootstrap confidence intervals, resampling prompts.
- **Key quantity:** the drop from subject prompts to object prompts in condition A, compared with the same drop in
  condition C (control).
- **Visual check:** blind judgment by both of us on a sample (2 images per prompt and painter, A only): is the object
  there, is a landscape of the painter taking over, is the brushwork there?

**Reading.**

| If we observe… | Conclusion |
| --- | --- |
| CLIP and DINO drop sharply on objects, style descriptors do not | generalist descriptors follow the subject |
| Style descriptors confuse close painters (painter level) | their notion of style is too coarse: a real limitation |
| Style descriptors near chance at the source level | expected: style similarity cannot find the works |
| Style descriptors above chance at the source level | they capture more than style (properties of individual paintings) |
| Objects replaced by landscapes in many images (visual check) | the drop is underestimated; report it, use the judged subsample |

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
| Generation, 2 prompt types | ~1 h 30 |
| Features on all images | ~15 min |
| Reproduction (LAION features are provided) | little |
| Mapper training (10 folds × several feature types) | minutes, CPU is enough |
