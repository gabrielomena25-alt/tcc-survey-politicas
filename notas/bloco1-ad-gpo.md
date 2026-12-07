# Bloco 1 – Active Directory e GPO

## Active Directory

O Active Directory (AD) é o serviço de diretório da Microsoft. Ele guarda quem
existe na organização (usuários, computadores, grupos), confere quem é quem no
login (autenticação, via Kerberos) e define o que cada um pode acessar
(autorização). Consultas externas, como as feitas por um firewall, usam LDAP.

O AD roda em servidores chamados controladores de domínio (DC). Há sempre pelo
menos dois, que replicam as alterações entre si; sem DC disponível ninguém faz
login e nenhuma política é entregue.

A organização é hierárquica: floresta, domínio e unidades organizacionais (OU).
O site representa a localização física/de rede.

**OU não é grupo.** A OU organiza os objetos e recebe políticas; cada objeto
está em uma única OU. O grupo serve para conceder permissões e atravessa as
OUs; um objeto pode estar em vários grupos. Permissão igual para pessoas de
setores diferentes se resolve com um único grupo.

Quando alguém muda de setor, muda de OU (passa a receber as políticas do novo
setor) e precisa ter os grupos revisados. Grupos antigos esquecidos geram
acúmulo de privilégios (privilege creep), contrariando o princípio do menor
privilégio.

## GPO

Uma GPO (Group Policy Object) é um pacote de configurações aplicado
automaticamente a máquinas e usuários. Tem duas partes: configuração do
computador (aplicada na inicialização) e do usuário (aplicada no login). Só tem
efeito se estiver vinculada a um site, domínio ou OU. As máquinas reaplicam as
GPOs a cada 90 minutos, com variação de até 30 minutos (`gpupdate /force`
aplica na hora; `gpresult /r` mostra o que foi aplicado).

**Ordem LSDOU.** As GPOs são aplicadas na ordem Local, Site, Domínio, OU, e a
última aplicada vence. Exceções: uma GPO marcada como *Enforced* não pode ser
sobrescrita; uma OU com *Block Inheritance* recusa as GPOs de cima; *Enforced*
prevalece sobre *Block Inheritance*. A filtragem de segurança restringe uma
GPO a um grupo.

Comparação útil: no firewall FortiGate vale a primeira regra que casa; na GPO
vale a última aplicada. Em ambos, uma política pode ficar sem efeito por causa
de outra, o que dificulta a auditoria.

## Limites da GPO ("GPO sozinho é livro velho")

- Depende de a máquina alcançar um DC; em home office sem VPN, a política fica
  desatualizada.
- Só se aplica a Windows; não cobre Linux, macOS ou celulares.
- Exige a máquina ingressada no domínio.
- Difícil de auditar com muitas GPOs.

Por isso o modelo atual é híbrido: AD e GPO on-prem combinados com Entra ID e
Intune na nuvem.
