# Pilot of the training and generation notebook (Sisley), 21 December 2026

Kaggle notebook `DL_05_train_and_generate`, version 1 (private, GPU T4 x2), 26 minutes, no failed job.

## What ran

| Cell | Model | Images | Time |
| --- | --- | --- | --- |
| Model A | Custom Diffusion on Sisley's lot A, 250 steps | 88 | training 444 s, generation 699 s |
| Name | base model, "in the style of Alfred Sisley" | 88 | 686 s |
| No style | base model | 88 | 685 s |

88 images = 22 prompts x 4: the 6 subjects, the 8 objects with the template "a close-up painting of X on a plain
background", and the same 8 objects with the plain template "a painting of X".
The 32 weight tensors of Custom Diffusion are loaded (checked in the log).

Measured cost on one T4: 1.8 s per training step, 7.9 s per image.

## What the images show

Reading of the sheets by eye, not a measure. The blind check by both of us is still to do.

- **Close-up template, model A.** The object is there in almost all 32 images and it fills the frame. A sky or a field
  still appears behind it in about half of the images (bicycle, car, airplane, helicopter); the typewriter, the robot and
  the microscope are mostly on a plain background. The brushwork is visible.
- **Plain template, model A.** The object is smaller and the scene takes more room: trees, a street, a riverbank. In a
  few images the scene dominates.
- **No style.** The objects are on plain backgrounds, with no landscape at all. So the landscape behind the objects comes
  from the style, not from the prompt: Sisley's 12 paintings are landscapes.
- **Name.** The images look close to those of model A. Stable Diffusion already knows Sisley. The portrait prompt gives a
  man in a suit, often in a frame.
- **Subjects.** The six subjects are all drawn, including those absent from Sisley's lots (portrait, still life,
  religious painting).

## Decisions

- The close-up template is kept for the object prompts, as planned. It reduces the landscape, it does not remove it; this
  goes in the limits.
- The plain template is dropped (it was only in the pilot).
- Full run launched the same day in two notebooks, `DL_05_generate_part1` (painters 1 to 10) and `DL_05_generate_part2`
  (painters 11 to 20): 40 models at 250 steps, the name images of the 20 painters, the no-style images (112), and the
  three training durations (125, 250, 1,000 steps) for Sisley, Rembrandt and Pirosmani. 3,808 images, about 4 hours per
  notebook, about 8 hours of GPU quota.
- Change made after the pilot, not tested before the full run: the GPU memory is released before each training, because a
  worker now trains several models in a row.

## Full run, check after 40 minutes

- Both notebooks run. The memory release works: each worker trains its second and third models (32 tensors each time).
- In both notebooks the first job of GPU 0 failed during its first minute (Monet lot A, Van Gogh lot A), while the first
  job of GPU 1, started at the same second, went through. In the pilot the two workers did not start a training at the
  same time. The training log is saved in the output of each notebook and is to be read when the runs end.
- Notebook 05 now starts the second worker 90 seconds after the first, tries a failed training a second time, and prints
  the end of the log of each failed training. A `jobs` mode runs an explicit list of jobs.
- Catch-up notebook `DL_05_generate_part3_catchup` (the two missing models) is ready and waits for a free GPU session:
  Kaggle allows two at a time.

## Full run, result (evening of 21 December)

| Notebook | Time | Images | Failed jobs |
| --- | --- | --- | --- |
| `DL_05_generate_part1` | 3 h 42 | 1,848 | 1 (Monet lot A, first job of GPU 0) |
| `DL_05_generate_part2` | 3 h 54 | 1,848 | 1 (Van Gogh lot A, first job of GPU 0) |
| `DL_05_generate_part3_catchup` | 19 min | 112 | 0 |

- Total: 3,808 images, as planned: 40 models at 250 steps (2,240), 6 models at 125 and 1,000 steps for Sisley, Rembrandt
  and Pirosmani (336), the name images of the 20 painters (1,120), the images without style (112).
- Every model loads its 32 weight tensors. One training of 250 steps takes about 7 minutes, 1,000 steps about 27.
- The catch-up run used the corrected notebook (second worker started 90 seconds after the first): both trainings went
  through at the first attempt.
- Cause, read in `logs/train_monet_A_250.log` (output of part 1, 21 December evening): `accelerate launch` opens a local
  port (29500) when it starts, even for one process on one GPU, and the two trainings started at the same second asked
  for the same port (`address already in use`). The training itself never began. Each training runs as one process on
  one GPU, so the models are not affected. The log of the Van Gogh job (part 2) has not been opened; the symptom is the
  same.
- The two caught-up models were trained and sampled in a separate session with the same code, seeds and settings.
- Overview sheet of part 1, by eye: all models give usable images; for a given prompt the composition is close from one
  painter to the next (same seeds); with a painter's model the painter's subjects come along (Cassatt's "landscape" is a
  woman with a hat in a field); the two models of a painter give different images.
- GPU quota used on 21 December: about 8.5 hours (18 hours left for the week).
