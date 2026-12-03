---
type: source
title: "Escrevendo mais testes (JavaScript Ninja, semana 33, vídeo 04)"
aliases: ["JS Ninja mais testes", "04 - Escrevendo mais testes (semana 33)", "JS Ninja isNumber"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, tdd, refactor, typeof, wrapper-objects, object-prototype-tostring, isnan, living-documentation, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-escrevendo-mais-testes.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Escrevendo mais testes (JavaScript Ninja, semana 33, vídeo 04)

## TL;DR

Quarto vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha o `sum` com a checagem de tipo, refatora com duas funções auxiliares e defende os testes como documentação.

- **Green com `typeof`:** `if (typeof num1 !== 'number' || typeof num2 !== 'number') return new Error('Os parâmetros devem ser números')`. Dois tropeços no caminho: comparar com uma variável inexistente (`... is not defined`) e usar `erro` em vez de `Error`. Cinco testes passando.
- **Refactor:** extrai `isEmpty(arg)` ("se o argumento for em branco") e `isNumber(arg)`. No refactor "você não deve escrever nenhuma implementação nova", e "os testes que passam devem continuar passando" ([[wiki/concepts/refatoracao]]).
- **`typeof` não basta:** `new Number(9)` é objeto, e `typeof` diz `'object'` ([[wiki/concepts/wrapper-objects-javascript]], [[wiki/concepts/typeof-javascript]]).
- **`isNumber` com `Object.prototype.toString.call(arg) === '[object Number]'`**: aceita o primitivo e o `new Number` ([[wiki/concepts/object-prototype-tostring-javascript]]).
- **`isNaN` não substitui:** com `'9'` a checagem não pega, então "interessante utilizar o próprio `isNumber`".
- **Quando parar:** escreva mais testes "se eu tiver mais alguma coisa para testar"; se a regra mudar (só somar de 1 a 10), remova o teste que não vale mais, "porque o teste, ele deve refletir exatamente aquilo que o módulo faz".
- **Testes como documentação:** a saída do Mocha lista o que o módulo faz; "depois de um tempo [...] você esquece como ele está funcionando" ([[wiki/concepts/living-documentation]]).

## Key Claims

### Tipos

- "Lembro que a gente tinha um método de objetos, que é o `toString` [...] Ele traz exatamente o tipo de objeto [...] E é isso que a gente vai usar, porque ele não é tão seguro se a gente utilizar, por exemplo, o `typeof`."
- "Quando eu utilizo `new Number` [...] vai gerar um novo objeto do tipo `Number` [...] ele já não é mais um número puro, ele é um objeto."
- "Isso aqui vai retornar [true] independente se o nosso número for um número mesmo, ou se ele for um número criado a partir do objeto `Number`."
- "Ainda que você utilize `new`, ele transforma aquele cara no objeto, ele vai ser um número, ele vai poder ser utilizado como um número."

### Refactor

- "Agora é o momento de você escrever código limpo [...] Mas você não deve escrever nenhuma implementação nova."
- "Na hora que você vai fazer um refactor [...] você não deve quebrar nenhum teste."

### Por que testar

- "Um dos motivos [é] de você testar e garantir que tudo vai funcionar. O segundo motivo é: depois de um tempo que você escreve um módulo, você esquece como ele está funcionando."
- "Você testa primeiro o que você precisa, e depois você começa a implementar."

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-patterns-tdd-bdd.md` (refactor sem quebrar; testar comportamento, não implementação). lang-dynamic como domínio secundário. Conferido no Node 22: `typeof new Number(9)` → `'object'`; `isNaN('9')` → `false`; `isNaN('a')` → `true`; `Number.isNaN('a')` → `false`; `Object.prototype.toString.call(NaN)` → `'[object Number]'`; na reconstrução, `sum(new Number(1), new Number(9))` → `10`.

1. **`isNaN` coage antes de testar:** `isNaN('9')` é `false`, porque `'9'` vira 9. Por isso não serve para "é número". `Number.isNaN` (ES2015) não coage, mas só responde "é o valor NaN?"; também não serve. A aula chega à conclusão certa ([[wiki/concepts/operadores-aritmeticos-javascript]]).
2. **`isNumber` deixa passar `NaN` e `Infinity`:** os dois são `[object Number]`. Na reconstrução, `sum(NaN, 1)` só cai no erro porque `NaN` é falsy e o `isEmpty` pega antes (com a mensagem errada, "Passe dois números"). `sum(Infinity, 1)` dá `Infinity`. Para "número finito": `Number.isFinite` (sem coerção) `[external]`.
3. **Aceitar `new Number` é escolha discutível.** Ninguém cria número com `new Number` em código real; a wiki já registra os wrappers como armadilha ([[wiki/concepts/wrapper-objects-javascript]]). O teste que justifica o `isNumber` protege um caso que quase não existe. `typeof x === 'number'` cobre o uso normal.
4. **`isEmpty = !arg` herda o bug do zero** (ver [[wiki/sources/javascript-ninja-red-green-blue]]): `sum(0, 5)` vira erro. Nenhum dos cinco testes usa zero, e a cobertura de 100% do vídeo 06 não acusa.
5. **"Remova o teste que não vale mais"** está certo: teste desatualizado é documentação errada. Mudar o teste junto com a regra é o fluxo do TDD (o teste novo, vermelho, vem antes).
6. **Testes como documentação** é a ideia de [[wiki/concepts/living-documentation]]; a skill acrescenta que a versão completa é a especificação legível por quem não é dev (BDD/Gherkin). Aqui é documentação para devs.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: as armadilhas da linguagem que os testes expõem.
- [[wiki/entities/mocha]]: o runner.

## Concepts

- [[wiki/concepts/tdd]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/typeof-javascript]]
- [[wiki/concepts/wrapper-objects-javascript]]
- [[wiki/concepts/object-prototype-tostring-javascript]]
- [[wiki/concepts/operadores-aritmeticos-javascript]]
- [[wiki/concepts/living-documentation]]
- [[wiki/concepts/criterios-de-bom-teste]]

## Open Questions

- **"não se nota falha"**, **"eu passei na tecla todo"**, **"ele testa por meio da frente"**: literais (o erro da variável não definida).
- **"disse que Gay is not found"**: provavelmente "`erro` is not defined"; literal.
- **"criar um incidente: eu passasse o site e retornar"**, **"se isso é invertido"**, **"ele vai retornar àquele"**: literais. O nome `isEmpty` ("exemplos" na legenda) é correção por contexto.
- **"Só cresceu testagem de, é pior do que"**: literal (testar com `typeof`?).
- **"se ele é um `NaN`, acha que isso aqui ele vai ser falso"**: a frase sobre `isNaN` está truncada; literal.
- **"exceto algumas melhorias"**, **"esses refactors"** ("malfeitores"), **"o meu tio, o que tinha um parâmetro"**, **"o módulo deveria, então, na 5"**: literais ou correções por contexto.

## Raw quotes

- "O teste, ele deve refletir exatamente aquilo que o módulo faz."
- "Depois de um tempo que você escreve um módulo, você esquece como ele está funcionando."
