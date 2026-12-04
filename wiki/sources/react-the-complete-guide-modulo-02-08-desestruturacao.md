---
type: source
title: "Desestruturação (React: The Complete Guide, módulo 02, aula 08)"
aliases: ["Max React módulo 02 aula 08", "next-gen-javascript-08-destructuring", "destructuring"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, desestruturacao, destructuring, array, objeto, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-08-desestruturacao.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Desestruturação (React: The Complete Guide, módulo 02, aula 08)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). [[wiki/concepts/desestruturacao-javascript|Desestruturação]] puxa elementos ou propriedades **individuais** para variáveis; [[wiki/concepts/spread-e-rest-javascript|spread]] pega **todos** e os distribui num array ou objeto novo.

- **Array:** a posição manda. `[a, b] = ['Hello', 'Max']`. No [[wiki/entities/jsbin|JSBin]]: `[num1, num2] = numbers` dá 1 e 2; `[num1, , num3]` pula o do meio e dá 1 e 3.
- **Objeto:** o nome manda. `{name} = {name: 'Max', age: 28}` pega `'Max'`; "registrar `age` resultaria em undefined". Só no slide: o JSBin não suportava.

No curso, "não vou usar essas sintaxes [...] com muita frequência".

## Key Claims

- "A desestruturação permite extrair facilmente elementos de array ou propriedades de objeto e guardá-los em variáveis."
- "O spread pega todos os elementos, todas as propriedades, e os distribui [...]. A desestruturação permite puxar elementos ou propriedades individuais."
- "Onde na desestruturação de array a ordem define qual propriedade pegamos, para a desestruturação de objeto é o nome da propriedade."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]].

## Concepts

- [[wiki/concepts/desestruturacao-javascript]]
- [[wiki/concepts/spread-e-rest-javascript]]
- [[wiki/concepts/useState]]
- [[wiki/concepts/props-react]]

## Precisões e tensões com a wiki

- **`age` não dá `undefined`: dá erro.** `const {name} = myObj` não cria `age`; `console.log(age)` lança `ReferenceError: age is not defined` (verificado no Node 22). `undefined` sairia de `const {age2} = myObj` ou de `myObj.age2`, uma propriedade que não existe. O erro está também no PDF do módulo ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]). Confiança alta.
- **"Não vou usar com frequência" envelheceu.** No React de hoje é o padrão: `const [count, setCount] = useState(0)` ([[wiki/concepts/useState]]) e `function Card({ title, children })` nas [[wiki/concepts/props-react|props]]. O próprio PDF do módulo já mostra a desestruturação no parâmetro. Confiança alta.
- **Faltou:** renomear (`{name: n}`), valor padrão (`{age = 0}`, só para `undefined`) e rest (`{name, ...rest}`), todos cobertos na wiki pela NLW e pelo FrontPUSH ([[wiki/concepts/desestruturacao-javascript]]).
- A aula usa `num1, num2` sem `const`; num script não estrito isso cria globais ([[wiki/concepts/poluicao-do-escopo-global]]). Provavelmente omissão da fala, não do código.

## Open Questions

- "Você deixa de fora aquele um com um espaço vazio": a legenda diz "leave out the one space with an empty space", traduzido literalmente.

## Raw quotes

- "Parece que estamos criando um array, mas não estamos."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]
