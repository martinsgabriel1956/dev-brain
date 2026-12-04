---
type: concept
title: "Pitfalls de Linguagem"
aliases: ["language pitfalls", "armadilhas de linguagem", "gotchas", "bad parts"]
date_created: 2026-04-22
date_updated: 2026-12-04
source_count: 30
tags: [javascript, typescript, linguagem, qualidade, anti-pattern]
skill: tech-mentor-leadership
status: stable
---

# Pitfalls de Linguagem

Funcionalidades que existem em uma linguagem mas que **não deveriam ser usadas** — seja por comportamento inesperado, risco de bug ou decisões de design que envelheceram mal.

## Por que importam

O argumento de "aprenda 100% de uma linguagem antes de programar" tem um problema: nem tudo que existe numa linguagem é bom. Saber *o que não usar* é parte do aprendizado.

## Exemplos em JavaScript

**`var` — escopo de função, não de bloco**
```javascript
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 0); // imprime 3, 3, 3 — não 0, 1, 2
}
// Solução: usar let (escopo de bloco)
```

**Coerção implícita**
```javascript
[] + [] // ""
[] + {} // "[object Object]"
{} + [] // 0
"5" - 3 // 2 (coerção numérica)
"5" + 3 // "53" (coerção de string)
```

**`with` statement** — cria escopo dinâmico, impossível de otimizar, proibido em strict mode.

**`==` vs `===`** — coerção de tipo em `==` produz resultados contraintuitivos. Exemplo: `null == undefined` → `true` (coerção), mas `null === undefined` → `false` (comparação estrita, sem conversão).

**`typeof null === "object"`** — bug histórico da linguagem, mantido por compatibilidade retroativa. Internamente tudo em JS deriva de `Object`, então `typeof` erra nesse caso. `Object.prototype.toString.call(null)` (→ `"[object Null]"`) é uma forma mais precisa de checar tipo, historicamente usada em bibliotecas como Underscore. Ver [[wiki/concepts/tipos-primitivos-javascript]] para os 8 tipos primitivos e a comparação completa `typeof` vs. `Object.prototype.toString.call()`.

**Parâmetro default vs. `||` fallback — pitfall sutil.** `function bar(a = [1,2,3])` só usa o default quando `a` é `undefined` — `bar(null)` retorna `null`. Já `a = a || [1,2,3]` substitui *qualquer* valor falsy (incluindo `0` e `null`), não só `undefined`. Confundir os dois mecanismos é fonte comum de bugs silenciosos.

## O padrão geral

Toda linguagem com história longa acumula features que:
- Foram adicionadas antes de boas práticas serem estabelecidas
- Existem por backward compatibility
- Causam bugs difíceis de rastrear em escala

Conhecer os pitfalls permite usar a linguagem com as partes boas e evitar as armadilhas.

## Referência

*JavaScript: The Good Parts* (Douglas Crockford) — livro inteiro dedicado a separar o que usar do que evitar em JS.

## Ver também

- [[wiki/concepts/principio-da-inversao]] — hábito ruim nº 4: aprender 100% antes de praticar
- [[wiki/concepts/tutorial-hell]] — armadilha de consumir sem construir

## `++`, `--` e espaços (JavaScript Ninja, aula 02)

Em [[wiki/sources/javascript-ninja-operadores-aritmeticos]], dois pontos que a aula trata como simples têm armadilha. `++`/`--` mudam de valor conforme a posição (`y = x++` × `y = ++x`) e convertem string para número, ao contrário de `+=` ([[wiki/concepts/incremento-e-decremento]]). E espaço "não tem diferença nenhuma" só entre tokens: `a+++b` vira `a++ + b`, e `return` seguido de quebra de linha devolve `undefined` pela inserção automática de ponto e vírgula. `[external]`

## Comparações (JavaScript Ninja, aula 03)

Em [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]], `==` converte tipos e a aula manda usar `===`. As armadilhas que ficam de fora são as dos relacionais, que não têm versão estrita: `'10' < '9'` é true (comparação de texto), `null >= 0` é true com `null == 0` false, e tudo com `NaN` dá false ([[wiki/concepts/operadores-relacionais-javascript]]). `[external]`

## Ponto e vírgula (JavaScript Ninja, aula 04)

Em [[wiki/sources/javascript-ninja-funcoes]], o ponto e vírgula vai "sempre" no fim de cada instrução. A ASI torna isso opcional na maioria dos casos; as armadilhas são linha começando com `(`, `[` ou crase (cola na anterior) e `return` seguido de quebra de linha. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#automatic_semicolon_insertion

## `!x === 3` (JavaScript Ninja, semana 2, vídeo 01)

Em [[wiki/sources/javascript-ninja-operadores-logicos]], "not X é igual a 3" dá falso. Escrito como `!x === 3`, o `!` vem primeiro (`false === 3`) e o resultado bate por coincidência; negar a comparação é `!(x === 3)` ou `x !== 3`. Outro: `&&`/`||` devolvem operando, não booleano ([[wiki/concepts/operadores-logicos-javascript]]).

## `+` concatena, `-` converte (JavaScript Ninja, semana 2, vídeo 02)

Em [[wiki/sources/javascript-ninja-operadores-unarios]], string com número no `+` "não soma, ele concatena". Mas só o `+`: `'3' - 1` é `2`, `1 + 2 + '3'` é `'33'`, `'1' + 2 + 3` é `'123'`. Para somar, `+'3' + 3`. Sintaxe: `a+++b` é `(a++) + b` ([[wiki/concepts/operadores-unarios-javascript]]).

## Case sensitive (JavaScript Ninja, semana 2, vídeo 03)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], `animal` × `Animal` × `ANIMAL` são nomes diferentes, e o errado dá "não está definido" (`ReferenceError`). A aula anuncia "como separar uma instrução de outra", mas não trata da ASI, que está na seção de ponto e vírgula acima ([[wiki/concepts/estrutura-lexica-javascript]]).

## `if` sem chaves e `if (x = 2)` (JavaScript Ninja, semana 2, vídeo 04)

Em [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]], o `if` sempre vem com chaves e `===`. As duas armadilhas que isso evita: sem chaves, só a primeira instrução fica no `if` (o *goto fail* da Apple, 2014); `if (x = 2)` atribui e sempre entra. `[external]` https://www.imperialviolet.org/2014/02/22/applebug.html

## No JavaScript Ninja, semana 8, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], "eu preciso sempre colocar o ponto e vírgula no final" de `return function (y) { ... };`. `[external]` Sem o `;` funciona igual, pela ASI (verificado). A armadilha é a quebra de linha logo depois do `return`: a função devolve `undefined` (verificado no Node 22).

## No JavaScript Ninja, semana 8, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], dois tropeços. Um `;` dentro do objeto literal dá `SyntaxError: Unexpected token ';'` (verificado). E passar a função "sem invocar" é obrigatório: `showFunction(fn())` entrega o retorno e quebra em `TypeError: fn is not a function` (verificado). `[external]`

## No JavaScript Ninja, semana 10, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-wrapper-objects]], `new String`, `new Number` e `new Boolean` aparecem como algo que "não é o que você vai utilizar muito". As razões concretas: `typeof` dá `'object'`, `===` com o primitivo falha e `new Boolean(false)` é truthy (verificados). ESLint tem `no-new-wrappers` `[external]` ([[wiki/concepts/wrapper-objects-javascript]]).

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]]: `typeof null === 'object'`, `typeof [] === 'object'`, `typeof NaN === 'number'` (por isso uma guarda de tipo deixa `NaN` passar) e `{} + []` dando `'[object Object]'`. Todos verificados ([[wiki/concepts/typeof-javascript]]).

## No JavaScript Ninja, semana 11, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-lacos-loops]], o [[wiki/concepts/for-in-javascript|for...in]] aparece sem o aviso principal: ele percorre também as chaves herdadas e, em array, devolve índices como string. `in` também vê o protótipo (`'toString' in car` é `true`). Tudo verificado.

## No JavaScript Ninja, semana 11, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-saltos]], dois furos fora da aula (verificados): `continue` antes do incremento num `while` é loop infinito, e `break` dentro de `forEach` é `SyntaxError`. Ver [[wiki/concepts/break-e-continue-javascript|break e continue]].

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], dois objetos iguais não são `===`, e `objCopy = obj` não copia: mudar um muda o outro ([[wiki/concepts/valor-e-referencia-javascript]]). `Object.create()` sem argumento é `TypeError`.

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], `for...in` lista as propriedades herdadas, e o filtro `obj.hasOwnProperty(prop)` quebra em `Object.create(null)` (`TypeError`, verificado) `[external]`; `Object.hasOwn` evita. Mudar o pai muda o que todos os filhos leem.

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], três surpresas: `arr[12] = 12` cria buracos (que `forEach` pula), `push` devolve o `length` e não o array, e `JSON.stringify` descarta `undefined`, funções e herdadas sem avisar (verificado).

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], duas armadilhas do `sort`. Primeiro, ele muda o original e devolve o mesmo array. Segundo, sem comparador ele não é alfabético nem numérico: `[10, 9, 1, 100].sort()` dá `[1, 10, 100, 9]`, e `'Zebra'` vem antes de `'banana'` (verificado).

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], duas surpresas que a aula não mostra. `concat` espalha um nível dos arrays passados (dez itens, não seis, com `[1..5].concat([6,7,8,9])`), mas não os seguintes. E o `toString` do array apaga `null` e `undefined` e achata subarrays no texto: `String([1,[2,[3]],null,undefined])` dá `'1,2,3,,'` (verificado).

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], dois nomes que diferem por uma letra e fazem o oposto (`slice` copia, `splice` muta). `[external]` Dentro do `splice`, `splice(1)` remove até o fim, mas `splice(1, undefined)` não remove nada; `splice` devolve sempre um array, mesmo com um item removido (verificado).

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], a aula mostra os logs certos do `every(i => i < 5)` (1 a 5), mas explica que "ele já achou o 6, o 7". `[external]` `every` para no primeiro false e `some` no primeiro true, então efeitos dentro do callback não rodam para os itens seguintes (verificado). E `[].every(...)` é sempre `true`.

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], a aula diz que "o map vai receber o retorno do filter", o contrário do que acontece (a cadeia roda da esquerda para a direita). `[external]` `['1', '2', '3'].map(parseInt)` dá `[1, NaN, NaN]`, e `map(i => { i + 1 })` dá só `undefined` (verificado).

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], o valor inicial é apresentado como opcional. `[external]` Sem ele, `[].reduce(fn)` lança `TypeError`, `[7].reduce(fn)` nem chama o callback e, com objetos, o primeiro acumulado é o próprio objeto (`'[object Object]3'`) (verificado).

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: `typeof []` é `'object'`; `indexOf` devolve 0 (falsy) quando acha no primeiro índice; `indexOf(NaN)` nunca acha. `[external]` Use `Array.isArray`, `> -1` ou `includes` (verificado).

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], o ponto e vírgula deixa de ser "sempre": com a ASI, basta não começar linha com `(` ou `[` ([[wiki/concepts/insercao-automatica-de-ponto-e-virgula]]). A aula não cita a armadilha do `return` com o valor na linha de baixo, que devolve `undefined` (conferido).

## Key Sources

- [[wiki/sources/principio-da-inversao-programador]]
- [[wiki/sources/8-tipos-de-javascript]]
- [[wiki/sources/javascript-ninja-operadores-aritmeticos]]: JavaScript Ninja, aula 02: pré × pós-incremento; espaço e ASI
- [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]]: JavaScript Ninja, aula 03: == converte; relacionais sem versão estrita
- [[wiki/sources/javascript-ninja-funcoes]]: JavaScript Ninja, aula 04: ponto e vírgula "sempre" e a ASI
- [[wiki/sources/javascript-ninja-operadores-logicos]]: JavaScript Ninja, semana 2, vídeo 01: precedência do ! sobre ===
- [[wiki/sources/javascript-ninja-operadores-unarios]]: JavaScript Ninja, semana 2, vídeo 02: + concatena, - converte
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: case sensitive; ASI só anunciada
- [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]]: JavaScript Ninja, semana 2, vídeo 04: chaves e === no if
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: ponto e vírgula depois de return function; quebra de linha após return
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: ; no objeto literal; fn × fn() como argumento
- [[wiki/sources/javascript-ninja-wrapper-objects]]: JavaScript Ninja, semana 10, vídeo 01: new String/Number/Boolean como armadilha
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: typeof null, typeof [], typeof NaN, {} + []
- [[wiki/sources/javascript-ninja-lacos-loops]]: JavaScript Ninja, semana 11, vídeo 01: for...in com herdadas e em array; in vê o protótipo
- [[wiki/sources/javascript-ninja-saltos]]: JavaScript Ninja, semana 11, vídeo 02: continue no while, break no forEach
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: igualdade por identidade; atribuição não copia
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: for...in com herdadas; hasOwnProperty em objeto sem protótipo
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: array esparso, retorno do push, perdas do JSON
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: sort muta e compara como string
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: concat espalha um nível; toString apaga null e achata
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice × splice; splice(1, undefined) não remove
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: every e some param cedo; every vazio é true
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: ordem da cadeia; map(parseInt); map sem return
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce sem valor inicial
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: typeof [], indexOf 0 e NaN
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: ponto e vírgula opcional com ASI; linhas com ( e [

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], a diretiva só vale como **primeira** instrução da função ou do script; `[external]` depois de qualquer código, `'use strict'` vira uma string solta e o modo continua normal, sem aviso (verificado: `var a = 1; "use strict"; b = 2` cria `b` global) ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], duas armadilhas do modo normal: `with`, onde o mesmo nome pode ser propriedade ou variável de fora conforme o objeto ([[wiki/concepts/with-javascript]]), e o construtor chamado sem `new`, que pendura as propriedades no `window` sem erro. O modo estrito transforma as duas em erro ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], falhas silenciosas do modo normal: `delete myVar` devolve `false` sem aviso, a propriedade duplicada no literal sobrescreve a primeira e o parâmetro duplicado esconde o primeiro argumento ([[wiki/concepts/modo-estrito-javascript]]). `[external]` Só a primeira e a terceira viram erro no estrito; a propriedade duplicada é permitida desde o ES2015, e o lint (`no-dupe-keys`) é quem pega.

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], duas armadilhas: o `if`/`else` sem chaves, em que o `console.log` da linha seguinte "vai mostrar sempre" (a aula recomenda chaves "por segurança" e `if` de uma única linha), e o `with`. `[external]` Também o `prompt` testado com `if (resposta)`: OK com o campo vazio devolve `""`, falsy como o `null` do Cancelar ([[wiki/concepts/truthy-e-falsy]]).
