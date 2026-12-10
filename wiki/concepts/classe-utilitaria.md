---
type: concept
title: "Classe Utilitária"
aliases: ["utility class", "classe utilitária", "classe de utilidades", "helper class", "TextUtils", "StringUtils"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [oop, static, helper, utility-class, elegant-objects]
skill: tech-mentor-backend
status: stub
---

# Classe Utilitária

Classe que só agrupa métodos estáticos (procedimentos), sem estado nem instâncias: `TextUtils.caps(texto)`, `StringUtils`, `Math`.

## Na wiki

- **Legibilidade vs. módulo misturado.** [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] compara `TextUtils.caps(@title)` com o mesmo método vindo de um [[wiki/concepts/mixin-oop|mixin]] e chamado só como `caps(@title)`. [[wiki/entities/yegor-bugayenko]] rejeita os dois em nome da OOP, mas acha a classe utilitária mais legível: o nome da classe diz de onde o método vem.
- **Por que Yegor rejeita.** Põe na mesma família de getters, DTOs e anotações: tudo que tira comportamento do objeto e o deixa em lugar que o objeto não vê ([[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]]). A alternativa OOP que ele defende é um objeto por operação, compondo como [[wiki/concepts/decorator-pattern|decoradores]].
- **Testabilidade.** [[wiki/concepts/metodo-estatico-e-testabilidade]] traz outra objeção: chamada estática direta não tem ponto de substituição para mock.

## Key sources

- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]]
