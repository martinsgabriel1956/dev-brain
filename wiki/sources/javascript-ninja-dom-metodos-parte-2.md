---
type: source
title: "Percorrer DOM, métodos, parte 2 (JavaScript Ninja, semana 26, vídeo 05)"
aliases: ["JS Ninja removeChild replaceChild", "JS Ninja createTextNode createElement", "05 - Percorrer DOM - Métodos - parte 2"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, removechild, replacechild, createtextnode, createelement, appendchild, clonenode, manipulacao-do-dom, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-metodos-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Percorrer DOM, métodos, parte 2 (JavaScript Ninja, semana 26, vídeo 05)

## TL;DR

Quinto vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 7 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Tirar, trocar e criar nós ([[wiki/concepts/criacao-de-elementos-dom]]).

- **`pai.removeChild(filho)`:** `header.removeChild(header.firstElementChild)` tira o `h1`.
- **`pai.replaceChild(novo, antigo)`:** com o `header` existente no lugar do `footer`, o header **sai** de onde estava (como no `appendChild`); com `header.cloneNode(true)`, ficam dois.
- **`document.createTextNode(texto)`:** método do `document`, não do elemento; o nó criado entra com `main.appendChild(newText)`.
- **`document.createElement(tag)`:** cria um elemento que dá para manipular "antes mesmo de ele entrar no DOM": `newP.appendChild(texto)` e depois `main.appendChild(newP)`.
- O próximo vídeo é sobre atributos.

## Key Claims

### removeChild

- "Basicamente, remove um filho, ou remove um elemento filho, e você vai passar quem é esse elemento filho, por parâmetro."
- Na demo, o `h1` "aparece no título e depois já é removido do DOM. Então ele é arrancado daqui."

### replaceChild

- "Ele vai substituir, vai trocar [...] vou passar por parâmetro [...] o novo filho, e o filho que vai ser trocado."
- `main.replaceChild(header, mainFooter)`: "ele simplesmente tira o header de lá e joga no lugar do footer". "Como eu peguei um elemento já existente [...] ele remove do lugar onde ele estava."
- "E se eu quiser manter dois headers? [...] eu faço um clone do meu header", `cloneNode(true)`, "ele copiou o conteúdo também"; o resultado mostra dois títulos e nenhum footer.

### createTextNode

- "Faz exatamente isso [...] que é criar um nó de texto." Correção no meio da aula: "o createTextNode é um método do document".
- `var newText = document.createTextNode('Opa'); main.appendChild(newText)`: o texto aparece "logo depois o footer, porque ele tem um append".

### createElement

- "Ele cria o elemento que você passa uma tag. Ele cria um novo elemento para você."
- `var newP = document.createElement('p')`: "ele já é um elemento. Ele não está inserido ainda na nossa tela, mas eu já posso manipular ele como objeto."
- `newP.appendChild(document.createTextNode('novo p'))` e `main.appendChild(newP)`: "dentro do main vai aparecer agora um parágrafo escrito novo p".
- "Você consegue criar qualquer tipo de elemento, manipular ele como você quiser, como você precisar."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para o DOM. Precisões `[external]` pelo DOM Standard e pela MDN; demos no Chrome 156.

1. **Ordem do `replaceChild`: novo primeiro.** A aula diz certo, e o erro é comum. Verificado: `main.replaceChild(footer, clone)` com os argumentos trocados lançou `NotFoundError`, porque o segundo argumento precisa ser filho do pai. Na ordem certa, o método devolveu o nó substituído (`old === footer`).
2. **`removeChild` devolve o nó removido** (verificado: `H1`). Ele continua existindo e pode ser reinserido; passar um nó que não é filho lança `NotFoundError`. O atalho ES5 para "me remova" é `no.parentNode.removeChild(no)`; hoje, `no.remove()` e `no.replaceWith(novo)`.
3. **Onde a classe do footer.** A aula pega o footer pela classe `main-footer`, contra a regra do `data-js` que ela mesma repete ([[wiki/concepts/atributos-data-html]]).
4. **`createTextNode` é a forma segura de pôr texto.** O texto entra literal, sem interpretar HTML; `textContent` faz o mesmo em uma linha. `innerHTML` com dado do usuário abre [[wiki/concepts/xss]] ([[wiki/concepts/criacao-de-elementos-dom]]).
5. **Montar antes de anexar** (como a aula faz com o `p`) evita recálculos de layout a cada passo; para muitos nós, `DocumentFragment` (`nodeType` 11, citado no vídeo 02) ([[wiki/concepts/reflow-layout]]).
6. **Legenda.** Trocas principais: "Rômulo"/"quem moveu"/"foi multado"/"Conto O Imortal"→removeChild, "play boy para isso"/"replay Shield"/"replay"/"infeliz"→replaceChild/replace, "teste na Technology"/"Kuweit"/"sei que esta noite"→createTextNode, "documento de outro cliente elementos"/"sete elementos"/"cliente lembra"→createElement, "vai no Texas"/"áudio"/"novo destino"→newText, "vai Nil B"/"anel p"→newP, "uma aparência"/"uma patente"/"uma faixa"→append, "e-reader"/"errado"/"enxada"/"rédeas"→header(s), "futebol"/"futuro"/"folha"→footer, "Colony"/"Cone"→cloneNode/clone, "muita tropa"→true. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/criacao-de-elementos-dom]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/xss]]
- [[wiki/concepts/reflow-layout]]
- [[wiki/concepts/atributos-data-html]]

## Open Questions

- **"da API"** (legenda: "da operação"), **"remove um filho"** (legenda: "quem moveu um filho"), **"por parâmetro"** (legenda: "Preparar"), **"header.removeChild"** (legenda: "nada. Conto O Imortal agora"), **"o h1 no header"** (legenda: "órgão criado"), **"o novo e o child que vai ser trocado"** (legenda: "bem sei até que vai ser trocado"), **"dentro do main"** (legenda: "dentro do estádio"), **"Se olhar na tela"** (legenda: "sei lá na mesa"), **"dois headers"** (legenda: "dois migué"), **"passou para true"** (legenda: "passou para muita tropa"), **"o createTextNode é um método do document"** (legenda: "o Kuweit e questionou o método do bloco mente"), **"Vou dar um append main"** (legenda: "apelo nem"), **"dei um appendChild"** (legenda: "d uma tendinite"), **"um inspect"** (legenda: "um aspecto"): média.
- **"Muito duro... murchar"**, **"largar o dedo"**, **"vou me removê-la"**, **"tinha o novo filho, que eu tive o filho"**, **"onde aquilo ali, a classe também falta"**, **"isso não entra aqui"**, **"não tem uma main-content aqui"**, **"Vai fazer ao manter dois headers"**, **"Questionou o editor"**, **"Como é que te utilizei? E disponibilizar aqui"**: literais.

## Raw quotes

- "Ele não está inserido ainda na nossa tela, mas eu já posso manipular ele como objeto."
- "Ele simplesmente tira o header de lá e joga no lugar do footer."
- "Você consegue manipular esse elemento antes mesmo de ele entrar no DOM."
