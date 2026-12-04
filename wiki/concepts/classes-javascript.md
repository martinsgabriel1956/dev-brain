---
type: concept
title: "Classes em JavaScript (class, extends, super, campos de classe)"
aliases: ["class", "classes ES6", "extends", "super", "campos de classe", "class fields", "class properties", "constructor"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [javascript, es6, es2022, classes, heranca, prototipos, this, react, lang-dynamic]
skill: lang-dynamic
status: stub
---

# Classes em JavaScript

Sintaxe do ES2015 para definir um construtor e seus métodos num bloco só: `class Person { constructor() {...} metodo() {...} }`, instanciada com `new` ([[wiki/concepts/ecmascript]]). Por baixo, é a mesma [[wiki/concepts/funcao-construtora-javascript|função construtora]] com métodos em `Person.prototype`; `extends` liga as cadeias de [[wiki/concepts/prototipos-javascript|protótipos]]. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes

```js
class Human {
  species = 'human'                       // campo público (ES2022)
}
class Person extends Human {
  #secret = 42                            // campo privado (ES2022)
  constructor(name) {
    super()                               // obrigatório antes de usar this
    this.name = name
  }
  printMyName() { console.log(this.name) }        // no protótipo, compartilhado
  handleClick = () => { console.log(this.name) }  // por instância, this fixo
}
```

## O que muda em relação à função construtora

- Chamar sem `new` lança `TypeError`.
- Declaração não é içada utilizável: zona morta temporal, como `let` ([[wiki/concepts/hoisting-javascript]]).
- Corpo sempre em [[wiki/concepts/modo-estrito-javascript|modo estrito]]; métodos não enumeráveis.
- Na classe filha, `super()` tem que vir antes de qualquer `this` ("Must call super constructor in derived class before accessing 'this'", verificado no Node 22).

## Método normal × campo com arrow function

- **Método normal** (`m() {}`) fica no protótipo: um só para todas as instâncias. O [[wiki/concepts/this-javascript|this]] depende de como é chamado; passado solto (`onClick={this.m}`), perde a instância.
- **Campo-arrow** (`m = () => {}`) é criado em cada instância e usa o `this` léxico, que no inicializador do campo é a instância ([[wiki/concepts/arrow-functions]]). Custo: uma função por instância, aparece em `Object.keys`, não dá para chamar via `super.m()`. Verificado no Node 22.
- Regra prática: método normal por padrão; campo-arrow quando o método vai ser passado como callback.

## No React

Componentes de classe (`class App extends React.Component`, com `this.state` e métodos de ciclo de vida) foram uma das duas formas de componente até os Hooks (React 16.8, 2019); hoje são legado, e a documentação ensina só funções ([[wiki/entities/react]], [[wiki/concepts/useState]], [[wiki/concepts/component-lifecycle]]). A exceção são *error boundaries*. Entre componentes, o React recomenda composição, não herança ([[wiki/concepts/heranca-vs-composicao]]) `[external]`.

## No React: The Complete Guide (Maximilian Schwarzmüller)

- Aula 05: classes como "plantas para objetos", `constructor`, `extends Human`, o erro de `super` e a ressalva de que são "comparáveis a funções construtoras" e a herança, "a protótipos" ([[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]).
- Aula 06: a sintaxe "mais moderna" que o curso usa: propriedades no corpo e métodos como campos-arrow, sem `constructor`, "sem problemas com this"; exigia o Babel na época ([[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]).
- PDF: diz que classes "substituem funções construtoras e protótipos"; não substituem protótipos, são feitas deles ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]).

## Key sources

- [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]: React: The Complete Guide, módulo 02, aula 05: class, extends, super
- [[wiki/sources/react-the-complete-guide-modulo-02-06-propriedades-e-metodos-de-classe]]: aula 06: campos de classe e métodos-arrow
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]: PDF de resumo do módulo
