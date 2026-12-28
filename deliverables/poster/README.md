# Poster

A1 portrait (594 x 841 mm), in English, for the poster session of 5 January.

- `poster.pdf`: the poster to print (A1, one page). Made in a Claude design canvas; exported on 28 December (evening
  version: paper's method outline, Question / Test / Result in every block, numbered result figures).
- `poster_preview.png`: the same poster as an image (2245 x 3179 px).
- `web/poster.html` and `web/assets/`: the poster as a standalone HTML page with its images and figures; open it in a
  browser and print it to A1 with no margins to rebuild `poster.pdf`. Assets are named by their upload id.
- `web/figures/`: the scripts that drew the figures, run from the repository root with the table as first argument
  and the output image as second: Fig. 1 (`repro_bar.py`, output image only: its three values, CLIP with the mapper on
  10 Artchive painters, are those of `results/tables/0_reimplementation/regenerated_vs_theirs.csv`), Fig. 2
  (`levels_mapper.py`, mean of CLIP, DINO and ViT without and with the mapper, from
  `results/tables/1_evaluation_on_our_data/paper_method_levels.csv`), Fig. 3 (`crossed_2p.py`, CLIP, DINO and ViT, from
  `results/tables/2_understanding/crossed_use_style_subject.csv`) and Fig. 4 (`presence_4c.py`, from
  `results/tables/4_influence_by_construction/presence_among_impressionists.csv`).
- Pictures. Top band: image 4 of `sisley_dup_s1` (generated), the painting CLIP finds closest to it (`B_10`, never
  used), the painting made influential (`A_00`) and `A_01` (used, among the least similar to the image by the
  5 features). Section 3: Rembrandt's `A_01`, and image 16 of the models `rembrandt_dup_s0` (with it copied 5 times) and
  `rembrandt_loo` (without it), same prompt and seed; illustration only (notebook 4a, `results/figures/make_twins.py`,
  check over the 32 pairs in `notebooks/4_influence_by_construction/read_twins.py`).
