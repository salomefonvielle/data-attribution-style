# Result tables

Values written `estimate [low, high]` are an estimate and its 95 % bootstrap interval (painters, then prompts; 2,000
draws). Figures are drawn from these files by `src/make_figures.py` into `results/figures/`.

| File | Written by | How it came here |
| --- | --- | --- |
| `step2a_represented_and_manner.csv`, `step2b_name_and_fame.csv`, `step2c_effect_of_training.csv`, `step2d_confusion_summary.csv`, `step3_recall_and_pairs.csv`, `side_training_length.csv`, `confusion_csd.csv`, `confusion_clip_b32.csv` | Kaggle `DL_07_evaluate`, version 2 | Printed by `DL_09_tables_and_figures` as one compressed block; each file checked against its SHA-256 |
| `false_positives_three_levels.csv`, `..._second_reading.csv`, `used_before_not_used_without_reproduced.csv`, `reproduced_paintings_flagged.csv` | Kaggle `DL_12_false_positives`, version 1 | Copied from its log (the flagged list: the 23 flagged rows only) |
| `top12_used_lot.csv` | Kaggle `DL_11_top12_measure`, version 1 | Copied from its log |
| `mapper_same_painter.csv` | Kaggle `DL_10_mapper_same_painter`, version 1 | The 20 rows read from its log and checked by SHA-256 against the log |
| `mapper_unseen_candidates.csv` | Kaggle `DL_08b_mapper_unseen_candidates`, version 1 | Same |
| `mapper.csv` | Kaggle `DL_08_train_mapper`, version 1 (leave one painter out, 480 candidates) | The run was stopped after the five single descriptors and a stopped run keeps no output: the 30 rows were read from its log and checked by SHA-256 against the log |

The confusion tables of the other descriptors are in the output of `DL_07_evaluate` only.

## crossed_use_style_subject.csv (notebook 13, Kaggle DL_13_crossed_use_style_subject, 22 Dec 2026)

Probability that a painting of the first cell is ranked above a painting of the second cell (0.5 = no effect), averaged over painters and prompts, 95 % bootstrap interval. U = used lot, N = same painter, other lot, O = other painters; + / - = WikiArt genre equals / differs from the prompt subject. Copied from the run log.
