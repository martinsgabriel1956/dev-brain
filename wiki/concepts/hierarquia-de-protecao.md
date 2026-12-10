---
type: concept
title: "Hierarquia de Proteção"
aliases: ["hierarquia de proteção", "hierarchy of protection", "controle direcional", "directional control", "setas apontam para o que se protege"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [clean-architecture, open-closed, dependency-inversion, componentes, uncle-bob]
skill: tech-mentor-backend
status: stub
---

# Hierarquia de Proteção

## TL;DR

É o arranjo de componentes em que as dependências apontam para o que se quer proteger de mudança. Se A deve ser protegido de mudanças em B, B depende de A. As regras de negócio (Interactor) ficam no topo e são as mais protegidas. Os detalhes de apresentação (Views) ficam na base e são os menos protegidos. É como o [[wiki/concepts/open-closed-principle|OCP]] funciona no nível de arquitetura, no cap. 8 de *Clean Architecture* ([[wiki/entities/uncle-bob]]; [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]).

## O exemplo do relatório financeiro

Os componentes são Controller, Interactor, Database e os pares Presenter/View para tela e impressão.

| Componente | Nível | Protegido de |
|---|---|---|
| Interactor (regras de negócio) | mais alto | tudo o mais |
| Controller | médio | Presenters e Views |
| Presenters | abaixo do Controller | Views |
| Views | mais baixo | nada |
| Database | baixo, plugin do Interactor | nada |

Cada fronteira é cruzada num só sentido. Periferia é relativa: o Controller é periférico ao Interactor, mas central para Presenters e Views.

## Como as setas viram

Quando o fluxo de controle iria do alto para o baixo nível (caso de uso → banco), uma interface do lado de quem é protegido inverte a dependência de código-fonte ([[wiki/concepts/dependency-inversion-principle]]). No exemplo, `FinancialDataGateway` fica no Interactor e o `FinancialDataMapper`, no componente Database, a implementa. É a mesma ideia da [[wiki/concepts/arquitetura-de-plugins]].

## Nível

"Nível" aqui é distância da política, não do hardware ([[wiki/concepts/alto-nivel-vs-baixo-nivel]] trata do outro sentido). `[external]` No cap. 19 do livro, nível é a distância das entradas e saídas do sistema.

## Relacionado

- [[wiki/concepts/clean-architecture]]: a regra de dependência é a forma geral desta hierarquia
- [[wiki/concepts/single-responsibility-principle]]: decide o que separar antes de ordenar

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-13-open-closed-principle]]: aula 13, o relatório financeiro web e impresso
