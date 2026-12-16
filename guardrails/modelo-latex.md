# Guardrail do modelo LaTeX (Markdown → LaTeX)

## Regra geral

O texto do trabalho é escrito e revisado em Markdown, na pasta
`modelo-uerj/`. O documento LaTeX em `doc/`, no modelo de TCC da UERJ, é
gerado a partir desses arquivos. **O Markdown é a fonte; o LaTeX é a saída.**
Nenhum texto do trabalho é escrito direto no LaTeX.

## Fluxo de cada alteração

1. **Branch.** O autor abre uma branch de rodada a partir da `main`
   (`guardrails/git.md`). Nada disto acontece na `main`.
2. **Editar o Markdown.** O autor (ou um agente, a pedido dele) altera os
   arquivos de `modelo-uerj/`, por acréscimo (`guardrails/proveniencia.md`).
3. **Ler as mudanças.** O agente `sincronizalatex` compara o Markdown da
   branch com o da `main` e lista o que mudou.
4. **Pedir permissão.** Para cada mudança, o agente mostra ao autor o trecho
   Markdown, o arquivo LaTeX de destino e o LaTeX que pretende escrever. Só
   aplica o que o autor aprovar explicitamente na conversa. O que não for
   aprovado fica de fora e é anotado como pendente.
5. **Reaplicar no LaTeX.** O agente escreve no LaTeX somente o que foi
   aprovado, na mesma branch, seguindo o mapa de `modelo-uerj/README.md`.
6. **Revisar a metodologia.** As mudanças em `doc/` vão para o agente
   `metodologiadapesquisa` (`guardrails/metodologia.md`).
7. **Registrar.** Tabela da rodada em `doc/proveniencia/` e linha no
   `diario.md`.
8. **Levar para a principal.** O autor revisa, faz o commit, abre o pull
   request e faz o merge na `main`. Nenhum agente faz commit, push ou merge.

## Regras para agentes

- Nunca alterar o LaTeX sem permissão do autor dada na rodada atual.
  Permissão de uma rodada não vale para a seguinte.
- Nunca editar o LaTeX para mudar texto: a mudança volta para o Markdown e é
  reaplicada. Se o autor editar o LaTeX direto, o agente aponta a diferença e
  propõe levar a mudança de volta para o Markdown.
- Mudanças na classe `uerj.cls` ou no preâmbulo são de formatação: são
  descritas em `modelo-uerj/04-formatacao.md`, com o motivo, antes de
  serem aplicadas.
- Trechos marcados `> Nota:` no Markdown não vão para o LaTeX.
- Citação só com chave existente em `doc/referencias.bib`. Chave inexistente
  bloqueia a reaplicação daquele trecho até a fonte ser registrada
  (`guardrails/referencias.md`).

## Documento como código (issue #1 do orientador, 08/12/2026)

Pedido do orientador na issue #1 ("guardrail latex"), acrescentado na
rodada 004:

- **Fluxo completo.** Markdown (`modelo-uerj/`, texto) → LaTeX (`doc/`,
  diagramação) → PDF (entregável). O corpo de todo o trabalho sai do LaTeX,
  e toda a diagramação é feita sobre o LaTeX.
- **Modelo base.** Classe repUERJ (Instituto de Física da UERJ, v.2026.03),
  configurada para graduação (`\grau{Bacharel}`). A versão original do
  modelo entra em `doc/` num commit próprio, sem alterações, antes de
  qualquer adaptação.
- **LaTeX tratado como código.** Toda modificação passa por branch, commit,
  push, análise, aceite e merge. Nada vai direto para a `main`.
- **Entregável.** A geração produz o PDF em `doc/build/tcc-latest.pdf`,
  versionado no repositório junto com as fontes (`doc/build/README.md`).
- **Declaração de uso de IA.** O documento traz, como elemento pré-textual,
  a declaração de que as referências iniciais, a Introdução e a revisão de
  literatura especializada foram apoiadas por IA, com responsabilidade
  direta do autor (texto em `modelo-uerj/01-pre-textuais.md`, LaTeX em
  `doc/01_Pre_textuais/declaracao-ia.tex`).
- **Só a primeira etapa.** O apoio de IA vale somente para a primeira etapa
  do trabalho. Fora dela, nenhum agente escreve texto do trabalho.
- **Scripts.** Toda manipulação suplementar do LaTeX é feita por scripts em
  Python, na pasta `scripts/`. Bash só quando necessário e em último caso,
  com o motivo registrado na tabela de proveniência da rodada. JavaScript
  não é usado em hipótese nenhuma.
- **Issues.** Ao modificar os artefatos, as issues e os bugs relacionados são
  atualizados, ajustados ou encerrados conforme o progresso
  (`guardrails/git.md`).

## Hifenização

- O documento não hifeniza palavras (issue #23). A regra fica no preâmbulo
  de `doc/tcc.tex` e está descrita em `modelo-uerj/04-formatacao.md`.
- Nenhum agente pode afrouxar essa regra. Se uma linha estourar, a solução é
  reescrever o trecho no Markdown.
