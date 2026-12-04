---
type: source
title: "Classes, propriedades e métodos (React: The Complete Guide, módulo 02, aula 06)"
aliases: ["Max React módulo 02 aula 06", "next-gen-javascript-06-classes-properties-and-methods", "class fields", "campos de classe"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, classes, class-fields, campos-de-classe, arrow-function, this, babel, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Classes, propriedades e métodos (React: The Complete Guide, módulo 02, aula 06)

## TL;DR

Aula de 3 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Sintaxe "mais moderna", a que o curso usa: propriedade direto no corpo da [[wiki/concepts/classes-javascript|classe]] (`myProperty = value`), sem `constructor`; método como propriedade que guarda uma [[wiki/concepts/arrow-functions|arrow function]] (`myMethod = () => {...}`). "Por trás dos panos" vira função construtora. A vantagem do método-arrow: "você não tem problemas com a palavra-chave [[wiki/concepts/this-javascript|this]]".

Demo no [[wiki/entities/jsbin|JSBin]]: o exemplo da aula 05 sem `constructor` nem `super`:

```js
class Human {
  gender = 'male'
  printGender = () => { console.log(this.gender) }
}
class Person extends Human {
  name = 'Max'
  gender = 'female'
  printMyName = () => { console.log(this.name) }
}
```

Só roda com o JavaScript do JSBin trocado para "ES6 / Babel" ([[wiki/entities/babel]]); o editor ainda marca erros, que ele manda ignorar.

## Key Claims

- "Existe uma sintaxe mais moderna que nos poupa de usar esta função constructor."
- "Por trás dos panos, isso ainda vai ser transformado para usar funções construtoras, mas você vai ter mais facilidade para escrever isso."
- Pense "num método como uma propriedade que guarda uma função como valor".
- "Como você usa uma arrow function como valor da propriedade aqui, você não tem problemas com a palavra-chave this, e esse é o exato motivo pelo qual vamos usar esta sintaxe."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]], [[wiki/entities/babel]].

## Concepts

- [[wiki/concepts/classes-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/transpilador]]

## Precisões e tensões com a wiki

- **Era proposta em 2017; virou padrão no ES2022.** Campos públicos de classe (e privados `#x`) entraram no ES2022 `[external]` (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Public_class_fields). Na época, só com o plugin de *class properties* do Babel, por isso o dropdown do JSBin. Hoje rodam nativos. Confiança alta.
- **O "problema do this" que isso resolve é o do React de classe.** `onClick={this.handleClick}` passa o método solto e ele perde o `this`; antes era `this.handleClick = this.handleClick.bind(this)` no constructor. O campo-arrow captura o `this` da instância ([[wiki/concepts/this-javascript]]). Com componentes de função, o problema some. Confiança alta.
- **O custo:** método-arrow é criado **por instância** (não fica no protótipo), aparece em `Object.keys` e não pode ser chamado via `super.metodo()` na filha. Verificado no Node 22: `x.f === y.f` é `false`, `x.m === y.m` é `true`, `Object.keys(x)` é `['f']`. Para classes com muitas instâncias, método normal é o certo ([[wiki/concepts/classes-javascript]]). Confiança alta.
- **Não é exatamente "transformado em função construtora":** o motor inicializa os campos na construção, com semântica de `defineProperty` (não atribuição); a transformação para `this.x = ...` no constructor é o que o Babel fazia por padrão (modo *loose*) `[external]`. Confiança média-alta.

## Open Questions

- "Mas você pode ignorar aquele erro por enquanto" e "você ainda vai ver os erros à esquerda": a legenda diz "arrow"/"arrows", lido como "error"/"errors" (o JSBin marcava a sintaxe nova como erro).

## Raw quotes

- "Esta é a sintaxe que é JavaScript de próxima geração e que vamos de fato usar neste curso."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]
