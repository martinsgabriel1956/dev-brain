---
type: entity
title: "Clojure"
aliases: ["clj", "clojurescript", "cljs"]
date_created: 2026-05-31
date_updated: 2026-12-10
source_count: 5
tags: [clojure, lisp, jvm, programacao-funcional, imutabilidade]
skill: tech-mentor-backend
status: draft
---

# Clojure

## TL;DR

Dialeto Lisp funcional rodando na JVM, criado por [[rich-hickey]] em 2007. [[wiki/concepts/imutabilidade]] por default em todas as estruturas de dados. Acesso ao ecossistema Java completo. Linguagem principal do [[nubank]].

## Características

- **Imutabilidade nativa** — todas as estruturas de dados são persistentes (imutáveis)
- **JVM** — acesso ao ecossistema Java maduro sem reinventar a roda
- **REPL-driven development** — desenvolvimento interativo
- **Homoiconicidade** — código é dado (Lisp)
- **Concorrência** — atoms, refs, agents para gerenciar estado mutável quando necessário

## Por que o Nubank Escolheu

1. [[wiki/concepts/programacao-funcional|Programação funcional]] nativa — elimina [[complexidade-acidental]]
2. **Ecossistema JVM** — bibliotecas Java maduras disponíveis imediatamente
3. **[[wiki/concepts/imutabilidade]]** por default — alinha com princípios do [[wiki/concepts/event-sourcing]]
4. Criado pelo mesmo autor do [[datomic]] ([[rich-hickey]]) — integração natural

## Ecossistema JVM como Vantagem

> *"Having to roll all of your own libraries to do basic things would have been an unbelievable detour from our core mission."* — Nubank Engineer

A JVM oferece bibliotecas para criptografia, networking, serialização, logging e muito mais — tudo battle-tested e maduro.

## Requisito raro em vagas

Na contagem de [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]], Clojure aparece só na vaga do [[wiki/entities/nubank]] ("nenhuma outra empresa vai pedir"), mas entra com prioridade alta para quem mira o Nubank; Java, pela interoperabilidade, conta nas duas vagas de fintech da demo.

## Exemplo do cap. 6 de *Clean Architecture*

No curso de [[wiki/entities/otavio-lemos]], Clojure é a linguagem funcional do exemplo de Martin: `(println (take 25 (map (fn [x] (* x x)) (range))))` imprime os quadrados dos 25 primeiros inteiros sem variável que mude. Os átomos aparecem como forma de proteger a parte mutável ([[wiki/concepts/segregacao-de-mutabilidade]]). `[external]` Átomo é atualização atômica de uma referência; a STM da linguagem são as `ref` com `dosync` ([clojure.org/reference/atoms](https://clojure.org/reference/atoms), [clojure.org/reference/refs](https://clojure.org/reference/refs)) ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]).

## Key Sources

- [[wiki/sources/nubank-clojure-datomic-event-sourcing]]
- [[wiki/sources/nubank-arquitetura-escala-122-milhoes-clientes]] — reforço da tese de imutabilidade (dados que não mudam eliminam classes inteiras de bugs em sistemas concorrentes), sem detalhe técnico novo sobre a linguagem em si
- [[wiki/sources/design-by-contract-video]] — Clojure citada como linguagem com suporte nativo a pré/pós-condições (exemplo `deposito`)
- [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]] — Clojure como requisito exclusivo do Nubank numa amostra de vagas
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: o exemplo dos quadrados do cap. 6; átomos como proteção da parte mutável
