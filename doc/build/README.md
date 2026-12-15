# doc/build: artefatos gerados

Esta pasta é o equivalente ao `target` de um projeto de código: recebe o que
a compilação do LaTeX gera a partir de `doc/tcc.tex`.

| Arquivo | O que é | Versionado |
| --- | --- | --- |
| `tcc-latest.pdf` | PDF entregável, sempre o da última geração aceita | Sim |
| `tcc.pdf`, `.aux`, `.bbl`, `.blg`, `.log`, `.toc` e outros | Intermediários da compilação | Não (ver `.gitignore`) |

## Como gerar

Na raiz do repositório:

    python scripts/gerar_pdf.py

O script roda `pdflatex` → `bibtex` → `pdflatex` → `pdflatex` e copia o
resultado para `tcc-latest.pdf`. Toda mudança no PDF entra por branch,
commit, pull request e merge, como o resto do LaTeX
(`guardrails/modelo-latex.md`).
