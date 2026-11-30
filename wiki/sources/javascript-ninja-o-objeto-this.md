---
type: source
title: "O objeto this (JavaScript Ninja, semana 15, vídeo 02)"
aliases: ["JavaScript Ninja this", "JS Ninja o objeto this", "02 - O objeto this"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, this, metodos, funcao-construtora, new, window, escopo-global, var, objetos]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-o-objeto-this.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# O objeto this (JavaScript Ninja, semana 15, vídeo 02)

## TL;DR

Segundo vídeo da semana 15 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 19,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois de [[wiki/sources/javascript-ninja-js-no-browser|JS no browser]]. Apresenta o [[wiki/concepts/this-javascript|this]]: "dependendo do lugar onde ele está, ou dependendo da forma como a gente for acessar ele, ele pode representar uma coisa diferente".

- **Em método de objeto, `this` é o objeto:** `myObject.init()` com `return this` devolve o próprio `myObject`, e `this.prop` lê a propriedade ([[wiki/concepts/objetos-javascript]]).
- **Em função solta, `this` é o objeto global:** `myFunction()` com `return this` devolve `window`, e `myFunction() === window` dá `true` ([[wiki/concepts/window-e-bom]]).
- **`window` no browser, `global` no Node:** tudo que é global "está pendurado" nesse objeto, inclusive `Array`.
- **`new Object()` cria um objeto vazio novo a cada chamada:** dois deles comparados dão `false`, porque são "pontos diferentes da memória" ([[wiki/concepts/valor-e-referencia-javascript]]).
- **Construtor próprio:** função com a primeira letra maiúscula (por convenção) que faz `this.prop1 = ...`, `this.prop2 = ...` e é chamada com `new`. Aí `this` é "o objeto instanciado" ([[wiki/concepts/funcao-construtora-javascript]]).
- **Construtor sem `new`:** retorna `undefined` e pendura `prop1` e `prop2` no `window`. Mesmo problema de atribuir sem `var` ([[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/var-let-const]]).

## Key Claims

### O que é

- "Ele é uma palavra-chave. Ele é um objeto dentro do JavaScript, e dependendo do lugar onde ele está, ou dependendo da forma como a gente for acessar ele, ele pode representar uma coisa diferente."
- "A tradução de this significa 'isso'. Então ele vai apontar para este objeto onde ele está dentro."
- Aparece "basicamente em dois lugares": em métodos de objetos e em funções. Nas funções, "pode ter dois valores": o objeto global ou o objeto instanciado.

### Em métodos

- `myObject` tem uma propriedade e um método `init` que faz `return this`. Chamado, devolve o objeto: "o this, ele aponta para o objeto em que ele está dentro."
- "Isso poderia ser a mesma coisa que ele retornar aqui o próprio myObject."
- Com `return this.prop`, o método devolve o valor da propriedade, "porque o this é referência para o objeto myObject".

### Em funções

- "Sempre que você tem uma função e ela não está dentro de algum objeto, ou não é o método de um objeto, o this, basicamente, ele vai apontar para o objeto global. Nesse caso, ele vai apontar para o window."
- Compara `myFunction() === window` (verdadeiro) e `myObject.init() === myObject` (verdadeiro): "o this, ele nunca é o mesmo, dependendo do lugar onde ele está, ou da forma como ele é chamado."
- "No browser ele se chama window. [...] No Node, ele se chama global, é um objeto diferente."

### new Object e referência

- `new Object()` "é na verdade um objeto vazio". "Quando você cria novos objetos, ele cria pontos diferentes da memória", então comparar dois dá `false`.

### Construtores

- "A gente pode criar os nossos próprios construtores", como `new Object`, `new Array` e `new String`.
- O construtor da aula atribui `this.prop1` e `this.prop2` e não retorna nada. Chamado como função, "retorna undefined". Com `return` de qualquer coisa, devolve essa coisa.
- "Isso aqui é por convenção; [...] funciona com a primeira minúscula, mas por convenção [...] a gente cria um construtor com a primeira letra maiúscula. E a gente usa a palavra-chave new."
- Com `new`, "ele criou um novo objeto que tem as propriedades prop1 [...] prop2". "O this vai apontar para o que tiver em construção."

### Construtor sem new

- Chamado sem `new`, o construtor "vai pendurar o prop1 no window". `prop1` passa a existir solto e como `window.prop1`.
- Liga com a aula anterior: atribuir "sem var dentro de uma função, ou de qualquer lugar do teu código: ele vai criar essa variável em escopo global".
- "O this é bastante perigoso se você não souber como usar isso. Se você declarar variáveis sem o var, também é bastante perigoso."
- Promete voltar ao `this` com desafios e continuar no próximo vídeo.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `this` nem para funções construtoras. As precisões vêm da MDN e da especificação, marcadas `[external]`. As demos de Node foram reproduzidas no Node 22.23.

1. **O valor de `this` depende da chamada, não do lugar onde a função está escrita.** `[external]` A aula diz "dependendo do lugar onde ele está, ou da forma como ele é chamado". Só a segunda parte vale para funções comuns. Verificado: `var f = obj.init; f() === globalThis` dá `true`, mesmo com `init` escrito dentro do objeto. A exceção é a arrow function, que pega o `this` do lugar onde foi escrita ([[wiki/concepts/arrow-functions]]). Faltam também `call`, `apply` e `bind`, que definem o `this` explicitamente, e os listeners de evento, onde ele é o elemento ([[wiki/concepts/this-javascript]]).
2. **Em modo estrito, `this` de função solta é `undefined`.** `[external]` O "aponta para o window" é do modo não estrito. Com `'use strict'`, em módulos ES e dentro de `class`, `myFunction()` devolve `undefined`. O construtor sem `new` então falha na hora: `TypeError: Cannot set properties of undefined` (verificado). É o remédio mais simples para o problema do fim da aula, e a aula não o menciona.
3. **`class` impede a chamada sem `new`.** `[external]` Desde o ES2015, `class C {}` chamado como função lança `TypeError: Class constructor C cannot be invoked without 'new'` (verificado). Na era ES5, a defesa era testar `if (!(this instanceof Construtor)) return new Construtor(...)`.
4. **O que o `new` faz.** `[external]` Cria um objeto vazio cujo protótipo é `Construtor.prototype`, chama a função com `this` apontando para ele e devolve esse objeto, a não ser que a função retorne outro objeto (verificado: `return {b: 2}` substitui a instância; retornar primitivo é ignorado). A aula diz que um `return` qualquer seria devolvido, o que só vale para a chamada sem `new` ([[wiki/concepts/funcao-construtora-javascript]], [[wiki/concepts/prototipos-javascript]]).
5. **"Dois lugares"** é uma simplificação. `[external]` No topo de um script clássico, `this` é `window`; no topo de um módulo ES, `undefined`; no topo de um arquivo CommonJS do Node, `module.exports` (não `global`).
6. **Node "é um framework de JavaScript".** `[external]` Node é um runtime (V8 + APIs de sistema), não framework nem linguagem. Desde o ES2020, `globalThis` é o nome do objeto global nos dois ambientes ([[wiki/entities/nodejs]]).
7. **`new Object()` × literal.** `[external]` `new Object()` equivale a `{}`; a preferência atual é o literal. Dois `{}` também são diferentes entre si, porque objetos se comparam por referência ([[wiki/concepts/igualdade-javascript]]).
8. **Legenda.** É uma das mais deturpadas do curso. Trocas principais: "disco"/"disse"/"diz"/"dia"/"display"/"índice"/"Visa"→this, "metros"→métodos, "Maior Object"/"mais objetivo"/"maior bilheteria"/"May Object"→myObject, "Ignite"/"Int"/"inútil"→init, "Funchal"/"mais fundo chão"/"mais infantil"→myFunction, "Windows"→window, "dom Odilo"/"frutinha"/"novo"→Node, "Rei"/"Rui"→Array, "estilingue"/"suingue"→String, "mil"/"vinil"/"uniu"→new, "consultores"→construtores, "a definir"/"ao default"→undefined, "propio"/"próprio um"/"próprio 2"→prop1/prop2, "vai"/"Vaio"→var. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/nodejs]]: comparado pelo objeto global.

## Concepts

- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/var-let-const]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/igualdade-javascript]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/arrow-functions]]
- [[wiki/concepts/funcoes-javascript]]

## Open Questions

- **"Própria TIM"**, **"Tim Maia próprio"**: o nome da propriedade de `myObject`, provavelmente `prop` (média); literal no raw.
- **"Ela está muito doente"**, **"uma loja de ponto limite"**, **"o bisneto"**, **"mais um ponto para o window 8"**, **"20 vezes, data e hora"**, **"uma nova Jersey"**, **"o hobbit é igualzinho ao bilhete"**, **"Maicossuel"**, **"supercomputador"**, **"a Xiaomi prop1"**, **"para o filme"**, **"da Intel"**, **"seu brilhante construtor"**: trechos ilegíveis da legenda; literais.
- **"Mais construtor"**: talvez o nome da função (`MyConstructor`) e da instância (`myConstructor`); literal.
- **"Como var, ser, eu não sei como var"**: talvez "com var e sem var"; literal.
- **"Gostei do nosso HTML"**: talvez "criei"; literal.
- O próximo vídeo promete "mais algumas coisas" sobre o mesmo tema. Na wiki, o seguinte é [[wiki/sources/javascript-ninja-objeto-arguments]] (semana 15, vídeo 03), sobre o `arguments`.

## Raw quotes

- "dependendo do lugar onde ele está, ou dependendo da forma como a gente for acessar ele, ele pode representar uma coisa diferente"
- "o this, ele nunca é o mesmo"
- "o this é bastante perigoso se você não souber como usar isso"
