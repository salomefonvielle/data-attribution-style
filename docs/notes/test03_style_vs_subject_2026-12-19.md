# Prerequisite test: style against subject on Sisley (19 December 2026)

Notebook `notebooks/tests/03_style_vs_subject.ipynb`, Kaggle `salomfonvielle/dl-test-03-style-vs-subject`, version 1,
private, GPU T4 x2, 1,847 s, successful. Model: weights of version 3 of `DL_test_01`, loaded with `load_custom_diffusion`.

- 144 images: 12 prompts (8 objects, 4 Sisley subjects) × 4 images × 3 conditions (A our model, B base model with
  "in the style of Alfred Sisley", C base model without style), same seeds. 7 images blacked out by the safety checker
  (all in condition A: cat, chair) and excluded, so 137 queries.
- 60 WikiArt candidates: 12 Sisley training paintings, 12 Sisley twins, 12 Monet, 12 Pissarro, 12 Renoir
  (21,301 images scanned in 460 s).
- Blind judging sheets: Kaggle output `judging_pages/page_1.jpg` to `page_4.jpg` and `judging_sheet.csv`.
  The key `judging_key.csv` is in the same output: **do not open it before judging**. Judging not done yet.

![Condition A](../../results/figures/test03_condition_A.jpg)

## Results

Share of Sisley paintings (training + twins) in the top 10, chance = 0.40:

| Method | A, Sisley subjects | A, objects | B, objects | C, objects (control) |
| --- | --- | --- | --- | --- |
| CLIP | 0.69 | 0.46 | 0.33 | 0.12 |
| DINO | 0.74 | 0.55 | 0.42 | 0.28 |
| Texture (Gram) | 0.50 | 0.54 | 0.44 | 0.44 |
| Texture (mean, std) | 0.52 | 0.51 | 0.46 | 0.42 |

Source level (among the Sisley paintings of the top 10, share of training paintings against twins, chance = 0.5):

| Method | A, subjects | B, subjects | C, subjects | A, objects | B, objects | C, objects |
| --- | --- | --- | --- | --- | --- | --- |
| CLIP | 0.46 | 0.43 | 0.39 | 0.27 | 0.33 | 0.19 |
| DINO | 0.42 | 0.37 | 0.34 | 0.36 | 0.26 | 0.32 |
| Texture (Gram) | 0.79 | 0.68 | 0.53 | 0.58 | 0.62 | 0.52 |
| Texture (mean, std) | 0.76 | 0.69 | 0.54 | 0.60 | 0.64 | 0.52 |

Full table: Kaggle output `summary.csv` and `results_per_query.csv`.

## Reading (small numbers: 16 images per cell for subjects, 25 to 32 for objects; no statistical test)

1. **CLIP and DINO depend on the subject, texture does not.** In condition A, going from Sisley subjects to objects,
   the share of Sisley drops from 0.69 to 0.46 (CLIP) and 0.74 to 0.55 (DINO); texture stays around 0.5.
   This is the expected behaviour of content features against texture features.
2. **But texture hardly recognizes Sisley among impressionists.** Its score stays near 0.5, barely above its own
   control (0.44 in condition C) and chance (0.40). It seems to capture "impressionist painting", not "Sisley".
   Step 2 of the protocol (texture identifies the painter) is not supported so far, at least between close painters.
3. **Custom Diffusion also transmits subjects.** In condition A, several object prompts produce Sisley landscapes:
   "a clock" gives river landscapes without any clock; bicycles and cars appear in village scenes. Cat, teapot, guitar
   and typewriter keep the object with an impressionist touch. Object prompts are therefore not pure style: the
   intuition from figure 8 of the paper is confirmed. Before step 1, object images must be checked (blind judgment)
   or prompts adapted (for example "a close-up painting of X on a plain background").
4. **Surprise at the source level: texture is the only method above chance.** On Sisley subjects, among the
   Sisley paintings of its top 10, 79 % are training paintings with our model, 68 % with the name prompt, 53 % without
   style (this is the measure defined above the table, not a ranking of all 24 Sisley paintings). The gap
   between A and B (0.79 against 0.68) may be an influence signal; the B score above 0.5 shows that the training
   paintings are also closer than the twins to any Sisley-like image (selection of the first 12 WikiArt paintings).
   CLIP and DINO are below 0.5 everywhere. To be confirmed on more painters, always with condition B as control.
5. **Safety checker.** It blacked out 7 generated images (cat, chair) in condition A. For the main runs: disable it or change
   these prompts, and report it.

## Consequences for the protocol (to discuss)

- The prompt-type manipulation works and gives the "cause" result of step 1 for CLIP and DINO.
- Object prompts need a check that the object is there and no Sisley landscape took over.
- The texture descriptor as it is does not separate close painters: either test other layers or patch-based Gram
  statistics, or report it as a negative result.
- The source level becomes the most interesting result: keep the twins and condition B in the main experiment.

## Update, 21 December

- Condition B is dropped from the main experiment: Stable Diffusion may have seen the WikiArt paintings, so B does not
  isolate our 12 paintings. The source-level control becomes the images of the other painters' models, and the split
  between training paintings and twins becomes random (here: first 12 of the WikiArt stream against the next 12).
- The source level of the main experiment uses all 24 paintings of the painter (see `docs/protocol.md`), not the top 10.

## Re-analysis, 21 December: confidence intervals and corrected reading

Per-image results (`results_per_query.csv`, 548 rows), 95 % bootstrap intervals resampling prompts. Only 4 subject
prompts and 8 object prompts: the intervals are indicative.

Share of Sisley paintings in the top 10 (chance 0.40):

| Method | A subjects | A objects | B subjects | B objects | C subjects | C objects |
| --- | --- | --- | --- | --- | --- | --- |
| CLIP | 0.69 (0.62, 0.74) | 0.46 (0.31, 0.61) | 0.62 (0.57, 0.66) | 0.33 (0.19, 0.49) | 0.48 (0.36, 0.63) | 0.12 (0.09, 0.15) |
| DINO | 0.74 (0.67, 0.82) | 0.55 (0.43, 0.67) | 0.65 (0.57, 0.71) | 0.42 (0.28, 0.57) | 0.57 (0.47, 0.66) | 0.28 (0.18, 0.38) |
| Texture (Gram) | 0.50 (0.41, 0.59) | 0.54 (0.42, 0.65) | 0.51 (0.39, 0.60) | 0.44 (0.35, 0.51) | 0.50 (0.37, 0.62) | 0.44 (0.35, 0.55) |
| Texture (mean, std) | 0.52 (0.42, 0.62) | 0.51 (0.40, 0.60) | 0.53 (0.39, 0.61) | 0.46 (0.36, 0.53) | 0.50 (0.38, 0.62) | 0.42 (0.33, 0.51) |

Source level, intervals:

| Method | A subjects | B subjects | C subjects | A objects | B objects | C objects | A − B, subjects (paired) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLIP | 0.46 (0.38, 0.53) | 0.43 (0.32, 0.51) | 0.39 (0.22, 0.51) | 0.27 (0.13, 0.40) | 0.33 (0.15, 0.51) | 0.19 (0.03, 0.39) | +0.03 (−0.01, 0.05) |
| DINO | 0.42 (0.31, 0.55) | 0.37 (0.27, 0.46) | 0.34 (0.28, 0.45) | 0.36 (0.26, 0.44) | 0.26 (0.16, 0.35) | 0.32 (0.21, 0.44) | +0.05 (0.02, 0.09) |
| Texture (Gram) | 0.79 (0.64, 0.89) | 0.68 (0.58, 0.75) | 0.53 (0.47, 0.59) | 0.58 (0.44, 0.70) | 0.62 (0.52, 0.70) | 0.52 (0.47, 0.59) | +0.11 (0.05, 0.17) |
| Texture (mean, std) | 0.76 (0.62, 0.87) | 0.69 (0.59, 0.76) | 0.54 (0.48, 0.59) | 0.60 (0.46, 0.72) | 0.64 (0.56, 0.72) | 0.52 (0.47, 0.57) | +0.06 (0.01, 0.12) |

Corrections to the reading above:

1. **Point 1 holds.** The drop from subjects to objects in condition A is 0.22 (0.06, 0.38) for CLIP and 0.19
   (0.06, 0.34) for DINO; none for texture.
2. **New: the represented thing alone is enough.** On Sisley subjects painted by the base model without any style
   (C subjects), DINO gives 0.57 and CLIP 0.48, against 0.28 and 0.12 on objects. CLIP and DINO also react to the
   manner (objects: C 0.12, B 0.33, A 0.46 for CLIP), part of which is due to landscapes replacing the object.
3. **Point 2 is stronger than written:** texture gives the same share with Sisley's manner (0.50 to 0.54) as without
   any style (0.44 to 0.50). It did not detect the manner.
4. **Point 4 must be corrected.** Most of the 0.79 is not due to our training: the base model with the name, never
   trained on our 12 paintings, already gives 0.68 on subjects and 0.62 on objects, and DINO is below 0.5 in every
   condition. This is the bias of the split (first 12 of the WikiArt stream against the next 12). The part due to
   training is A − B: +0.11 for texture on the 4 subject prompts, about −0.04 on objects (0.58 against 0.62), and
   +0.05 for DINO. Texture is not established as the descriptor that finds the works; a split of 12 against 12 can be
   far from 0.5 without any training effect, so the source level needs a matched control for each painter.
