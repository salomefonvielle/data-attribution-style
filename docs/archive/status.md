# Where we are: the protocol, step by step, with the answers

State on 22 December 2026, 11:00. This file follows [protocol.md](protocol.md) in order. For each question: what was
run, the answer, and where to find the numbers. Values are `estimate [95 % interval]` (bootstrap on painters, then
prompts). All tables are in [`results/tables/`](../results/tables/), all figures in [`results/figures/`](../results/figures/).

How to read the three measures (detail in the protocol):

- **Painter level**: share of the painter's own paintings among the 10 most similar of the 480. Chance 0.05.
- **Effect of training**: a painting of lot A is ranked before a painting of lot B, for the images of model A, minus the
  same for model B. 0 means the descriptor cannot tell which paintings were used.
- **Recall@10** (the paper's measure): share of the 12 training paintings in the top 10. Chance 0.02; 0.42 if the
  painter is found but his paintings come in random order.

## The question

For a model customized on a painter, what do attribution methods actually retrieve: what is represented, a style, or the
works themselves?

**Short answer so far.** Methods based on similarity find what is represented and the painter, and very little of the
works that were actually used. A learned mapper (the paper's, or ours trained for exactly this) does not change that.

## Data (done, 21 December)

| What | Result | Notebook | Kaggle |
| --- | --- | --- | --- |
| Paintings | 20 painters × 24 paintings (lots A and B of 12), 512 × 512 | 03, 04 | `DL_03_collect_paintings`, `DL_04_select_paintings` (v3) |
| Models and images | 40 models (A and B), 6 extra for training length, 3,808 images | 05 | `DL_05_train_and_generate` (pilot), `DL_05_generate_part1`, `_part2`, `_part3_catchup` |
| Descriptors | CLIP B/32 and B/16, DINO, ViT, CSD, SSCD, texture (2 versions) | 06 | `DL_06_extract_features` |

Two trainings (Monet A, Van Gogh A) failed at the first start: two trainings asked for the same network port at the
same second. They were run again and succeeded; nothing else is affected. Pilot and checks:
[notes/pilot_sisley_2026-12-21.md](notes/pilot_sisley_2026-12-21.md).

## Step 1. Reproduction on the paper's data

**Not done yet. Required by the course** ("reimplement the method": a reimplementation is checked on the authors' data).

| Piece | State |
| --- | --- |
| Artchive paintings (3,081) | Downloaded (output of `DL_02_reproduce_data`, version 2) |
| Authors' mapper weights and LAION features (CLIP, DINO, ViT) | Downloaded on 21 December at 21:15 (output of `DL_02_reproduce_laion`, version 2) |
| Artchive generated images | Google Drive refused them for 9 hours. **Found on Hugging Face** (`sywang/GenDataAttribution`, `synth_test`, 78 GB in 8 parts). Probe running on 22 December morning: speed 30 MB/s, 150 GB of disk available on Kaggle |

Plan, if the archive can be extracted:
1. The authors' evaluation, their code unchanged: CLIP, DINO, ViT, without and with their mapper, against their Table 4
   (CLIP without mapper, ChatGPT prompts: Recall@10 0.234).
2. Check of **our** mapper: trained on part of the 255 Artchive artists, tested on the others, compared with the authors'
   mapper on the same artists.
3. Optional: the same measure with the 3,081 paintings of all artists as candidates.

Notebook: [`notebooks/02_reproduce_artchive.ipynb`](../notebooks/02_reproduce_artchive.ipynb) (to be adapted to the
Hugging Face archive).

## Step 2. What existing descriptors rely on

All from notebook 07 (`DL_07_evaluate`, version 2). Detail: [notes/results_2026-12-21.md](notes/results_2026-12-21.md).

### 2a. Do generalist descriptors rely on what is represented? **Yes.**

Painter level, images of the painter's model:

| Descriptor | Subject the painter paints | Subject he never paints | Objects |
| --- | --- | --- | --- |
| CLIP B/32 | 0.434 | 0.050 | 0.116 |
| ViT | 0.384 | 0.038 | 0.157 |
| DINO | 0.456 | 0.112 | 0.181 |
| CSD | 0.536 | 0.200 | 0.291 |

- When the subject is not one of the painter's, CLIP and ViT fall to chance (0.05). The manner alone is not enough for
  them.
- Effect of what is represented (present minus absent): CLIP 0.254 [0.163, 0.345], ViT 0.245, DINO 0.219, CSD 0.207.
- Effect of the manner (his model minus no style, on subjects): CSD 0.308 [0.221, 0.394], the largest; CLIP 0.171.

Table: `step2a_represented_and_manner.csv`. Figure 2.

### 2b. Does the learned style descriptor (CSD) find the style? **It is the best at it, but it confuses close painters.**

- CSD reacts the most to the manner (above) and finds the painter best overall (0.323 against 0.156 for CLIP).
- Confusion (figure 5): images of the 10 other-style painters find their own painter (0.47) or a painter of the same
  group (0.49), almost never an impressionist (0.05). Images of the 10 impressionists find their own painter in 0.18 of
  the cases only, other impressionists 0.31, other styles 0.51.
- Van Gogh's paintings come up for 8 of the 10 impressionists (0.14 to 0.24), as often as their own painter or more for
  7 of them. Error of the descriptor or real influence of Van Gogh through what Stable Diffusion already knew? Not
  verifiable with similarity alone.

Tables: `step2d_confusion_summary.csv`, `confusion_csd.csv`. Figure 5.

### 2c. Fame (side experiment, measured with the "name" images). **The paper's "label noise" depends on fame.**

| CSD | Famous painters | Lesser-known painters |
| --- | --- | --- |
| Name in the prompt, minus no style | 0.388 [0.208, 0.574] | 0.142 [0.068, 0.213] |
| Our model, minus the name | -0.067 [-0.128, -0.012] | +0.082 [0.009, 0.180] |

- Writing the painter's name finds him as well as our trained model (CSD 0.315 against 0.323).
- For famous painters the name does better than our model; our training adds something only for lesser-known painters.

Table: `step2b_name_and_fame.csv`. Figure 3.

### 2d. Do existing descriptors find the works? **A little, the same for all.**

Effect of training (0 = cannot tell lot A from lot B):

| CSD | SSCD | DINO | Texture | ViT | CLIP B/16 | CLIP B/32 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.106 [0.084, 0.130] | 0.104 | 0.090 | 0.077 to 0.081 | 0.061 | 0.043 | 0.034 [0.026, 0.044] |

- Non-zero for every descriptor. In probabilities: a training painting comes before another painting of the same painter
  about 55 times in 100 instead of 50.
- Control: with the "name" images, which saw neither lot, the value is 0.49 to 0.50 for all descriptors, as it should be.
- Same effect for famous and lesser-known painters, for subjects and objects.
- Recall@10 (the paper's measure): CSD 0.156 [0.118, 0.200], SSCD 0.107, DINO 0.100, ViT 0.078, CLIP 0.073.

Tables: `step2c_effect_of_training.csv`, `step3_recall_and_pairs.csv`. Figure 1.

## Step 3. Our proposal: texture, then combinations

### 3a. Texture. **No.**

Weaker than CSD everywhere (effect of training 0.077, Recall@10 0.084). It adds nothing to any pair (below).

### 3b. The five pairs fixed in advance. **No pair beats CSD alone. Our prediction is not confirmed.**

From notebook 07, Recall@10:

| Method | Recall@10 | Comment |
| --- | --- | --- |
| CSD alone | 0.156 [0.118, 0.200] | best single descriptor |
| Control: CSD then CSD (two stages, one descriptor) | 0.193 [0.146, 0.244] | +0.037 [0.022, 0.054] |
| Best fixed pair: CSD then DINO | 0.188 | below the control |
| Weighted sums of the fixed pairs | 0.093 to 0.159 | at most +0.002 over the better descriptor |
| Exploratory, not fixed in advance: CSD + SSCD | 0.171 [0.133, 0.213] | effect of training 0.124 [0.101, 0.148] |

- Ranking in two stages (first the painter, then his paintings) improves Recall@10, but the gain comes from the ranking,
  not from a second descriptor. It needs the painter of each candidate, which the paper's setting does not have.

Table: `step3_recall_and_pairs.csv`. Figure 4.

### 3c. The paper's mapper, reimplemented. **It helps CLIP find the painter, not the works.**

The authors do not release their training code; reimplemented from the paper (notebook 08).

First test, leave one painter out among the 480 paintings (`DL_08_train_mapper`, stopped by Claude after the single
descriptors): unfair to the mapper, which has seen 456 of the 480 candidates. Kept as a check only (it gives back
notebook 07 exactly). Table `mapper.csv`, figure 7.

Fair test, candidates never seen by the mapper (`DL_08b_mapper_unseen_candidates`): 5 folds of 4 painters, trained on 16,
each image searched among the 96 paintings of its fold. Recall@10 chance 0.10.

| Descriptor | Recall@10 as it is | With mapper | Effect of training as it is | With mapper |
| --- | --- | --- | --- | --- |
| CLIP B/32 | 0.192 | 0.296 (+0.104 [0.061, 0.148]) | 0.034 | 0.066 |
| ViT | 0.200 | 0.258 | 0.061 | 0.069 |
| DINO | 0.233 | 0.272 | 0.090 | 0.080 |
| CSD | 0.318 | 0.323 | 0.106 | 0.055 (-0.051 [-0.073, -0.030]) |
| SSCD | 0.241 | 0.192 | 0.104 | 0.064 |

- The mapper makes CLIP find the painter (painter level 0.43 to 0.66). It does not help CSD and halves its effect of
  training. No mapper beats CSD as it is.
- Limit: 32 models for training; the paper trains on thousands. The authors' own mapper (now downloaded) can be applied
  to our painters to check this limit.

Table `mapper_unseen_candidates.csv`, figure 8.

### 3d. The mapper with the painter's other lot as wrong answers. **No. Criterion fixed in advance not met.**

Added on 21 December after 3c and written in the protocol before running (`DL_10_mapper_same_painter`, notebook 10).

| Descriptor | Effect of training as it is | Paper's loss | + same painter | Same painter only |
| --- | --- | --- | --- | --- |
| CSD | 0.106 | 0.055 | 0.055 | 0.036 |
| SSCD | 0.104 | 0.064 | 0.036 | 0.042 |
| DINO | 0.090 | 0.080 | 0.070 | 0.047 |
| CLIP B/32 | 0.034 | 0.066 | 0.068 | 0.029 |
| CSD + SSCD | 0.124 | 0.063 | 0.054 | 0.066 |

- Criterion for CSD: effect -0.051 [-0.074, -0.028] against CSD as it is, Recall@10 -0.005 [-0.048, 0.037]: not met.
- The new term alone learns the 16 training painters by heart (loss from 0.5 to 0.1) and does not transfer to new
  painters (Recall@10 of CSD falls to 0.140).
- Reading: what tells the 12 used paintings from the 12 others is specific to each painter and his lots. With these
  descriptors and 16 painters, no linear map learns a rule that transfers.
- Check: the "paper's loss" variant gives back exactly the numbers of 3c.

Table `mapper_same_painter.csv`.

## Side experiments

| Experiment | State | Answer |
| --- | --- | --- |
| Training length (Sisley, Rembrandt, Pirosmani; 125, 250, 1,000 steps) | done | The effect of training is already there at 125 steps, the paper's setting (CSD 0.145, 0.162, 0.163). It is not a matter of memorizing. Wide intervals (3 painters). Figure 6 |
| Fame | done | 2c |
| Blind visual check (240 images) | **not done** | |

## Not done, compared with the protocol

- Step 1 (in progress, see above).
- Mapper trained on the paper's Artchive set and tested on our painters: needs step 1.
- The measure with the 3,081 Artchive paintings as candidates: needs step 1.
- Blind visual check.

## Possible extension (outlook in the protocol)

D-TRAK: attribution through the model's gradients instead of image similarity. Measured with the effect of training only
(24 paintings per model). Estimated 1 to 2 GPU hours. Not started.

## Map of the files

| Notebook | Kaggle (all private) | Output in the repository |
| --- | --- | --- |
| 02 reproduce | `DL_02_reproduce_data`, `_laion`, `_synth`, probes `DL_02_probe_downloads`, `DL_02_probe_huggingface` | none yet |
| 03, 04 data | `DL_03_collect_paintings`, `DL_04_select_paintings` | |
| 05 models and images | `DL_05_*` (4 notebooks) | notes/pilot_sisley |
| 06 descriptors | `DL_06_extract_features` | notes/first_look |
| 07 measures | `DL_07_evaluate` (v2) | `step2*`, `step3*`, `side*`, `confusion*` tables |
| 08 mapper | `DL_08_train_mapper` (unfair test), `DL_08b_mapper_unseen_candidates` (fair test) | `mapper.csv`, `mapper_unseen_candidates.csv` |
| 09 tables and figures | `DL_09_tables_and_figures` | figures 1 to 8 (redrawn locally by `src/make_figures.py`) |
| 10 mapper, same painter | `DL_10_mapper_same_painter` | `mapper_same_painter.csv` |

GPU quota: Kaggle showed 16 hours left on 21 December at 22:15, before notebook 10 (about 26 minutes of GPU).
