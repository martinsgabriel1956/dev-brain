---
type: source
title: "Trabalhando com arrow functions (React: The Complete Guide, módulo 02, aula 03)"
aliases: ["Max React módulo 02 aula 03", "next-gen-javascript-03-working-with-arrow-functions"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, arrow-function, this, retorno-implicito, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-03-arrow-functions.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Trabalhando com arrow functions (React: The Complete Guide, módulo 02, aula 03)

## TL;DR

Aula de 5,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). [[wiki/concepts/arrow-functions|Arrow function]] = lista de argumentos, `=>`, corpo; guardada numa `const`. Mais curta (sem `function`) e, "o grande benefício", resolve problemas do [[wiki/concepts/this-javascript|this]]: dentro dela, `this` "sempre mantém seu contexto".

Demo no [[wiki/entities/jsbin|JSBin]], de `function printMyName(name)` a `const printMyName = (name) => ...`:

1. **Um argumento:** parênteses opcionais (`name => ...`). Só com exatamente um.
2. **Zero argumentos:** `() => ...` obrigatório.
3. **Vários:** `(name, age) => ...`.
4. **Só retorna:** sem chaves e sem `return`: `const multiply = number => number * 2`; `multiply(2)` dá 4.

"Você não tem que lembrar de todas elas agora."

## Key Claims

- "Quando você usa this dentro de uma arrow function, ela sempre mantém seu contexto e não o muda de forma surpreendente em tempo de execução."
- A questão do `this` "se torna importante assim que você adiciona funções a objetos".
- Omitir os parênteses "só vale para exatamente um argumento, porém, não para mais e não para menos".
- Se o corpo só retorna, "você pode omitir as chaves [...] e então você também tem que omitir a palavra-chave return".

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]].

## Concepts

- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/funcoes-javascript]]

## Precisões e tensões com a wiki

- **A arrow não "mantém" o `this`: ela não tem um.** Usa o `this` do escopo onde foi criada (`this` léxico), e `call`, `apply` e `bind` não o mudam ([[wiki/concepts/this-javascript]]). Por isso "funções em objetos" é justamente onde ela atrapalha: um método `obj = { f: () => this.x }` não enxerga `obj`. A aula promete o caso de objetos para depois; ele aparece como campo de classe na aula 06 ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]), onde funciona porque o `this` léxico ali é a instância. Confiança alta.
- **Faltou o objeto literal no retorno implícito:** `() => { id: 1 }` devolve `undefined` (as chaves viram bloco); é `() => ({ id: 1 })` ([[wiki/concepts/arrow-functions]]).
- **Outras diferenças não citadas:** a arrow não tem `arguments` nem `prototype` e não pode ser chamada com `new`; guardada em `const`, não é içada com o corpo ([[wiki/concepts/hoisting-javascript]]). Confiança alta.
- **Concorda com a wiki** (FrontPUSH, JavaScript Ninja) nas formas de sintaxe ([[wiki/concepts/arrow-functions]]).

## Open Questions

- "Aqui só omitimos a palavra-chave return, e a temos omitida": a legenda diz "we have 2 omitted", provavelmente "we have it omitted" ou as chaves; traduzido pelo sentido mais próximo.

## Raw quotes

- "A sintaxe da arrow function é um pouco mais curta do que a sintaxe normal, já que omite a palavra-chave function."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-04-exports-e-imports]]
