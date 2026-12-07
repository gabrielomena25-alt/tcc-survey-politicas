# 2 Escopo e recorte (proposta para validar com o orientador)

## Ambiente de referência

Um ambiente híbrido típico de órgão público ou empresa de médio porte:

| Camada | Tecnologia considerada |
| --- | --- |
| Identidade on-prem | Windows Server com Active Directory |
| Identidade em nuvem | Microsoft Entra ID, MFA com Microsoft Authenticator |
| Estações | Windows 11 |
| Servidores | Windows Server e Linux |
| Borda / rede | Firewall FortiGate ou pfSense (FreeBSD) |
| Gestão de dispositivos | GPO e Intune (co-gerenciamento) |
| Atualizações | WSUS e substitutos |
| Monitoramento | SIEM/XDR (Wazuh, Trend Vision One, FortiSIEM) |
| Virtualização | VMware vCenter e Hyper-V (comparados no survey) |
| Banco de dados | SQL Server como cenário comum, sem aprofundar |
| Nuvem | Foco on-prem integrado à nuvem Microsoft (Azure como extensão) |

## Dentro e fora do escopo

**Dentro:** levantamento e comparação das tecnologias acima; ambiente misto
Windows/Linux/FreeBSD; integração com SIEM; contratação pública.

**Fora (trabalhos futuros):** implementação de uma plataforma completa;
auditoria de bancos de dados (alta disponibilidade, Oracle, multibanco);
ambientes multinuvem.

## Perguntas do orientador e situação

| Pergunta | Situação |
| --- | --- |
| Survey: quem já faz isso (concorrentes) | Em andamento (`tecnologias.md`) |
| Encaixe na estratégia de SIEM | Proposta: SIEM mostra eventos; gestão de políticas mostra postura |
| Estratégia com múltiplos sistemas operacionais | Em estudo (blocos 1 e 2 concluídos) |
| Estrutura de containers | A estudar (Azure Service Fabric, gMSA) |
| Sistemas operacionais, hypervisor e bancos | Proposta na tabela acima |
| Cloud: Azure ou on-prem | Proposta: on-prem integrado, Azure como extensão |
| Contexto do "fabric" | **Dúvida aberta:** Azure Service Fabric ou Fortinet Security Fabric? |
| Autenticação com Microsoft Authenticator | A estudar (treinamento Entra ID) |
| Integração com Microsoft 365 | A estudar |
| Licitações e base de clientes públicos | Iniciado (Lei 14.133, PNCP, ata Microsoft do PRODERJ) |
