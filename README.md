# TCC – Gestão de políticas de segurança em infraestrutura de TI híbrida

**Aluno:** Gabriel Costa da Silva Omena
**Curso:** Bacharelado em Ciência da Computação – UERJ Zona Oeste (UERJ-ZO)
**Orientador:** Prof. Esp. Anderson Ferreira de Oliveira
**Disciplina:** Projeto Final I
**Formato:** Technology Survey + case aplicado

## Tema

Levantamento do estado da arte das tecnologias usadas para definir, aplicar e
auditar políticas de segurança em ambientes corporativos híbridos: identidade
(Active Directory e Microsoft Entra ID), gestão de dispositivos (GPO e Intune),
atualizações (WSUS e substitutos), monitoramento (SIEM/XDR) e firewall, num
parque com múltiplos sistemas operacionais. O trabalho fecha com um case
aplicado pequeno (script) que demonstra, na prática, um dos pontos levantados.

## Status

Fase atual: **esboço inicial, estudo das tecnologias e definição dos guardrails.**

## Uso de IA e guardrails

Este trabalho usa agentes de IA como apoio, sob regras explícitas definidas com
o orientador: ver `AGENTS.md` e a pasta `guardrails/`. Cada rodada de trabalho
fica registrada numa branch própria e numa tabela suplementar em
`doc/proveniencia/`.

## Organização do repositório

| Pasta / arquivo | Conteúdo |
| --- | --- |
| `esboco/00-estrutura.md` | Sumário proposto do trabalho |
| `esboco/01-introducao.md` | Primeiro rascunho da introdução |
| `esboco/02-escopo.md` | Recorte do ambiente e perguntas do orientador |
| `notas/` | Anotações de estudo por bloco, já em texto |
| `tecnologias.md` | Mapa das tecnologias por categoria (base do comparativo) |
| `referencias.md` | Fontes levantadas até agora |
| `diario.md` | Registro do que foi feito a cada dia |
| `AGENTS.md`, `CLAUDE.md` | Instruções para agentes de IA |
| `guardrails/` | Regras de proveniência, git, referências, metodologia, ética e modelo LaTeX |
| `agentes/` | Agentes de metodologia (`metodologiadapesquisa`) e de sincronização Markdown → LaTeX (`sincronizalatex`) |
| `modelo-uerj/` | Texto do trabalho em Markdown, no formato do modelo UERJ (fonte do LaTeX) |
| `doc/` | Documento final em LaTeX, referências (`.bib`) e tabelas de proveniência |
