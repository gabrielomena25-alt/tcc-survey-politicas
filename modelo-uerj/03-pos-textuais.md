# Elementos pós-textuais

**Status:** estrutura definida
**Destino:** referências, apêndices e anexos

## Referências

- Fonte única: `doc/referencias.bib`, mantido conforme
  `guardrails/referencias.md`. O `referencias.md` da raiz continua sendo o
  registro de acesso; os dois ficam coerentes entre si.
- O modelo usa `\bibliography{dissertacao}` com estilo `abnt-num`. Neste
  trabalho o arquivo é `referencias` (`\bibliography{referencias}`).
- Só entra no `.bib` fonte efetivamente aberta e lida.

> Nota: o estilo `abnt-num` (pacote abnTeX) pode não imprimir o campo
> `urldate` que usamos para o último acesso; o abnTeX costuma usar
> `urlaccessdate`. Conferir na primeira compilação e, se preciso, registrar
> as duas formas no `.bib` (ver `04-formatacao.md`).

## Apêndices

| Apêndice | Conteúdo | Origem |
| --- | --- | --- |
| A | Tabelas de proveniência por rodada | `doc/proveniencia/rodada-NNN.tex` |
| B | Código do case aplicado | a definir com o orientador |

## Anexos

Nenhum por enquanto.
