# Result tables

Values are an estimate and its 95 % bootstrap interval (painters, then prompts). Which experiment each table belongs
to: [docs/experiments.md](../../docs/experiments.md). Tables of the first question, not used any more: [archive/](archive/).

| File | Experiment | Written by | How it came here |
| --- | --- | --- | --- |
| `top12_used_lot.csv` | Step 1: four-case table within the painter's 24 paintings | Kaggle `DL_11_top12_measure`, version 1 | Copied from its log |
| `false_positives_three_levels.csv`, `false_positives_three_levels_second_reading.csv` | Steps 1 and 2: provenance of the 12 most similar among the 480, the floor | Kaggle `DL_12_false_positives`, version 1 | Copied from its log |
| `crossed_use_style_subject.csv` | Step 2: crossed experiment | Kaggle `DL_13_crossed_use_style_subject`, version 1 | Copied from its log |
| `step3_recall_and_pairs.csv` | Step 2: attempts to improve resemblance (texture, pairs of metrics) | Kaggle `DL_07_evaluate`, version 2 | Printed by `DL_09_tables_and_figures` as one compressed block, checked by SHA-256 |
| `mapper.csv` | Step 2: the paper's mapper, reimplemented (leave one painter out, 480 candidates) | Kaggle `DL_08_train_mapper`, version 1 | The run was stopped after the five single descriptors; the 30 rows were read from its log and checked by SHA-256 |
| `mapper_same_painter.csv` | Step 2: the mapper with the painter's other lot as wrong answers | Kaggle `DL_10_mapper_same_painter`, version 1 | Read from its log and checked by SHA-256 |
| `reproduced_paintings_flagged.csv`, `used_before_not_used_without_reproduced.csv` | Limits: does Stable Diffusion already reproduce our paintings? | Kaggle `DL_12_false_positives`, version 1 | Copied from its log (the 23 flagged rows only) |

In `crossed_use_style_subject.csv`: probability that a painting of the first cell is ranked above a painting of the
second cell (0.5 = no effect). U = used lot, N = same painter, other lot, O = other painters; + / - = WikiArt genre
equals / differs from the prompt subject.
