# Mapa de tecnologias (base do comparativo)

| Categoria | Tecnologia | Fornecedor | Onde roda | Licença | Observação |
| --- | --- | --- | --- | --- | --- |
| Identidade | Active Directory | Microsoft | On-prem | Comercial (Windows Server) | Base do modelo tradicional |
| Identidade | Entra ID | Microsoft | Nuvem | Assinatura | Login, MFA, acesso condicional |
| Gestão de dispositivos | GPO | Microsoft | On-prem | Incluída no AD | Só Windows; depende do DC |
| Gestão de dispositivos | Intune | Microsoft | Nuvem | Assinatura | Windows, macOS, iOS, Android, Linux (parcial) |
| Gestão de dispositivos | Configuration Manager | Microsoft | On-prem | Comercial | Comum em grandes ambientes |
| Atualização | WSUS | Microsoft | On-prem | Incluída no Windows Server | Descontinuado (2024) |
| Atualização | Windows Autopatch / WUfB | Microsoft | Nuvem | Assinatura | Substitutos recomendados |
| Atualização | Azure Update Manager | Microsoft | Nuvem | Por uso | Servidores Windows e Linux |
| Atualização | Ansible | Red Hat | Qualquer | Aberta / comercial | Multiplataforma |
| SIEM/XDR | Wazuh | Wazuh | On-prem / nuvem | Aberta | SIEM + verificação de hardening (CIS) |
| SIEM/XDR | Trend Vision One | Trend Micro | Nuvem | Comercial | XDR e gestão de exposição a riscos |
| SIEM | FortiSIEM | Fortinet | On-prem / nuvem | Comercial | Integra com o Security Fabric |
| Firewall – gestão de políticas | Tufin, AlgoSec, FireMon | Diversos | On-prem / nuvem | Comercial | Skybox encerrou operações em 2025 |
| Firewall – gestão de políticas | FortiManager | Fortinet | On-prem / nuvem | Comercial | Policy Check |
| Plataforma de serviços | Azure Service Fabric | Microsoft | On-prem / nuvem | — | Serviços rodando como usuário do AD / gMSA |

## Critérios de comparação (proposta)

1. Sistemas operacionais suportados
2. On-prem, nuvem ou híbrido
3. Modelo de licença e custo
4. Código aberto ou proprietário
5. Integração com SIEM
6. Capacidade de auditoria e relatório de conformidade
7. Dependência de conectividade com a rede interna

> Pendente: confirmar cada célula na documentação oficial.
