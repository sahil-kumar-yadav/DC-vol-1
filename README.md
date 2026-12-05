# Digital Communication: From First Principles to 6G

A ten-volume textbook on digital and wireless communication, written in LaTeX.
It starts from "what is a bit" and builds up to OFDM, MIMO, 5G and the emerging
6G. No prior knowledge of electronics or communication engineering is assumed.

## Status

| Vol | Title | Part | Status |
|-----|-------|------|--------|
| 1 | Introduction to Digital Communication: From Information to Bits | I | Chapters 1-3 drafted (of 24) |
| 2 | Mathematics and Physics for Communication Engineers | II | Planned |
| 3 | Signals and Systems: The Language of Communication | II | Planned |
| 4 | Digital Communication: From Baseband to Detection | III | Planned |
| 5 | Information Theory and Error-Control Coding | IV | Planned |
| 6 | Advanced Digital Communication and Physical-Layer Design | IV | Planned |
| 7 | Wireless Communication, Propagation and RF Systems | V | Planned |
| 8 | Cellular Communication: From 1G to 5G-Advanced | V | Planned |
| 9 | Communication Ecosystems and Specialized Networks | V | Planned |
| 10 | Advanced Wireless Communication, 6G and Research Frontiers | VI | Planned |

The full chapter list is in [`docs/Master_Syllabus.md`](docs/Master_Syllabus.md);
each volume also has its own `volumes/volNN/outline.md` with chapter status.

## Repository layout

```
Volume_01.tex ... Volume_10.tex   master file of each volume (compile one of these)
shared/
  preamble.tex                    packages, typography, teaching boxes, notation macros
  titlepage.tex                   title page (uses volume settings)
  notation.tex                    notation register (grows volume by volume)
  bibliography.tex                reference list
  references.bib                  one BibTeX database for the whole series
volumes/volNN/
  chapters/chapters.tex           the chapter list of the volume
  chapters/chNN.tex               one file per chapter
  frontmatter/preface.tex         preface of the volume
  code/  figures/  appendices/    Python/MATLAB labs, images, appendices
  outline.md                      planned chapters and their status
templates/chapter_template.tex    skeleton for a new chapter
tools/new_chapter.py              creates a chapter from the template
docs/                             master syllabus and writing standards
releases/                         published PDFs (only place PDFs are tracked)
```

All paths inside the LaTeX files are relative to the **repository root**, so a
volume always compiles from the root, both locally and on Overleaf.

## Building

- **Overleaf:** import this repository (or upload it as a zip), then set the
  main document to the volume you want, for example `Volume_01.tex`.
  Compiler: pdfLaTeX. `latexmkrc` is picked up automatically.
- **Locally:** `make vol1` (or `latexmk -pdf Volume_01.tex`). `make all` builds
  every volume, `make clean` removes auxiliary files,
  `make release V=1` builds Volume 1 and copies the PDF to `releases/`.

## Writing a new chapter

```
python3 tools/new_chapter.py 1 4
```

This creates `volumes/vol01/chapters/ch04.tex` from the template, takes the title
from the outline, switches on its `\input` line in `chapters.tex`, and marks the
chapter as Draft. Then fill in the template sections. Follow
[`docs/Writing_Standards.md`](docs/Writing_Standards.md).

## Project settings

Author name, draft number and date are set once, at the top of
`shared/preamble.tex` (`\dcauthor`, `\dcdraft`, `\dcdate`). Each volume's
title, subtitle and folder are set at the top of its master file.

## Teaching boxes

`learningobjectives`, `prerequisites`, `intuition`, `chemlens`, `keyidea`,
`keyresult`, `sanitycheck`, `workedexample[title]`, `commonmistake`,
`techstatus`, `chaptertakeaway`; exercises with `\exercise[type]`.
Units use `siunitx`, for example `\SI{1.544}{\mega\bit\per\second}`.
British spelling is used throughout.
