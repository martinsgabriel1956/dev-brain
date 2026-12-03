---
type: concept
title: "Truthy e falsy em JavaScript"
aliases: ["truthy", "falsy", "valores falsos", "ToBoolean", "coerção para booleano", "!!"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 15
tags: [javascript, booleano, coercao, condicionais, tipos]
skill: lang-dynamic
status: draft
---

# Truthy e falsy em JavaScript

Toda condição (`if`, `while`, ternário, `!`, `&&`, `||`) converte o valor para booleano (`ToBoolean` na especificação). Os valores que viram `false` são os **falsy**; todo o resto é **truthy**. `[external]` https://developer.mozilla.org/en-US/docs/Glossary/Falsy

## Os oito falsy

`false`, `0`, `-0`, `0n` (bigint), `''` (string vazia), `null`, `undefined` e `NaN`. (Mais `document.all`, um resquício histórico dos navegadores.)

## Truthy que surpreendem

- `'0'`, `'false'`, `' '`: strings não vazias.
- `[]` e `{}`: todo objeto é truthy, inclusive vazio. Para lista vazia, `lista.length === 0`.
- `-1`, `Infinity`.

## Usos e armadilhas

- `!!valor` ou `Boolean(valor)` convertem explicitamente.
- `valor || padrão` troca qualquer falsy, inclusive `0` e `''`; `valor ?? padrão` troca só `null`/`undefined` ([[wiki/concepts/null-e-undefined]]).
- `cond && <Componente />` no React renderiza `0` se `cond` for `0` ([[wiki/concepts/renderizacao-condicional]]).
- Truthy ≠ `== true`: `'2' == true` é `false`, porque o `==` converte o `true` para `1` ([[wiki/concepts/igualdade-javascript]]).

Relacionado: [[wiki/concepts/logica-booleana]], [[wiki/concepts/tipos-primitivos-javascript]], [[wiki/concepts/estruturas-condicionais-javascript]].

## No FrontPUSH

Em [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]], [[wiki/entities/nasser|Násser]] testa no `if`: string não vazia e número diferente de 0 entram; `''`, `0`, `false`, `undefined` e `NaN` não. "É mais fácil tratar o falso porque ele é mais específico." Faltam `-0`, `0n` e (por um trecho sem legenda) provavelmente `null`; "o único número [falso] é o 0" não é exato.

## No JavaScript Ninja, semana 2, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-logicos]], os operadores lógicos aparecem "combinando ou invertendo valores booleanos", só com comparações. Com valores quaisquer, `&&` e `||` decidem por truthy/falsy e devolvem o próprio operando (`'' || 'padrão'` é `'padrão'`); só o `!` devolve booleano ([[wiki/concepts/operadores-logicos-javascript]]).

## No JavaScript Ninja, semana 2, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]], a condição do `if` "vai se tornar um valor booleano". A aula só usa comparações; a conversão vale para qualquer valor, e é aqui que truthy e falsy decidem se o bloco roda ([[wiki/concepts/estruturas-condicionais-javascript]]).

## No JavaScript Ninja, semana 4, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-truthy-e-falsy]], a aula inteira é sobre o tema: truthy é o que, "booleanamente falando", é "representado por true"; falsy, o contrário. Lista `NaN`, `0`, `-0`, string vazia (aspas simples e duplas), `null` e `false`; `undefined` não aparece em trecho legível e `0n` é posterior. Mostra `'0'`, `'Fernando'`, `{}` e `[]` como truthy e ensina `!!valor` como forma de ver o booleano sem `if`. Testa só com `if` e `!!`, sem passar pelo `==` (`'0' == false` é `true`).

## No JavaScript Ninja, semana 4, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-condicional-ternario]], a condição do ternário também passa por truthy/falsy: `'sim' ? 'porta' : 'janela'` dá `'porta'`; com `false`, `'janela'` ([[wiki/concepts/operador-ternario-javascript]]).

## No JavaScript Ninja, semana 6, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]], a condição do `while` passa pela mesma conversão: "ele converte esse valor aqui em um valor booleano". Com 0, o loop "simplesmente não vai entrar"; a aula lembra que `0 == false` e `0 !== false`. No contador descendente, `while (counter)` para no zero por ele ser falsy, mas só se o contador passar exatamente pelo zero; `counter > 0` é mais seguro.

## No JavaScript Ninja, semana 10, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-wrapper-objects]], `Boolean(0)` dá falso e `Boolean({})` dá verdadeiro, "porque o objeto vazio representa true", o mesmo que `!!`. Armadilha que a aula não mostra: `new Boolean(false)` é objeto, logo truthy (verificado; [[wiki/concepts/wrapper-objects-javascript]]).

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], `!valor` aparece como teste de "valor não entrado": "ele testa todos os tipos de valores falsos". O efeito colateral, que a aula não comenta, é barrar `0`, argumento válido de uma subtração (verificado). Para "faltou o valor", `x == null` é mais preciso.

## No JavaScript Ninja, semana 11, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-lacos-loops]], a condição do `while` e do `do...while` é avaliada como booleano; a diferença entre os dois é só quando ela é avaliada (antes ou depois da primeira volta).

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], `every` e `some` testam o retorno do callback como truthy: `[1, 0, 3].every(i => i)` dá `false` e `[0, '', null].some(i => i)` dá `false` (verificado).

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], o `filter` mantém os itens em que a função dá truthy: `[0, 1, '', 2, null].filter(Boolean)` dá `[1, 2]` (verificado).

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], a checagem de existência é `indexOf(x) > -1`, "porque ele pode ser um índice zero". `[external]` `if (arr.indexOf(x))` falha justamente no índice 0, que é falsy (verificado).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], o retorno do `prompt` vai direto num `if`. `[external]` O Cancelar devolve `null` e o OK com campo vazio devolve `""`: os dois falsy, então os dois caem no "resposta não OK" (verificado no Node com os valores). `resposta === null` separa os casos ([[wiki/concepts/alert-confirm-prompt]]).

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], o nome do `prompt` "é um valor truthy" e cai no `if`; o Cancelar (`null`) cai no `else`. `[external]` O `confirm` não depende disso: devolve `true`/`false` de verdade.

## O zero que vira erro (JavaScript Ninja, semana 33)

Em [[wiki/sources/javascript-ninja-red-green-blue]], "se algum dos dois não for passado" vira `if (!num1 || !num2)`. Como `0` é falsy, `sum(0, 5)` devolve o erro (conferido na reconstrução; o código vem da legenda). Para "não passado": `=== undefined`.

## Key sources

- [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]]: FrontPUSH, JavaScript aula 03: string vazia, 0, undefined e NaN como falsos
- [[wiki/sources/javascript-ninja-operadores-logicos]]: JavaScript Ninja, semana 2, vídeo 01: &&, || e ! só com booleanos
- [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]]: JavaScript Ninja, semana 2, vídeo 04: condição do if vira booleano
- [[wiki/sources/javascript-ninja-truthy-e-falsy]]: JavaScript Ninja, semana 4, vídeo 01: aula dedicada; seis falsy listados e `!!`
- [[wiki/sources/javascript-ninja-condicional-ternario]]: JavaScript Ninja, semana 4, vídeo 02: truthy/falsy na condição do ternário
- [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]]: JavaScript Ninja, semana 6, vídeo 02: 0 na condição do while; while (counter) para no zero
- [[wiki/sources/javascript-ninja-wrapper-objects]]: JavaScript Ninja, semana 10, vídeo 01: Boolean() = !!; new Boolean(false) é truthy
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: !valor como teste de ausência; barra o 0
- [[wiki/sources/javascript-ninja-lacos-loops]]: JavaScript Ninja, semana 11, vídeo 01: condição do while avaliada antes, do do...while depois
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: every e some leem o retorno como truthy
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: filter(Boolean)
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: indexOf > -1, porque 0 é falsy
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: prompt devolve null ou "", ambos falsy
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: resposta do prompt testada como truthy
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: baby steps (return 10), testes de erro com return new Error
