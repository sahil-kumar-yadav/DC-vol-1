# Digital Communication: From First Principles to 6G

Overleaf-ready LaTeX starter project.

## Compile
- Upload the ZIP to Overleaf using **New Project -> Upload Project**.
- Set the compiler to **pdfLaTeX**.
- Set `main.tex` as the Main document if Overleaf does not detect it automatically.
- Compile twice if references or the table of contents need updating.

## Project structure
- `main.tex`: master document and volume/part assembly.
- `preamble.tex`: packages, typography, notation and reusable teaching boxes.
- `chapters/`: individual chapter source files.
- `frontmatter/`: preface and introductory pages.
- `references/`: BibTeX database.
- `figures/`: images and exported diagrams.
- `appendices/`: appendices.

## Chapter workflow
1. Copy `chapters/chapter01.tex` to a new chapter file.
2. Change the chapter title and label.
3. Complete the learning objectives.
4. Follow the chapter sequence: motivation, intuition, definitions,
   mathematical development, examples, engineering context, takeaways
   and review questions.
5. Add references to `references/references.bib` and cite them with
   `\\citep{key}` or `\\citet{key}`.

## Important
The current Chapter 1 is a starter draft demonstrating the structure,
not the final reviewed textbook chapter. Figures can be created directly
in TikZ or saved under `figures/` and included with `\\includegraphics`.
