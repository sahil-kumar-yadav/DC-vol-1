# Digital Communication: From First Principles to 6G
## Volume 1 -- Introduction to Digital Communication: From Information to Bits

Stand-alone Overleaf/LaTeX project. Draft 0.1 contains Chapters 1-3.

## Compile
- Overleaf: New Project -> Upload Project, compiler **pdfLaTeX**, main document `main.tex`.
- Locally: `latexmk -pdf main.tex`.

## Structure
- `main.tex` -- master document (add `\input{chapters/chNN}` for each new chapter).
- `preamble.tex` -- packages, diagram styles, teaching boxes, notation macros.
- `frontmatter/` -- preface and notation register.
- `chapters/` -- `ch01.tex` ... one file per chapter.
- `references/references.bib` -- BibTeX database (cite with `\citep{key}` / `\citet{key}`).
- `code/` -- Python labs referenced from the chapters.
- `figures/`, `appendices/` -- images and appendices (empty for now).

## Teaching boxes available
`learningobjectives`, `prerequisites`, `intuition`, `chemlens`, `keyidea`,
`keyresult`, `sanitycheck`, `workedexample[title]`, `commonmistake`,
`techstatus`, `chaptertakeaway`. Exercises: `\exercise[optional title]`.

## Conventions
British spelling. Units via siunitx (`\SI{1.544}{\mega\bit\per\second}`).
Dated claims about standards are tagged and cited (see the `techstatus` box).

## Placeholders to replace
Author name in `main.tex` and `preamble.tex` (PDF metadata).
