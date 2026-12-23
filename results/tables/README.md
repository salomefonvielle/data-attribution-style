# Result tables

Grouped like the notebooks, by step of the storyline ([docs/experiments.md](../../docs/experiments.md)). Values are an
estimate and its 95 % bootstrap interval (painters, then prompts). Tables of the first question: [archive/](archive/).

| Folder | File | Experiment | From Kaggle (how) |
| --- | --- | --- | --- |
| `0_reproduction/` | `table_artchive.csv` | Reproduction of the paper's Table 4 (Artchive) with the authors' code | `DL_02_reproduce_eval` v2 (log; the paper's values copied from its Table 4) |
| `2_what_the_paper_sees/` | `benchmark_gap.csv` | How much the paper's test overestimates the metrics | `DL_14_benchmark_gap` v1 (log) |
| `2_what_the_paper_sees/` | `top12_used_lot.csv` | Four-case table within the painter's 24 paintings | `DL_11_top12_measure` v1 (log) |
| `3_understanding/` | `crossed_use_style_subject.csv` | Crossed experiment | `DL_13_crossed_use_style_subject` v1 (log) |
| `3_understanding/` | `membership_summary.csv` | Membership test: loss of the model on the painter's paintings | `DL_16_membership` v2 (log; third score added after v1) |
| `3_understanding/` | `dtrak_pilot_summary.csv` | D-TRAK on our test, pilot on 5 painters (sisley, cassatt, rembrandt, hokusai, saryan) | `DL_15_dtrak` v1 (log) |
| `3_understanding/` | `false_positives_three_levels.csv`, `false_positives_three_levels_second_reading.csv` | Provenance of the 12 most similar among the 480, the floor | `DL_12_false_positives` v1 (log) |
| `3_understanding/attempts_to_improve/` | `step3_recall_and_pairs.csv` | Texture and pairs of metrics | `DL_07_evaluate` v2 (compressed block, SHA-256 checked) |
| `2_what_the_paper_sees/` | `mapper.csv` | The paper's mapper, reimplemented (leave one painter out, 480 candidates) | `DL_08_train_mapper` v1 (log, SHA-256 checked; run stopped after the five single descriptors) |
| `3_understanding/attempts_to_improve/` | `mapper_same_painter.csv` | The mapper with the painter's other lot as wrong answers | `DL_10_mapper_same_painter` v1 (log, SHA-256 checked) |
| `limits/` | `reproduced_paintings_flagged.csv`, `used_before_not_used_without_reproduced.csv` | Does Stable Diffusion already reproduce our paintings? (notebook 05b, and its robustness check in notebook 10) | `DL_12_false_positives` v1 (log; the 23 flagged rows only) |

In `crossed_use_style_subject.csv`: probability that a painting of the first cell is ranked above a painting of the
second cell (0.5 = no effect). U = used lot, N = same painter, other lot, O = other painters; + / - = WikiArt genre
equals / differs from the prompt subject.
