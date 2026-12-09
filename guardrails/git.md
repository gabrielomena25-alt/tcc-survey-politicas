# Guardrail de git

## Regra geral

A branch `main` contém apenas trabalho revisado e aceito pelo autor. Nenhum
agente altera a `main` diretamente.

## Fluxo de cada rodada

1. **Abrir a branch.** O autor cria uma branch nova a partir da `main`, com o
   nome `rodada-NNN-descricao-curta` (exemplo: `rodada-002-guardrails`).
2. **Trabalhar na branch.** O autor interage com os agentes; todas as
   alterações acontecem nessa branch.
3. **Aceitar manualmente.** O autor revisa cada alteração antes do commit e
   faz o commit ele mesmo. Alterações não revisadas não entram.
4. **Encerrar a branch.** Ao fim da rodada, o autor publica a branch, abre um
   pull request para a `main`, revisa o conjunto e faz o merge.

## Proibições

- Sem automação neste processo: nenhum agente faz commit, push, merge ou
  abertura de pull request por conta própria, e não há merge automático.
- Nenhum agente trabalha diretamente na `main`.
- Nenhum agente reescreve o histórico (`rebase`, `push --force`, `reset` em
  commits publicados).
