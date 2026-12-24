# Result tables

Grouped like the notebooks, by step of the storyline ([docs/experiments.md](../../docs/experiments.md)). Values are an
estimate and its 95 % bootstrap interval (painters, then prompts). Tables of the first question, and `mapper.csv` (the paper's mapper retrained on our painters, archived on 23 December): moved out of the repository. Tables still to come, once their notebooks have run: 0e (`our_features_vs_theirs.csv`, `regenerated_vs_theirs.csv`, `regenerated_vs_theirs_per_artist.csv`, in `0_reimplementation/`) and 1f (`paper_method_on_our_data.csv`, in `1_evaluation_on_our_data/`).

**Where the results are.** Kaggle holds the heavy, raw outputs (paintings, models, generated images, features); they are only needed to run the computations again. This folder holds the final tables, copied from the Kaggle outputs: they are the ones to cite in the report and the poster. Each row below gives the notebook of the repository and the Kaggle notebook that produced the table.

| Folder | File | Experiment | Notebook (repository) | Kaggle notebook (how copied) |
| --- | --- | --- | --- | --- |
| `0_reimplementation/` | `table_artchive.csv` | Reproduction of the paper's Table 4 (Artchive) with the authors' code | `0a to 0c` | `DL_02_reproduce_eval` v2 (log; the paper's values copied from its appendix Table 4: "Pretrained" rows, and "Object+Style" rows for `_tuned`, added on 23 December) |
| `2_understanding/` | `benchmark_gap.csv` | First test of the hypothesis: with and without the same painter's unused paintings among the candidates | `2c_benchmark_gap` | `DL_14_benchmark_gap` v1 (log) |
| `2_understanding/` | `top12_used_lot.csv` | Four-case table within the painter's 24 paintings | `2d_top12_measure` | `DL_11_top12_measure` v1 (log) |
| `2_understanding/` | `crossed_use_style_subject.csv` | Crossed experiment | `2e_crossed_use_style_subject` | `DL_13_crossed_use_style_subject` v1 (log) |
| `2_understanding/` | `false_positives_three_levels.csv`, `false_positives_three_levels_second_reading.csv` | Provenance of the 12 most similar among the 480, the floor | `2f_false_positives_floor` | `DL_12_false_positives` v1 (log) |
| `2_understanding/` | `dtrak_pilot_summary.csv` | D-TRAK on our test, pilot on 5 painters (sisley, cassatt, rembrandt, hokusai, saryan) | `2g_dtrak` | `DL_15_dtrak` v1 (log) |
| `2_understanding/` | `membership_summary.csv` | Membership test: loss of the model on the painter's paintings | `2h_membership` | `DL_16_membership` v2 (log; third score added after v1) |
| `2_understanding/` | `no_subject_summary.csv`, `no_subject_per_painter.csv` | Prompt without a subject: used paintings among the 12 most similar | `2i_no_subject_prompt` | `DL_17_no_subject` v1 (log; values copied from the printed tables) |
| `limits/` | `reproduced_paintings_flagged.csv`, `used_before_not_used_without_reproduced.csv` | Does Stable Diffusion already reproduce our paintings? | `2_understanding/2f_false_positives_floor` (part B) | `DL_12_false_positives` v1 (log; the 23 flagged rows only) |
| `limits/` | `overlap_with_artchive.csv` | Are our paintings among the paper's Artchive works? (SSCD, 0.75 fixed in advance) | `1_evaluation_on_our_data/data_prep/1c_overlap_with_artchive` | `DL_19_artchive_overlap` v3 (output file `overlap_artchive.csv`, renamed) |

In `crossed_use_style_subject.csv`: probability that a painting of the first cell is ranked above a painting of the
second cell (0.5 = no effect). U = used lot, N = same painter, other lot, O = other painters; + / - = WikiArt genre
equals / differs from the prompt subject.
