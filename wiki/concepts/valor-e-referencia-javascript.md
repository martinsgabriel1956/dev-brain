---
type: concept
title: "Valor e referência em JavaScript"
aliases: ["passagem por referência", "manipulado por referência", "call by sharing", "cópia de objeto", "referência de objeto", "cópia rasa", "shallow copy", "deep copy", "structuredClone"]
date_created: 2026-11-27
date_updated: 2026-12-04
source_count: 12
tags: [javascript, objetos, referencia, mutabilidade, copia, igualdade]
skill: lang-dynamic
status: stub
---

# Valor e referência em JavaScript

Primitivos (`string`, `number`, `boolean`...) são valores imutáveis. Objetos (inclusive arrays e funções) são acessados por referência: a variável aponta para o objeto, e atribuir copia o ponteiro, não o objeto ([[wiki/concepts/tipos-primitivos-javascript]], [[wiki/concepts/objetos-javascript]]). `[external]` https://developer.mozilla.org/en-US/docs/Glossary/Primitive

```js
var obj  = { prop1: 'prop1', prop2: 'prop2' }
var obj2 = { prop1: 'prop1', prop2: 'prop2' }
obj === obj2          // false: dois objetos na memória
var objCopy = obj
objCopy === obj       // true: a mesma referência
objCopy.prop1 = 'x'
obj.prop1             // 'x'
```

## Consequências

- **Igualdade compara identidade.** `==` e `===` entre objetos só dão `true` se for o mesmo objeto; conteúdo igual não basta ([[wiki/concepts/igualdade-javascript]]).
- **Atribuir não copia.** Para copiar: `{ ...obj }` ou `Object.assign({}, obj)` (rasa: objetos aninhados continuam compartilhados) e `structuredClone(obj)` (profunda) `[external]`.
- **Função recebe a referência por valor** (*call by sharing*). Mutar o parâmetro muda o objeto de fora; reatribuir o parâmetro, não (`o.x = 1; o = {}` deixa o de fora com `x`, verificado no Node 22).
- **`const` não congela.** Trava a variável, não o objeto; para isso, `Object.freeze` (raso) ([[wiki/concepts/imutabilidade]]).

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], "os objetos [...] são mutáveis, eles são manipulados por referência": `obj === obj2` é falso ("dois objetos diferentes criados na memória"); `objCopy = obj` "não tem uma cópia [...] simplesmente tem uma referência do mesmo objeto", e mudar `objCopy.prop1` muda `obj`. A aula não distingue isso de passagem por referência nem mostra como copiar.

Relacionado: [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]] (objeto como argumento é a mesma referência), [[wiki/concepts/pitfalls-de-linguagem]].

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], "o Object.create [...] cria um novo objeto. Não é uma [...] referência para o objeto". Meia verdade: `obj2 !== obj`, mas o protótipo de `obj2` é uma referência a `obj` (verificado), e por isso a mudança no pai aparece no filho. Nada é copiado.

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], `JSON.parse(JSON.stringify(obj))` devolve outro objeto (`=== obj` é falso, verificado). `[external]` Serve de cópia profunda só para dados JSON; `structuredClone` cobre `Date`, `Map` e ciclos ([[wiki/concepts/json]]).

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], `reverse` e `sort` mudam o array e devolvem o mesmo array (`arr.sort() === arr`, verificado). Assim, `const b = a.sort()` não cria cópia: `a` e `b` apontam para o mesmo array ordenado. `[external]` Para ter uma cópia, use `toSorted` ou `[...a].sort()`.

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], `concat` devolve outro array (`c === b` é `false`), mas `[external]` copia só as referências dos itens: `[o].concat([])[0] === o` dá `true` (verificado). Mudar um objeto interno aparece nos dois arrays.

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], `slice()` sem argumento devolve outro array (`x.slice() === x` é `false`), mas `[external]` a cópia é rasa: `[o].slice()[0] === o` dá `true` (verificado).

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], `indexOf` compara por referência: `[{x: 1}].indexOf({x: 1})` dá -1, porque o literal cria outro objeto (verificado).

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], dois `new Object()` comparados dão `false`: "quando você cria novos objetos, ele cria pontos diferentes da memória" ([[wiki/concepts/funcao-construtora-javascript]]).

## No JavaScript Ninja, semana 25, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]], `removeEventListener` com uma função anônima não remove nada: "uma função, ela é um objeto em JavaScript", e cada literal cria outro objeto. Extraída para `handleClick`, a mesma referência vai para o `on` e para o `off`, e a remoção funciona.

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], `arr2 = arr` "não faz uma cópia real", e `arr === arr2` dá true. A cópia sai com `arr.map(item => item)` ou `arr.slice()`. `[external]` As duas são rasas: arrays dentro do array continuam compartilhados (verificado; `structuredClone` copia fundo).

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], a revisão para quem ficou em dúvida: `var b = a` faz das duas variáveis "ponteiros desse objeto"; `b.prop2 = 2` aparece em `a`, e `a === b` é `true`. Dois literais com as mesmas propriedades são objetos diferentes (`false`). A aula liga isso ao [[wiki/concepts/garbage-collection-javascript|garbage collector]]: o objeto fica na memória enquanto houver referência para ele.

## Key sources

- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: objetos manipulados por referência; obj === obj2 falso, objCopy === obj verdadeiro
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: Object.create não copia; o protótipo é uma referência
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: JSON ida e volta como cópia
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: sort devolve o mesmo array, não uma cópia
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: concat é cópia rasa
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice() como cópia rasa
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: indexOf com objetos compara referência
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: new Object() === new Object() é false
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: removeEventListener exige a mesma referência de função
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: arr2 = arr é referência; map e slice copiam (raso)
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: duas variáveis, um objeto; literais iguais são objetos diferentes

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]: primitivos copiam o valor; objetos e arrays guardam "um ponteiro", e `secondPerson = person` copia o ponteiro. A saída do curso é `{...person}`, chamada de "cópia real"; é rasa, como registrado acima. O motivo React dado (mexer no mesmo objeto em dois lugares) é o mais fraco; o principal é que o React compara referências para decidir o render ([[wiki/concepts/shallow-compare]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]
