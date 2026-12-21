# Work plan

Experimental protocol (three experiments in logical order): [docs/protocol.md](protocol.md).

Tick boxes as we go. S = Salomé, T = Téodora.

## Setup (Friday 18 December)

- [ ] S: push this repository to GitHub, invite Téodora
- [ ] S and T: Kaggle accounts verified by phone
- [ ] T: run `notebooks/tests/00_check_data_access` (download the paper's data)
- [ ] S or T: run `notebooks/tests/01_check_custom_diffusion` as a saved version (one painter)
- [ ] S and T: confirm the list of painters in `src/configs/painters.yaml`

## Deep Learning block (Wednesday 23 to Sunday 27 December)

### Wednesday 23
- [ ] S: collect about twelve paintings per painter (WikiArt)
- [ ] S: launch Custom Diffusion on all painters as saved versions (runs overnight)
- [ ] T: reproduce CLIP and DINO on Artchive with the authors' code
- [ ] T: compare with Table 4 of the paper
- [ ] S and T: 30 minutes to go through Custom Diffusion and the evaluation protocol

### Thursday 24 (half day)
- [ ] S: check the trained models, launch generation (about 40 images per painter)
- [ ] T: texture descriptors (Gram matrices) on Artchive

### Friday 25
- [ ] Rest; at most, launch feature extraction on our data

### Saturday 26
- [ ] S: evaluation on our data, candidates = similar painters (CLIP, DINO, texture)
- [ ] S: painter confusion matrix, famous vs. lesser-known painters
- [ ] T: contrastive mapper, trained and tested on Artchive (optional)
- [ ] S and T: choose the 2 or 3 poster figures

### Sunday 27
- [ ] S and T: complete poster, proofreading
- [ ] S and T: upload the poster the same evening (deadline 28 December)

## January
- [ ] Report (5 pages max)
- [ ] 5-minute video
- [ ] Clean up the code, add links to the course Excel file before 31 January

## Decisions to make together
- **Candidate set for comparing methods.** The paper searches the source among one million
  LAION images plus the training images of the query's model. Features of these LAION images are provided
  for the encoders of the authors' code (DINO, CLIP, MoCo, ViT, SSCD: to check when unpacking). Texture features would require
  downloading those images and recomputing everything: too heavy. Proposal:
  1. reproduction of CLIP and DINO with the million LAION images (as in the paper);
  2. comparison of CLIP, DINO, texture and mapper with **exemplars only** as candidates
     (all Artchive paintings, then all our Impressionist paintings).
  This way every method is judged on the same candidate set.
- **Final list of painters** (`src/configs/painters.yaml`).
- **Who owns what** during the 23 to 27 December block.

## Fallback plans
- Custom Diffusion runs out of memory: `--use_8bit_adam`, then `--resolution=384`, then LoRA.
- The paper's data cannot be downloaded: cite their numbers, reproduce on our dataset only.
- The mapper does not work: it becomes future work.
