# Instruções para agentes de IA neste repositório

Este repositório contém o TCC de Gabriel Costa da Silva Omena (Ciência da
Computação, UERJ), orientado pelo professor Anderson. O trabalho usa agentes de
IA como apoio, sob as regras abaixo. **Todo agente deve ler e seguir todos os
guardrails antes de qualquer alteração.**

| Guardrail | Arquivo | Resumo |
| --- | --- | --- |
| Proveniência | `guardrails/proveniencia.md` | Nada se perde; trabalho por acréscimo; cada rodada gera uma tabela suplementar LaTeX |
| Git | `guardrails/git.md` | Uma branch por rodada; aceitação manual de cada mudança; merge feito pelo autor |
| Referências | `guardrails/referencias.md` | Toda fonte registrada com data do primeiro acesso e do último acesso por rodada |
| Metodologia | `guardrails/metodologia.md` | Pesquisa descritiva com revisão de literatura especializada; toda edição no LaTeX passa pelo agente `metodologiadapesquisa` |
| Ética | `guardrails/etica.md` | Usuários de sistemas tratados com ética (Lei 14.874/2024); agentes respeitam os usuários |
| Modelo LaTeX | `guardrails/modelo-latex.md` | Texto escrito em Markdown (`modelo-uerj/`); o agente `sincronizalatex` reaplica no LaTeX só com permissão do autor, sempre em branch |

## Ordem de trabalho em cada rodada

1. Conferir que se está numa branch de rodada, nunca na `main` (guardrail de git).
2. Fazer as alterações pedidas pelo autor, sempre por acréscimo (proveniência).
3. Registrar ou atualizar as fontes usadas (referências).
4. Se a rodada alterou o texto em `modelo-uerj/` e o autor pediu, reaplicar
   no LaTeX com o agente `sincronizalatex`, mudança por mudança, com
   permissão do autor (modelo LaTeX).
5. Se a rodada alterou qualquer arquivo em `doc/`, submeter as mudanças ao
   agente `metodologiadapesquisa` e registrar o parecer (metodologia).
6. Gerar a tabela suplementar da rodada em `doc/proveniencia/` e atualizar o
   `diario.md`.
7. Entregar ao autor para revisão. Commit, push e merge são feitos por ele.

## Agentes

As definições dos agentes ficam em `agentes/`:

| Agente | Papel |
| --- | --- |
| `metodologiadapesquisa` | Revisa toda alteração em `doc/` e emite parecer; não edita |
| `sincronizalatex` | Reaplica no LaTeX as mudanças do Markdown, com permissão do autor |

Para usar um agente como subagente no Claude Code, copie o arquivo para `.claude/agents/`.
