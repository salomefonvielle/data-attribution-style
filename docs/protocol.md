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
- **Methods:** CLIP, DINO, texture (VGG Gram matrices, `src/features.py`), combinations.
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
- Note: the October run (`DL_custom_diffusion_sisley`) used `load_attn_procs` and an unscaled learning rate:
  its images do not reflect the trained weights and are not used. We use the weights of version 3 of `DL_test_01`.

## Step 1. Show the failure, and its cause

- **The failure:** reproduce CLIP and DINO on Artchive with the provided LAION features, compared with the paper's table.
- **The cause:** on our data, compare the two prompt types. If CLIP and DINO collapse on object prompts while the style
  is still there, they were relying on subjects. Same check on the "object" images the paper already generated for
  Artchive (each Artchive model has 40 ChatGPT prompts and 40 object prompts).

## Step 2. A measure of style

- **Question:** does texture retrieve the right painter, especially on object prompts and between close painters?
- **Measures:** painter level, painter confusion matrix.

## Step 3. Combine to find the works

- **Question:** combining style (texture) and content (DINO), do we find the works that were used?
- **Methods:** two stages (texture selects the painter, then DINO ranks that painter's paintings) and weighted sum.
- **Measure:** source level, with the twins.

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
| C. Reproduction | Artchive, LAION features, comparison with the paper's table; Artchive object images | nothing |
| D. Analysis and poster | reading the table, figures, poster | A, B, C |

## GPU budget (Kaggle T4, 30 h per week)

| Task | GPU |
| --- | --- |
| Prerequisite test (144 images, features) | ~30 min |
| 10 Custom Diffusion trainings | ~1 h 30 |
| Generation, 2 prompt types | ~1 h 30 |
| Features on all images | ~15 min |
| Reproduction (LAION features are provided) | little |
