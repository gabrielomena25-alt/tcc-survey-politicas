# Estrutura proposta do trabalho (esboço)

**Título provisório:** Gestão de políticas de segurança em infraestrutura de TI
híbrida: um levantamento do estado da arte e um case aplicado

**Pergunta norteadora:** Como as organizações definem, aplicam e verificam
políticas de segurança hoje, num ambiente que mistura servidores locais, nuvem e
vários sistemas operacionais, e quais lacunas ainda existem?

## Sumário

1. **Introdução**
   Contexto (migração do modelo on-prem para o híbrido), motivação, problema,
   objetivos e organização do texto.

2. **Fundamentos**
   O que é política de segurança, hardening, baseline (CIS), postura de
   segurança, menor privilégio e auditoria contínua.

3. **Metodologia do survey**
   Como as tecnologias foram escolhidas, quais fontes foram usadas (documentação
   oficial, editais públicos, relatórios) e quais critérios de comparação.

4. **Identidade**
   Active Directory on-prem (domínio, OU, grupos, DC), Microsoft Entra ID,
   autenticação com MFA (Microsoft Authenticator), modelo híbrido.

5. **Gestão de políticas em dispositivos**
   GPO e a ordem LSDOU, Intune, co-gerenciamento e conflitos entre GPO e Intune;
   o caso de Linux e FreeBSD/pfSense, sem GPO.

6. **Atualizações (patch management)**
   WSUS e sua descontinuação, Windows Update for Business, Intune, Windows
   Autopatch, Azure Update Manager; atualização em Linux e FreeBSD.

7. **Monitoramento e resposta**
   SIEM, EDR e XDR; Wazuh, Trend Vision One, FortiSIEM; como a postura de
   configuração se encaixa na estratégia de SIEM.

8. **Rede e firewall**
   Políticas de firewall, Fortinet Security Fabric, ferramentas de gestão de
   políticas (Tufin, AlgoSec, FireMon, FortiManager).

9. **Infraestrutura de suporte**
   Virtualização (VMware vCenter e Hyper-V), containers e Azure Service Fabric,
   bancos de dados, on-prem e nuvem.

10. **Mercado e setor público**
    Lei 14.133/2021, pregão eletrônico, PNCP, atas de registro de preço
    (exemplo: PRODERJ) e quem compra esse tipo de solução.

11. **Comparativo e tendências**
    Tabela comparativa das tecnologias contra os critérios; tendências (fim do
    WSUS, migração para nuvem) e lacunas.

12. **Case aplicado**
    Script pequeno que demonstra um ponto do survey. A definir com o orientador.

13. **Conclusão**

## Ideias de case aplicado (a decidir)

- Script PowerShell que lista usuários cujos grupos não combinam com a OU atual
  (acúmulo de privilégios após mudança de setor).
- Script PowerShell que mostra, numa máquina, de onde ela recebe atualizações
  (WSUS, Microsoft ou Intune) e se há configurações conflitantes.
- Script que confere controles básicos de hardening num FortiGate (interface de
  gerência exposta, contas administrativas padrão, MFA), motivado pelo caso
  FortiBleed de 2026.
