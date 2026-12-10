---
type: concept
title: "Lei de Conway"
aliases: ["Conway's law", "lei de conway", "conway", "manobra inversa de Conway", "inverse Conway maneuver"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 2
tags: [lei-de-conway, organizacao, arquitetura-de-software, times, solid]
skill: tech-mentor-backend
status: stub
---

# Lei de Conway

## TL;DR

`[external]` Melvin Conway, 1968: organizações que projetam sistemas produzem desenhos que copiam a própria estrutura de comunicação ([melconway.com](https://www.melconway.com/Home/Committees_Paper.html)). Na aula 11 do curso de [[wiki/entities/otavio-lemos]], ela é a base do [[wiki/concepts/single-responsibility-principle|SRP]]. A estrutura do sistema tende a seguir a das equipes, então cada módulo deve responder a uma equipe só e ter uma única razão para mudar ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]).

## Desenvolve ou usa

A formulação de Conway fala de quem projeta o sistema. `[external]` Martin, no resumo da Parte III de *Clean Architecture*, chama o SRP de "corolário ativo" da lei, mas fala da estrutura social da organização que usa o sistema (de memória, confiança média). Os dois lados importam: os times que programam definem as fronteiras de comunicação, e os atores que pedem mudança definem as razões para mudar.

## Na wiki

A lei já aparece em várias páginas sem ter página própria, como argumento para fronteiras de serviço e de time: [[wiki/concepts/microsservicos]], [[wiki/concepts/cognitive-load]], [[wiki/concepts/platform-engineering]], [[wiki/concepts/contexto-organizacional-para-arquitetura]], [[wiki/concepts/backlog-coupling]], [[wiki/concepts/application-boundary]] e [[wiki/concepts/contexto-na-decisao-arquitetural]].

## Precisão da aula 12

Na aula seguinte ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]), o critério do SRP é o ator que pede a mudança (CFO, COO, CTO), não o time que programa. A aula fala em "código que responde a diferentes times", mas os times são as áreas de negócio. A lei de Conway explica por que essas fronteiras aparecem no código; o SRP manda respeitá-las.

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11, a lei de Conway como base do SRP
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: o ator como critério do SRP, não o time de desenvolvimento
