---
type: source
title: "Array-like e EditorConfig (JavaScript Ninja, semana 22, vídeo 04)"
aliases: ["JavaScript Ninja array-like", "JS Ninja Array.prototype.forEach.call(arguments)", "JS Ninja editorconfig", "04 - Array-like, editorconfig"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, array-like, arguments, call, apply, prototype, foreach, reduce, editorconfig, padronizacao, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-array-like-e-editorconfig.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Array-like e EditorConfig (JavaScript Ninja, semana 22, vídeo 04)

## TL;DR

Último vídeo da semana 22 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Junta o [[wiki/sources/javascript-ninja-prototype|prototype]] com o [[wiki/concepts/call-e-apply-javascript|call e o apply]] para usar métodos de array em [[wiki/concepts/array-like-javascript|array-likes]]. Fecha com o EditorConfig e o desafio 22.

- **Os métodos moram no `Array.prototype`:** `concat`, `filter`, `forEach`, `map`... "estão todos pendurados no prototype", e dá para usá-los com `call`/`apply` "pra enganar, entre aspas, o JavaScript".
- **`arguments` é array-like:** tem itens indexados e `length`, mas `arguments.forEach` "não é a função", porque "não é um array de verdade". O resultado de `document.querySelectorAll` também ([[wiki/concepts/htmlcollection-e-nodelist]]); eles "não herdam daquele Array.prototype".
- **O segundo argumento do `forEach` é o `this` do callback:** `arr.forEach(fn, arguments)` mostra o `arguments` como `this`, mas itera só pelos 4 itens do array, não pelos 8 argumentos.
- **O truque:** `Array.prototype.forEach.call(arguments, function (item) { ... })` itera o `arguments` "como se ele fosse um array"; com `apply` o segundo argumento iria num array. O mesmo com `Array.prototype.reduce.call(arguments, ...)` para somar ([[wiki/concepts/metodos-de-array-javascript]]).
- **EditorConfig:** arquivo `.editorconfig` na raiz define fim de linha `lf`, newline final, `charset = utf-8`, indentação (espaço 4, ou tab) por tipo de arquivo. Vários editores leem nativo; outros precisam de plugin. Vale a partir do desafio 22 ([[wiki/concepts/editorconfig]]).

## Key Claims

### Métodos emprestados

- "Os métodos que a gente tem de array [...] eles estão todos pendurados no protótipo do array. E a gente consegue utilizar esses métodos junto com o call e junto com o apply."
- "Fazer com que ele transforme o array-like pra gente em array de verdade, para que a gente possa tê-los com essas propriedades de array."

### arguments, array-like

- `myFunction(1, 2, 3, 4, 5, 6)`: o `arguments` "tem seis itens, e ele tem a propriedade length", mas "arguments.forEach não é a função. Por quê? Porque o arguments, na verdade, não é um array de verdade; ele é um array-like [...] ele tem o formato de array".
- "Os elementos HTML [...] com o document.querySelectorAll [...] é como se fosse um agrupamento de elementos [...] que você pode utilizar como se fossem arrays", mas "eles não herdam daquele Array.prototype".
- Um `for` comum (`i = 0; i < arguments.length; i++`) itera "de 1 até 8, como exatamente o esperado".

### thisArg do forEach

- "Todos os métodos, forEach, map, filter, [...] você consegue passar um segundo parâmetro", que é "o this dentro" do callback. Sem ele, o `this` aparece `undefined` (a aula roda em modo estrito); com o array, "ele chama quatro vezes aqui o this".
- Passando o `arguments` como `this` num `forEach` do array de 4 itens com 8 argumentos: "ele vai somente até o 4 [...] O forEach está indo com a quantidade de itens que tem esse array".

### call e apply com o prototype

- `Array.prototype.forEach.call(arguments, function (item) { console.log(item) })`: "estou invocando forEach, passando o arguments como this para ele"; "eu consigo fazer a iteração como se ele fosse um array".
- Com `apply`, "esse parâmetro aqui teria que estar dentro de um array"; como é um só, `call` basta.
- `Array.prototype.reduce.call(arguments, function (acumulado, atual) { return acumulado + atual })` soma os argumentos, "exatamente a mesma coisa que eu utilizaria com [um array] normal".
- "A gente não precisa criar os nossos próprios métodos de reduce para utilizar com arguments [...] simplesmente utilizando o prototype e utilizando o call e o apply."

### EditorConfig

- "Não tem nada a ver com o JavaScript", mas "vai criar alguns padrões": fim de linha "um tipo LF", inserir final de linha "true ou false", `charset`.
- Com o `.editorconfig` "na raiz do meu projeto", os arquivos casados com cada seção seguem o padrão: JS com `charset` UTF-8 e "indentação do estilo espaço, com tamanho de 4"; outros com tab.
- "A gente vai começar a utilizar a partir [...] do nosso desafio 22." Alguns editores "não precisam de plugin"; para os outros, o site lista como instalar.
- "Vamos nos manter sempre um padrão de codificação [...] Estamos nas retas finais." Desafio da semana 22 lançado.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para array-like nem para o EditorConfig (`references/dev-tooling-ecosystem.md` cobre hooks e lint, não o `.editorconfig`). Precisões `[external]` pela MDN e por editorconfig.org, demos no Node 22.23.

1. **Hoje, `Array.from` e spread.** `Array.from(arguments)` e `[...arguments]` (ES2015) convertem o array-like de vez (verificado: `Array.from(arguments).map(x => x * 2)` dá `[2, 4, ..., 12]`). Em função nova, o rest parameter (`...args`) já é um array de verdade e dispensa o `arguments` ([[wiki/concepts/arguments-javascript]]). `Array.prototype.x.call(arrayLike)` segue útil quando não se quer copiar.
2. **NodeList tem `forEach`.** O `NodeList` de `querySelectorAll` ganhou `forEach` nos navegadores modernos `[external]` ([MDN, NodeList.forEach](https://developer.mozilla.org/en-US/docs/Web/API/NodeList/forEach)); `map`, `filter` e `reduce`, não. `HTMLCollection` não tem nenhum ([[wiki/concepts/htmlcollection-e-nodelist]]).
3. **"Não é uma função"** é literal: `arguments.forEach` é `undefined` (verificado), e chamar `undefined` dá `TypeError`.
4. **`thisArg` com arrow function é ignorado:** arrow herda o `this` do escopo ([[wiki/concepts/arrow-functions]]). Sem `thisArg`, o `this` do callback é `undefined` no estrito e o global fora dele (verificado).
5. **Métodos genéricos.** A especificação define a maioria dos métodos de `Array.prototype` como genéricos: só precisam de `length` e índices, por isso o "enganar" funciona ([[wiki/concepts/array-like-javascript]]).
6. **EditorConfig.** As chaves reais são `end_of_line`, `insert_final_newline`, `charset`, `indent_style`, `indent_size`, mais `root = true` no arquivo do topo; seções por glob (`[*.js]`) `[external]` ([editorconfig.org](https://editorconfig.org/)). VS Code precisa de extensão; JetBrains, Visual Studio e GitHub leem nativo. Prettier também lê o `.editorconfig`.
7. **Legenda.** Trocas principais: "a raiz lá"/"uma lei"→array-like, "Harry"/"rei"/"rede"/"homem"/"carro"→array, "Harry Potter"→Array.prototype, "kit"/"foi hit"/"fait"/"feitiço"/"foi"→forEach, "Mac"→map, "deduzi"/"Windows"→reduce, "COL"/"pau"/"Google"/"qual"→call, "pai"/"player"/"aplicativo"/"offline"→apply, "argumento(s)"→arguments, "lei"/"link"→length, "editor eu confio"/"editor com filho"/"editor configure"→EditorConfig, "chat F8"→charset UTF-8, "ideia da ação"/"tentação"→indentação, "Truffaut se"→true ou false. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/array-like-javascript]]
- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/editorconfig]]

## Open Questions

- **"array-like"** (legenda: "a raiz lá", "uma lei"), **"prototype"** (legenda: "para portanto"), **"de array"** (legenda: "diarreia"), **"concat"** (legenda: "com Kate"), **"forEach"** (legenda: "foi hit", "kit", "feitiço", "foi"), **"lastIndexOf"** (legenda: "léxicos off"), **"document.querySelectorAll"** (legenda: "documento ponto quais se ou"), **"reduce"** (legenda: "Windows", "deduzi"), **"enganando o JavaScript"** (legenda: "vingando em vez de scripting"), **"forEach do Array.prototype"** (legenda: "fora de Rei Prototype"), **"índices"** (legenda: "ainda que sei"), **"array"** (legenda: "carro"), **"teu editor"** (legenda: "território"), **"Sou Fernando Daciuk"** (legenda: "sofreram no Brasil"), **"o apply"** (legenda: "offline"), **"indentação"** (legenda: "ideia da ação", "tentação"): média.
- **"Convenceu com o uso disso"**, **"novela"**, **"criou animais"**, **"ainda que só de homem"**, **"pode pintar"**, **"uma relíquia"** (talvez "um array-like"), **"O que eu achei lá e lá"** (talvez "O que é array-like? É"), **"as de..."**, **"todos os dados"** (talvez "divs"), **"uma rendibilidade"**, **"tirar esses caras"**, **"aquilo foi o último colocado"**, **"o site"/"do site"** (talvez o `forEach`), **"Por outro lado, é bem diferente disso"**, **"nenhuma propriedade branca"**, **"no passado"**, **"que o indique"**, **"o link do meu amigo"**, **"eu dou com o acessório para o lobby não é violento se é"** (provavelmente `i++` e `console.log(arguments[i])`), **"do meu estado"**, **"outro prototype, outro aqui"**, **"o de que só para você"**, **"de que o falei"**, **"é muito difícil precisar dele"**, **"do meu olho"**, **"esse mundo"**, **"num resumo"**, **"com o pessoal do futebol. Jesus"**, **"com a renda normal"**, **"um amigo ai guerra"**, **"outro dois pontos"**, **"a Dilma"** (talvez "o arguments"), **"do meu produto"**, **"configurado editor"**, **"JavaScript, Python"**, **"eu voltei"**, **"do 29"**, **"de bebê digite o cordel lá eu tiver um entalhe de Maio este legado histórico"** e **"um buraco de boxe, Eclipse, Mac mini Edition, by Comodo"** (listas de editores), **"eu consigo um ponto onde"**, **"tirando e baixando atividade"**, **"Abro o baixo no vídeo Bambi comendo muito"**: literais.

## Raw quotes

- "eles estão todos pendurados no prototype"
- "o arguments, na verdade, não é um array de verdade; ele é um array-like"
- "Eu consigo fazer a iteração como se ele fosse um array"
