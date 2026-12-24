# Experimental protocol

Version of 21 December 2026. Facts about the paper: [notes/paper_checked_2026-12-21.md](notes/paper_checked_2026-12-21.md).
Earlier tests: [notes/](notes/).

## Question

**For a model customized on a painter, what do attribution methods actually retrieve: what is represented, a style, or
the works themselves?**

The paper (Wang et al., ICCV 2023) looks for a model's training paintings among one million random web images. It never
asks a method to separate them from **other paintings by the same painter** or by **close painters**. We do.

| Step | Question | Data |
| --- | --- | --- |
| 1. Reproduction | Are the works retrieved, in the paper's setting? | the paper's (Artchive) |
| 2. Existing descriptors | Generalist descriptors: do they rely on what is represented? Learned style descriptor: does it retrieve the style? Does either find the works? | ours |
| 3. Our proposal | Texture, which the paper does not test, then combinations: do they find the works? | ours |

Steps 2 and 3 are readings of one table: one row per generated image, one column per method, ranks of the 480 paintings.

## Data

**Painters.** 20 painters (`src/configs/painters.yaml`), four groups of five: impressionists / other styles × famous /
lesser known. "Famous" is our estimate; it is measured below.

**Paintings.** For each painter, 60 WikiArt works drawn at random (`notebooks/03`), from which the first 24 paintings in
colour are kept (`notebooks/04`): no drawings, prints, design sketches or nudes. The first 12 form **lot A**, the next 12
**lot B**. All works are 512 × 512 centre crops. Candidates: the 480 paintings.

**Models.** Two Custom Diffusion models per painter on Stable Diffusion 1.4: **model A** trained on lot A, **model B**
trained on lot B. Settings validated on 18 December (batch 1 × 8 accumulation steps, learning rate 1e-5 with
`--scale_lr`, 250 steps, no regularization images, prompt "a picture in the style of <new1> art"). The painter's name is
never used. Weights are loaded with `src/custom_diffusion.py` (`load_attn_procs` silently ignores them).

**Prompts**, the same for all painters (`notebooks/05`):
- 6 subjects, one per WikiArt genre: a landscape, a portrait, a city street, a still life, an everyday scene with
  several people, a religious scene. For each painter a subject is **present** (at least 2 works of this genre in each
  lot), **absent** (none in his 24 works) or unclear (left out of the comparison);
- 8 objects absent from all paintings, alone on a plain background: bicycle, typewriter, car, telephone, robot,
  airplane, microscope, helicopter. Template: "a close-up painting of X on a plain background".

**Generated images**, 4 per prompt, same seeds everywhere:

| Cell | Model | Style in the prompt | Images |
| --- | --- | --- | --- |
| Model A | painter's model A | "in the style of <new1> art" | 20 × 56 |
| Model B | painter's model B | "in the style of <new1> art" | 20 × 56 |
| Name | base model | "in the style of [painter's name]" | 20 × 56 |
| No style | base model | none | 112, once for all painters |

About 3,500 images. Safety checker disabled; reported.

## Measures

For each generated image, a method ranks the 480 paintings by similarity.

- **Painter level:** share of the right painter's 24 paintings in the top 10. Chance: 0.05.
- **Source level:** among the painter's 24 paintings, probability that a painting of lot A is ranked before a painting of
  lot B. The **effect of training** is this value for the images of model A minus the same value for the images of
  model B. Zero if the method cannot tell which lot was used; any preference for one lot that does not come from
  training cancels out.
- **As in the paper:** Recall@10 and mAP, the 12 paintings of the lot used for training being the correct answers.
  Reading scale for Recall@10: 0.02 by chance; 0.42 when the right painter is found but his paintings come at random;
  0.83 at best.
- **Uncertainty:** 95 % bootstrap intervals, resampling painters, then prompts. Results for the 20 painters, then per group.

## Step 1. Reproduction on the paper's data

Run the authors' evaluation code unchanged on their Artchive test set (255 artist models, images already generated) for
CLIP, DINO and ViT, with and without their mapper weights. **Success:** their Table 4 within a few points (CLIP: 0.234
Recall@10 on ChatGPT prompts). Then the same measure with the 3,081 paintings of all artists as candidates.

## Step 2. What existing descriptors rely on

**Generalist descriptors (CLIP, DINO, ViT).** The painter level is compared across four cells: subject present or
absent, with the painter's manner (his model) or without any style (base model).
- Effect of what is represented: present minus absent.
- Effect of the manner: his model minus no style.
- On Sisley (test of 19 December) both effects exist: a river painted without any style is already attributed to
  Sisley by DINO (0.57 against 0.28 for objects; chance 0.40).

**Learned style descriptor (CSD).** Same cells: a style descriptor should react to the manner, not to the subject.
Then the painter confusion matrix: are close painters (Sisley, Monet, Pissarro) confused more than distant ones?

**Copy-detection descriptor (SSCD, Pizzi et al. 2022).** Built to tell whether an image is a copy of another one, so it
looks for the trace of a particular image rather than for a style. It is one of the paper's descriptors (among the weakest
of its Table 4 on Artchive: 0.171 Recall@10). Added on 21 December, after the images were generated and looked at but before any measure,
because the trace of a lot of 12 paintings looked weak. It joins the single descriptors; the five pairs of step 3 are
unchanged.

**Do they find the works?** Source level and effect of training, for each descriptor.

## Step 3. Texture and combinations

**Texture** (VGG Gram matrices; channel means and standard deviations as a light variant): a fixed formula, never
trained on artists, with the position of the patterns discarded, hence explainable by construction. It goes through the
same tests as the others. On Sisley it did not detect the manner, and its apparent success at the source level was
mostly a bias of the split; nothing is assumed.

**Combinations.** Five pairs fixed in advance: DINO + texture, DINO + CSD, CLIP + texture, CLIP + CSD, CSD + texture.
- Two stages: one descriptor orders the painters (mean similarity of each painter's 5 most similar paintings; 5 fixed
  before any result), the other ranks the paintings of each painter (both orders). The order within a painter, hence
  the effect of training, is that of the second descriptor.
- Weighted sum of the standardized similarities, the weight (0 to 1 by steps of 0.1) chosen on 19 painters for the best
  Recall@10 and tested on the 20th.
- CLIP in the pairs is ViT-B/32, the model of the authors' code, until the reproduction says which one matches the
  paper's table; the texture is the Gram version.
- Learned: the paper's mapper, reimplemented (the training code is not released). Trained on the paper's Artchive test
  set without our painters and tested on ours; and trained on our painters, leaving one out.

**Prediction, written before the results:** generalist + texture wins on present subjects, CSD + texture on absent
ones. **Success:** a combination beats the best single descriptor on Recall@10, with a positive effect of training.
Either outcome is a result: a combination finds the works, or looking alike is not having been used.

**Added on 21 December, 22:15, after the results of the mapper and before running this test (archived on 23 December: `attempts_to_improve/12_mapper_same_painter`).** In the fair
test of the mapper (candidates never seen), the paper's loss helps CLIP find the painter but halves the effect of
training for CSD and SSCD. In that loss almost every wrong answer is a painting of another painter. Change: add a second
term where, for each generated image of model A of a painter, the 12 paintings of lot A are the right answers and the 12
of lot B the wrong ones (and the reverse for model B); softmax over the 24 paintings, temperature 0.1, weight 1. Same
fair test, descriptors CSD, SSCD, DINO, CLIP ViT-B/32, and CSD + SSCD. **Success, for CSD:** the effect of training is
above that of CSD as it is (0.106), the 95 % interval of the difference above 0, and Recall@10 not lower by more than
0.02. Variants reported: the paper's loss alone (must give back the mapper reimplemented on our painters, archived on 23 December: `attempts_to_improve/08_mapper_trained_on_our_painters`) and the new term alone.

## Side experiments

- **How much training (3 painters fixed in advance: Sisley, Rembrandt, Pirosmani):** model A trained 125 steps (as the
  paper), 250 and 1,000. If the effect of training
  appears only when the model is trained far too much, attribution by similarity works when the model memorizes.
- **Fame:** the painter level of the "name" images measures what Stable Diffusion already knew of each painter. Results
  are then read against this value.
- **Visual check:** blind judgment by both of us on 240 images: is the subject there, is the brushwork visible?

## Limits to state

- 20 painters, 12 + 12 paintings each: wide intervals.
- "Present" and "absent" rely on WikiArt genre labels, which are imperfect.
- Web-trained models (Stable Diffusion, CLIP, CSD) may have seen reproductions of famous paintings.
- Works excluded by a colour rule and by hand (list in `notebooks/04`).
- Our Custom Diffusion training is longer than the paper's (250 steps against 125).
- With a painter's model, a sky or a field still appears behind about half of the objects (pilot on Sisley): the object
  prompts reduce the painter's subjects, they do not remove them.

## Outlook

Similarity is not influence: methods that look inside the model (D-TRAK; unlearning, Wang et al. 2024).

## Computing budget

Kaggle, 30 GPU hours per week (shared with another course). Measured on the pilot: 1.8 s per training step and 7.9 s per image
on one T4. Training and generation: 15 hours of single GPU; with one worker per GPU (T4 × 2), about 8 hours of quota, in
two notebooks of about 4 hours.
