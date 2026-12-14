"""Gera o PDF do TCC a partir do LaTeX em doc/.

Uso (na raiz do repositório):
    python scripts/gerar_pdf.py

Sequência: pdflatex -> bibtex -> pdflatex -> pdflatex (ver
modelo-uerj/04-formatacao.md). Os arquivos gerados vão para doc/build/,
que é o equivalente ao "target" de um projeto de código. Ao fim, o PDF é
copiado para doc/build/tcc-latest.pdf, que é versionado no repositório.

Regras (guardrails/modelo-latex.md): script em Python, sem bash e sem
JavaScript. Precisa de uma distribuição LaTeX instalada (MiKTeX no Windows
ou TeX Live no Linux) com pdflatex e bibtex no PATH.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOC = RAIZ / "doc"
ARQUIVO_PRINCIPAL = "tcc"  # doc/tcc.tex
SAIDA = DOC / "build"
PDF_FINAL = SAIDA / "tcc-latest.pdf"


def rodar(comando: list[str], aceita_aviso: bool = False) -> None:
    """Roda um passo da compilação dentro de doc/ e para se ele falhar.

    O bibtex devolve 1 quando só há avisos (por exemplo, campo vazio numa
    referência); isso não impede o PDF. Erro de verdade devolve 2 ou mais.
    """
    print(">", " ".join(comando))
    resultado = subprocess.run(comando, cwd=DOC)
    limite = 1 if aceita_aviso else 0
    if resultado.returncode > limite:
        extensao = "blg" if comando[0] == "bibtex" else "log"
        log = SAIDA / f"{ARQUIVO_PRINCIPAL}.{extensao}"
        sys.exit(f"Falhou: {' '.join(comando)}. Veja o log em {log}.")


def conferir_ferramentas() -> None:
    faltando = [f for f in ("pdflatex", "bibtex") if shutil.which(f) is None]
    if faltando:
        sys.exit(
            "Não encontrei " + ", ".join(faltando) + " no PATH. "
            "Instale o MiKTeX (Windows) ou o TeX Live (Linux) e tente de novo."
        )


def main() -> None:
    conferir_ferramentas()
    if not (DOC / f"{ARQUIVO_PRINCIPAL}.tex").exists():
        sys.exit(f"Não encontrei doc/{ARQUIVO_PRINCIPAL}.tex.")
    SAIDA.mkdir(exist_ok=True)

    pdflatex = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-output-directory=build",
        f"{ARQUIVO_PRINCIPAL}.tex",
    ]
    rodar(pdflatex)
    # O bibtex roda em build/, mas precisa achar os .bib que estão em doc/.
    rodar(["bibtex", f"build/{ARQUIVO_PRINCIPAL}"], aceita_aviso=True)
    rodar(pdflatex)
    rodar(pdflatex)

    shutil.copyfile(SAIDA / f"{ARQUIVO_PRINCIPAL}.pdf", PDF_FINAL)
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    print(f"PDF gerado em {PDF_FINAL.relative_to(RAIZ)} ({agora}).")


if __name__ == "__main__":
    main()
