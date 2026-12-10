---
type: concept
title: "SOLID"
aliases: ["princípios SOLID", "SOLID principles", "solid principles", "princípios de design de classe"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 6
tags: [solid, clean-architecture, design-de-software, uncle-bob]
skill: tech-mentor-backend
status: stub
---

# SOLID

## TL;DR

Os cinco princípios de design de [[wiki/entities/uncle-bob]] para organizar dados e funções em "classes" e ligar essas classes entre si. "Classe" é qualquer agrupamento de dados e funções, em qualquer paradigma. Atuam no nível médio, acima do código e abaixo dos componentes. São três objetivos: tolerar mudança, ser fácil de entender e servir de base para componentes usados em vários sistemas ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]).

| Letra | Princípio | Em uma frase |
|---|---|---|
| S | [[wiki/concepts/single-responsibility-principle]] | uma, e só uma, razão para mudar; ligado à [[wiki/concepts/lei-de-conway]] |
| O | [[wiki/concepts/open-closed-principle]] | mudança é código novo, não código alterado ([[wiki/entities/bertrand-meyer]]) |
| L | [[wiki/concepts/liskov-substitution-principle]] | quem cumpre o mesmo contrato tem que ser substituível (Liskov, 1988) |
| I | [[wiki/concepts/interface-segregation-principle]] | não depender do que não usa; interfaces enxutas |
| D | [[wiki/concepts/dependency-inversion-principle]] | detalhe depende de política, nunca o contrário |

## Tijolos e prédio

Os [[wiki/concepts/paradigmas-de-programacao]] são os tijolos. O SOLID evita a bagunça feita com tijolos bons. Classes bem projetadas ainda podem formar uma bagunça, e por isso *Clean Architecture* segue com princípios de componente e de arquitetura ([[wiki/concepts/clean-architecture]]).

## História

Martin discutiu as ideias na USENET no fim dos anos 1980. O conjunto se estabilizou nos anos 2000, e por volta de 2004 Michael Feathers propôs o acrônimo ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]).

## No nível de serviço `[skill: tech-mentor-backend]`

Os cinco também valem acima da classe. Bounded contexts são SRP de serviço. Plugins e feature flags são OCP. Adapters intercambiáveis (Postgres e InMemory) são LSP. BFF e GraphQL aplicam ISP. O domínio dono das interfaces é DIP.

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11, panorama dos cinco, objetivos e história
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: o S em detalhe, com o exemplo Employee
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13: o O em detalhe, no nível de arquitetura
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-14-liskov-substitution-principle]]: aula 14: o L em detalhe, da herança à interface REST
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-15-interface-segregation-principle]]: aula 15: o I em detalhe, de OPS a S → F → D
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-16-dependency-inversion-principle]]: aula 16: o D em detalhe; fecha o bloco SOLID do curso
