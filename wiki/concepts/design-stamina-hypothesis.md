---
type: concept
title: "Design Stamina Hypothesis"
aliases: ["hipótese da estamina do design", "design stamina", "design payoff line"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 1
tags: [martin-fowler, arquitetura, design, tech-debt, refatoracao, monolito, yagni]
skill: tech-mentor-backend
status: stub
---

# Design Stamina Hypothesis

Hipótese de [[wiki/entities/martin-fowler]] (bliki, 2007 `[external]` https://martinfowler.com/bliki/DesignStaminaHypothesis.html): sem design, o time anda rápido no começo, mas a velocidade de entrega cai com o tempo; com bom design, começa um pouco mais devagar e mantém o ritmo. As duas curvas se cruzam na "design payoff line". Antes dela, economizar design compensa; depois, não. Fowler a chama de hipótese porque não há como medir produtividade de forma objetiva.

## Como a Shopify usa

Em [[wiki/sources/desconstruindo-o-monolito-shopify]], é o argumento para não arquitetar cedo demais: no início dá para trocar qualidade de design por tempo de mercado, e o sinal de que chegou a hora de investir em design é a velocidade de entrega começar a cair. Foi o que a [[wiki/entities/shopify]] viu em 2016, e a resposta foi o [[wiki/concepts/monolito-modular]], não microsserviços.

Ressalva da própria fonte: não é licença para abandonar boas práticas, e sim para não gastar meses desenhando um sistema que ainda não se conhece.

## Relacionados

[[wiki/concepts/monolith-first]] · [[wiki/concepts/arquitetura-de-sacrificio]] · [[wiki/concepts/yagni]] · [[wiki/concepts/tech-debt]] · [[wiki/concepts/refatoracao]]

## Key sources

- [[wiki/sources/desconstruindo-o-monolito-shopify]] — citada na conclusão como base para "refatorar o mais tarde possível"
