# 1 Introdução (rascunho)

Durante cerca de duas décadas, a gestão de estações e servidores Windows em
empresas e órgãos públicos seguiu um mesmo desenho: um domínio Active Directory
mantido em servidores locais, políticas distribuídas por GPO e atualizações
controladas por um servidor WSUS. Esse desenho pressupõe que todas as máquinas
estão dentro da rede corporativa, rodam Windows e conseguem falar com o
controlador de domínio.

Esse pressuposto não vale mais. O trabalho remoto tirou parte das máquinas da
rede interna, os serviços migraram para a nuvem (Microsoft 365, Entra ID) e o
parque passou a misturar Windows, Linux, FreeBSD e equipamentos de rede como
firewalls. A própria Microsoft sinalizou essa mudança ao anunciar, em setembro
de 2024, a descontinuação do WSUS, recomendando ferramentas de nuvem como
Intune e Windows Autopatch.

O resultado é um ambiente híbrido em que as políticas de segurança vêm de
várias fontes ao mesmo tempo: GPO, Intune, configuração local dos servidores
Linux, regras do firewall. Cada fonte tem sua ferramenta, sua lógica de
precedência e seu painel, e é difícil responder a perguntas simples como "esta
máquina está com a política correta?" ou "quem ainda tem acesso que não deveria
ter?".

Falhas desse tipo têm consequências concretas. Em 2026, o vazamento conhecido
como FortiBleed expôs credenciais administrativas de dezenas de milhares de
firewalls Fortinet; segundo levantamentos divulgados, a maioria dos
equipamentos atingidos mantinha a interface de gerência exposta à internet e
boa parte das credenciais eram de contas administrativas padrão. São falhas de
política e de configuração, não de produto.

**Objetivo.** Este trabalho faz um levantamento do estado da arte (technology
survey) das tecnologias usadas para definir, aplicar e verificar políticas de
segurança em ambientes híbridos, organizadas por categoria e comparadas por
critérios explícitos, e apresenta um case aplicado que demonstra um dos
problemas identificados.

**Objetivos específicos (provisórios).**

1. Mapear as tecnologias de identidade, gestão de dispositivos, atualização,
   monitoramento e firewall usadas hoje.
2. Definir critérios de comparação (multiplataforma, on-prem ou nuvem, custo,
   licença, integração com SIEM).
3. Comparar as tecnologias e identificar tendências e lacunas.
4. Mostrar como o setor público adquire essas soluções (Lei 14.133/2021, PNCP).
5. Desenvolver um case aplicado que ilustre um dos pontos levantados.

> Notas para revisão: conferir datas e números do FortiBleed nas fontes de
> `referencias.md` antes da versão final.
