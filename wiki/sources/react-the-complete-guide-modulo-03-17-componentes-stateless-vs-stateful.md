---
type: source
title: "Componentes stateless vs stateful (React: The Complete Guide, módulo 03, aula 17)"
aliases: ["Max React módulo 03 aula 17", "base-syntax-16-stateless-vs-stateful-components", "smart e dumb components", "container e presentational"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, state, stateful, stateless, container, presentational, smart-dumb, arquitetura, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-17-componentes-stateless-vs-stateful.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Componentes stateless vs stateful (React: The Complete Guide, módulo 03, aula 17)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]), regravada para a era dos Hooks. Independente de classe ou função, o que separa os componentes é gerenciar state ou não:

- **Stateful** = "inteligente" = **container**: gerencia state (com `this.state` ou `useState`). Poucos, conforme o tamanho do app.
- **Stateless** = "burro" = **de apresentação**: só recebe dados e os exibe de forma estruturada, como o `Person`. O máximo possível.

**Por quê:** fluxo de dados claro, lógica principal em poucos lugares, fácil saber onde mudar. Com state em todo lugar, "código espaguete, em que todo mundo está fazendo tudo".

## Key Claims

- "Um componente stateful é um componente que gerencia state, não importa se está usando o hook useState ou uma abordagem baseada em classe."
- "É uma boa prática usar o máximo possível desses componentes stateless, burros, de apresentação na sua aplicação."
- "Se todo componente no seu app gerencia seu próprio state, você rapidamente acaba com código espaguete."
- "Você tem um fluxo de dados claro, e fica muito claro onde fica sua lógica principal."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].

## Concepts

- [[wiki/concepts/container-presenter]]
- [[wiki/concepts/levantamento-de-estado]]
- [[wiki/concepts/code-espaguete]]
- [[wiki/concepts/componente-de-classe-react]]
- [[wiki/concepts/modelo-mental-de-fluxo-de-dados]]

## Precisões e tensões com a wiki

- **O autor do padrão o relativizou.** Dan Abramov, que popularizou "smart and dumb components" (2015), acrescentou em 2019 que não recomenda mais dividir componentes assim, porque Hooks permitem extrair a lógica sem a divisão artificial `[external]` (https://medium.com/@dan_abramov/smart-and-dumb-components-7ca2f9a7c7d0). Confiança alta.
- **O que sobrevive:** colocar o state o mais perto possível de quem usa e subi-lo só quando é compartilhado (colocation). O container/presenter segue útil para testabilidade, com a lógica muitas vezes num custom hook ou em TanStack Query `[skill: tech-mentor-frontend]` (`react-core.md`, Container/Presenter e Colocation) ([[wiki/concepts/container-presenter]], [[wiki/concepts/custom-hooks]]).
- **"Stateless" aqui é de componente**, não o stateless de servidor da wiki ([[wiki/concepts/stateless]]): um componente stateless só não guarda state próprio.
- **Ordem:** o arquivo VTT é o `16`, mas a aula vem depois da de `useState` (ela cita o hook como já visto); nesta wiki é a 17.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-18-passando-referencias-de-metodos]]
