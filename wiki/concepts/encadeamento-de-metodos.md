---
type: concept
title: "Encadeamento de métodos (method chaining)"
aliases: ["method chaining", "métodos encadeados", "encadeamento", "chaining", "fluent interface", "interface fluente"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 1
tags: [javascript, encadeamento-de-metodos, fluent-interface, string, arrays, design-patterns]
skill: lang-dynamic
status: stub
---

# Encadeamento de métodos (method chaining)

Chamar um método diretamente sobre o valor que o método anterior devolveu, numa única expressão: `a.f().g().h()`. Funciona sempre que cada chamada devolve um valor que tenha o próximo método. `[external]`

```js
'fernando'.charAt(0).toUpperCase();          // 'F' (string → string)
'Fernando'.split('n').join('z');             // 'Ferzazdo' (string → array → string)
[1, 2, 3, 4].map(n => n * 10).filter(n => n > 15); // [20, 30, 40]
```

## Dois jeitos de existir

- **Retorno de valor novo (imutável):** métodos de string e `map`/`filter`/`slice` de array devolvem um valor novo; o original fica igual. A cadeia é uma sequência de transformações, e o resultado só fica se for atribuído ([[wiki/concepts/imutabilidade]], [[wiki/concepts/programacao-funcional]]).
- **Retorno de `this` (interface fluente):** o método muda o objeto e devolve ele mesmo, como em builders e no jQuery (`$('p').addClass('x').show()`) ([[wiki/concepts/builder-pattern]]).

## Cuidados

- **O tipo muda no meio:** depois de `split` a cadeia é de array; um método de string ali dá `TypeError: ... is not a function` ([[wiki/concepts/metodos-de-array-javascript]], [[wiki/concepts/metodos-de-string-javascript]]).
- **Métodos que devolvem outra coisa quebram a cadeia:** `push` devolve o `length`, `forEach` devolve `undefined`, `sort` muta e devolve o mesmo array.
- **`undefined` no meio:** `''[0].toUpperCase()` lança `TypeError`; o encadeamento opcional (`?.`, ES2020) para a cadeia em vez de quebrar ([[wiki/concepts/null-e-undefined]]).
- **Depuração:** uma cadeia longa vira uma linha só no stack trace; quebrar em várias linhas, uma chamada por linha, ajuda.

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], `fer[0].toUpperCase() + fer.slice(1)` deixa a primeira letra maiúscula, e a aula dá o nome: "pode utilizar métodos encadeados", porque "como foi uma string, charAt é um método. Ele retorna também uma outra [...] string. Então eu posso continuar utilizando o método". Retoma o `split('n').join('z')` de [[wiki/sources/javascript-ninja-objeto-string]]. Antes, a semana 13 já tinha encadeado `map(...).filter(...)` sem dar nome ([[wiki/sources/javascript-ninja-arrays-map-e-filter]]).

## Key sources

- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: JavaScript Ninja, semana 16, vídeo 05: "métodos encadeados" porque o método retorna outra string
