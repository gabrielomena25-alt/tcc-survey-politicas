# TCC – Gestão de políticas de segurança em infraestrutura de TI híbrida

**Aluno:** Gabriel Costa da Silva Omena
**Curso:** Bacharelado em Ciência da Computação – UERJ Zona Oeste (UERJ-ZO)
**Orientador:** Prof. Esp. Anderson Ferreira de Oliveira
**Disciplina:** Projeto Final I
**Formato:** Technology Survey + case aplicado

## Tema

Levantamento do estado da arte das tecnologias usadas para definir, aplicar e
auditar políticas de segurança em ambientes corporativos híbridos: identidade
(Active Directory e Microsoft Entra ID), gestão de dispositivos (GPO e Intune),
atualizações (WSUS e substitutos), monitoramento (SIEM/XDR) e firewall, num
parque com múltiplos sistemas operacionais. O trabalho fecha com um case
aplicado pequeno (script) que demonstra, na prática, um dos pontos levantados.

## Status

Fase atual: **esboço inicial, estudo das tecnologias e definição dos guardrails.**

## Uso de IA e guardrails

Este trabalho usa agentes de IA como apoio, sob regras explícitas definidas com
o orientador: ver `AGENTS.md` e a pasta `guardrails/`. Cada rodada de trabalho
fica registrada numa branch própria e numa tabela suplementar em
`doc/proveniencia/`.

## Organização do repositório

| Pasta / arquivo | Conteúdo |
| --- | --- |
| `esboco/00-estrutura.md` | Sumário proposto do trabalho |
| `esboco/01-introducao.md` | Primeiro rascunho da introdução |
| `esboco/02-escopo.md` | Recorte do ambiente e perguntas do orientador |
| `notas/` | Anotações de estudo por bloco, já em texto |
| `tecnologias.md` | Mapa das tecnologias por categoria (base do comparativo) |
| `referencias.md` | Fontes levantadas até agora |
| `diario.md` | Registro do que foi feito a cada dia |
| `AGENTS.md`, `CLAUDE.md` | Instruções para agentes de IA |
| `guardrails/` | Regras de proveniência, git, referências, metodologia, ética e modelo LaTeX |
| `agentes/` | Agentes de metodologia (`metodologiadapesquisa`) e de sincronização Markdown → LaTeX (`sincronizalatex`) |
| `modelo-uerj/` | Texto do trabalho em Markdown, no formato do modelo UERJ (fonte do LaTeX) |
| `doc/` | Documento final em LaTeX, referências (`.bib`) e tabelas de proveniência |

## Documento em LaTeX: como gerar o PDF

O texto é escrito em Markdown (`modelo-uerj/`), diagramado em LaTeX (`doc/`)
e entregue em PDF (`doc/build/tcc-latest.pdf`). As regras estão em
`guardrails/modelo-latex.md`.

### Modelo da UERJ usado

- **repUERJ – Instituto de Física – UERJ, v.2026.03** (Luis Fernando de
  Oliveira, licença LPPL 1.3c), na versão de graduação:
  [página do modelo no Overleaf](https://www.overleaf.com/latex/templates/repuerj-dot-instituto-de-fisica-dot-uerj-v-dot-2026-dot-03/kpjgrmjfpfdw).
- Outros modelos LaTeX da UERJ:
  [galeria UERJ no Overleaf](https://www.overleaf.com/gallery/tagged/uerj).
- O código original do modelo está em `doc/`, no commit em que foi
  adicionado, sem alterações. As adaptações para o TCC vêm em commits
  seguintes e estão descritas em `modelo-uerj/04-formatacao.md`.

### Passo a passo

1. **Instalar o LaTeX** (uma vez). No Windows, o
   [MiKTeX](https://miktex.org/download); no Linux, o TeX Live. Na primeira
   compilação o MiKTeX pede para baixar pacotes que faltam: aceite.
2. **Instalar o Python 3** (uma vez), para o script de geração.
3. **Abrir uma branch** a partir da `main` (`guardrails/git.md`).
4. **Editar o texto** em `modelo-uerj/` e levar para o LaTeX com o agente
   `sincronizalatex`, com permissão do autor.
5. **Gerar o PDF**, na raiz do repositório:

       python scripts/gerar_pdf.py

   O script roda `pdflatex` → `bibtex` → `pdflatex` → `pdflatex` sobre
   `doc/tcc.tex` e grava os artefatos em `doc/build/` (o equivalente ao
   `target`). O PDF entregável fica em `doc/build/tcc-latest.pdf`.
6. **Conferir o PDF**: acentos, referências com data de acesso, sumário e a
   declaração de uso de IA antes do resumo.
7. **Commit, pull request e merge**: as fontes e o `tcc-latest.pdf` entram
   juntos, com `refs #N` ou `Closes #N` da issue que a mudança responde.

### Pelo Overleaf (alternativa)

O mesmo projeto pode ser aberto no Overleaf importando os arquivos de `doc/`.
O que for mudado lá volta para o repositório pelo mesmo fluxo de branch e
merge; o Overleaf não substitui o git.
