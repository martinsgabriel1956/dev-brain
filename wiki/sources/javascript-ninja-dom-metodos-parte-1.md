---
type: source
title: "Percorrer DOM, métodos, parte 1 (JavaScript Ninja, semana 26, vídeo 04)"
aliases: ["JS Ninja appendChild insertBefore", "JS Ninja cloneNode", "JS Ninja hasChildNodes", "04 - Percorrer DOM - Métodos - parte 1"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, appendchild, insertbefore, clonenode, haschildnodes, queryselectorall, manipulacao-do-dom, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-metodos-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Percorrer DOM, métodos, parte 1 (JavaScript Ninja, semana 26, vídeo 04)

## TL;DR

Quarto vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Primeiros métodos que mudam a árvore ([[wiki/concepts/criacao-de-elementos-dom]]).

- **`pai.appendChild(no)`:** põe o nó no final do pai. Com um elemento que já está na página, ele **sai** de onde estava: o `header` vai parar no fim do `main-content`.
- **`pai.insertBefore(novo, referencia)`:** insere antes do nó de referência, aqui o `firstChild` (texto) do `main-content`, e o `header` vira o primeiro item.
- **`no.cloneNode(true | false)`:** `true` copia com todo o conteúdo; `false` traz "só a casca". Anexar o clone não remove o original: `querySelectorAll('header').length` vai a 2.
- **`no.hasChildNodes()`:** `true` se há qualquer filho, inclusive texto. Um `h1` sem texto dá `false`.

## Key Claims

### appendChild

- "Append significa você pegar um elemento e colocar dentro dele, no final daquele elemento. Você vai passar por parâmetro quem é o child."
- `mainContent.appendChild(header)`: "Ele vai simplesmente mover o meu header para o final."
- "Aquele elemento que já existe, ele é removido do lugar onde ele está colocado, e feito o append dele no lugar onde você manda ele." É como arrastar no painel Elements: "ele move de um lugar para o outro".
- Elemento que ainda não existe: "a gente vai ver depois" (vídeo 05).

### insertBefore

- "Recebe dois parâmetros. O primeiro é o node que vai ser inserido, e o segundo parâmetro é antes de quem ele vai ser inserido."
- `mainContent.insertBefore(header, mainContent.firstChild)`: "o primeiro elemento que tenho aqui é o header. Então o nosso código funcionou da forma como esperávamos."

### cloneNode

- "Ele vai clonar um nó que a gente já tem." O booleano pergunta "se você quer copiar o conteúdo".
- `document.querySelectorAll('header')` devolve "o array-like [...] que vai ter a propriedade length": 1 antes, 1 depois de só clonar ("a gente não inseriu esse cara no nosso DOM"), 2 depois de `mainContent.appendChild(cloneHeader)`.
- "Agora ele não removeu o header daqui [...] porque ele fez um clone dele."
- Com `false`, "o header vem vazio. Ele traz a casca". "Dificilmente você vai precisar disso."

### hasChildNodes

- "Ele vai verificar se aquele elemento, ele tem algum filho." `h1.hasChildNodes()` → `true` "porque tem texto dentro dele"; sem o texto, `false`.
- "É um método, então uma função, precisa dos parênteses."
- "Esse tipo de... hasChildNodes vai verificar se ele tem nós de texto ou não."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para o DOM. Precisões `[external]` pelo DOM Standard e pela MDN; demos no Chrome 156.

1. **Um nó só tem um lugar.** Verificado: `mainContent.appendChild(header)` devolveu o próprio `header` (`ret === header`), que virou o `lastElementChild` do `main-content`, e o primeiro filho elemento do `main` passou a ser a `section`. `insertBefore` também move ([[wiki/concepts/criacao-de-elementos-dom]]).
2. **`insertBefore(no, null)` anexa no fim** (verificado). Não existe `insertAfter`; o idioma ES5 é `pai.insertBefore(novo, ref.nextSibling)`, e hoje `ref.after(novo)`.
3. **`cloneNode` não leva os listeners.** Verificado: com um `click` registrado por `addEventListener` no `h1`, clicar no `h1` do clone não disparou nada. Atributos e handlers inline (`onclick="..."`) são copiados. O clone também duplica `id`, que deixa de ser único ([[wiki/concepts/event-listener-javascript]]).
4. **Sem argumento, `cloneNode()` é raso.** O padrão hoje é `false`; navegadores antigos exigiam o argumento, e uma versão do DOM4 chegou a usar `true`, então vale sempre passar. Verificado: `header.cloneNode()` sem argumento tem 0 filhos.
5. **`hasChildNodes()` conta o espaço em branco.** Verificado: o `header` indentado e o `h1` com texto dão `true`; um `p` recém-criado dá `false`. Para saber se há elementos filhos, `childElementCount > 0` ([[wiki/concepts/travessia-do-dom]]).
6. **APIs novas.** `append(...nós ou strings)`, `prepend`, `before`, `after` e `replaceWith` aceitam vários nós e texto direto; `appendChild` aceita um nó só e devolve ele.
7. **Legenda.** Trocas principais: "aprende tilt"/"aprende fato"/"apelo"/"app"/"aparente chat"/"uma pizzaria"→appendChild, "Insert Before"/"site que foi"/"7 B"/"sexo fora"→insertBefore, "condenou"/"quando noite"/"Cony"/"Corgo"→cloneNode, "muito truque"/"mútuo"→true, "falsidade"/"falso"→false, "resto de nós"/"resto do noite"/"notícia"→hasChildNodes, "e-reader"/"Rei"/"recado"/"mercado"→header, "incompetente"/"encontrei"/"encontro"/"contém"→main-content, "Harry Lee"→array-like, "quarto seletor"→querySelectorAll. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/criacao-de-elementos-dom]]
- [[wiki/concepts/travessia-do-dom]]
- [[wiki/concepts/array-like-javascript]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/dom]]

## Open Questions

- **"de que ele... adiciona um filho"** (legenda: "de que ele deixou um filho"), **"elemento.appendChild"** (legenda: "Ponto a está aprende"), **"quem é o child"** (legenda: "quem altitude"), **"var header = document.querySelector"** (legenda: "trabalhava em documento ponto Selecta"), **"main-content.appendChild"** (legenda: "me encontrei ontem à tarde"), **"Bom, a gente vai ver depois"** (legenda: "bom incentivo à vida pois"), **"main-content, firstChild"** (legenda: "conta. Seguida. Foi esse jeito"), **"o segundo, que vai ser inserido"** (legenda: "dois fiquem bem inserido"), **"ou false, de parâmetro booleano"** (legenda: "ou falta de parâmetro"), **"cloneHeader"** (legenda: "em queda adiciona"), **"Ele traz a casca"** (legenda: "ele trai sarcástica"), **"hasChildNodes, true"** (legenda: "já era de noite"): média.
- **"Eu me engana, que eu vou fazer"**, **"o último texto 2"**, **"A gente não faz text"**, **"Bom humor"** e **"o edital, que começa"** (o trecho que apresenta o `cloneNode`), **"Continuo achando"**, **"Me diga o que eu vou fazer: eu vai pressionar ele"**, **"um outro meio, médio"**, **"ele é até então"**, **"Até que mais"**, **"daquele nó presente"**, **"vou criar um deputado"**: literais.

## Raw quotes

- "Aquele elemento que já existe, ele é removido do lugar onde ele está colocado, e feito o append dele no lugar onde você manda ele."
- "Ele traz a casca."
- "É um método, então uma função, precisa dos parênteses."
