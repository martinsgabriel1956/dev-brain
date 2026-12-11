---
type: source
title: "Desconstruindo o monolito: o monolito modular da Shopify (Kirsten Westeinde)"
aliases: ["deconstructing the monolith", "deconstructing the monolith shopify", "componentization shopify", "shopify modular monolith 2019"]
date_created: 2026-12-09
date_updated: 2026-12-11
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/desconstruindo-o-monolito-shopify.md
source_url: "https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity"
author: "Kirsten Westeinde"
date_published: 2019-02-21
date_ingested: 2026-12-09
source_count: 0
tags: [monolito-modular, monolito, microsservicos, shopify, ruby-on-rails, acoplamento, fronteiras-de-modulo, fitness-functions, onboarding, arquitetura-evolutiva, monolith-first]
skill: tech-mentor-backend
status: stable
---

# Desconstruindo o monolito: o monolito modular da Shopify

## TL;DR

Post de 2019 de [[wiki/entities/kirsten-westeinde|Kirsten Westeinde]] no blog de engenharia da [[wiki/entities/shopify]]. A empresa tinha um dos maiores codebases [[wiki/entities/ruby-on-rails|Rails]] do mundo (mais de dez anos, mais de mil devs) e em 2016 o [[wiki/concepts/monolito]] começou a custar mais do que rendia: testes frágeis e lentos, e onboarding que exigia entender o sistema inteiro. A empresa recusou [[wiki/concepts/microsservicos]] (várias pipelines, rede, deploys coordenados) e escolheu o [[wiki/concepts/monolito-modular]]: um deploy só, com fronteiras **impostas** entre domínios. O projeto "Componentization" (2017) teve três fases: (1) reorganizar o código por domínio de negócio num único PR gerado por script; (2) isolar dependências com API pública e dono exclusivo dos dados, medido pelo [[wiki/entities/wedge-shopify|Wedge]], que lê o grafo de chamadas no CI; (3) planejar a imposição das fronteiras em runtime. O fechamento retoma [[wiki/entities/martin-fowler|Fowler]]: no começo, pouca arquitetura é a melhor arquitetura ([[wiki/concepts/design-stamina-hypothesis]], [[wiki/concepts/monolith-first]]).

## Key Claims

- **Monolito é o resultado padrão.** Sem arquitetura imposta, sai um monolito, mais ainda em Rails, onde todo o código está disponível globalmente. Evidência: relato da própria empresa. Confiança: alta (é o argumento clássico; ver [[wiki/concepts/big-ball-of-mud]]).
- **Vantagens reais do monolito:** um repositório, uma pipeline ([[wiki/concepts/pipeline-de-ci]]), um banco, uma infraestrutura, chamadas diretas sem [[wiki/concepts/api-versioning|versionamento de API]] nem latência. Cada infraestrutura a mais é um ponto de falha a mais.
- **Gatilhos da mudança (2016):** (a) fragilidade: mudar o cálculo de impostos alterava o de frete sem motivo óbvio, com falhas em cascata em testes não relacionados e CI lento; (b) contexto demais: quem entrava no time de frete precisava entender pedidos e pagamentos. Diagnóstico da empresa: os dois vinham da falta de fronteiras. → [[wiki/concepts/acoplamento]], [[wiki/concepts/carga-cognitiva]], [[wiki/concepts/onboarding-de-codebase]]
- **Microsserviços recusados por custo, não por ideologia:** pipelines múltiplas, overhead de infra por serviço, dado nem sempre acessível, rede com latência e menos confiabilidade, refatorações que exigem deploys coordenados. → [[wiki/concepts/falacias-da-computacao-distribuida]], [[wiki/concepts/distributed-monolith]]
- **Definição operacional:** monolito modular é código que alimenta **uma** aplicação com fronteiras **estritamente impostas** entre domínios. O verbo importa: fronteira só por convenção não conta.
- **Decisão com dados:** antes de escolher, mandaram uma pesquisa a todos os devs do sistema central para achar as dores reais, não as anedóticas.
- **Fase 1, organização por domínio:** de `models/views/controllers` para pedidos, frete, estoque, cobrança, cada um como mini app Rails. ~6.000 classes rotuladas à mão numa planilha; um único PR *big bang* gerado por scripts, validado pela suíte de testes, CI e staging. Custo: o GitHub perdeu o histórico (registrou exclusão + criação); `git log --follow` ainda funciona. → [[wiki/concepts/vertical-slice-architecture]], [[wiki/concepts/git]]
- **Fase 2, isolamento:** cada componente expõe uma API pública e é dono exclusivo dos seus dados ([[wiki/concepts/database-per-service|propriedade de dados]], mesmo num banco só). O time central não isolou tudo: deu padrões e ferramentas aos especialistas de cada domínio.
- **Wedge:** captura o grafo de chamadas pelos *tracepoints* do Ruby durante o CI e cruza com análise estática (associações ActiveRecord, herança). Regras: associação entre componentes sempre viola; chamada só ao que é público; herança ainda não implementada. Gera score por componente. É uma [[wiki/concepts/fitness-functions|fitness function]] de acoplamento.
- **Fase 3, imposição (plano em 2019):** cada componente carrega só as dependências declaradas; acesso fora disso ou fora da API pública vira erro em runtime ou teste falhando. Também remover dependências acidentais e circulares.
- **Benefício já colhido:** o motor de impostos legado foi trocado por um sistema novo, algo que antes seria "quase impossível". Evidência: um caso, sem números. Confiança: média.
- **Escala evolutiva:** monolito → monolito modular → [[wiki/concepts/soa-service-oriented-architecture|SOA]], cada um para um tamanho de time e app, separados por "períodos de dor". Refatorar o mais tarde possível, porque o conhecimento do domínio cresce. → [[wiki/concepts/design-stamina-hypothesis]], [[wiki/concepts/monolith-first]], [[wiki/concepts/arquitetura-de-sacrificio]]

## Entities

[[wiki/entities/shopify]] · [[wiki/entities/kirsten-westeinde]] · [[wiki/entities/wedge-shopify]] · [[wiki/entities/martin-fowler]] · [[wiki/entities/simon-brown]] · [[wiki/entities/ruby-on-rails]]

## Concepts

[[wiki/concepts/monolito-modular]] · [[wiki/concepts/monolito]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/monolith-first]] · [[wiki/concepts/design-stamina-hypothesis]] · [[wiki/concepts/fitness-functions]] · [[wiki/concepts/acoplamento]] · [[wiki/concepts/bounded-context]] · [[wiki/concepts/carga-cognitiva]] · [[wiki/concepts/onboarding-de-codebase]] · [[wiki/concepts/soa-service-oriented-architecture]] · [[wiki/concepts/vertical-slice-architecture]] · [[wiki/concepts/database-per-service]]

## Cruzamento com a skill

- [skill: tech-mentor-backend] `architecture-foundations.md` tem a mesma regra de ouro: módulo A só fala com B pela interface pública ou por eventos, nunca pelo repositório ou entidade interna. Lá a imposição é estática (Dependency Cruiser, por caminho de import); a Shopify mediu em runtime (grafo de chamadas no CI), porque Rails carrega tudo globalmente e não há `import` para inspecionar.
- [skill: tech-mentor-backend] `architecture-evolutionary.md` trata isso como [[wiki/concepts/fitness-functions|fitness function]] (ArchUnit, Deptrac). O Wedge é um caso real, e o score por componente com tendência no tempo é a versão "progresso" de uma fitness function, não um gate binário.
- [skill: tech-mentor-backend] A tabela da skill põe monolito modular para times de 1 a 5 pessoas e microsserviços para 5+ times. O caso Shopify contradiz o limite: mais de mil devs num monolito modular. A tabela é heurística, não regra.

## Contradição com a wiki

[[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] registra que a Shopify "migrou de monolito para microsserviços" (relato do áudio, sem link). A fonte primária diz o contrário: a Shopify **recusou** microsserviços e foi para monolito modular. A nota foi corrigida em [[wiki/concepts/microsservicos]] e [[wiki/entities/shopify]]. Pode ser que o vídeo citasse outro artigo, mas nenhum artigo de engenharia da Shopify sobre migração para microsserviços foi encontrado aqui.

## Open Questions

- **O que aconteceu depois?** `[external, não verificado nesta ingestão]` A Shopify publicou em 2020 o post "Under Deconstruction: The State of Shopify's Monolith" e abriu o código do Packwerk, ferramenta estática de fronteiras para Rails que parece ter tomado o lugar do plano de runtime descrito aqui. Candidato natural a próxima ingestão.
- O post de Dan Manges sobre imposição de fronteiras em Rails é citado sem título; não seguido.
- Nenhuma métrica de antes e depois (tempo de CI, onboarding, taxa de falhas) é dada. O ganho é relatado, não medido.
- A palestra de [[wiki/entities/simon-brown]] no GOTO 2018 sobre monolitos modulares fica como leitura indicada.
- **Fonte primária de Fowler ingerida (2026-12-11):** [[wiki/sources/design-stamina-hypothesis-martin-fowler]] é mais restritiva que a leitura daqui. Fowler põe a design payoff line em semanas, não meses, e (inferência a partir do gráfico) a velocidade cai antes do cruzamento das curvas. "Refatorar o mais tarde possível" é leitura da Shopify, não do artigo.

## Raw Quotes

> "no architecture is often the best architecture in the early days of a system"

*(Fichamento em `raw/desconstruindo-o-monolito-shopify.md`; texto completo em `source_url`.)*
