---
type: concept
title: "DOMA (Domain-Oriented Microservice Architecture)"
aliases: ["doma", "domain-oriented microservice architecture", "microsserviços orientados a domínio", "arquitetura de microsserviços orientada a domínio"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 1
tags: [microsservicos, ddd, api-gateway, layer-design, extensoes, blast-radius, uber, arquitetura]
skill: tech-mentor-backend
status: draft
---

# DOMA (Domain-Oriented Microservice Architecture)

Forma de organizar uma arquitetura de [[wiki/concepts/microsservicos]] já grande, proposta pela [[wiki/entities/uber]] em 2020 ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]). Parte de uma premissa: se um microsserviço é uma biblioteca chamada pela rede, o conjunto é um grande programa distribuído, e os princípios usados para organizar código ([[wiki/concepts/ddd]], [[wiki/concepts/clean-architecture]], [[wiki/concepts/soa-service-oriented-architecture|SOA]], design orientado a interface) servem para organizar serviços. Os próprios autores dizem que a novidade está só em aplicar isso em sistemas e organizações grandes.

## As quatro peças

1. **Domínio:** coleção de um ou mais serviços com um papel lógico (busca no mapa, tarifas, matching). Sem regra de tamanho, e não precisa seguir o organograma. Parente operacional do [[wiki/concepts/bounded-context]].
2. **Layer design:** domínios agrupados em camadas; cada camada só depende das de baixo. Na Uber: infraestrutura → negócio → produto → apresentação → edge. Embaixo fica o genérico, com mais dependentes e maior [[wiki/concepts/blast-radius]]; em cima, o específico de um app. Funcionalidade tende a descer com o tempo (feature vira plataforma). É [[wiki/concepts/design-em-camadas]] aplicado ao grafo de serviços.
3. **Gateway:** ponto único de entrada de cada domínio. Esconde serviços, tabelas e ETL; expõe RPC, eventos e consultas. É o [[wiki/concepts/api-gateway]] levado para dentro, um por domínio, e funciona como interface: o consumidor tem uma dependência, e os serviços por trás podem ser reescritos sem migrar ninguém.
4. **Extensões:** um domínio não deve conter lógica de outro. Quando um time precisa pôr regra ou dado no domínio alheio, usa um ponto de extensão:
   - *de lógica*: padrão provider/plugin com interface definida pelo serviço ([[wiki/concepts/arquitetura-de-plugins]]);
   - *de dados*: payload opaco (`Any` do [[wiki/concepts/protobuf]], ou JSON) que a plataforma guarda ou repassa sem desserializar.

## Por que existe

Em escala, microsserviços sem estrutura degeneram em [[wiki/concepts/distributed-monolith]]: debug atravessando dezenas de serviços e times, features com muitos pontos de contato, ownership diluído. A DOMA ataca a [[wiki/concepts/carga-cognitiva]] reduzindo o número de coisas de que um consumidor depende (de N serviços para um gateway) e isolando o que cada time pode mudar.

Argumento de manutenção: a Uber mediu a meia-vida de um microsserviço em 1,5 ano. Com essa rotatividade, dependência direta em serviço interno é migração garantida; dependência no gateway, não.

## Quando faz sentido

Pelo próprio post: quase nunca em startup (adiar microsserviços é razoável, ver [[wiki/concepts/monolith-first]]); em médio porte, pensar em domínios e plataformas agnósticas a produto, talvez extensões; em grande porte, a DOMA inteira. Mesmo com um serviço por domínio, o raciocínio "orientado a domínio" já vale.

## Relação com o monolito modular

É a mesma ideia do [[wiki/concepts/monolito-modular]] (módulo só pela interface pública, dono exclusivo dos dados) em outra topologia. A Shopify chegou lá sem distribuir ([[wiki/sources/desconstruindo-o-monolito-shopify]]); a Uber, já distribuída, pôs a fronteira acima dos serviços.

## Pontos em aberto

- O post não diz como a regra de camadas é imposta (verificação automática ou convenção).
- Os ganhos são relatados pela empresa, sem método.

## Relacionados

[[wiki/concepts/microsservicos]] · [[wiki/concepts/distributed-monolith]] · [[wiki/concepts/api-gateway]] · [[wiki/concepts/bounded-context]] · [[wiki/concepts/blast-radius]] · [[wiki/concepts/arquitetura-de-plugins]] · [[wiki/concepts/platform-engineering]] · [[wiki/concepts/monolito-modular]]

## Key sources

- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — fonte primária (Uber, 2020)
- [[wiki/sources/arquitetura-limpa-na-pratica]] — cita a DOMA como baseada em DDD e Clean Architecture
- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — menção de passagem (número dos "50 microsserviços" impreciso; ver source primária)
