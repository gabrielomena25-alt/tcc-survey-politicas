# Modelo UERJ em Markdown

Esta pasta é a **fonte editável** do documento final. O texto do TCC é escrito
e revisado aqui, em Markdown. O LaTeX em `doc/` é gerado a partir destes
arquivos pelo agente `sincronizalatex`, sempre numa branch de rodada e só
depois da permissão do autor (ver `guardrails/modelo-latex.md`).

## Origem do modelo

| Campo | Valor |
| --- | --- |
| Modelo | Modelo de dissertação UERJ (PPG em Engenharia Mecânica) |
| Autor do modelo | Felipe Marques dos Santos |
| Licença | Creative Commons CC BY 4.0 |
| Onde | Overleaf: https://pt.overleaf.com/latex/templates/modelo-de-dissertacao-uerj-ppg-em-engenharia-mecanica/gnmmhshkvkkj |
| Indicado por | Orientador (Anderson), 11/12/2026 |
| Chave na bibliografia | `overleafuerj` |

O modelo foi feito para dissertação de mestrado. Este trabalho é um TCC de
graduação (Projeto Final, Ciência da Computação). O que muda está em
`04-formatacao.md`, seção "Adaptações para o TCC".

## Mapa Markdown → LaTeX

Os caminhos em `doc/` seguem as pastas do modelo. Os marcados com (\*) devem
ser conferidos quando o código do modelo estiver em `doc/`.

| Arquivo Markdown | Elemento do modelo | Arquivo LaTeX de destino |
| --- | --- | --- |
| `00-metadados.md` | Capa, folha de rosto, ficha catalográfica, folha de aprovação | arquivo principal (`doc/main.tex`) (\*) |
| `01-pre-textuais.md` | Dedicatória, agradecimentos, epígrafe, resumo, abstract | arquivo principal ou `doc/01_Pre_textuais/` (\*) |
| `02-textuais/01-introducao.md` | Introdução | `doc/01_Pre_textuais/introducao.tex` |
| `02-textuais/02-…` a `02-textuais/12-…` | Capítulos | `doc/02_Cap1/capitulo1.tex` (fundamentos) a `doc/02_Cap11/capitulo11.tex` (case); o destino exato está no cabeçalho de cada arquivo |
| `02-textuais/13-conclusao.md` | Conclusão | `doc/03_Conclusao/conclusao.tex` |
| `03-pos-textuais.md` | Referências, apêndices, anexos | `doc/referencias.bib`, `doc/proveniencia/` |
| `04-formatacao.md` | Regras de formatação | Preâmbulo do arquivo principal e classe `uerj.cls` |

## Como escrever nos arquivos

- Cada arquivo tem um cabeçalho com **Status** e **Destino**. Não apague esse
  cabeçalho.
- Seções do capítulo: `##` vira `\section`, `###` vira `\subsection`.
- Citação: escreva `[@chave]` com a chave de `doc/referencias.bib`
  (exemplo: `[@wsusdeprecation]`). O agente converte para `\cite{chave}`.
- Figura: `![Legenda](figuras/arquivo.png){#fig:rotulo}`. Use PNG ou JPG.
- Tabela: tabela Markdown com a legenda logo acima em `Tabela: legenda {#tab:rotulo}`.
- Referência cruzada: `@fig:rotulo`, `@tab:rotulo`, `@sec:rotulo`.
- Nota de revisão que **não** vai para o LaTeX: use `> Nota:` no início da linha.
- Nada de dado pessoal identificável, de cliente ou do empregador
  (`guardrails/etica.md`).

## Troca de modelo (rodada 004, 14/12/2026)

O modelo de dissertação acima foi substituído pelo **repUERJ** (Instituto de
Física da UERJ, v.2026.03), que atende a tese, dissertação e TCC, na versão
de graduação. O registro acima fica preservado (guardrail de proveniência).

| Campo | Valor |
| --- | --- |
| Modelo | repUERJ – Instituto de Física – UERJ, v.2026.03 |
| Autor do modelo | Luis Fernando de Oliveira |
| Licença | LaTeX Project Public License 1.3c |
| Onde | Overleaf: https://www.overleaf.com/latex/templates/repuerj-dot-instituto-de-fisica-dot-uerj-v-dot-2026-dot-03/kpjgrmjfpfdw |
| Chave na bibliografia | `repuerj` |
| Arquivo principal | `doc/tcc.tex` (a partir do `modelo.tex` do repUERJ) |

O repUERJ usa um arquivo principal único; as pastas `01_Pre_textuais/`,
`02_CapN/` e `03_Conclusao/` do mapa acima continuam como destino, carregadas
no `doc/tcc.tex` com `\input`.
