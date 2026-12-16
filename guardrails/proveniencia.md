# Guardrail de proveniência

## Princípio: não haverá perda

Nenhum conteúdo produzido na pesquisa é apagado. O trabalho segue a lógica de
**acréscimo**:

- Texto novo é acrescentado; texto existente não é sobrescrito em silêncio.
- Quando um trecho precisa ser substituído (erro, mudança de escopo, decisão do
  orientador), a versão anterior é preservada no histórico do git e a mudança é
  registrada na tabela suplementar da rodada, com o motivo.
- Conteúdo descartado do texto principal vai para `historico/`, com a data e o
  motivo, em vez de ser removido.
- Decisões do orientador são registradas no `diario.md` na data em que foram
  tomadas.

## Rodadas

Cada interação de trabalho com agentes de IA é uma **rodada**, numerada em
sequência (`rodada-001`, `rodada-002`, ...). Cada rodada corresponde a uma
branch (ver `guardrails/git.md`).

## Tabela suplementar LaTeX por rodada

Cada evolução da pesquisa gera um arquivo
`doc/proveniencia/rodada-NNN.tex` com uma tabela que registra:

| Coluna | Conteúdo |
| --- | --- |
| Item | Arquivo ou seção alterada |
| Tipo | Inclusão, complemento ou substituição (com motivo) |
| Origem | Autor, orientador ou agente de IA (qual) |
| Fontes | Chaves das referências usadas (ver `guardrails/referencias.md`) |
| Revisão | Parecer do agente de metodologia, quando aplicável |
| Aceite | Data em que o autor aceitou a mudança |

As tabelas são incluídas como material suplementar do documento final.

## Autoria do texto (issue #25)

"A responsabilidade é do autor. O auxílio é da máquina." A partir da rodada
007 (16/12/2026):

1. O autor escreve o primeiro rascunho de todo texto do trabalho (pode ser
   cru, a partir das anotações à mão, leituras e conversas com a orientação).
2. A IA auxilia: melhora a redação, organiza, sugere fontes e confere
   referências. Não escreve texto do trabalho do zero.
3. A tabela da rodada registra, na coluna Origem, "Rascunho do autor;
   melhoria com auxílio de IA (Claude)".

Textos anteriores redigidos com auxílio de IA (Resumo da rodada 005) estão
declarados na Declaração de uso de IA e registrados nas tabelas das rodadas.
