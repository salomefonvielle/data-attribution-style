# Report

5 pages max (course instructions, `docs/instructions.md`), references and appendix after. Due 31 January.

- `main.tex`: the frame (title, authors, abstract, bibliography); it gathers the parts with `\input`.
- `sections/`: one file per part (`1_context.tex`, `2_reimplementation.tex`, `3_critique_new.tex`, `4_leads.tex`,
  `5_conclusion.tex`, `appendix.tex`). Working notes are in orange (`\note{...}`), and the notebooks and tables each
  passage draws on in green (`\src{...}`). Set `\drafttrue` to `\draftfalse` in `main.tex` to hide them all before
  submission.
- Not called by `main.tex`: `sections/2_1_draft_for_teodora.tex`, the previous draft of section 2.1, kept for Téodora,
  who writes that section. Her draft of the abstract, introduction and related work is in `../report_teodora/`. The
  former version of section 3 (`3_critique.tex`) was moved out of the repository on 28 December.
- Third-level headings are written `\subsubsec{...}`, a command defined in `main.tex`: acmart 2.14 and later (May 2025 onwards)
  stops with an error if `\subsubsection` itself is redefined.
- `refs.bib`: references (check each entry before submission).
- Figures: put them in `results/figures/` with the names used in `sections/` (`fig_crossed.pdf`,
  `fig_all_methods.pdf`); a grey box shows each one that is still missing.

Compile: `latexmk -pdf main.tex` (the `acmart` class is in TeX Live and on Overleaf). On Overleaf, upload this folder
and `results/figures/` with the same relative paths.

## Plan and progress

State on 28 December.

| Section | Content | Status |
| --- | --- | --- |
| Abstract | question, method, findings (150 words) | to write (Téodora) |
| 1. Context | problem, the paper, related work, our question | plan only (notes); to write (Téodora) |
| 2. Reproduction and evaluation on our data | 2.1 on the paper's data (Table 1); 2.2 on our data: construction, models and generated images, attribution | 2.1 to write (Téodora), its table filled; 2.2 written |
| 3. What the benchmark measures | 3.1 the score follows style and subject; 3.2 presence is not influence, painting by painting | written |
| 4. Can similarity and presence recover influence? | 4.1 a painting influential by construction; 4.2 what similarity recovers; 4.3 what presence adds | written (reordered on 28 December) |
| 5. Conclusion | what each question needs; limits | written |
| Appendix | A our data and models; B our six subject prompts; C removing one painting (reference model, test fixed before the runs, the painting copied 5 times); D similarity and presence (rules and details of sections 4.2 and 4.3) | written |

Length: with the notes hidden, the body already ends on page 5 while the abstract, section 1 and section 2.1 are still
to write; the written sections will have to be shortened to stay within 5 pages.

## Before writing

- [ ] Check the paper's tuned values (Table 4) against ours.
- [ ] Ask the teaching team whether the appendix and references count in the 5 pages.
- [x] Make the three figures (`results/figures/make_figures.py`).
