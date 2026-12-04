---
type: concept
title: "Template literals (template strings) em JavaScript"
aliases: ["template string", "template strings", "crase", "interpolação de string", "concatenação de strings"]
date_created: 2026-11-16
date_updated: 2026-12-04
source_count: 9
tags: [javascript, string, es6, template-literals, concatenacao, interpolacao]
skill: lang-dynamic
status: stub
---

# Template literals

String delimitada por crase (`` ` ``), do ES2015 ([[wiki/concepts/ecmascript]]). Aceita interpolação com `${expressão}` e quebra de linha sem `\n`. Substitui a concatenação com `+`. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals

```js
const nome = 'Násser'
const sobrenome = 'Yousef'
nome + sobrenome              // 'NásserYousef' (sem espaço)
nome + ' ' + sobrenome        // 'Násser Yousef'
`${nome} tem o sobrenome ${sobrenome}`
```

- **O que cabe no `${}`:** qualquer expressão (`${a + b}`, `${f()}`, `${ok ? 'sim' : 'não'}`). Comandos como `if` e `for` não cabem.
- **Conversão:** o resultado da expressão vira string; um objeto vira `[object Object]`.
- **Tagged templates:** `` tag`texto ${x}` `` passa as partes para uma função (ex.: `String.raw`, bibliotecas de SQL e CSS-in-JS).
- **Herança:** a interpolação veio do CoffeeScript, entre outros ([[wiki/concepts/transpilador]]). Ver também [[wiki/concepts/string]].

## No FrontPUSH

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], [[wiki/entities/nasser|Násser]] concatena `nome + sobrenome` ("juntou uma na outra", sem espaço), corrige com `' '` e mostra a alternativa do ES6: crase e "dólar entre chaves", onde dá para pôr "o que eu quiser de JavaScript" (na verdade, qualquer expressão).

Em [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]], a saída do loop ainda concatena com `+` (`'fruta ' + frutas[i]`), duas aulas depois de apresentar a template string.

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], `'marca: ' + item` e `item + ' ' + carros[index]` seguem com `+`; com template, `` `${item} ${carros[index]}` ``.

## Literais em geral (JavaScript Ninja)

[[wiki/sources/javascript-ninja-estrutura-lexica]] lista os literais da era ES5 (número, string com aspas simples ou duplas, booleano, objeto, array); o template literal, do ES2015, não aparece ([[wiki/concepts/estrutura-lexica-javascript]]).

## Placeholders no desafio do JavaScript Ninja

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]], os enunciados marcam com nomes "todo em maiúsculo [...] entre colchetes" onde entra um valor: "Olá, meu nome é [NOME] [SOBRENOME]!". O curso, na era ES5, espera concatenação com `+`; com template literal, `` `Olá, meu nome é ${this.nome} ${this.sobrenome}!` ``.

## No JavaScript Ninja, semana 4, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-truthy-e-falsy]], a string vazia é falsy "tanto com aspas simples como com aspas duplas". A template literal vazia (`` `` ``), ausente da aula ES5, também é `''` e também é falsy `[external]`.

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], a aula escapa aspas com `\'` e `\"`. `[external]` A crase dispensa os dois (`` `it's "x"` ``), e ``String.raw`\d` `` evita a barra dupla no `new RegExp` (verificado no Node 22) ([[wiki/concepts/sequencia-de-escape]]).

## Key sources

- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: concatenação com + e template string
- [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]]: FrontPUSH, JavaScript aula 06: concatenação com + no loop
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: concatenação com + no map
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: literais sem template
- [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]]: JavaScript Ninja, semana 3, vídeo 03: [NOME] [SOBRENOME] nos enunciados, resolvidos por concatenação
- [[wiki/sources/javascript-ninja-truthy-e-falsy]]: JavaScript Ninja, semana 4, vídeo 01: string vazia com crase também é falsy
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: alternativa a \' e à barra dupla

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aula 07: `` styled.div`...` `` como **tagged template**: uma chamada de função com o texto entre crases como argumento, "JavaScript normal" e não React ([[wiki/sources/react-the-complete-guide-modulo-05-07-apresentando-styled-components]]).
- Aula 09: `${props => props.alt ? 'red' : 'green'}`: a função interpolada só faz sentido porque a tag (`styled.button`) a recebe; o styled-components a chama com as props ([[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]).
