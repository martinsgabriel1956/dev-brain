---
type: concept
title: "O objeto Math do JavaScript"
aliases: ["Math", "Math.random", "Math.floor", "Math.ceil", "Math.round", "Math.max", "Math.min", "Math.abs", "Math.PI", "Math.sqrt", "Math.cbrt"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [javascript, math, math-random, arredondamento, built-in-objects]
skill: lang-dynamic
status: stub
---

# O objeto Math do JavaScript

## TL;DR

`Math` é um objeto comum com constantes e funções matemáticas; não é construtor (`new Math()` lança `TypeError`) e tudo é chamado direto: `Math.floor(x)`.

## O essencial

| Grupo | Membros | Detalhe que pega |
|---|---|---|
| Constantes | `PI`, `E`, `LN2`, `SQRT2` | |
| Valor | `abs`, `sign` | |
| Arredondamento | `ceil` (↑), `floor` (↓), `round` (,5 para +∞), `trunc` (corta) | `Math.round(-10.5)` é -10; `floor` e `trunc` diferem nos negativos |
| Raízes e potência | `sqrt`, `cbrt`, `pow`, `hypot` | `**` faz o papel de `pow` desde o ES2016 |
| Extremos | `max`, `min` | sem argumentos: -Infinity / Infinity; não numérico: NaN |
| Aleatório | `random()` em [0, 1) | inclui 0; não serve para segredo (`crypto.getRandomValues`) |
| Trigonometria e log | `sin`, `cos`, `atan2`, `log`, `log10` | radianos |

Receitas:

```javascript
Math.floor(Math.random() * n);            // inteiro de 0 a n-1
Math.floor(Math.random() * (max - min + 1)) + min;  // inteiro de min a max
Math.max.apply(Math, arr);                // ES5
Math.max(...arr);                         // ES2015
```

Com arrays muito grandes, `apply` e spread estouram o limite de argumentos; aí, `arr.reduce((a, b) => Math.max(a, b))` `[external]`. Para dinheiro, trabalhar em centavos inteiros: o problema é o ponto flutuante (IEEE 754), não o `Math` `[external]`.

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-math]]: "ele é um objeto mesmo, não é uma função"; `PI` para canvas, `abs` num contador regressivo, `ceil`/`floor`/`round` com 10.2, 10.9 e 10.5, `sqrt` e `cbrt`, `max`/`min` e o truque do `apply` ([[wiki/concepts/call-e-apply-javascript]]), e `random` multiplicado e arredondado. A aula diz que `random` é "sempre maior que zero" (pode ser 0) e que `Math.ceil(Math.random() * 3)` dá 1 a 3 (dá 0 se `random()` for exatamente 0).

## Key sources

- [[wiki/sources/javascript-ninja-objeto-math]]: JavaScript Ninja, semana 31, vídeo 06: tour do Math; max.apply; random
