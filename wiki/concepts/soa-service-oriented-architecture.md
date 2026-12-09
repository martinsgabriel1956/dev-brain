---
type: concept
title: "SOA (Service Oriented Architecture)"
aliases: ["SOA", "arquitetura orientada a serviços", "Service Oriented Architecture"]
date_created: 2026-10-02
date_updated: 2026-12-09
source_count: 3
tags: [soa, arquitetura, servicos, esb, historia]
skill: tech-mentor-system-design
status: stub
---

# SOA (Service Oriented Architecture)

Estilo de [[wiki/concepts/arquitetura-distribuida]] baseado em serviços reutilizáveis expostos pela rede, tipicamente com [[wiki/concepts/esb-enterprise-service-bus]] e [[wiki/concepts/soap]]. Segundo [[wiki/sources/arquitetura-distribuida-introducao-historico-desafios-bernardo-lobato]], consolidou-se em meados dos anos 2000 ('levanta a mão quem já passou raiva com isso'), antes da explosão dos [[wiki/concepts/microsservicos]] nos anos 2010. Contexto histórico detalhado em [[wiki/sources/microsservicos-historia-soa-esb-bernardo-lobato]].

## Microsserviços como extensão da SOA

A Uber define microsserviços como extensão da SOA, com escopo mais estreito que os serviços grandes dos anos 2000, e cita SOA entre as bases da [[wiki/concepts/doma-domain-oriented-microservice-architecture|DOMA]] ([[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]]).

## Key sources

- [[wiki/sources/arquitetura-distribuida-introducao-historico-desafios-bernardo-lobato]] — introdução da série de arquiteturas distribuídas de [[wiki/entities/bernardo-lobato]]
- [[wiki/sources/desconstruindo-o-monolito-shopify]] — monolito → monolito modular → SOA como escala evolutiva conforme cresce a complexidade (Shopify)
- [[wiki/sources/introduzindo-doma-microsservicos-orientados-a-dominio-uber]] — microsserviços como extensão da SOA; base da DOMA
