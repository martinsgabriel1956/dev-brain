---
type: source
title: "Introducing Domain-Oriented Microservice Architecture: o DOMA da Uber (Adam Gluck)"
aliases: ["doma uber", "domain-oriented microservice architecture", "introducing domain-oriented microservice architecture", "uber microservice architecture 2020"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-de-microsservicos-orientada-a-dominio-uber-doma.md
source_url: "https://www.uber.com/us/en/blog/microservice-architecture/"
author: "Adam Gluck"
date_published: 2020-07-22
date_ingested: 2026-12-09
source_count: 0
tags: [microsservicos, doma, uber, ddd, clean-architecture, api-gateway, blast-radius, arquitetura-de-plugins, protobuf, distributed-monolith, platform-engineering, system-design]
skill: tech-mentor-backend
status: stable
---

# Introducing Domain-Oriented Microservice Architecture: o DOMA da Uber

## TL;DR

Post de 2020 de [[wiki/entities/adam-gluck|Adam Gluck]] no blog de engenharia da [[wiki/entities/uber]]. A Uber saiu de dois monolitos (2012-2013) para [[wiki/concepts/microsservicos]] e ganhou autonomia, mas com ~2.200 serviços críticos e milhares de engenheiros a complexidade explodiu: debug atravessando 50 serviços de 12 times, features exigindo 10 pontos de contato, times mexendo no serviço alheio e [[wiki/concepts/distributed-monolith|monolitos em rede]]. A resposta não foi voltar ao monolito, e sim a [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]]: agrupar serviços em **domínios**, domínios em **camadas** que só dependem das de baixo, um **gateway** como entrada única de cada domínio e **extensões** (de lógica e de dados) para que um time ponha regra no domínio de outro sem tocar no núcleo. Tese central: uma arquitetura de microsserviços é um grande programa distribuído, e os princípios de sempre ([[wiki/concepts/ddd]], [[wiki/concepts/clean-architecture]], interfaces) valem para ela.

## Key Claims

- **Microsserviço = biblioteca com custo de rede.** O que define o estilo é como o código é hospedado, chamado e implantado; o ganho é operacional (deploy e escala independentes), pago em performance e infraestrutura. Por isso é argumento contra adoção prematura. Confiança: alta (enquadramento clássico; ver [[wiki/concepts/falacias-da-computacao-distribuida]]).
- **Por que a Uber saiu do monolito (2012-2013):** risco de disponibilidade (uma regressão derrubava tudo), deploys caros com rollbacks frequentes, fronteiras ruins sob crescimento exponencial, times sem autonomia. Ganhos relatados: confiabilidade, separação de responsabilidades, dono claro, deploy autônomo. → [[wiki/concepts/monolito]]
- **O custo em escala (centenas → milhares de devs):** caixas-pretas que mudam a qualquer momento; investigar uma causa-raiz exigiu ~50 serviços de 12 times; picos de latência em dependências profundas se propagam em cascata; sem ferramentas não há visibilidade ([[wiki/concepts/distributed-tracing]], figura da arquitetura vista no [[wiki/entities/jaeger]]). → [[wiki/concepts/carga-cognitiva]]
- **Ownership se degrada:** times escrevem código e mudam modelos de dados em serviços alheios, fazem deploy pelo dono; surgem "monolitos em rede", serviços que só podem ser implantados juntos. É o [[wiki/concepts/distributed-monolith]] descrito por dentro.
- **Não há volta:** para quem já adotou microsserviços, abandonar não é opção realista; os benefícios operacionais pesam demais. Evidência: opinião do autor. Confiança: média.
- **DOMA em quatro peças:** domínio (coleção de serviços com papel lógico, de 1 a dezenas de serviços, nem sempre igual ao organograma: Uber Maps = 3 domínios, 80 serviços, 3 gateways); layer design; gateway; extensões. Ver [[wiki/concepts/doma-domain-oriented-microservice-architecture]].
- **Layer design = gestão de dependências em escala.** Cinco camadas: infraestrutura, negócio, produto, apresentação, edge. Cada uma só depende das de baixo; quanto mais baixa, mais genérica e maior o [[wiki/concepts/blast-radius]]. Funcionalidade migra para baixo com o tempo (feature vira plataforma). → [[wiki/concepts/design-em-camadas]], [[wiki/concepts/dependency-inversion-principle]]
- **Gateway por domínio, não só na borda.** O conceito de [[wiki/concepts/api-gateway]] aplicado a cada domínio: esconde serviços, tabelas e ETL; expõe só RPC, eventos e consultas. Em termos de OO, é a interface; os serviços são a implementação. → [[wiki/concepts/bounded-context]]
- **Extensões de lógica:** variação de provider/plugin. Exemplo do motorista que fica online: cada time (segurança, compliance) registra uma extensão que devolve um booleano; o endpoint só agrega. Isola núcleo e extensões entre si. → [[wiki/concepts/arquitetura-de-plugins]], [[wiki/concepts/strategy-pattern]]
- **Extensões de dados:** `Any` do [[wiki/concepts/protobuf]] para anexar contexto arbitrário a requests sem inchar o modelo da plataforma, que nunca desserializa o dado. Alternativa mais simples: string JSON, com tipagem mais fraca.
- **Números relatados:** custo de suporte de plataforma caiu "muitas vezes uma ordem de grandeza"; integração de feature de 3 dias para 3 horas (um caso); onboarding de feature 25-50% menor; 2.200 serviços classificados em 70 domínios, ~metade implementados. Evidência: relato da empresa, sem metodologia. Confiança: média.
- **Meia-vida de microsserviço = 1,5 ano.** Metade dos serviços muda a cada 1,5 ano; sem gateway, isso vira "inferno de migração" para os consumidores. Duas grandes reescritas de plataforma aconteceram atrás de gateways, sem migrar centenas de dependentes. → [[wiki/concepts/strangler-fig-pattern]]
- **Conselho por porte:** startup pode adiar microsserviços (os primeiros serviços serão os mais duradouros, porque descrevem o núcleo); médio porte deve pensar em hierarquia, domínios e plataformas agnósticas a produto; grande porte colhe a DOMA inteira. Evoluir é "podar a cerca viva", nunca reescrever tudo. → [[wiki/concepts/monolith-first]], [[wiki/concepts/platform-engineering]]

## Entities

[[wiki/entities/uber]] · [[wiki/entities/adam-gluck]] · [[wiki/entities/jaeger]] · [[wiki/entities/linkedin]]

## Concepts

[[wiki/concepts/doma-domain-oriented-microservice-architecture]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/distributed-monolith]] · [[wiki/concepts/api-gateway]] · [[wiki/concepts/blast-radius]] · [[wiki/concepts/arquitetura-de-plugins]] · [[wiki/concepts/protobuf]] · [[wiki/concepts/ddd]] · [[wiki/concepts/clean-architecture]] · [[wiki/concepts/bounded-context]] · [[wiki/concepts/soa-service-oriented-architecture]] · [[wiki/concepts/distributed-tracing]] · [[wiki/concepts/platform-engineering]] · [[wiki/concepts/carga-cognitiva]] · [[wiki/concepts/onboarding-de-codebase]] · [[wiki/concepts/monolith-first]]

## Cruzamento com a skill

- [skill: tech-mentor-backend] `architecture-foundations.md` define o [[wiki/concepts/distributed-monolith]] por sinais (deploys acoplados, banco compartilhado, chamadas síncronas em cadeia) e manda, ao achar dois ou mais, considerar juntar serviços. A Uber via os mesmos sinais e fez outra coisa: manteve os serviços e pôs fronteira **acima** deles (domínio + gateway). Não contradiz a skill, mas mostra a saída para quem já não pode juntar 2.200 serviços.
- [skill: tech-mentor-backend] A mesma referência põe monolito modular como ponto de partida para "90% dos casos" e microsserviços para "5+ times". A DOMA concorda com a direção (startup adiar) e é, na prática, a regra de ouro do monolito modular ("módulo só pela interface pública") aplicada entre serviços: gateway = interface pública, extensão = ponto de variação explícito.
- [skill: tech-mentor-backend] A skill diferencia API Gateway (borda externa) de service mesh (tráfego interno). O gateway da DOMA é um terceiro uso, interno e por domínio, mais perto de uma fachada ([[wiki/concepts/bounded-context]] com porta única) que de um produto como Kong. Vale não confundir os três.

## Conexão com a wiki

- Contraponto direto a [[wiki/sources/desconstruindo-o-monolito-shopify]]: as duas empresas atacaram o mesmo problema (fronteiras fracas e carga cognitiva) por lados opostos. A Shopify impôs fronteiras sem distribuir ([[wiki/concepts/monolito-modular]]); a Uber, já distribuída, impôs fronteiras sobre os serviços. Nos dois casos a solução é "módulos com interface pública e dono dos dados", não a topologia de deploy.

## Correção na wiki

[[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] registra "50+ microsserviços por equipe" como o problema da Uber. O post não diz isso: diz que **investigar um problema** exigiu passar por cerca de 50 serviços de **12 times**. A ordem de grandeza total era ~2.200 serviços. Nota corrigida em [[wiki/entities/uber]] e na source da Kiper.

## Open Questions

- Os números (ordem de grandeza no custo de suporte, 25-50% no onboarding, 3 dias → 3 horas) não trazem método nem linha de base. O autor promete dados futuros; não verificado se saíram.
- O que aconteceu com a DOMA depois de 2020? `[external, não verificado]` Não há aqui fonte sobre a adoção dos outros ~35 domínios.
- O Superblocks do [[wiki/entities/linkedin]] é citado como inspiração, sem link nem descrição. Candidato a pesquisa.
- Como a regra "camada só depende das de baixo" é **imposta**? O post não diz se há verificação automática (lint de dependências, política no service mesh) ou só convenção. Na Shopify isso foi o centro do problema ([[wiki/entities/wedge-shopify]]).

## Raw Quotes

> "a microservice architecture is really just one, large, distributed program"

*(Fichamento em `raw/arquitetura-de-microsservicos-orientada-a-dominio-uber-doma.md`; texto completo em `source_url`.)*
