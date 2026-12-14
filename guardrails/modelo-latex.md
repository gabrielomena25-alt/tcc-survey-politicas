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
