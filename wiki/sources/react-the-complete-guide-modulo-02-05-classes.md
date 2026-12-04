---
type: source
title: "Entendendo classes (React: The Complete Guide, módulo 02, aula 05)"
aliases: ["Max React módulo 02 aula 05", "next-gen-javascript-05-understanding-classes"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, classes, heranca, extends, super, constructor, prototipos, componente-de-classe, jsbin, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-05-classes.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo classes (React: The Complete Guide, módulo 02, aula 05)

## TL;DR

Aula de 4,5 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). [[wiki/concepts/classes-javascript|Classes]] são "plantas para objetos", com propriedades (variáveis anexadas) e métodos (funções anexadas), instanciadas com `new`. São "uma forma mais conveniente de criar [[wiki/concepts/funcao-construtora-javascript|funções construtoras]]", e a herança lembra [[wiki/concepts/prototipos-javascript|protótipos]].

Demo no [[wiki/entities/jsbin|JSBin]]:

```js
class Human {
  constructor() { this.gender = 'male' }
  printGender() { console.log(this.gender) }
}
class Person extends Human {
  constructor() {
    super()                 // sem isto: erro "must call super constructor"
    this.name = 'Max'
    this.gender = 'female'  // sobrescreve o do pai
  }
  printMyName() { console.log(this.name) }
}
const person = new Person()
person.printMyName()   // Max
person.printGender()   // female
```

Classes são "uma das duas formas" de criar componentes React, e é a que o curso usa.

## Key Claims

- "Classes são essencialmente plantas para objetos, no nosso caso aqui, para objetos JavaScript."
- O `constructor` "vai ser executado sempre que você instanciar a classe".
- "Se você está estendendo outra classe e está implementando o constructor, o que você não tem que fazer, mas se estiver, então você tem que adicionar super."
- `super` "simplesmente executa o constructor pai".
- "Classes são usadas pelo React para criar seus componentes; pelo menos esta é uma das duas formas de criar componentes."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/jsbin]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/classes-javascript]] (criada neste ingest)
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/heranca-vs-composicao]]

## Precisões e tensões com a wiki

- **Classe não substitui protótipo: é feita dele.** `class` é sintaxe sobre a mesma cadeia de protótipos: métodos vão para `Person.prototype`, `extends` liga `Person.prototype` a `Human.prototype` ([[wiki/concepts/prototipos-javascript]]). "Comparável a protótipos" está certo; "plantas" que copiam não. Diferenças reais para a função construtora: chamar sem `new` lança erro, a declaração não é içada utilizável (zona morta, como `let`), o corpo é sempre [[wiki/concepts/modo-estrito-javascript|modo estrito]] e os métodos não são enumeráveis `[external]`. Confiança alta.
- **O erro do `super` é sobre o `this`.** Mensagem real no Node 22: "Must call super constructor in derived class before accessing 'this' or returning from derived constructor" (verificado). O `super()` tem que vir antes de qualquer `this`; a frase da aula que explica o porquê ficou truncada. Confiança alta.
- **Componente de classe é legado.** Desde os Hooks (React 16.8, fev/2019), função é o padrão e a documentação atual ([[wiki/entities/react]], [[wiki/concepts/useState]]) só ensina funções. Classe ainda é necessária para *error boundaries* (`componentDidCatch`) `[external]`. Confiança alta.
- **Herança no exemplo:** `Person extends Human` só para reaproveitar `gender` é o caso que [[wiki/concepts/heranca-vs-composicao]] desaconselha; no React, a documentação recomenda composição, não herança, entre componentes `[external]`.

## Open Questions

- "Para o qual você, claro, tem que... para inicializar corretamente a classe pai": legenda truncada ("to which you of course have to to correct to initialize").
- "Porém, antes de rodarmos isto com sucesso, na verdade, vamos tentar": autocorreção na fala, mantida.

## Raw quotes

- "Isso também pode parecer familiar para você: você pode conhecer de protótipos."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]
