# Elementos pré-textuais

**Status:** vazio — texto escrito pelo autor no fim do trabalho
**Destino:** dedicatória, agradecimentos, epígrafe, resumo e abstract
(arquivo principal ou `doc/01_Pre_textuais/`, conferir no modelo)

Ordem do modelo: capa, folha de rosto, ficha catalográfica, folha de
aprovação, dedicatória, agradecimentos, (epígrafe), resumo, abstract, lista de
figuras, lista de tabelas, sumário. Capa, folha de rosto, ficha e aprovação
vêm de `00-metadados.md`; as listas e o sumário são gerados pelo LaTeX.

## Dedicatória

**Usar:** a decidir (opcional)

> Nota: texto do autor.

## Agradecimentos

**Usar:** a decidir (opcional)

> Nota: texto do autor.

## Epígrafe

**Usar:** não (no modelo vem comentada)

## Resumo

> Nota: primeira versão (rodada 005, issue #20), escrita como proposta do
> Projeto Final I. Será revista quando os capítulos estiverem fechados. Um
> parágrafo único, com objetivo, método, escopo do survey e case aplicado.

Este trabalho apresenta um levantamento do estado da arte (*technology survey*) sobre a gestão de políticas de segurança em infraestrutura de tecnologia da informação híbrida, em que servidores locais, serviços em nuvem e diferentes sistemas operacionais convivem no mesmo ambiente. O objetivo é descrever como as organizações definem, aplicam e verificam políticas de segurança nesse cenário e identificar as lacunas que ainda existem. A pesquisa é descritiva, com revisão de literatura especializada, e compara soluções de identidade (Active Directory e Microsoft Entra ID), de gestão de dispositivos e políticas (GPO e Microsoft Intune), de atualização (WSUS), de monitoramento e resposta (Wazuh, Trend Vision One e SIEM) e de rede (*firewall*). Como case aplicado, propõe-se um conjunto de *scripts* em PowerShell, executados em máquina virtual no nível gratuito do Microsoft Azure, que provisionam o servidor, configuram a conectividade, aplicam uma política de configuração do Windows Server e automatizam o ciclo de vida das contas de usuário de uma empresa fictícia com cerca de 500 funcionários: cadastro, desligamento e afastamentos temporários. Os *scripts* fazem parte do corpo do documento. A primeira etapa do trabalho contou com apoio de inteligência artificial generativa, sob regras escritas e versionadas (*guardrails*) que registram a proveniência de cada contribuição.

**Palavras-chave:** Gestão de políticas. Segurança da informação.
Infraestrutura de TI híbrida.

> Nota: três palavras-chave escolhidas pelo autor em 15/12/2026 (issue #18).
> Podem mudar depois, mas são sempre três.

## Abstract

> Nota: o Abstract **não é escrito**: é a tradução mais literal possível do
> Resumo, gerada no Google Tradutor (decisão do autor, issue #20). O autor
> cola o Resumo, as palavras-chave e o título no Google Tradutor
> (português → inglês) e copia o resultado aqui, sem editar. Toda mudança no
> Resumo gera um Abstract novo do mesmo jeito.

**Title:** Security policy management in hybrid IT infrastructure: a
state-of-the-art survey and an applied case study

This work presents a state-of-the-art survey on security policy management within hybrid information technology infrastructures, where on-premises servers, cloud services, and various operating systems coexist. The objective is to describe how organizations define, implement, and verify security policies in such environments, while identifying existing gaps. The research is descriptive and includes a review of specialized literature, comparing solutions for identity (Active Directory and Microsoft Entra ID), device and policy management (GPO and Microsoft Intune), updates (WSUS), monitoring and response (Wazuh, Trend Vision One, and SIEM), and network security (firewalls). As a practical case study, a set of PowerShell scripts—executed on a virtual machine within the Microsoft Azure free tier—is proposed. These scripts provision the server, configure connectivity, apply a Windows Server configuration policy, and automate the user account lifecycle for a hypothetical company with approximately 500 employees, covering onboarding, offboarding, and temporary leaves. The scripts are included within the body of the document. The initial phase of this work was supported by generative artificial intelligence, governed by documented and version-controlled rules ("guardrails") that track the provenance of each contribution.

**Keywords:** Policy management. Information security. Hybrid IT infrastructure.

**Aviso (vai no documento, abaixo do Abstract):** Abstract gerado por
tradução automática do Resumo (Google Tradutor), sem revisão manual.

## Declaração de uso de inteligência artificial

**Usar:** sim (pedido do orientador, issue #1)
**Destino:** `doc/01_Pre_textuais/declaracao-ia.tex`, antes do resumo

> Nota: preencher o nome da ferramenta e a data antes da entrega.

Declaro que este trabalho contou com o auxílio de ferramenta de inteligência
artificial generativa (Claude, da Anthropic) na primeira etapa do Projeto
Final, nas seguintes partes: auxílio ao levantamento das referências
iniciais, auxílio para melhoria da redação da Introdução, apoio
suplementar na redação da revisão de literatura especializada e auxílio na
redação da primeira versão do Resumo.

O uso seguiu regras escritas e versionadas no repositório do trabalho
(guardrails de proveniência, git, referências, metodologia, ética e modelo
LaTeX). Cada contribuição da ferramenta foi feita em branch própria, revisada
por mim e aceita por meio de commit e merge, e está registrada nas tabelas de
proveniência de cada rodada.

Revisei, conferi as fontes e adaptei todo o conteúdo, e assumo responsabilidade direta e integral
pelo texto, pelas referências e pelas conclusões apresentadas.

> Nota (rodada 006, 16/12/2026): declaração ajustada pelas issues #25 (o
> auxílio é da máquina, a responsabilidade é do autor) e #26 (cortada a frase
> sobre as demais etapas, cedo demais para afirmar). Pelo mesmo motivo saiu
> o "exclusivamente". O Resumo entrou na lista porque sua primeira versão
> (rodada 005) foi redigida com auxílio de IA e revisada pelo autor.
