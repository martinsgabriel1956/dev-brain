---
type: concept
title: "Array-like (JavaScript)"
aliases: ["array-like", "objeto array-like", "array-like object", "Array.from", "métodos genéricos de array", "Array.prototype.forEach.call"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 5
tags: [javascript, arrays, array-like, arguments, dom, call, apply]
skill: lang-dynamic
status: stub
---

# Array-like

Objeto com `length` e propriedades indexadas (`0`, `1`, ...) que não herda de `Array.prototype`. Tem formato de array, mas não os métodos (`forEach`, `map`, `filter`...). Exemplos: o [[wiki/concepts/arguments-javascript|arguments]], `HTMLCollection` e `NodeList` ([[wiki/concepts/htmlcollection-e-nodelist]]), strings, `{ length: 2, 0: 'a', 1: 'b' }` `[external]` ([MDN, objetos array-like](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections#working_with_array-like_objects)).

```js
function f() {
  typeof arguments.forEach              // 'undefined'
  Array.isArray(arguments)              // false
  Array.prototype.reduce.call(arguments, (a, b) => a + b)  // 21 para f(1..6)
  Array.from(arguments)                 // array de verdade (ES2015)
  ;[...arguments]                       // idem, para iteráveis
}
```

Verificado no Node 22.23.

## Por que o empréstimo funciona

Os métodos de `Array.prototype` são **genéricos** pela especificação: leem `this.length` e `this[i]`, sem exigir um array. Por isso `Array.prototype.x.call(arrayLike, ...)` funciona ([[wiki/concepts/call-e-apply-javascript]], [[wiki/concepts/prototipos-javascript]]). Métodos que mudam o tamanho (`push`) também funcionam, mas mexem no objeto.

## Hoje

- `Array.from(x)` (aceita array-like e iterável, com função de mapeamento) ou spread (só iterável).
- Rest parameter (`...args`) no lugar do `arguments`.
- `NodeList` já tem `forEach`; `HTMLCollection`, não.

## No JavaScript Ninja, semana 22 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]], o `apply` aceita "um array, ou um array-like, de argumentos". Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], a aula do tema: o `arguments` "não é um array de verdade; ele é um array-like", "arguments.forEach não é a função", e o mesmo vale para o resultado de `querySelectorAll`; a saída é `Array.prototype.forEach.call(arguments, ...)` e `reduce.call`. A aula não cita `Array.from`, que é ES2015.

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], a NodeList do `childNodes` "não é um array. Lembra que a gente conversou sobre array-like [...]?" Em [[wiki/sources/javascript-ninja-dom-metodos-parte-1]], `querySelectorAll('header')` traz "o array-like [...] que vai ter a propriedade length", usado só para contar os headers depois do `cloneNode`.

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], `Array.prototype.slice.call(divs)` copia a NodeList do `querySelectorAll` para um array novo, "utilizando uma única linha de código". `[external]` Hoje, `Array.from(divs)` ou `[...divs]`.

## Key sources

- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: apply aceita array-like
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: arguments e querySelectorAll como array-like; forEach/reduce emprestados
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: childNodes como array-like
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: querySelectorAll(...).length para contar clones
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: Array.prototype.slice.call(nodeList) como cópia
