---
type: source
title: "JS no browser, parte 2: prompt, confirm, alert e o DOM (JavaScript Ninja, semana 20, vídeo 02)"
aliases: ["JavaScript Ninja confirm e DOM", "JS Ninja getElementById, getElementsByClassName, getElementsByTagName", "02 - JS no browser - parte 2"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, window, prompt, confirm, alert, document, dom, getelementbyid, getelementsbyclassname, getelementsbytagname, htmlcollection, array-like, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-js-no-browser-confirm-e-dom.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# JS no browser, parte 2: prompt, confirm, alert e o DOM (JavaScript Ninja, semana 20, vídeo 02)

## TL;DR

Segundo vídeo da semana 20 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 14 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha os diálogos de `window` e entra no [[wiki/concepts/dom|DOM]].

- **`prompt` com nome:** `var name = prompt('Qual seu nome?')`; se tem valor ("um valor truthy"), loga "Olá, Fernando"; no Cancelar, cai no `else` e loga "não respondeu" ([[wiki/concepts/alert-confirm-prompt]], [[wiki/concepts/truthy-e-falsy]]).
- **`confirm`:** pergunta sem campo de entrada, para confirmar "uma deleção"; devolve boolean: OK dá `true`, Cancelar `false`. A aparência muda por navegador (Chrome × Firefox).
- **As três caixinhas:** `alert` só mostra mensagem com OK; `confirm` pede sim ou não; `prompt` pede "uma entrada de dados".
- **`document` e o DOM:** `window.document` (ou só `document`) é o HTML lido pelo navegador e convertido "em formato de objeto JavaScript", não "de texto HTML". Uma imagem mostra a árvore: Document, root element `html`, `head` e `body`, `title`, `a` com o texto "My link", `h1` com "My header" ([[wiki/concepts/arvore]]). Cada elemento e cada texto é um nó.
- **`var doc = document`** "pra diminuir a quantidade de chamadas ao documento".
- **Três seletores:** `getElementById('my-link')` devolve um elemento (`Element` sem `s`, porque o id é único); `getElementsByClassName('my-link')` e `getElementsByTagName('p')` devolvem uma [[wiki/concepts/htmlcollection-e-nodelist|HTMLCollection]] ([[wiki/concepts/seletores-css]]).
- **HTMLCollection é array-like**, como o [[wiki/concepts/arguments-javascript|arguments]]: dá para percorrer com `for`, mas não tem métodos de array. Converter fica "mais pra frente".
- Mais sobre o DOM antes do desafio da semana.

## Key Claims

### prompt

- O `prompt` "vai retornar a resposta que você colocou"; sem resposta, cai no `else` com `console.log('não respondeu')`.
- `name` recebe o `prompt('qual seu nome?')`. "Ele tem valor? [...] Ele é um valor truthy. Se ele tiver valor, ele vai cair no console.log": "Olá, Fernando". Cancelar "sem responder" loga "não respondeu".

### confirm

- "Outro método [...] é um método confirm [...] o método de confirmação mesmo", para quando "você quer fazer uma deleção, você vai excluir o registro".
- Uma variável recebe `confirm('você deseja realmente excluir?')`. Com valor, loga "excluído com sucesso"; sem, uma mensagem de cancelado.
- "Ele não pergunta, não tem nenhuma caixa de entrada aqui." "Confirm, ele vai retornar boolean pra gente": OK é `true`; "se eu quiser cancelar: falso".
- "Essa caixinha [...] pode ser diferente para cada browser. No Chrome [...] de um jeito, no Firefox vai ser de outro jeito."
- As três: "confirmação", "alert" e "prompt", para "interagir com o usuário", seja confirmando "uma deleção" ou qualquer coisa "que o usuário diga sim ou não". "O prompt [é] para o usuário colocar uma entrada de dados, e o alert [...] pra mostrar uma mensagem, e só com o botão OK."

### document e DOM

- "Window, ele representa então a janela do browser em si." Também tem `document`, que "vai representar [...] o nosso HTML".
- No `index.html`: DOCTYPE, a tag `html` ("a tag principal"), `head` com `title` e `meta`, `body` com o script. "Isso aqui é a nossa árvore [...] chamado DOM, ou Document Object Model."
- O DOM é "este objeto que é criado quando [a] gente tem uma estrutura HTML ou XML". Na imagem: Document, "o root element, HTML, que é o elemento raiz"; dentro dele, `head` e `body`; no `head`, `title` (e uma `meta charset UTF-8` que "não está aqui"); no `body`, um elemento com texto "My link" e um `h1` com "My header".
- "Imagine isso aqui como uma árvore genealógica [...] seus avós, seus pais." O navegador "pega todos os elementos aqui e pendura no documento".
- "Cada um desses elementos, desses textos aqui, se chama nó [...] amarrado à nossa árvore."
- O DOM é "um documento apresentado em formato de objeto, e não no formato de string [...] de texto HTML". Acesso por `window.document` ou só `document`, "sem o window".

### getElementById

- No `body`, um `a` com id `my-link`. "Pra diminuir a quantidade de chamadas ao documento", guarda `document` numa variável `doc`.
- `document.getElementById('my-link')` traz o elemento, que "na verdade é um objeto do JavaScript".

### getElementsByClassName

- "A gente não pode ter o mesmo [id] pra vários elementos, mas a gente pode ter uma classe." Quatro elementos com a classe `my-link`.
- `getElementsByClassName` "vai me gerar um array, tecnicamente falando. Ele não é um array, ele é uma HTMLCollection."
- "O getElementById, element sem o s, porque eu só consigo pegar um [...] o id só pode ter um na tela. Então, primeiro que ele achar, aquele que ele vai pegar."
- Selecionar vem antes de manipular: "mudar classe [...] trocar texto".

### getElementsByTagName e HTMLCollection

- `document.getElementsByTagName` "vai trazer para mim aquela mesma HTMLCollection".
- Trocando o último elemento por um parágrafo com a mesma classe, a busca por classe traz 4; por tag `a`, 3; por tag `p`, uma HTMLCollection "com apenas um item, e o item 0 vai ser esse meu cara".
- "HTMLCollection [...] funciona como array e como arguments [...] é um array-like, não é um array." Dá para "iterar eles com for", como com o `arguments`, "que também não é um array, porque ele não tem método de array". Converter para array fica para depois.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de DOM; as precisões vêm da MDN, marcadas `[external]`. O que é de navegador foi conferido no painel de navegador do app (Chromium, `dom.html` local servido por `http.server`); o resto, no Node 22.23.5.

1. **`prompt` com OK vazio.** `[external]` OK sem digitar devolve `""`, que é falsy como o `null` do Cancelar: os dois caem no "não respondeu" ([[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], precisão 4). A frase "ele vai [...] retornar true" no começo do vídeo é imprecisa: o `prompt` nunca devolve `true`; devolve a string, que é truthy.
2. **`confirm` só devolve `true` ou `false`.** `[external]` "Se ele clicar em OK, o valor aqui vai ser outro": é `true` ([MDN, Window.confirm](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm)). Confirmar exclusão com `confirm` é o caso clássico, mas a caixa nativa não deixa trocar o texto dos botões nem estilizar ([[wiki/concepts/alert-confirm-prompt]], [[wiki/concepts/modal]]).
3. **`getElementById` com id repetido.** A aula está certa: o HTML exige id único, mas o navegador não impede, e `getElementById` devolve o primeiro. Verificado no navegador com dois `a#my-link`: devolve o primeiro (`'Tex'`). Sem o id, devolve `null`.
4. **HTMLCollection é viva.** `[external]` `getElementsByClassName` e `getElementsByTagName` devolvem uma HTMLCollection que se atualiza sozinha quando o DOM muda; `querySelectorAll` devolve uma NodeList estática. Verificado: depois de inserir um `span.my-link`, a HTMLCollection foi de 4 para 5 e a NodeList ficou em 4 ([[wiki/concepts/htmlcollection-e-nodelist]]). Remover itens dentro de um `for` sobre a coleção viva pula elementos.
5. **O que dá para fazer com ela.** `[external]` Verificado: `Array.isArray` é `false`; `forEach` não existe na HTMLCollection (existe na NodeList); `for...of` funciona (tem `Symbol.iterator`); `item(0)` e `[0]` dão o mesmo; `Array.from(colecao).map(...)` funciona ([[wiki/concepts/arguments-javascript]], [[wiki/concepts/metodos-de-array-javascript]]).
6. **`getElementsByTagName('a')`** deu 3 e `('p')` deu 1 no exemplo reproduzido, como na aula.
7. **Nós de texto em branco.** `[external]` A imagem mostra só elementos e textos com conteúdo. No DOM real, a quebra de linha entre tags vira nó de texto: verificado, `document.body.firstChild` é `#text`. Quem navega por `childNodes`/`firstChild` encontra esses nós; `children`/`firstElementChild` pulam ([[wiki/concepts/dom]]).
8. **DOM não é só JavaScript.** `[external]` A aula diz que "o JavaScript vai montar a estrutura do DOM". Quem monta é o parser HTML do navegador; o DOM é uma API do navegador, especificada pelo WHATWG, que o JavaScript acessa ([[wiki/concepts/window-e-bom]]). A própria aula se corrige depois ("quando o browser [...] fez a leitura").
9. **`var doc = document`** não economiza nada mensurável hoje; o ganho real era o minificador poder encurtar o nome, o mesmo argumento do `window` como parâmetro da IIFE ([[wiki/concepts/iife]]).
10. **`querySelector`/`querySelectorAll`** não aparecem neste vídeo. São o jeito mais usado hoje e aceitam qualquer seletor CSS; a wiki já os registra em [[wiki/concepts/dom]] (NLW, FrontPUSH).
11. **A imagem da árvore** com "Root element: `<html>`", "My link" e "My header" é a do tutorial de HTML DOM da [[wiki/entities/w3schools|W3Schools]] (inferência pelos rótulos; a aula não cita a origem).
12. **Legenda.** Trocas principais: "conforme"→confirm, "bolando"→boolean, "Trophy"→truthy, "leite"/"Atlético"→alert, "Brasil"/"brasileiro"→browser, "rádio"/"Red"/"Read"/"rede"→head, "bar"/"baile"/"blog"→body, "mailing"→my-link/My link, "mais líder"→My header, "rei tinha elementos"→root element, "nota"→nó, "rei"→array, "uma Relay"→um array-like, "HTML Collection"→HTMLCollection, "Clécio"→class, "Haiti"/"EDI"→id, "GET The Element Bad"→getElementById, "Great Bay Clécio nem"→getElementsByClassName, "ganho de elementos Bay game"→getElementsByTagName. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.
- [[wiki/entities/w3schools]]: origem provável da imagem da árvore do DOM.

## Concepts

- [[wiki/concepts/alert-confirm-prompt]]
- [[wiki/concepts/truthy-e-falsy]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/arvore]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/seletores-css]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/array]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/modal]]

## Open Questions

- **"Se você não responder, vai retornar em breve"**: talvez "vai retornar null"; literal. **"aquilo prometia"**, **"o que eu prompt, passa a ser surpreendente e Finney"** (talvez "if name"), **"que o nome nem está"**, **"eu prometi uma variável"**: literais.
- **"Uma variável dele"**, **"Se o dela tiver valor"**: talvez a variável se chame `del`; literais. **"E quem tiver o valor de dar o sinal"**, **"a sessão cancelada"** (talvez "ação cancelada"), **"cancelar o quê"** (talvez "cancelar ou OK"), **"isso com sucesso"** (talvez "excluído com sucesso"): literais.
- **"mailing"→my-link** (média): o id e a classe da demo podem ser `my-link` ou `myLink`; a escolha segue o "My link" da imagem.
- **"a tag title dentro do head"** (legenda: "até que vale dentro do rádio") e **"meta charset UTF-8"** (legenda: "meta cheia 7 e 8"): reconstruções de confiança média.
- **"O nome da sala"**, **"To me abordou e disse"**, **"O browser tem uma chamada do que essa gente acabou de ver"** (talvez "chamada DOM, que a gente"), **"o material"**, **"o texto Tex"**, **"Bola era selecionar o app"** (talvez "o a"), **"Tem aqui o Wal-Mart"**, **"o elemento mais técnico"**, **"mais de um lado"**, **"todos os estados"**, **"todos os dados"**, **"o que tem mais limpo"**, **"tirar ele"** / **"vai ter esses caras pra array"** (talvez "converter"), **"que também venceu o nós"**: literais.
- O vídeo seguinte é [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]] (semana 20, vídeo 03): `getElementsByName`, coleções vivas e `querySelector`/`querySelectorAll`.

## Raw quotes

- "ele vai retornar boolean pra gente"
- "ele não é um array, ele é uma HTMLCollection"
- "o id só pode ter um na tela"
