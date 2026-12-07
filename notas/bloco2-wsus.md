# Bloco 2 – WSUS e gestão de atualizações

## Gestão de patches

Gestão de patches é decidir qual atualização instalar, onde e quando, e
confirmar que foi instalada. Motivos para não deixar cada máquina se atualizar
sozinha: risco (uma atualização pode quebrar sistemas; testa-se antes num grupo
pequeno), controle (auditoria de quem está atualizado) e banda.

## WSUS

O WSUS (Windows Server Update Services) é um servidor interno de atualizações.
Ele sincroniza com a Microsoft, o administrador aprova as atualizações por
grupo de computadores (teste antes de produção), as máquinas instalam o que foi
aprovado e reportam o resultado. Portas padrão: 8530 (HTTP) e 8531 (HTTPS).

## "WSUS policy"

A máquina passa a usar o WSUS por GPO, em Configuração do Computador > Modelos
Administrativos > Componentes do Windows > Windows Update. Configurações
principais: local do serviço de atualização na intranet, atualizações
automáticas (quando baixar e instalar), direcionamento do lado do cliente
(grupo no WSUS) e controle de reinicialização. Com LSDOU, servidores e
estações podem ter políticas diferentes.

## Descontinuação

Em setembro de 2024 a Microsoft anunciou a descontinuação (deprecation) do
WSUS. Ele continua funcionando e presente no Windows Server 2025, mas sem novos
recursos; desde abril de 2025 não sincroniza drivers. A recomendação é Intune
ou Windows Autopatch para clientes e Azure Update Manager para servidores.

## Substitutos e ambiente misto

| Ferramenta | Uso |
| --- | --- |
| Configuration Manager | Gestão completa on-prem |
| Windows Update for Business | Políticas de quando atualizar, download direto da Microsoft |
| Intune (anéis de atualização) | Mesmo papel, pela nuvem |
| Windows Autopatch | Ondas de atualização automatizadas |
| Azure Update Manager | Servidores, inclusive Linux e on-prem via Azure Arc |
| Linux | apt/dnf, unattended-upgrades, Ansible |
| FreeBSD/pfSense | freebsd-update, pkg, atualização pela interface |

Num parque misto cada sistema tem sua ferramenta e não há visão única de quem
está atualizado. Em ambiente híbrido, GPO de WSUS e políticas do Intune/WUfB
podem conflitar e fazer a máquina buscar atualizações fora do fluxo aprovado.

> Pendente: responder as perguntas de fixação do bloco.
