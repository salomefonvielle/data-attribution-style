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

**Is the style recognizable? No.** The training paintings are pale, light and airy; the generated images are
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
