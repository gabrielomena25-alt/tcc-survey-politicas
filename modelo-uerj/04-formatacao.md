# Formatação do modelo UERJ

**Status:** levantado da página do modelo no Overleaf em 11/12/2026; conferir
contra o código quando ele estiver em `doc/`
**Destino:** preâmbulo do arquivo principal e classe `uerj.cls`

## Configuração do modelo

| Item | Valor no modelo |
| --- | --- |
| Classe | `uerj` (arquivo `uerj.cls`, vem junto com o modelo) |
| Opções da classe | `a4paper, 12pt, oneside, openany` |
| Idioma | `babel` com `english, brazil`; `inputenc` em `utf8` |
| Bibliografia | estilo `abnt-num`; arquivo `.bib` |
| Numeração de equações | por capítulo |
| Ambiente de definição | `deff`, numerado por seção |
| Figuras | PNG e JPG funcionam (o original usava EPS) |
| Links | `hyperref` com `hidelinks` |
| Pastas do texto | `01_Pre_textuais/`, `02_Cap1/`, `03_Conclusao/` |
| Índice remissivo e lista de abreviaturas | existem no modelo, comentados |

## Adaptações para o TCC

O modelo é de dissertação de mestrado. Para este TCC:

| Item | No modelo | Neste trabalho |
| --- | --- | --- |
| Tipo de trabalho | Dissertação de mestrado | Projeto Final de graduação |
| Programa | PPG em Engenharia Mecânica | Bacharelado em Ciência da Computação |
| Grau | Mestre | Bacharel |
| Texto da folha de rosto | do PPG | ver `00-metadados.md` |
| Arquivo `.bib` | `dissertacao.bib` | `referencias.bib` |
| Introdução | `01_Pre_textuais/introducao.tex` | mantida no mesmo lugar |
| Capítulos | `02_Cap1/exemplo.tex` | uma pasta por capítulo: `02_Cap1/` a `02_Cap11/` |
| Apêndices | não tem | tabelas de proveniência |

> Nota: toda adaptação feita na classe ou no preâmbulo é registrada na tabela
> de proveniência da rodada, com o motivo. A versão original do modelo fica
> preservada no histórico do git (guardrail de proveniência).

## Compilação

- Editor: Overleaf (o mesmo projeto pode ser importado do GitHub) ou
  instalação local (MiKTeX no Windows).
- Sequência: `pdflatex` → `bibtex` → `pdflatex` → `pdflatex`.
- Conferir na primeira compilação: acentos (utf8), estilo `abnt-num`
  encontrado, datas de acesso aparecendo nas referências.

## repUERJ: o que mudou na rodada 004

> Nota: levantado ao compilar o repUERJ v.2026.03 em 14/12/2026.

- Arquivo principal: `doc/tcc.tex` (o `modelo.tex` original fica ao lado,
  sem alterações). Classe `repUERJ`, citação autor-data (`abntex2cite`,
  opção `alf`), estilo `abntex2-alf.bst`.
- Tabelas: o repUERJ usa `\begin{table}[posição]{largura}`. As tabelas de
  proveniência usam a sintaxe padrão do LaTeX; o `tcc.tex` restaura essa
  sintaxe só no apêndice das tabelas.
- Data de acesso: o `abntex2-alf.bst` imprime o campo `urlaccessdate`, não
  o `urldate`. Quando o texto começar a citar, registrar as duas formas no
  `.bib`.
- Não usar `\nocite{*}`: ele puxa as entradas de controle do abnTeX2 e o
  BibTeX falha. As referências aparecem conforme o texto cita.
- Na folha de aprovação, o orientador entra sozinho; as outras assinaturas
  não podem começar com `[`, porque o LaTeX lê como medida de espaço.

## Hifenização (issue #23)

Regra: **nenhuma palavra é quebrada no fim da linha**, salvo em caso
praticamente impossível de evitar. No preâmbulo de `doc/tcc.tex`:

- `\hyphenpenalty=10000` e `\exhyphenpenalty=10000`: penalidade máxima para
  hifenizar, inclusive em palavras que já têm hífen;
- `\tolerance=2000` e `\emergencystretch=3em`: o LaTeX pode esticar um pouco
  mais os espaços entre palavras para fechar a linha sem quebrar palavra.

Ao gerar o PDF, conferir no log se apareceram avisos de linha estourada
(*overfull hbox*); se aparecer, ajustar a frase no Markdown, nunca liberar a
hifenização.

Nas tabelas de proveniência, as colunas são estreitas; sem hifenização, o
texto justificado abria buracos entre as palavras. Por isso, só nessas
tabelas, a letra é menor e as células ficam alinhadas à esquerda (ajuste
feito em `doc/tcc.tex`, sem mexer nos arquivos das rodadas).
