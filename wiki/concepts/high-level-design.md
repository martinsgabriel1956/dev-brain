---
type: concept
title: "High Level Design (HLD)"
aliases: ["HLD", "High-Level Design"]
date_created: 2026-05-17
date_updated: 2026-12-01
source_count: 8
tags: [system-design, arquitetura, hld, documentacao]
skill: tech-mentor-system-design
status: stable
---

# High Level Design (HLD)

**TL;DR:** HLD é a primeira camada de documentação arquitetural — responde "o que o sistema faz e como os grandes blocos se conectam" antes de qualquer linha de código. Opera no nível de serviços, integrações e fluxo de dados.

## O Que É

Artefato que alinha engenheiros, PMs e stakeholders técnicos sobre a direção do sistema. Não entra em detalhe de implementação.

## Cinco Perguntas que o HLD Responde

1. Quais são os componentes principais (APIs, bancos, filas, CDNs, serviços externos)?
2. Como eles se comunicam (REST, gRPC, eventos, WebSocket)?
3. Quais tecnologias foram escolhidas por camada e por quê?
4. Quais são as decisões arquiteturais centrais (monolito vs. microsserviços, sync vs. async)?
5. Onde estão os pontos de falha e como são mitigados?

## Quando Usar / Evitar

**Usar:** iniciando projeto/feature de porte médio+, múltiplos times ou serviços envolvidos, aprovação de direção técnica antes de investir em implementação, onboarding.

**Evitar:** feature pequena e isolada, protótipo ou spike de validação, time de uma pessoa com contexto total.

## Relação com LLD

HLD define os blocos. [[wiki/concepts/low-level-design]] define como cada bloco é implementado internamente.

## Em entrevista de system design

Em uma [[wiki/concepts/entrevista-system-design|entrevista de system design]], o desenho do HLD é a última etapa da sessão, não a primeira — vem depois de levantar requisitos, montar plano de capacidade ([[wiki/concepts/estimativas-back-of-envelope]]) e modelar dados/API. O entrevistador avalia se o desenho é coerente com tudo que foi dito antes dele.

## Key Sources

- [[wiki/sources/high-level-design]]
- [[wiki/sources/5-dicas-entrevistas-lousa-branca-system-design]]
- [[wiki/sources/system-design-por-nivel-junior-pleno-senior]] — desenhar o HLD completo de um sistema do zero é atribuído majoritariamente a sênior/sênior-plus; júnior e pleno tipicamente desenham HLD só em contexto de entrevista, não no trabalho real
- [[wiki/sources/anatomia-entrevista-system-design-bigtech]] — HLD é o "vocabulário" da sessão (load balancer, CDN, API gateway, cache, filas, workers, blob store), mas também onde o entrevistador tenta distinguir decoreba de domínio real; citar experiência concreta com uma peça específica é sinal mais forte do que só nomeá-la
- [[wiki/sources/system-design-entrevista-cinema-draw-io]] — exemplo concreto de HLD desenhado ao vivo no draw.io (client → load balancer → web server → MySQL/API seatmap/API pagamentos/Redis), com a lógica não óbvia (consulta ao Redis) explicitada em fala, não só no diagrama
- [[wiki/sources/escalar-para-um-milhao-de-usuarios]] — o HLD construído de forma incremental (um usuário → servidor → banco → cluster+LB → réplicas → cache → CDN → filas/workers → multi-região), guiado por eliminar SPOF/gargalo a cada passo
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-2-o-que-e-arquitetura-de-software]] — contraponto: para Martin, o alto nível não existe "divorciado" dos detalhes; arquitetura e design são um contínuo

## Conceitos Relacionados

[[wiki/concepts/low-level-design]] · [[adr-architecture-decision-record]] · [[wiki/concepts/trd-technical-requirements-document]] · [[wiki/concepts/entrevista-system-design]]
- [[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] — desenhar o HLD cedo demais é o antipadrão central: o desenho é consequência dos requisitos levantados, não substituto deles


## Key sources (adição 2026-10-07)

- [[wiki/sources/desafio-sistema-notificacao-system-design-reprova-senior-ana]] — alto nível (client→server→infra) antes da API.
