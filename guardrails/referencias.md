# Guardrail de referências

## Regra

Toda fonte usada em qualquer parte do trabalho (texto, notas, tabelas, código,
links citados pelo orientador) é registrada, seja qual for o local ou o tipo:
artigo, livro, lei, documentação técnica, página web, edital, notícia.

## O que registrar

| Campo | Significado |
| --- | --- |
| Chave | Identificador único, usado no `doc/referencias.bib` |
| Fonte | Autor, título, veículo e link |
| Primeiro acesso | Data em que a fonte foi acessada e incluída no trabalho pela primeira vez |
| Último acesso | Data do acesso mais recente, atualizada a cada rodada de IA que abrir a fonte |
| Rodadas | Rodadas em que a fonte foi usada |

## Regras para agentes

- Só registrar como acessada uma fonte que o agente efetivamente abriu na
  rodada. Fonte apenas indicada, mas não aberta, fica marcada como "não acessada".
- Ao reabrir uma fonte numa nova rodada, atualizar o "último acesso".
- Nunca inventar autor, data, página ou DOI. Dado não confirmado fica marcado
  como "a confirmar".
- Manter `referencias.md` e `doc/referencias.bib` coerentes entre si. No
  `.bib`, `urldate` guarda o último acesso e `primeiroacesso` guarda o primeiro.
