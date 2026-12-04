---
type: concept
title: "Protótipos e cadeia de protótipos (JavaScript)"
aliases: ["prototype", "Object.prototype", "cadeia de protótipos", "encadeamento de protótipos", "prototype chain", "herança prototípica", "prototypal inheritance", "Object.create", "__proto__", "Object.getPrototypeOf", "hasOwnProperty", "shadowing", "herança pai e filho"]
date_created: 2026-11-27
date_updated: 2026-12-04
source_count: 11
tags: [javascript, objetos, prototipo, heranca, object-create]
skill: lang-dynamic
status: stub
---

# Protótipos e cadeia de protótipos

Todo objeto tem um link interno (`[[Prototype]]`) para outro objeto ou `null`. Ao ler uma propriedade que o objeto não tem, o motor procura no protótipo, depois no protótipo dele, até `null`: a **cadeia de protótipos**. Nada é copiado; é delegação na leitura. `[external]` https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain

```js
Object.getPrototypeOf({}) === Object.prototype       // true
Object.getPrototypeOf([]) === Array.prototype        // true
Object.getPrototypeOf(Array.prototype) === Object.prototype  // true
Object.getPrototypeOf(Object.prototype)              // null: fim da cadeia
Object.create({ a: 1 }).a                            // 1, herdado
Object.create(null)                                  // sem protótipo: nem toString
Object.create()                                      // TypeError: Object prototype may only be an Object or null: undefined
```

Verificado no Node 22.23.

## Duas coisas com nome parecido

- **`F.prototype`** é uma propriedade de funções construtoras: o objeto que vira protótipo das instâncias de `new F()`. `Object.prototype`, `Array.prototype`, `String.prototype`.
- **O protótipo de um objeto** (`Object.getPrototypeOf(obj)`, ou o legado `obj.__proto__`) é o link interno. `({}).prototype` é `undefined`.

## Armadilhas

- `for...in` e o operador `in` enxergam a cadeia; `Object.keys` e `Object.hasOwn`, não ([[wiki/concepts/for-in-javascript]]).
- Mexer em `Object.prototype` afeta todos os objetos: é o vetor de *prototype pollution* em merges de input do usuário `[skill: lang-dynamic]` (`references/nodejs-security.md`). `Object.create(null)` serve de dicionário sem chaves herdadas.
- **Shadowing.** Atribuir `filho.x` cria `x` próprio no filho e esconde o do pai; o pai não muda. `delete filho.x` faz o herdado reaparecer.
- **Próprias × herdadas:** `Object.hasOwn(obj, k)` (ES2022) ou `obj.hasOwnProperty(k)`, que não existe em `Object.create(null)`.
- `class` (ES2015) é sintaxe sobre essa cadeia ([[wiki/concepts/programacao-orientada-a-objetos]]).

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], o `Object.create` sem argumento dá o erro do protótipo e abre o assunto: "cada vez que você cria um objeto, ele herda do seu próprio protótipo", acessível por `Object.prototype`; Array, RegExp e os demais "herdam Object.prototype. [...] Isso se chama encadeamento de protótipos", e ele é "o pai [...] todos os objetos vão herdar dele". A aula mistura `Object.prototype` (o objeto no topo) com o protótipo de cada objeto e não cita `Object.create(null)`. Continua no vídeo seguinte, sobre `Object.create`.

Relacionado: [[wiki/concepts/objetos-javascript]], [[wiki/concepts/wrapper-objects-javascript]] (autoboxing usa `String.prototype`).

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], a cadeia na prática: `obj2 = Object.create(obj)` aparece vazio mas lê `obj2.x`; `obj.x = 2` aparece no filho, `obj2.x = 3` não muda o pai ("o objeto pai não muda [...] mas o objeto filho muda"); `obj3 = Object.create(obj2)` vê o que `obj2` muda. `Object.create({})` e o literal herdam `toString` de `Object.prototype`. `[external]` Atribuir no filho cria propriedade própria que esconde a do pai (*shadowing*), verificado; a aula descreve como "modificar o valor que herdou".

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], `isPrototypeOf` testa a cadeia: `obj.isPrototypeOf(obj3)` é verdadeiro mesmo sem herança direta, e `obj3.isPrototypeOf(obj4)` passa a ser depois de `Object.create(obj3)`. A aula erra ao dizer que "o protótipo é sempre o objeto principal": o de `obj3` é `obj2` (verificado), e `obj2.isPrototypeOf(obj3)` também dá `true`.

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], "uma implementação diferente em cada tipo de objeto": o `toString` de um array junta os itens, o de um objeto dá `[object Object]`. `[external]` É *shadowing* na cadeia: `Array.prototype` tem `toString` próprio (`hasOwnProperty('toString')` é `true`, verificado), que esconde o de `Object.prototype`; `Object.prototype.toString.call([])` dá `[object Array]`.

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], o construtor com `new` aparece sem o `prototype`. `[external]` O `new` liga a instância a `Construtor.prototype`, que é onde os métodos compartilhados devem ficar ([[wiki/concepts/funcao-construtora-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], `length` é chamada de "a única propriedade" do objeto `String`. `[external]` Os métodos (`charAt`, `replace`, `split`...) não estão na string: ficam em `String.prototype`, alcançado pelo wrapper ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 22, vídeos 03 e 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-prototype]], o protótipo pelo construtor: `MyFunction.prototype.fullName` vira método das instâncias; adicionar ao protótipo depois do `new` aparece nelas ("mantém esse objeto vivo", verificado); a leitura procura "no objeto" e depois "no protótipo", então `this.age` própria esconde `prototype.age` (shadowing, verificado). A aula volta a chamar `Array.prototype` de "protótipo do array". Em [[wiki/sources/javascript-ninja-array-like-e-editorconfig]], os métodos "pendurados no prototype" emprestados a [[wiki/concepts/array-like-javascript|array-likes]] com `call`.

## No JavaScript Ninja, semana 27, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], `Array.prototype.toString` dá `"1,2,3"` e esconde o de `Object.prototype`; pegar o de `Object.prototype` com `call` devolve `[object Array]` ([[wiki/concepts/object-prototype-tostring-javascript]]).

## Key sources

- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: Object.create sem argumento, Object.prototype, encadeamento de protótipos
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: Object.create(obj), pai × filho, cadeia de três, toString herdado, hasOwnProperty
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: isPrototypeOf em qualquer elo; "protótipo é sempre o principal" é erro
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: Array.prototype.toString esconde o de Object.prototype
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: new sem prototype (a aula não mostra a ligação)
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: métodos de string em String.prototype
- [[wiki/sources/javascript-ninja-prototype]]: JavaScript Ninja, semana 22, vídeo 03: Construtor.prototype, protótipo vivo, ordem de leitura
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: métodos de Array.prototype usados com call
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: Object.prototype.toString emprestado para ler o tipo

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]], a herança com `extends` "é comparável a protótipos", o que está certo: `class` monta a mesma cadeia ([[wiki/concepts/classes-javascript]]). O PDF ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]) erra ao dizer que classes "substituem funções construtoras e protótipos": não substituem protótipos, são feitas deles.

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]
- [[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]
