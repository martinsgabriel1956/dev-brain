---
type: source
title: "Percorrer DOM, propriedades, parte 2 (JavaScript Ninja, semana 26, vídeo 03)"
aliases: ["JS Ninja children firstElementChild", "JS Ninja childElementCount", "JS Ninja hasAttribute hasAttributes", "03 - Percorrer DOM - Propriedades - parte 2"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, travessia-do-dom, children, htmlcollection, firstelementchild, nextelementsibling, childelementcount, hasattribute, hasattributes, naming, w3c, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-propriedades-de-no-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Percorrer DOM, propriedades, parte 2 (JavaScript Ninja, semana 26, vídeo 03)

## TL;DR

Terceiro vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. As versões da [[wiki/concepts/travessia-do-dom|travessia]] que ignoram texto e comentário, e os dois primeiros métodos de atributo.

- **`children`:** só os filhos que são elementos, numa [[wiki/concepts/htmlcollection-e-nodelist|HTMLCollection]]. A aula diz que "não é padronizada" pela [[wiki/entities/w3c|W3C]], mas que é muito usada e segura.
- **Só elementos:** `firstElementChild`, `lastElementChild`, `nextElementSibling` e `previousElementSibling` pulam o texto em branco que atrapalhava no vídeo 01.
- **`childElementCount`:** quantos filhos elementos há; "exatamente o mesmo que o `children.length`".
- **`hasAttribute(nome)`:** `true` se o elemento tem aquele atributo (`class`, `data-js`), `false` se não (`id`).
- **`hasAttributes()`:** `true` se tem qualquer atributo.
- **Nome de booleano:** métodos que devolvem booleano começam com `is` ou `has`, e o DOM segue o padrão ([[wiki/concepts/naming]]).

## Key Claims

### children

- "Essa propriedade não faz parte da especificação da W3C, que é o órgão que padroniza a especificação da API do DOM. Apesar de não ser padronizada, ela é bastante utilizada, e ela é muito suportada."
- Comparado ao `childNodes` (NodeList com texto e comentário), o `children` "não traz aquele tipo de nós que são um texto, do comentário. Ele traz simplesmente nó HTML. Por isso ela é chamada uma HTMLCollection."
- "Você pode usar tranquilamente, sem problemas."

### Os irmãos e filhos "elemento"

- "Essas propriedades [...] não trazem os nós de texto e nós do comentário. Elas trazem somente os nós que são elementos."
- `mainContent.firstChild` é a quebra de linha; `mainContent.firstElementChild` é a `section`: "tem um comentário, tem um texto, mas JavaScript [...] ignora e pega somente a section". No `main`, devolve o `header`.
- Uso: "quando eu precisar fazer uma manipulação de nós do DOM, que queira ignorar simplesmente nós de texto, ou nós de comentário".
- `lastElementChild` "faz exatamente a mesma coisa", com o último. `mainHeader.nextSibling` é um text; `mainHeader.nextElementSibling` é a `section`. O `previousElementSibling` "funciona exatamente da mesma forma".

### childElementCount

- "A quantidade de elementos HTML que tem. Nesse caso, é 3." Igual a `children.length`, porque `children` traz "objetos de HTMLCollection".

### hasAttribute e hasAttributes

- `hasAttribute`: "você vai passar o nome de um atributo para verificar se aquele elemento, ele tem um atributo específico". No `main` com `class` e `data-js`: `class` → `true`, `id` → `false`, `data-js` → `true`.
- Lembrando a aula de boas práticas: funções que retornam booleano "devem ter nomes que começam com is, começam com has [...] o has é o verbo ter". "O JavaScript, ele segue [...] esse mesmo padrão."
- `hasAttributes`, "com o s no final", "verifica se aquele elemento, ele tem qualquer atributo". O `p` dentro da `section` → `false`; o pai com atributo → `true`.

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para o DOM. Precisões `[external]` pelo DOM Standard e pela MDN; demos no Chrome 156.

1. **`children` é padrão hoje.** Começou como extensão do Internet Explorer e entrou no DOM4 da W3C e no DOM Standard do WHATWG, no mixin `ParentNode` (junto com `firstElementChild`, `lastElementChild` e `childElementCount`). `nextElementSibling` e `previousElementSibling` estão em `NonDocumentTypeChildNode`. As cinco vieram da Element Traversal Specification (W3C, 2008). A "não padronização" da aula é histórica ([[wiki/entities/w3c]]).
2. **Quem padroniza o DOM hoje é o WHATWG.** O DOM Standard é um "living standard" do WHATWG; desde o acordo de 2019, a W3C publica snapshots dele em vez de manter uma especificação própria.
3. **Verificado:** `main.children` é `HTMLCollection` (viva), `main.childNodes` é `NodeList`; `children.length` e `childElementCount` deram 3; `hasAttribute('class')` `true`, `hasAttribute('id')` `false`; `h1.hasAttributes()` `false`, `main.hasAttributes()` `true`.
4. **`hasAttribute` não lê o valor.** `class=""` ainda conta como presente; para o valor, `getAttribute` (vídeo 06, [[wiki/concepts/atributos-vs-propriedades-dom]]).
5. **Prefixos `is`/`has`:** a convenção também aparece em `Array.isArray`, `Number.isNaN`, `hasOwnProperty`, `hasChildNodes` ([[wiki/sources/javascript-ninja-dom-metodos-parte-1]]) e `isConnected`.
6. **Legenda.** Trocas principais: "todo ano"/"tio"/"lixo"/"tirou do Enem"→children, "foi esse elemento"/"foi ela mente"/"flash LED ela foi"→firstElementChild, "leste elemento"→lastElementChild, "deste elemento simbólico"/"muito simbólico"→nextElementSibling, "prédio os elemento simbólico"→previousElementSibling, "Shield ela Kautsky"/"ela mente Walt"→childElementCount, "Tio Rei ponto lei"/"ano ponto lei"→children.length, "RS Belt"/"rapaz eu tiro meu time"→hasAttribute, "REST Belt está"/"rezas e atributos"/"Bildt"→hasAttributes, "Clécio"→class, "isso"/"o resto"→is/has, "HTML Collection"→HTMLCollection. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/w3c]]: citada como o órgão que padroniza o DOM.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/travessia-do-dom]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/atributos-vs-propriedades-dom]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/atributos-data-html]]

## Open Questions

- **"padroniza"** (legenda: "padronizar"), **"browsers"** (legenda: "brasileiros"), **"childNodes"** (legenda: "cara de todos"), **"NodeList"** (legenda: "no de List"), **"é chamada uma HTMLCollection"** (legenda: "achou uma HTML Collection"), **"main-content"** (legenda: "uma incompetente", "bem contente", "mim conta", "encontrei"), **"de texto"** (legenda: "e ter esse software"), **"um atributo chamado data-js"** (legenda: "Data JS"), **"true"** (legenda: "olhando"), **"retornando"** (legenda: "preparando"), **"sabe que o JavaScript"** (legenda: "saber ver com JavaScript"), **"amarelinha"**, **"No próximo vídeo"** (legenda: "Pra sua vida"): média.
- **"está tudo o que você quer ser"**, **"era salteadores e levei NodeList"**, **"estourando aqui por meio"**, **"Está errado"** (provavelmente "está certo"), **"Eu colocar aqui o nosso sublinhe"**, **"de cauda"**, **"que mudam"**, **"começam com Red"**, **"porque foi que o attribute subiu"**, **"ele tem qualquer atributo errado"** (provavelmente "certo?"), **"Esse atributo é um atributo do qual"**: literais.

## Raw quotes

- "Apesar de não ser padronizada, ela é bastante utilizada, e ela é muito suportada."
- "Elas trazem somente os nós que são elementos mesmo."
- "No caso, o has é o verbo ter."
