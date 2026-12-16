# Metadados do trabalho

**Status:** rascunho — campos "a confirmar" precisam ser preenchidos pelo autor
**Destino:** capa, folha de rosto, ficha catalográfica e folha de aprovação
(arquivo principal em `doc/`)

Estes campos alimentam os elementos pré-textuais fixos. Mude aqui; o agente
reaplica no LaTeX.

## Identificação

| Campo | Valor |
| --- | --- |
| Título | Gestão de políticas de segurança em infraestrutura de TI híbrida |
| Subtítulo | um levantamento do estado da arte e um case aplicado |
| Autor | Gabriel Costa da Silva Omena |
| Orientadora | Profa. Dra. Adriana Aparicio Sicsú Ayres do Nascimento (Professora Associada da UERJ) |
| Coorientador | Prof. Esp. Anderson Ferreira de Oliveira (instituição a confirmar) |
| Universidade | Universidade do Estado do Rio de Janeiro |
| Campus | UERJ Zona Oeste (UERJ-ZO), Campo Grande |
| Centro | Centro de Tecnologia e Ciências (CTC) |
| Instituto / unidade | Faculdade de Ciências Exatas e Engenharias (FCEE), Departamento de Computação |
| Curso | Bacharelado em Ciência da Computação |
| Disciplina | Projeto Final I (depois Projeto Final II) |
| Tipo de trabalho | Projeto Final de graduação (TCC) |
| Cidade | Rio de Janeiro |
| Ano | 2027 (issue #22) |

## Texto da folha de rosto (natureza do trabalho)

> Nota: texto da versão de TCC de graduação do modelo repUERJ (definido pelo
> autor em 14/12/2026). O modelo gera "ao Faculdade…"; aqui a preposição foi
> corrigida para "à Faculdade…".

Trabalho de Conclusão de Curso apresentado, como requisito parcial para
obtenção do título de Bacharel em Ciência da Computação, à Faculdade de
Ciências Exatas e Engenharias, da Universidade do Estado do Rio de Janeiro.

> Nota (rodada 006, issue #24): o curso é bacharelado, então o título é
> "Bacharel em Ciência da Computação", e não "Graduado" como gerava o modelo.

## Folha de aprovação

| Campo | Valor |
| --- | --- |
| Data da aprovação | a confirmar |
| Banca — orientadora | Profa. Dra. Adriana Aparicio Sicsú Ayres do Nascimento |
| Banca — coorientador | Prof. Esp. Anderson Ferreira de Oliveira |
| Banca — membro 2 | a confirmar |
| Banca — membro 3 | a confirmar |

## Ficha catalográfica

> Nota: a ficha catalográfica normalmente é emitida pela biblioteca da
> universidade. Confirmar com o orientador se o TCC precisa dela; o modelo a
> inclui porque foi feito para dissertação.

| Campo | Valor |
| --- | --- |
| Palavras-chave (português) | ver `01-pre-textuais.md` |
| CDU / número de chamada | a confirmar pela biblioteca |

> Nota: centro e unidade preenchidos na rodada 004 (14/12/2026) a partir do
> Projeto Pedagógico do curso de Ciência da Computação (FCEE/UERJ, 2023),
> https://www.fcee.uerj.br/files/depcomp/cc/PPP_CC_2023_1.pdf. Conferir com o
> orientador. Com `\grau{Bacharel}`, o repUERJ chama o documento de
> "Trabalho de Conclusão de Curso"; o texto da folha de rosto acima entra no
> `doc/tcc.tex` pelo comando `\preambulo`.

> Nota: orientadora e coorientador corrigidos na rodada 005 (15/12/2026),
> issue #16. Nome completo da orientadora conferido pelo autor no resumo do
> currículo Lattes (via Escavador, dados coletados em 07/04/2026).

> Nota (rodada 006, 16/12/2026): no documento, o nome da orientadora aparece
> como "Adriana A. Sicsú Ayres do Nascimento" (Aparicio abreviado) para caber
> numa linha da folha de rosto. Decisão do autor.
