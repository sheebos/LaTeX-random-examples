# Research assignment LaTeX template

Open `main.tex` to edit the document. Both supplied screenshots (Google Scholar profile and Google Scholar Alerts) are included. The journal table cites the publisher sources, and the literature paragraph cites the three supplied 2025 articles.

Before submitting:

1. Keep both screenshot files beside `main.tex`, using their existing filenames.
2. Check the 24-month publication window against your actual submission date. All three articles qualify for submission on September 24, 2026.
3. The first supplied article, on the DMD-based Multi-Object Spectrograph, remains the designated MQE-type critical review selection. Change the final sentence in the literature section if you choose another article.

The document uses BibTeX with IEEE-style numbered citations. Figure and table references update automatically.

## Build locally

Run these commands in this folder:

```powershell
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The output is `main.pdf`. All article placeholders have been replaced with bibliographic entries and DOI links.

## Overleaf

Upload `main.tex`, `references.bib`, and the screenshot files into one project, select `main.tex` as the main document, and recompile using pdfLaTeX. Overleaf runs BibTeX automatically.
