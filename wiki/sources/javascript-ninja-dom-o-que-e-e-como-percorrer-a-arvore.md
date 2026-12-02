---
type: source
title: "O que é DOM e como percorrer os elementos da árvore (JavaScript Ninja, semana 26, vídeo 01)"
aliases: ["JavaScript Ninja o que é DOM", "JS Ninja parentNode childNodes", "JS Ninja firstChild lastChild nextSibling", "01 - O que é DOM e como percorrer os elementos da árvore"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, travessia-do-dom, parentnode, childnodes, firstchild, lastchild, nextsibling, previoussibling, nodelist, no-de-texto, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# O que é DOM e como percorrer os elementos da árvore (JavaScript Ninja, semana 26, vídeo 01)

## TL;DR

Primeiro vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 14 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. A semana anterior "tivemos apenas o nosso desafio", e esta promete "uma enxurrada de conteúdo" sobre a API do [[wiki/concepts/dom|DOM]].

- **O que é:** Document Object Model, o documento HTML ou XML "em formato de objeto". A API não é só de JavaScript, mas no navegador ela permite manipular a página "em tempo real". Cada elemento vira um nó, numa árvore "como uma árvore genealógica": `document` → `html` → `head`/`body` → filhos.
- **Subir:** `parentNode` devolve o pai (`main.parentNode` é o `body`).
- **Descer:** `childNodes` devolve uma NodeList ([[wiki/concepts/array-like-javascript|array-like]], não array). Com três filhos visíveis, o `main` mostra **sete**: cada quebra de linha entre tags é um nó de texto ([[wiki/concepts/travessia-do-dom]]).
- **Pontas:** `firstChild` e `lastChild` costumam devolver esse texto em branco; colando as tags, passam a devolver o `header` e o `footer`.
- **Lados:** `nextSibling` e `previousSibling`; sem irmão, `null`.
- **Regra do curso, de novo:** selecionar por `data-js`, não por classe ou id.

## Key Claims

### O DOM

- "DOM significa Document Object Model, ou Modelo do documento em formato de objeto", sempre que há página HTML ou documento XML e se trabalha com JavaScript.
- "A API do DOM não serve somente para JavaScript. Ela funciona também para outras linguagens de programação." O JavaScript, por rodar no browser junto com a página, manipula "de uma forma mais fácil [...] mais prática [...] mais rápida".
- "A API do DOM transforma cada elemento em um nó. E esse nó você consegue manipular separadamente."
- "Tudo começa no document"; o elemento principal é o `html`; `head` e `body` são filhos dele; `a` e `h1` são "irmãos e filhos de body". "É como uma árvore genealógica."
- Até aqui o curso viu como selecionar elementos e atrelar eventos, "mas a gente ainda não viu como é percorrer os elementos".

### parentNode

- "Ele vai pegar o nó que é pai daquele que você está selecionando." `main.parentNode` → `body`.
- A seleção da demo usa `document.querySelector`; "por padrão, não vamos manipular elementos utilizando classes", e sim o atributo `data-js` ([[wiki/concepts/atributos-data-html]]).

### childNodes e o nó de texto em branco

- `main.childNodes` "retorna uma NodeList", que "não é um array": "coisas que não são array, mas são parecidos" ([[wiki/concepts/htmlcollection-e-nodelist]]).
- O `main` tem `header`, `section` e `footer`, mas a lista diz sete. O primeiro é um `text` cujo valor é "simplesmente o enter apertado, ou seja, uma quebra de linha". "A cada quebra de linha [...] elas também são contadas como nós filhos."
- Com texto solto antes do `header`, esse texto (com os enters em volta) vira o primeiro filho. "Se eu remover esse espaçamento e juntar a tag header com a tag main", o primeiro filho passa a ser o `header`.
- "Muito cuidado com isso quando for fazer uma manipulação utilizando o childNodes."

### firstChild, lastChild, nextSibling, previousSibling

- `firstChild` traz o primeiro filho, aqui "um text em branco"; sem espaço, o `header` com a classe `main-header`. "O primeiro filho, então, pode variar conforme o espaço."
- `lastChild`, "exatamente o último filho": um `text` pela quebra antes do `</main>`; sem ela, o `footer`.
- `nextSibling` mostra o irmão: o `text`; sem espaço, o `script` (que também é tag e pode ser manipulada).
- `previousSibling` pega o irmão anterior: `text` com quebra, `null` "porque ele não tem irmão". Numa `section`, sem o texto entre as duas, o irmão anterior é o `header`.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para a API do DOM. Precisões `[external]` pelo DOM Standard (WHATWG) e pela MDN; demos no navegador embutido (Chrome 156, página local em 127.0.0.1).

1. **Não é só elemento que vira nó.** Texto, comentário, o próprio `document` e o doctype também são nós. Verificado: `document.documentElement.previousSibling` é o doctype (`nodeType` 10), então o `html` não é o único filho do `document` ([[wiki/concepts/tipos-de-no-dom]]).
2. **Os sete filhos conferem.** Numa marcação indentada igual à da aula, `main.childNodes.length` deu 7 e `main.children.length` deu 3; o primeiro nó é `#text` com valor `"\n    "`. Os nós de espaço em branco nascem do parser, não do JavaScript ([[wiki/concepts/travessia-do-dom]]).
3. **`childNodes` é NodeList viva.** Verificado: guardando a lista e anexando um texto ao `main`, o `length` foi de 7 para 8 sem nova consulta. É o contrário do `querySelectorAll`, que o curso escolheu por ser estático ([[wiki/concepts/htmlcollection-e-nodelist]]).
4. **"API do DOM para outras linguagens"** é correto: o DOM é especificado em Web IDL, neutro de linguagem; há implementações como `xml.dom.minidom` (Python) e `org.w3c.dom` (Java).
5. **Para pular os brancos** já existem `children`, `firstElementChild`, `nextElementSibling` e afins, que a aula mostra no vídeo 03 ([[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]). Juntar as tags para "consertar" a travessia deixa o código frágil a qualquer reformatação.
6. **Legenda.** Trocas principais: "aptidão"/"estado aptidão"/"Baidu"/"dou"→API do DOM/DOM, "Brasil"→browser, "Bali"/"Bari"/"baile"→body, "Red"/"rádio"/"RAD"/"e-reader"→head/header, "Taito"→title, "parente NowDigital"/"parente noite"→parentNode, "chapéu de notebook"/"tio Donald"/"Chad Mendes"/"Chega de nudes"→childNodes, "Manoel de lixo"→uma NodeList, "Texas"→text, "foi cafés"→firstChild, "de chat"/"Shard"→lastChild, "Next Tici Bling"→nextSibling, "prédio simbólico"→previousSibling, "homem"/"mim"/"meio"→main, "sex shop"/"sexo"→section, "futuro"/"futebol"/"folder"→footer. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/dom]]
- [[wiki/concepts/travessia-do-dom]]
- [[wiki/concepts/tipos-de-no-dom]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/array-like-javascript]]
- [[wiki/concepts/atributos-data-html]]

## Open Questions

- **"API do DOM"** (legenda: "aptidão", "estado aptidão", "Baidu", "o apelido", "pedido"), **"browser"** (legenda: "Brasil"), **"manipular elementos do DOM"** (legenda: "elementos do jogo"), **"Os filhos de HTML são o elemento body e o elemento head"** (legenda: "Bali e o elemento do RAD está"), **"a e h1 são irmãos"** (legenda: "Agora são irmãos"), **"meta de charset"** (legenda: "meta de 7"), **"com a classe main-content"** (legenda: "com o Atlético entrei"), **"com a classe main-footer"** (legenda: "com matérias mal"), **"data-js"** (legenda: "da pessoa aparece"), **"uma NodeList"** (legenda: "mandou ele disse que"), **"o text, se olhar o data dele"** (legenda: "Texas era só o data dele"), **"o enter apertado"** (legenda: "o interpretado"), **"retornar null"** (legenda: "retornando"): média.
- **"como aquela mão"**, **"um laço em mãos dentro do a"**, **"eu tenho um texto, a, e eu tenho um texto, não"**, **"quatro HTML"**, **"da Red Bull de body"**, **"com atletas em header, e tenho um lado algum atleta"**, **"até que a main é o body"** (legenda: "em meio ao baile"), **"quando a gente fica feliz aqui"**, **"Eles devem olhar para a gente"**, **"Isso não significa muito significado"**, **"medo de vir main no barco"**, **"por lá isso, clique aqui"**, **"da classe que deu errado também"**: literais.

## Raw quotes

- "É como uma árvore genealógica."
- "Então muito cuidado com isso quando for fazer uma manipulação utilizando o childNodes."
- "A cada quebra de linha [...] elas também são contadas como filho."
