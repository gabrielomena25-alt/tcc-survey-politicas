# Diário do TCC

## 16/12/2026 (rodada 006)
- Coorientador abriu as issues #22 a #27 sobre o PDF da rodada 004.
- #22: ano do trabalho na capa passa a ser 2027.
- #23: regra para evitar ao máximo a hifenização, no preâmbulo e descrita em
  `04-formatacao.md` e no guardrail de modelo LaTeX.
- #24: o curso é bacharelado; folha de rosto passa a dizer "título de
  Bacharel em Ciência da Computação".
- #25 e #26: declaração de uso de IA reescrita (o auxílio é da máquina, a
  responsabilidade é do autor; cortada a frase sobre as demais etapas).
- Declaração passa a citar também o auxílio na primeira versão do Resumo.
- Nova regra de autoria no guardrail de proveniência: a partir da rodada
  007, o autor escreve o primeiro rascunho e a IA auxilia na melhoria.
- #27: o Abstract já entrou na rodada 005.
- Nome da orientadora com "Aparicio" abreviado (A.) para caber numa linha
  na folha de rosto.
- Tabelas de proveniência com letra menor e células alinhadas à esquerda,
  porque sem hifenização o texto justificado abria buracos.
- Preenchidos o aceite (16/12/2026) e as revisões (Pendente) da tabela da
  rodada 005, que tinham ficado em branco no commit.

## 15/12/2026 (rodada 005)
- Coorientador abriu 13 issues (#9 a #21): experimento no Azure com scripts
  PowerShell (#9 a #15) e ajustes no documento (#16 a #21). Agrupadas em
  rodadas: 005 (#16, #18, #20), 006 (#17, #21), 007 (#19) e 008 em diante
  (#9 a #15).
- Issue #16: a orientadora é a Profa. Dra. Adriana Aparicio Sicsú Ayres do
  Nascimento; o Prof. Esp. Anderson Ferreira de Oliveira é coorientador.
- Issue #18: palavras-chave definidas (Gestão de políticas; Segurança da
  informação; Infraestrutura de TI híbrida).
- Issue #20: primeira versão do Resumo. O Abstract é a tradução literal do
  Resumo no Google Tradutor, com aviso no documento.
- Decisões para o experimento (#9 a #15): nuvem Azure (nível gratuito),
  conta pessoal do autor, scripts rodando no Windows do autor, dados de
  funcionários fictícios e script 24x7 com modo simulação (dia acelerado).

## 14/12/2026 (rodada 004)
- Orientador abriu três issues no GitHub: #1 guardrail LaTeX (08/12, com
  comentário em 14/12 pedindo que issues e bugs sejam atualizados ou
  encerrados conforme o progresso), #4 explicar no README os passos do LaTeX
  com links para o modelo da UERJ, e #5 versionar os artefatos gerados,
  inclusive o PDF mais recente.
- Definido: cada issue é respondida por uma branch e pelo merge; commits com
  `refs #N` e fechamento com `Closes #N`.
- Issue #1: modelo trocado para o repUERJ (graduação); guardrails de modelo
  LaTeX e de git complementados; declaração de uso de IA incluída.
- Issue #5: script `scripts/gerar_pdf.py` e pasta `doc/build/` com o PDF
  entregável `tcc-latest.pdf`.
- Issue #4: README com o passo a passo do LaTeX e os links do modelo.

## 11/12/2026 (rodada 003)
- Orientador enviou o modelo LaTeX da UERJ (Overleaf: modelo de dissertação
  UERJ, PPG em Engenharia Mecânica) e definiu: criar um conjunto de `.md` no
  formato do modelo, mantido no git; o agente lê as mudanças desses `.md` e
  as reaplica no LaTeX depois da permissão do autor; sempre em branch e
  depois na principal. Prazo: modelo no git neste fim de semana.
- Criados `modelo-uerj/` (metadados, pré-textuais, capítulos, pós-textuais e
  formatação), o guardrail `guardrails/modelo-latex.md` e o agente
  `sincronizalatex`.
- Pendente: baixar o código do modelo no Overleaf e colocá-lo em `doc/`;
  confirmar com o orientador centro/instituto, texto da folha de rosto e se o
  TCC precisa de ficha catalográfica.

## 08/12/2026 (rodada 002)
- Orientador definiu: documento final em LaTeX no modelo de TCC da UERJ;
  trabalho com IA regido por guardrails (proveniência, git, referências,
  metodologia e ética); agente de metodologia `metodologiadapesquisa`.
- Criados `AGENTS.md`, a pasta `guardrails/`, o agente de metodologia e a
  seção `doc/` (referências em BibTeX e tabelas suplementares das rodadas 001
  e 002).
- `referencias.md` passou a registrar primeiro e último acesso de cada fonte.
- Leitura da semana: Fontelles et al., diretrizes para protocolo de pesquisa.
- Pendente: receber o modelo LaTeX da UERJ do orientador.
- Estudo de guardrails(conceito e motivação), LaTeX e branch.
- Revisão e aceite da rodada 002

## 07/12/2026 (noite)
- Revisão e fechamento do bloco 2 (WSUS): papel da GPO, descontinuação
  (deprecated ≠ desligado), substitutos e fragmentação em parque misto.

## 07/12/2026
- Criado o repositório com o esboço inicial: estrutura do trabalho, rascunho da
  introdução, recorte de escopo, notas dos blocos 1 e 2, mapa de tecnologias e
  referências.
- Levantadas fontes sobre o incidente FortiBleed (2026) e o termo de referência
  da ata Microsoft do PRODERJ.
- Próximo: ler os eixos 29 e 30 do LAR 2026; responder as perguntas do bloco 2;
  iniciar o treinamento do Entra ID.

## 27/11/2026 a 06/12/2026
- Pausa: chá revelação (28/11), ENADE (29/11) e semana de trabalho intensa.
  Retomada em 07/12.

## 26/11/2026
- Definido com o orientador o formato: technology survey + case aplicado.
- Estudo do bloco 1 (Active Directory, OU x grupo, GPO, LSDOU, limites da GPO).
- Estudo do bloco 2 iniciado (WSUS, políticas de WSUS, descontinuação).
