---
type: concept
title: "Spread e rest em JavaScript (...)"
aliases: ["spread", "spread operator", "spread syntax", "operador spread", "rest", "rest parameters", "rest operator", "três pontos", "..."]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 4
tags: [javascript, es6, es2018, spread, rest, array, objeto, imutabilidade, react, lang-dynamic]
skill: lang-dynamic
status: stub
---

# Spread e rest em JavaScript (`...`)

Os mesmos três pontos com papéis opostos, conforme o lugar ([[wiki/concepts/ecmascript]]). A especificação não os chama de operador: é *spread syntax* e *rest parameters/elements*. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax

- **Spread** (onde se *usa* valores) espalha: `[...arr, 4]`, `{...obj, age: 28}`, `Math.max(...nums)`.
- **Rest** (onde se *declara* nomes) junta o que sobrou: `function f(...args)`, `const [first, ...others] = arr`, `const {name, ...rest} = obj` ([[wiki/concepts/desestruturacao-javascript]]).

Arrays e parâmetros: ES2015. Objetos: ES2018.

## Regras que pegam

- **Cópia rasa.** `{...obj}` e `[...arr]` copiam só o primeiro nível; objetos aninhados continuam compartilhados ([[wiki/concepts/valor-e-referencia-javascript]]). Cópia funda: `structuredClone`.
- **Ordem decide o conflito.** Vence a última: `{...o, x: 5}` dá 5; `{x: 5, ...o}` dá o `x` de `o` (verificado no Node 22).
- **Rest é array de verdade**, ao contrário de `arguments`, e existe em arrow functions ([[wiki/concepts/arguments-javascript]]). Só pode ser o último parâmetro.
- **Spread de objeto copia só propriedades próprias e enumeráveis**; getters viram valores, o protótipo fica para trás `[external]`.

## No React

Spread é a forma comum de atualizar estado sem mutar: `setUser({...user, name})`, `setItems([...items, novo])`, e espalhar props: `<Button {...props} />` ([[wiki/concepts/imutabilidade]], [[wiki/concepts/props-react]]). Como a cópia é rasa, estado aninhado precisa de spread em cada nível. O React compara a referência nova com a antiga para decidir o render ([[wiki/concepts/shallow-compare]]).

## No React: The Complete Guide (Maximilian Schwarzmüller)

- Aula 07: "é só um operador: três pontos"; spread em array e objeto, "nossa própria propriedade tem precedência", rest com `filter(...args)` ([[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]).
- Aula 08: spread pega todos; desestruturação pega individuais ([[wiki/sources/react-the-complete-guide-modulo-02-08-desestruturacao]]).
- Aula 09: `{...person}` como "cópia real", a técnica de cópia imutável do curso ([[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]).
- PDF: "clone (raso!)", a ressalva que falta nas aulas ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]: React: The Complete Guide, módulo 02, aula 07: spread e rest
- [[wiki/sources/react-the-complete-guide-modulo-02-08-desestruturacao]]: aula 08: spread × desestruturação
- [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]: aula 09: spread para copiar objeto
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]: PDF: clone raso
- Já citado antes desta página existir em [[wiki/concepts/desestruturacao-javascript]], [[wiki/concepts/arguments-javascript]] e [[wiki/concepts/imutabilidade]].
