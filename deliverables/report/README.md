# Report

5 pages max (course instructions, `docs/instructions.md`), references and appendix after. Due 31 January.

- `main.tex`: the frame (title, authors, abstract, bibliography); it gathers the parts with `\input`.
- `sections/`: one file per part (`1_context.tex` to `5_conclusion.tex`, `appendix.tex`). Each holds only its plan, as orange notes
  (`\note{...}`) and the notebooks and tables it draws on in green (`\src{...}`). Set `\draftfalse` at the top to hide
  them all before submission.
- `refs.bib`: references (check each entry before submission).
- Figures: put them in `results/figures/` with the names used in `sections/` (`fig_benchmark_gap.pdf`,
  `fig_crossed.pdf`, `fig_all_methods.pdf`); a grey box shows each one that is still missing.

Compile: `latexmk -pdf main.tex` (the `acmart` class is in TeX Live and on Overleaf). On Overleaf, upload this folder
and `results/figures/` with the same relative paths.

## Plan and progress

| Section | Content | Length | Who | Status |
| --- | --- | --- | --- | --- |
| Abstract | question, method, findings | 150 words | | to write last |
| 1. Context | problem, the paper, related work (Dai and Gifford), our question | 1 page | | plan |
| 2. Re-implementation | reproduction (Table 1), our data and mapper, protocol | 1 page | | plan, table filled |
| 3. Critique | test overestimates; what metrics react to; no image-based method works | 1.5 pages | | plan |
| 4. Leads | membership test; what it means for an audit; limits and next steps | 1 page | | plan |
| 5. Conclusion | resemblance is not use | 0.5 page | | plan |
| Appendix | per-painter tables, descriptors, more images | free | | plan |

## Before writing

- [ ] Check the paper's tuned values (Table 4) against ours.
- [ ] Ask the teaching team whether the appendix and references count in the 5 pages.
- [ ] Make the three figures (same as the poster).
