# Documento de entrega (LaTeX)

O documento final será diagramado em LaTeX, no modelo de TCC da UERJ
fornecido pelo orientador. O texto é escrito em Markdown em `modelo-uerj/` e
reaplicado aqui pelo agente `sincronizalatex` (ver
`guardrails/modelo-latex.md`).

## Estrutura

| Caminho | Conteúdo |
| --- | --- |
| `doc/` | Fontes LaTeX do trabalho (modelo UERJ, a incluir) |
| `doc/referencias.bib` | Referências em BibTeX, com datas de acesso |
| `doc/proveniencia/` | Tabelas suplementares, uma por rodada |

## Situação

- [x] Receber o modelo LaTeX da UERJ do orientador (11/12/2026, link do
      Overleaf; ver `modelo-uerj/README.md`).
- [x] Criar o conjunto de Markdown do modelo em `modelo-uerj/` (rodada 003).
- [ ] Baixar o código do modelo no Overleaf e adicioná-lo em `doc/`, sem
      alterações, num commit próprio (versão original preservada).
- [ ] Adaptar folha de rosto e `.bib` ao TCC (`modelo-uerj/04-formatacao.md`).
- [ ] Migrar o conteúdo de `esboco/` para os capítulos do modelo.
- [ ] Incluir as tabelas de `doc/proveniencia/` como material suplementar.

Toda alteração nesta pasta passa pelo agente `metodologiadapesquisa`
(ver `guardrails/metodologia.md`).

## Situação na rodada 004 (14/12/2026)

- [x] Modelo trocado para o repUERJ v.2026.03 (graduação) e código original
      adicionado em `doc/`, num commit próprio (issue #1).
- [x] Arquivo principal `doc/tcc.tex` com folha de rosto do TCC, declaração
      de uso de IA e um arquivo por capítulo (só os títulos, por enquanto).
- [ ] Migrar o conteúdo de `esboco/` para os capítulos do modelo.
- [x] Tabelas de `doc/proveniencia/` incluídas como apêndice.
