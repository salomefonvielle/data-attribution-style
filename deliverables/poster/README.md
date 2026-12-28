# Poster

A1 portrait (594 x 841 mm), in English, for the poster session of 5 January.

- `poster.pdf`: the poster to print (A1, one page). Made in a Claude design canvas; exported on 28 December. One digit
  was then corrected in the canvas and in the three files here ("at least 82%", not 83%: the lowest value is 0.827).
- `poster_preview.png`: the same poster as an image (2245 x 3179 px).
- `web/poster.html` and `web/assets/`: the poster as a standalone HTML page with its images and figures; open it in a
  browser and print it to A1 with no margins to rebuild `poster.pdf`. Assets are named by their upload id.
- `web/figures/`: the scripts that drew Fig. 1 (`levels_wide.py`, from `results/tables/1_evaluation_on_our_data/paper_method_levels.csv`),
  Fig. 2 (`crossed_2p.py`, from `results/tables/2_understanding/crossed_use_style_subject.csv`) and Fig. 3
  (`presence_4c.py`, from `results/tables/4_influence_by_construction/presence_among_impressionists.csv`).
  Section 3's pictures: the Sisley painting copied 5 times (lot A, `A_00`), the 4 images of models `sisley_dup_s1`/`s2`
  whose loss rises most without it (`data/from_colab/influence_control/control_per_image.csv`), and, in the top band,
  image 4 of `sisley_dup_s1`, the painting CLIP finds closest to it (`B_10`, never used) and `A_06` (used).

