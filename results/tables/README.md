# Result tables

Grouped like the notebooks, by step of the storyline ([docs/experiments.md](../../docs/experiments.md)). Values are an
estimate and its 95 % bootstrap interval (painters, then prompts). Tables of the first question, and `mapper.csv` (the paper's mapper retrained on our painters, archived on 23 December): moved out of the repository. Tables still to come, once their notebooks have run: 0e (`our_features_vs_theirs.csv`, `regenerated_vs_theirs.csv`, `regenerated_vs_theirs_per_artist.csv`, in `0_reimplementation/`).

**Where the results are.** Kaggle holds the heavy, raw outputs (paintings, models, generated images, features); they are only needed to run the computations again. This folder holds the final tables, copied from the Kaggle outputs: they are the ones to cite in the report and the poster. Each row below gives the notebook of the repository and the Kaggle notebook that produced the table.

| Folder | File | Experiment | Notebook (repository) | Kaggle notebook (how copied) |
| --- | --- | --- | --- | --- |
| `0_reimplementation/` | `table_artchive.csv` | Reproduction of the paper's Table 4 (Artchive) with the authors' code | `0a to 0c` | `DL_02_reproduce_eval` v2 (log; the paper's values copied from its appendix Table 4: "Pretrained" rows, and "Object+Style" rows for `_tuned`, added on 23 December) |
| `2_understanding/` | `top12_used_lot.csv` | Four-case table within the painter's 24 paintings | `b_similarity/2c_top12_measure` | recomputed locally from the outputs of `DL_06_extract_features` (26 December, 6 subject prompts); `DL_11_top12_measure` v1 not rerun |
| `2_understanding/` | `training_length.csv` | Error rate at 125, 250 and 1,000 training steps (model A of Sisley, Rembrandt, Pirosmani) | `b_similarity/2c_top12_measure`, section 10 | computed locally from the outputs of `DL_06_extract_features` (25 December; 6 subject prompts since 26 December); the Kaggle notebook has not been rerun with this section |
| `2_understanding/` | `prior_knowledge_fame.csv` | Level-1 Recall@10, famous against lesser-known impressionists, base Stable Diffusion with the painter's name and our models | `b_similarity/2c_top12_measure`, section 11 | computed locally from the outputs of `DL_06_extract_features` (26 December; 6 subject prompts); the Kaggle notebook has not been rerun with this section |
| `2_understanding/` | `crossed_use_style_subject.csv` | Crossed experiment | `b_similarity/2d_crossed_use_style_subject` | estimates from `DL_13_crossed_use_style_subject` v1 (log); intervals recomputed locally from the outputs of `DL_06_extract_features` (26 December), after the bootstrap was restricted to the 6 subject prompts; the two object comparisons removed; the Kaggle notebook has not been rerun |
| `2_understanding/` | `false_positives_three_levels.csv`, `false_positives_three_levels_second_reading.csv` | Provenance of the 12 most similar among the 480, the floor | `b_similarity/2e_false_positives_floor` | recomputed locally from the outputs of `DL_06_extract_features` (26 December, 6 subject prompts); `DL_12_false_positives` v1 not rerun |
| `2_understanding/` | `false_positives_other_painters.csv` | For each impressionist, the two other painters who come up most among the 12 most similar (CLIP B/32, CSD) | `b_similarity/2e_false_positives_floor`, section 8 | computed locally from the outputs of `DL_06_extract_features` (26 December, 6 subject prompts) |
| `3_beyond_similarity/` | `no_subject_summary.csv`, `no_subject_per_painter.csv` | Prompt without a subject: used paintings among the 12 most similar | `3a_no_subject_prompt` | `DL_17_no_subject` v1 (log; values copied from the printed tables) |
| `3_beyond_similarity/` | `dtrak_pilot_summary.csv` | D-TRAK on our test, pilot on 5 painters (sisley, cassatt, rembrandt, hokusai, saryan) | `3b_dtrak` | `DL_15_dtrak` v1 (log) |
| `3_beyond_similarity/` | `membership_summary.csv` | Membership test: loss of the model on the painter's paintings | `3c_membership` | `DL_16_membership` v2 (log; third score added after v1) |
| `limits/` | `base_model_lot_share.csv` | Does what Stable Diffusion already knew favour one of the two lots? | `1_evaluation_on_our_data/data_prep/1d_base_model_lot_share` | `DL_21_base_model_check` |
| `limits/` | `overlap_with_artchive.csv` | Are our paintings among the paper's Artchive works? (SSCD, 0.75 fixed in advance) | `1_evaluation_on_our_data/data_prep/1c_overlap_with_artchive` | `DL_19_artchive_overlap` v3 (output file `overlap_artchive.csv`, renamed) |

In `crossed_use_style_subject.csv`: probability that a painting of the first cell is ranked above a painting of the
second cell (0.5 = no effect). U = used lot, N = same painter, other lot, O = other painters; + / - = WikiArt genre
equals / differs from the prompt subject.
