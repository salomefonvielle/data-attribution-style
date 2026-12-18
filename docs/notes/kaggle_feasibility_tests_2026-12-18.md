# Feasibility tests on Kaggle (18 December 2026)

Both test notebooks were run as saved versions (*Save & Run All*), private, on **GPU T4 x2**, Internet on.
They were uploaded from `notebooks/tests/` without any change.

| Notebook | Kaggle (private) | Result | Duration |
| --- | --- | --- | --- |
| `00_check_data_access` | `salomfonvielle/dl-test-00-check-data-access`, version 1 | **Failed**: disk full while extracting | 355 s |
| `01_check_custom_diffusion` | `salomfonvielle/dl-test-01-check-custom-diffusion`, version 1 | **Success** | 805 s |

## 00. Access to the paper's data

| Item | Result |
| --- | --- |
| Mapper weights (CMU) | reachable (HTTP 200), 0.91 GB announced. Not downloaded: the run stopped before cell 4 |
| LAION features, 1M images (CMU) | reachable (HTTP 200), 13.42 GB announced |
| Original paintings, `exemplar` (Google Drive) | **download OK, not blocked**: `exemplar.tar.gz` is **17.5 GB**, downloaded in 2 min 30 s (116 MB/s) |
| Extraction of `exemplar` | **fails**: `No space left on device`. The archive alone takes most of the ~20 GB of `/kaggle/working`, and it contains every dataset of the paper (`bamfg`, `artchive`…), not only Artchive. The notebook then crashed (`OSError: [Errno 28]`) |
| Generated images, `testset` | not tested (run stopped before) |

So the Google Drive issue reported on GitHub does not affect us; the real constraint is disk space.

**Next try** (not run yet): download into `/tmp` instead of `/kaggle/working`, extract only Artchive
(`tar -xzf exemplar.tar.gz exemplar/artchive`, after `tar -tzf … | head` to check the paths), delete the archive,
and save the result as a private Kaggle dataset so it is downloaded only once. Same for `testset`.

## 01. Custom Diffusion on Sisley

| Measure | Value |
| --- | --- |
| GPU | Tesla T4, 15 GB (2 visible, training uses one: `--num_processes 1`) |
| Collecting 12 Sisley paintings (WikiArt streaming) | 437 s, after scanning 20,214 images (`alfred-sisley`, label 42) |
| Training (250 steps, 512 px, fp16, batch 1, accumulation 2) | **3.6 min** |
| Peak GPU memory | **7.4 GB**: fits easily, no fallback needed |
| Outputs | `pytorch_custom_diffusion_weights.bin` 77 MB, `<new1>.bin` 152 MB (it holds the whole token embedding matrix) |
| Generation (50 steps) | 8 images in 65 s, **8.1 s per image** |

![Training paintings](../../results/figures/test01_sisley_training_paintings.jpg)
![Generated images](../../results/figures/test01_sisley_generated.jpg)

**Is the style recognizable? No** (see the follow-up runs below). The training paintings are pale, light and airy; the generated images are
saturated, high contrast, closer to a generic "painting" or Fauvist look. The pipeline works, the style is not learned.
Likely cause: the learning rate. The notebook uses `1e-5` without `--scale_lr`, while the diffusers example scales it
by the batch size and the paper trains with an effective rate of about `8e-5`. To test next: add `--scale_lr` or set
`--learning_rate=5e-5`, maybe 500 steps; compare with the settings of the October run
(`DL_custom_diffusion_sisley`, which gave usable weights); and run the "Alfred Sisley" baseline without our weights.

### Estimate for 10 painters × 40 images

Per painter: about 4 min of training, 40 × 8 s ≈ 5.5 min of generation, plus 1 to 2 min of model loading,
i.e. about **11 min of GPU**, so **about 2 GPU hours** for 10 painters (out of 30 h per week), even with twice as many steps.
WikiArt collection should be done **once for all painters, on a CPU session**: the scan took 7 min for Sisley alone and
counted against the GPU quota. Storage: about 230 MB of weights per painter, 2.3 GB in total, to keep in a Kaggle dataset.

## Follow-up: versions 2 and 3 of notebook 01 (same evening)

| Version | Change | Training | Peak memory | Images |
| --- | --- | --- | --- | --- |
| 1 | settings above (lr 1e-5, not scaled) | 3.6 min | 7.4 GB | saturated, not Sisley |
| 2 | effective batch 8 and `--scale_lr`, so lr 8e-5 as in the paper | 9.6 min | 7.5 GB | **almost identical to version 1** |
| 3 | same, without gradient checkpointing (batch 1, 8 accumulation steps), plus a weight diagnostic | 8.1 min | 7.5 GB | **almost identical to versions 1 and 2** |

Diagnostic of version 3 (cell after training):
- the 32 trained key/value matrices moved by **4.7 %** on average (up to 11 %) relative to Stable Diffusion 1.4;
- the `<new1>` embedding moved far from its initialization `art` (cosine 0.55).

**Conclusion: training works, generation does not use what was learned.** With the same seeds, three models trained with
very different learning rates give nearly the same images; with weights that changed this much, that is only possible if the
trained weights are not applied when generating. The suspect is therefore the loading cell
(`pipe.unet.load_attn_procs` and `pipe.load_textual_inversion`), not training, not the learning rate, not the GPU.

![Version 2](../../results/figures/test01_v2_sisley_generated.jpg)
![Version 3](../../results/figures/test01_v3_sisley_generated.jpg)

**Baseline** (Stable Diffusion 1.4 without any training, "in the style of Alfred Sisley"): already a convincing Sisley
(pale skies, reflections, light touch). Useful for the project: for famous painters the base model already knows the style,
which is exactly the famous vs. lesser-known contrast we want to study.

![Baseline](../../results/figures/test01_v2_baseline_sd14.jpg)

**Next check** (a few minutes of GPU, no retraining): load the version 3 weights from the notebook output, print the
attention processor classes of `pipe.unet` and `pipe.tokenizer.tokenize('<new1>')`, then generate the same prompt and seed
with and without the weights and measure the pixel difference.

## Resolution: notebook 02, the loading bug (same evening)

`notebooks/tests/02_check_weight_loading.ipynb` reuses the weights of version 3 of notebook 01 (Kaggle notebook output added as input), without retraining.

- **Version 1:** after `pipe.unet.load_attn_procs(...)`, every attention processor is still `AttnProcessor2_0`. With diffusers 0.30.3 this call returns without error but **does not install the Custom Diffusion layers**: the trained key/value weights were ignored in every generation of notebook 01.
- **Version 3 (fix):** `src/custom_diffusion.py` installs `CustomDiffusionAttnProcessor2_0` by hand, as the training script does.
  Result: 32 key/value tensors loaded (the 16 other entries of the file belong to self-attention layers, which are not trained);
  processors become `CustomDiffusionAttnProcessor2_0`; the `<new1>` token is loaded correctly (cosine 1.0000 with the file).
  Mean pixel difference with the base model: 54 out of 255, against nearly 0 before.

![Weights loaded by hand](../../results/figures/test02_sisley_generated_fixed_loading.jpg)

**The style is now learned:** pale skies, reflections on the water, light broken touch, trees and village streets typical of Sisley.
The cat on red (bottom right) keeps more of the generic look: subjects far from the painter's work carry the style less well.

**Feasibility: confirmed.** Use `load_custom_diffusion` from `src/custom_diffusion.py` instead of `load_attn_procs` in every generation notebook.
Settings to keep for training: effective batch 8, `--scale_lr` (lr 8e-5), 250 steps, about 8 to 10 min on a T4, 7.5 GB.
