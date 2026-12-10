---
type: concept
title: "Mixin e Trait (OOP)"
aliases: ["mixin oop", "trait", "traits", "mixins", "módulo ruby include", "include de módulo"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [oop, mixin, trait, ruby, reuso, heranca, encapsulamento, acoplamento]
skill: tech-mentor-backend
status: draft
---

# Mixin e Trait (OOP)

Recurso de linguagem que injeta um conjunto de métodos numa classe sem herança de classe. Em Ruby, é um `module` incorporado com `include` (métodos de instância) ou `extend` (métodos no receptor, que no corpo da classe é a própria classe). Os módulos entram na cadeia de ancestrais, então um método do mixin pode sobrescrever outro e chamar o seguinte com `super`. Não confundir com [[wiki/concepts/mixin-sass]], que só reaproveita blocos de CSS.

## Como compõe

[[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] mostra três módulos (`AbbrMixin`, `CapsMixin`, `PlainMixin`) incluídos numa classe `Book`. Cada `to_s` chama `super` e transforma o resultado: o título cru vira capitalizado e depois abreviado. A ordem do `include` define a cadeia (`Book.ancestors` começa com `[Book, AbbrMixin, CapsMixin, PlainMixin]`, verificado em Ruby).

Armadilha do mesmo post: `extend` no corpo da classe não dá o método às instâncias; o exemplo do autor que chama o método de módulo dentro de um método de instância falha com `NoMethodError` (verificado). `[external]`

## A crítica de Yegor Bugayenko

Para [[wiki/entities/yegor-bugayenko]], mixins não são OOP. O módulo lê atributos privados da classe hospedeira (`@title`) e enxerga tudo nela; ele supõe uma estrutura interna e supõe que alguém vai lembrar dessas suposições quando a classe mudar. Isso viola o [[wiki/concepts/encapsulamento]] e prende o mixin ao interior do objeto ([[wiki/concepts/acoplamento]]). A troca proposta é o [[wiki/concepts/decorator-pattern]]: cada camada só usa a interface da que embrulha ([[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]]).

Leitura cruzada: o mixin é uma forma de herança de implementação, e a wiki já registra o custo disso em [[wiki/concepts/heranca-vs-composicao]].

## Trait vs. mixin (fora do post)

O post trata os dois como uma coisa só. Na definição clássica (Schärli et al., 2003), trait é um conjunto de métodos **sem estado**, cujos conflitos de nome a classe resolve explicitamente, enquanto mixin pode carregar estado e resolve conflitos pela ordem de linearização `[external: https://en.wikipedia.org/wiki/Trait_(computer_programming)]`. A objeção de Yegor (ler atributos privados) pega em cheio o mixin Ruby; um trait que só chama métodos abstratos declarados pela classe a evita em parte. Questão em aberto na fonte.

## Key sources

- [[wiki/sources/traits-e-mixins-nao-sao-oop-yegor-bugayenko]] — mecânica com módulos Ruby e crítica por quebra de encapsulamento
