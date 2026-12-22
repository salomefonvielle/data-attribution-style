# First look at the descriptors, 21 December 2026

Kaggle notebook `DL_06_extract_features`, version 1 (private, GPU), 18 minutes, the eight descriptors computed.
480 paintings (20 painters, lots A and B of 12) and 3,808 generated images.

**These are averages without intervals.** Nothing here is a conclusion: the evaluation with resampling of the painters
is notebook 07. Subjects are not yet split into present and absent, painters not yet split by fame.

## The table

Painter level: share of the painter's 24 paintings among the 10 most similar of the 480 (chance 0.05).
A before B: among the painter's 24 paintings, probability that a lot A painting is ranked before a lot B one (chance
0.5). Effect of training: this value for the images of model A minus the same for the images of model B (no effect: 0).
Models at 250 steps only.

| Descriptor | Painter, model, subjects | Painter, model, objects | Painter, name, subjects | Painter, name, objects | A before B, model A | A before B, model B | A before B, name | Effect of training |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLIP ViT-B/32 | 0.210 | 0.116 | 0.217 | 0.124 | 0.513 | 0.478 | 0.491 | 0.034 |
| CLIP ViT-B/16 | 0.210 | 0.120 | 0.232 | 0.138 | 0.521 | 0.479 | 0.503 | 0.043 |
| DINO | 0.235 | 0.181 | 0.225 | 0.148 | 0.553 | 0.463 | 0.488 | 0.090 |
| ViT | 0.168 | 0.157 | 0.159 | 0.130 | 0.540 | 0.480 | 0.494 | 0.061 |
| CSD | 0.365 | 0.291 | 0.381 | 0.266 | 0.551 | 0.445 | 0.488 | 0.106 |
| SSCD | 0.249 | 0.176 | 0.190 | 0.137 | 0.545 | 0.442 | 0.492 | 0.104 |
| Texture, means and standard deviations | 0.198 | 0.159 | 0.164 | 0.141 | 0.529 | 0.448 | 0.474 | 0.081 |
| Texture, Gram | 0.198 | 0.158 | 0.158 | 0.142 | 0.526 | 0.449 | 0.473 | 0.077 |

## What it suggests, to be confirmed

1. **Finding the painter.** Every descriptor is above chance. CSD, the style descriptor, is first by a wide margin (0.37
   on subjects, 0.29 on objects).
2. **Subject.** CLIP loses almost half of its score from subjects to objects (0.21 to 0.12). DINO, CSD, SSCD and the
   texture lose a fifth to a third. ViT moves little (0.17 to 0.16) but starts low.
3. **What Stable Diffusion already knew.** The images made by the base model with the painter's name find the painter as
   well as the images of our models (CSD: 0.38 against 0.37). At the painter level, our training is not what is being
   detected. To split by fame.
4. **Lot A against lot B.** With the name images the value stays close to 0.5 for every descriptor (0.47 to 0.50), as it
   must: the base model has seen neither lot more than the other. With our models it moves in the right direction for
   all eight descriptors: above 0.5 for model A, below for model B. The trace of the 12 training paintings is there, and
   it is small (about 0.55 against 0.45).
5. **Which descriptor sees this trace best.** CSD (0.106) and SSCD (0.104), then DINO (0.090), the texture (0.08), ViT
   (0.06), CLIP last (0.03 to 0.04). SSCD was added the same day for this question.

## Checks

- Images found: 1,848 + 1,848 + 112 = 3,808, every model with 56 images.
- CSD: checkpoint `tomg-group-umd/CSD-ViT-L` loaded on a CLIP ViT-L/14 backbone with no missing and no unexpected key;
  the backbone differs from plain CLIP.
- ViT: timm weights `vit_base_patch16_384.augreg_in21k_ft_in1k`.
- The measure code was run beforehand on fake images built so that the answer was known.

## Outputs for notebook 07

`sims/<descriptor>_generated_x_paintings.npy` (3,808 x 480), `sims/<descriptor>_paintings_x_paintings.npy`,
`feats/<descriptor>_{paintings,generated}.npy` (Gram features of the generated images are not stored: too large),
`index_paintings.csv`, `index_generated.csv`, `preview.csv`.
