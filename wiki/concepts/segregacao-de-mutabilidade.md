---
type: concept
title: "Segregação de Mutabilidade"
aliases: ["segregation of mutability", "separar componentes mutáveis e imutáveis", "transactional memory", "software transactional memory", "STM"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [imutabilidade, programacao-funcional, concorrencia, clean-architecture, clojure, uncle-bob]
skill: tech-mentor-backend
status: stub
---

# Segregação de Mutabilidade

## TL;DR

Recomendação de [[wiki/entities/uncle-bob]] (cap. 6 de *Clean Architecture*): dividir o sistema em componentes imutáveis, escritos em estilo funcional, e componentes mutáveis, que ficam o menor possível. A parte mutável é protegida de atualizações concorrentes por transactional memory, um esquema parecido com as transações de um banco relacional. O objetivo é jogar a maior parte do processamento para o lado imutável, onde [[wiki/concepts/race-condition|race conditions]] e [[wiki/concepts/deadlock|deadlocks]] não acontecem ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]).

## Por que separar

A [[wiki/concepts/imutabilidade]] tira os problemas de [[wiki/concepts/concorrencia]] que vêm de variáveis compartilhadas. Só que nenhum sistema útil é todo imutável: alguma coisa guarda o estado (banco, cache, sessão). Separar as duas partes deixa a mutável pequena, explícita e protegida, e o resto do código livre de locks.

## Transactional memory e o exemplo do Clojure

Na aula, o mecanismo é "um esquema parecido com o esquema utilizado em bancos de dados relacionais": transações para manter a consistência. Em [[wiki/entities/clojure]], o exemplo dado são as variáveis do tipo átomo.

`[external]` São dois mecanismos diferentes. `atom` atualiza uma única referência de forma atômica, por compare-and-swap (`swap!`) ([clojure.org/reference/atoms](https://clojure.org/reference/atoms)). A software transactional memory propriamente dita são as `ref` alteradas dentro de `dosync`, que coordenam várias referências numa transação ([clojure.org/reference/refs](https://clojure.org/reference/refs)).

## Em linguagens não funcionais

Sem garantia da linguagem, a regra vira disciplina: buscar "o máximo possível a imutabilidade dentro da arquitetura" e usar os recursos funcionais disponíveis. A imutabilidade não será perfeita, mas a maior parte do sistema fica imutável ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]).

## Relacionado

- [[wiki/concepts/programacao-funcional]]: o estilo dos componentes imutáveis
- [[wiki/concepts/event-sourcing]]: `[external]` o passo seguinte do mesmo capítulo, que guarda transações em vez de estado
- [[wiki/concepts/clean-architecture]]: onde a recomendação aparece
- [[wiki/concepts/paradigmas-de-programacao]]: a funcional como disciplina sobre a atribuição

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10, a ideia descrita sem o nome; átomos do Clojure como exemplo
