---
type: source
title: "use strict: uso do with e global this === undefined (JavaScript Ninja, semana 16, vídeo 02)"
aliases: ["JavaScript Ninja with", "JS Ninja use strict parte 2", "02 - use strict - uso do with e global this === undefined"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, use-strict, modo-estrito, with, this, funcao-construtora, escopo-global, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-use-strict-with-e-this-undefined.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# use strict: uso do with e global this === undefined (JavaScript Ninja, semana 16, vídeo 02)

## TL;DR

Segundo vídeo da semana 16 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], continuação de [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]. Mostra mais duas coisas que o [[wiki/concepts/modo-estrito-javascript|modo estrito]] muda.

- **`with`:** serve para "diminuir" um caminho longo de objeto. Com `obj.prop1.prop2.prop3` no `with`, `prop31`, `prop32` e `prop33` são lidos direto ([[wiki/concepts/with-javascript]], [[wiki/concepts/objetos-javascript]]).
- **O problema do `with`:** os nomes lá dentro "podem se confundir com variáveis fora do escopo". Por isso o modo estrito o proíbe: `SyntaxError` ([[wiki/concepts/escopo-javascript]]).
- **`this` de função solta:** no modo normal é o objeto global (`window`); no estrito é `undefined` ([[wiki/concepts/this-javascript]], [[wiki/concepts/window-e-bom]]).
- **Construtor sem `new`:** `Person('Fernando', 'Daciuk', 30)` sem `new` pendura `name`, `lastName` e `age` no `window`. Com `'use strict'`, lança erro ao tentar setar `name` em `undefined` ([[wiki/concepts/funcao-construtora-javascript]], [[wiki/concepts/poluicao-do-escopo-global]]).
- Promete mais restrições do modo estrito no vídeo seguinte.

## Key Claims

### with

- "Basicamente, o with serve pra, digamos, diminuir o tamanho de um objeto."
- Objeto de exemplo: `obj.prop1.prop2.prop3`, com `prop31`, `prop32` e `prop33` no último nível. Sem o `with`, cada leitura repete o caminho inteiro.
- "Ele é uma instrução: você vai colocar o objeto que você quer acessar [...] e na hora de chamar as propriedades dele [...] eu não vou precisar repetir todo esse tamanho de objeto."
- "As variáveis que eu chamo aqui dentro [...] são baseadas nesse ambiente aqui."
- "Só que isso gera um problema, porque esses caras aqui dentro, eles podem se confundir com variáveis fora do escopo. Então, por esse motivo, o with não é permitido no modo estrito."
- Com a diretiva, o navegador lança `SyntaxError`: o código estrito "não pode ser incluído com" `with` (leitura da mensagem do Chrome).

### this === undefined

- Num `console.log(this)` dentro de função no escopo global, o `this` "representa o objeto global; no caso do browser [...] o objeto global é window".
- Retoma o construtor `Person(name, lastName, age)` do último desafio: com `new Person('Fernando', 'Daciuk', 30)`, um objeto novo com as três propriedades.
- "Se eu não utilizar o new e chamar [...] como uma função, o this já não é mais em referência ao objeto." As três propriedades vão para o global: "é a mesma coisa que eu utilizar window.name, window.lastName, window.age".
- Com `'use strict'`: "não é possível setar a propriedade name [...] porque [...] this é undefined."
- `this === undefined` dentro da função dá `true` no modo estrito e `false` no normal, "porque o this [é] igual ao window".
- "O use strict, ele não deixa. Ele faz com que o this, ele seja undefined, ao invés de ficar pendurado no escopo global."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `with` nem para modo estrito. As precisões vêm da MDN e da especificação, marcadas `[external]`. Demos reproduzidas no Node 22.23 com `vm.runInNewContext` (script clássico).

1. **`with` não "diminui o objeto"; ele põe o objeto na frente da cadeia de escopo.** `[external]` Verificado: com `obj.prop1.prop2.prop3` no `with`, `[prop31, prop32, prop33]` dá `31,32,33`. O objeto continua igual; muda onde os nomes são procurados ([[wiki/concepts/with-javascript]]).
2. **A ambiguidade em números.** `[external]` Verificado: `var x = "fora"; with ({}) { x }` dá `"fora"`; `with ({ x: "dentro" }) { x }` dá `"dentro"`. O mesmo código muda de sentido conforme o objeto tem ou não a propriedade, e o motor não consegue resolver os nomes em tempo de compilação. `var y = 1` dentro de `with ({})` cria `y` fora, não no objeto (verificado).
3. **Substituto moderno.** `[external]` Uma variável com o caminho (`var p = obj.prop1.prop2.prop3`) ou desestruturação (`const { prop31, prop32 } = obj.prop1.prop2.prop3`) fazem o mesmo sem a ambiguidade ([[wiki/concepts/desestruturacao-javascript]]).
4. **A regra do `this` é de chamada, não de "escopo global".** `[external]` O `undefined` vale para toda função chamada solta no modo estrito, inclusive aninhada; o que decide é a forma da chamada (`f()`), não onde a função está ([[wiki/concepts/this-javascript]]). Verificado: `this === undefined` dá `false` sem a diretiva e `true` com ela. Com `call`/`apply`, o estrito também não converte primitivos: `f.call(5)` devolve `5`, não um `Number`.
5. **A mensagem do erro.** `[external]` O Chrome atual escreve `TypeError: Cannot set properties of undefined (setting 'name')`; versões antigas, `Cannot set property 'name' of undefined`, que é o que a aula lê (verificado no Node 22). É `TypeError`, não `ReferenceError` como na variável sem `var` ([[wiki/concepts/funcao-construtora-javascript]]).
6. **O "Fernando" que já estava no global.** Antes de chamar `Person` sem `new`, o console já mostra `name` como "Fernando": é o `window.name` dos vídeos anteriores, que persiste na aba ([[wiki/sources/javascript-ninja-js-no-browser]], [[wiki/concepts/window-e-bom]]). Inferência (alta).
7. **Hoje.** `[external]` Módulos ES e corpos de `class` já são estritos; uma `class` chamada sem `new` lança `TypeError` ("Class constructor cannot be invoked without 'new'") com ou sem a diretiva.
8. **Legenda.** Trocas principais: "da Silva"→Daciuk, "ISIS"/"sua equipe"/"e isso tudo"/"uso District"/"usa"/"eu uso e sei que"/"uso histórico"→use strict, "IP"/"IFE"/"infeliz"/"wi fi"/"Wi-Fi"→with, "próprio"/"Pop"/"POP3"/"portas"→prop, "diz"/"disse"→this, "definitivo"/"default"→undefined, "consultor pessoal"→construtor Person, "nem me lesionei e aí"→name, lastName e age, "mil"/"rio"/"uniu"→new, "Brasil"→browser, "Windows"→window, "campo global"→escopo global. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/with-javascript]]
- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/desestruturacao-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **"Não permite a declaração de Baghdadi seu estado"**: provavelmente "de variável sem o var", retomando o vídeo 01; literal.
- **"A gente vai ver agora o que é bom"**: provavelmente "o que é o with"; literal.
- **"3 1 3 2 4 3 2 3 3 3 3"**: digitação das propriedades e valores do objeto; literal.
- **"O mover primeiro"**, **"esse cara está mais competitivo"**, **"O chamado salto proferido aqui pra você"**: literais.
- **"Vai dizendo que de molde. O código não pode ser incluído com um estreitamento"**: leitura em voz alta de `Strict mode code may not include a with statement`; literal.
- **"Lembra do time do último desafio"**, **"em João Pessoa"**, **"o próximo como uma função da física"**, **"um empréstimo"**, **"o preço"**, **"a partir cima"**: todas falam do construtor `Person`, mas as palavras são incertas; literais.
- **"Nem me leve nem cliente"**, **"que name parece nem"**, **"o cinema"**, **"nem é"**: provavelmente `name`/`lastName`; literais.
- **"Deixando frente"**: provavelmente "of undefined" da mensagem antiga; literal.
- **"Dizer o desenvolvimento lindo"**, **"o que ele entende alguns problemas de acontecer"**: literais.
- O vídeo seguinte virou [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: `delete`, propriedades e parâmetros duplicados.
- O `with` volta em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]] (semana 20, vídeo 01), descrito como "sendo removido do JavaScript".

## Raw quotes

- "o with serve pra, digamos, diminuir o tamanho de um objeto"
- "eles podem se confundir com variáveis fora do escopo"
- "ele faz com que o this, ele seja undefined, ao invés de ficar pendurado no escopo global"
