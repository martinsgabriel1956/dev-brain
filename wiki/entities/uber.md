---
type: entity
title: "Uber"
aliases: []
date_created: 2026-07-16
date_updated: 2026-12-09
source_count: 6
tags: [empresa, custo-ia, token-economics, caso-real, microsservicos, doma]
skill: tech-mentor-ai
status: stub
---

# Uber

Empresa de mobilidade citada como caso concreto de estouro de orçamento de IA: segundo declaração do presidente/CFO da empresa, o gasto com IA "já está ficando difícil de justificar" — a empresa esgotou em abril todo o orçamento anual reservado para inteligência artificial, aparentemente por não ter limitado o consumo de tokens (ver [[wiki/concepts/token-maxing]]).

O caso ilustra o [[wiki/concepts/paradoxo-de-jevons]] em escala corporativa: mesmo com custo por token em queda, o volume de consumo cresce rápido o bastante para estourar orçamentos planejados com a lógica antiga.

## Uso como Exemplo de Ausência de FinOps

[[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] cita novamente o caso Uber, desta vez como exemplo central de recomendação prática: a empresa teria estourado o orçamento anual de IA no primeiro trimestre de 2026 provavelmente por não ter ferramentas para monitorar o limite de consumo por dev — ver [[wiki/concepts/finops-para-ia]]. A mesma fonte cita orçamentos de engenharia de 2026 estourando também na Microsoft e na Meta, sem detalhar números.

## Origem do modelo trimodal

O modelo de [[wiki/entities/gergely-orosz]] nasceu da distância entre os benchmarks públicos e o que a Uber oferecia em Amsterdã, onde fica a sede europeia ([[wiki/sources/trimodal-compensacao-tech]]; comentado em [[wiki/sources/aula-bonus-artigo-salarios-invisiveis-galego]]).

## Arquitetura: de dois monolitos a 2.200 microsserviços e à DOMA

Segundo [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] (2020), a Uber tinha basicamente dois monolitos em 2012-2013 e migrou para [[wiki/concepts/microsservicos]] por risco de disponibilidade, deploys caros e falta de autonomia dos times. Com ~2.200 serviços críticos e milhares de engenheiros, a complexidade cresceu (debug por ~50 serviços de 12 times, [[wiki/concepts/distributed-monolith|monolitos em rede]]). A resposta foi a [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]]: 70 domínios em cinco camadas, gateway por domínio e extensões. Autor: [[wiki/entities/adam-gluck]]. O grafo de serviços de 2018 foi mostrado no [[wiki/entities/jaeger]], `[external]` ferramenta de tracing nascida na própria Uber.

## Key Sources

- [[wiki/sources/custo-real-ia-tokens-produtividade-demissoes]]
- [[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] — reforça o caso como exemplo motivador de FinOps para IA
- [[wiki/sources/big-techs-salarios-vagas-processo-de-aplicacao]] — Big Tech adjacente à FANG

## Key sources (adição 2026-10-06)

- [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] — DOMA citada de passagem; o "50+ microsserviços por equipe" é impreciso (a fonte primária fala em ~50 serviços de 12 times para investigar um problema).
- [[wiki/sources/aula-bonus-artigo-salarios-invisiveis-galego]] — Uber em Amsterdã como ponto de partida do modelo trimodal

## Uber como Big Tech adjacente

Em [[wiki/sources/big-techs-salarios-vagas-processo-de-aplicacao]], listada entre as [[wiki/concepts/big-tech|Big Techs]] fora da FANG; conhecidos do autor "gostam bastante" de trabalhar lá.

## Key sources (adição 2026-12-09)

- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — DOMA, fonte primária da arquitetura de microsserviços da Uber
