---
type: concept
title: "Dependency Rule (Regra de Dependência)"
aliases: ["regra de dependência", "the dependency rule", "dependências apontam para dentro"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [clean-architecture, dependency-rule, dependency-inversion, arquitetura, uncle-bob]
skill: tech-mentor-backend
status: draft
---

# Dependency Rule (Regra de Dependência)

A regra que faz a [[wiki/concepts/clean-architecture]] funcionar: **dependências de código-fonte só podem apontar para dentro**, dos círculos de mecanismo (fora) para os de política (dentro) ([[wiki/sources/the-clean-architecture-uncle-bob]]).

## O que a regra proíbe

- **Nomes.** Nenhum nome declarado num círculo externo (função, classe, variável, qualquer entidade nomeada) aparece no código de um círculo interno.
- **Formatos de dados.** Um formato de um círculo externo, sobretudo o gerado por framework (ex.: a *RowStructure* que um framework de banco devolve), não entra num círculo interno. O dado cruza a fronteira na forma mais conveniente para quem está dentro, como estrutura de dados simples (ver [[wiki/concepts/objeto-vs-estrutura-de-dados]]).

## Quando o fluxo de controle vai "para fora"

O controle pode ir do Use Case ao Presenter, que está fora. A chamada não pode ser direta. O Use Case chama uma interface do próprio círculo (*Use Case Output Port*) e o Presenter a implementa: a dependência de código fica oposta ao fluxo de controle. É o [[wiki/concepts/dependency-inversion-principle]] via [[wiki/concepts/polimorfismo]] dinâmico, e é a porta do vocabulário de [[wiki/concepts/ports-adapters]].

## Independe do número de camadas

Os quatro círculos são esquemáticos; pode haver mais. A regra vale sempre, e o nível de abstração cresce para dentro ([[wiki/concepts/alto-nivel-vs-baixo-nivel]]).

## Relações

- Forma inicial no livro: [[wiki/concepts/hierarquia-de-protecao]] (cap. 8), onde as setas apontam para o que se quer proteger.
- Formalização quantitativa: [[wiki/concepts/metricas-de-acoplamento]] (estável deve ser abstrato).
- Mesmo princípio em [[wiki/concepts/hexagonal-architecture]] e [[wiki/concepts/onion-architecture]].

## Key Sources

- [[wiki/sources/the-clean-architecture-uncle-bob]] — enunciado original (2012): nomes e formatos de dados, cruzamento de fronteira via Output Port, quatro círculos como esquema
