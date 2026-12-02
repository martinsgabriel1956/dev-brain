---
type: source
title: "Percorrer DOM, propriedades, parte 1 (JavaScript Ninja, semana 26, vídeo 02)"
aliases: ["JS Ninja nodeType nodeValue nodeName", "JavaScript Ninja Can I Use", "02 - Percorrer DOM - Propriedades - parte 1"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, nodetype, nodevalue, nodename, comentario-html, can-i-use, compatibilidade, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-dom-propriedades-de-no-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Percorrer DOM, propriedades, parte 1 (JavaScript Ninja, semana 26, vídeo 02)

## TL;DR

Segundo vídeo da semana 26 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Três propriedades que dizem o que é um nó ([[wiki/concepts/tipos-de-no-dom]]) e um site para checar suporte.

- **`nodeType`:** um número por tipo. Elemento 1, texto 3, comentário 8, `document` 9, document fragment 11. "Você não vai gravar esses números de cabeça": se usar, guardar em variáveis.
- **`nodeValue`:** o conteúdo de nós de texto e de comentário. Comentário HTML também é nó e aparece no `childNodes`.
- **Encadeamento:** `firstChild.nextSibling.nodeValue` funciona porque cada passo devolve um nó.
- **`nodeName`:** o nome da tag para elementos (`SECTION`, `HEADER`), `#text` e `#comment` para os outros.
- **[[wiki/entities/can-i-use|Can I Use]]:** `nodeValue` tem suporte em todos os navegadores; `querySelector` é parcial no IE8 (só seletores CSS 2.1).

## Key Claims

### nodeType

- "Ele vai mostrar o tipo de nó." `main.nodeType` é 1; `main.firstChild.nodeType`, um texto, é 3.
- "O nodeType de documentos é o número 9"; elementos HTML "são do tipo 1"; texto 3; comentário 8; document fragment 11. "A gente vai ver o que são esses caras [...] mais adiante."
- "Dificilmente [a] gente vai utilizar isso de verdade [...] a gente vai colocar esses valores em variáveis para facilitar o entendimento", porque número solto "fica ruim de você visualizar" ([[wiki/concepts/naming]]).

### nodeValue

- "O nodeValue, ele é o conteúdo textual dos elementos text e comment."
- Com um `<!-- comentário -->` dentro da `section`, o `childNodes` mostra um text e um comment: "Eles também contam como nós dentro do HTML. Você pode pegar comentários."
- Manipular comentários pela API "para [...] trocar alguns códigos específicos" fica para depois.
- "Você consegue encadear as coisas assim, porque isso aqui é um nó": `mainContent.firstChild.nextSibling.nodeValue` devolve o texto do comentário.

### nodeName

- "Ela vai mostrar pra gente o nome daquele nó": comment e text com "a hash na frente"; a `section` dá `SECTION`, o `header` dá `HEADER`. "O nodeName daquele nó normalmente segue o nome da tag."

### Can I Use

- "Esse site chamado caniuse.com, que você pode verificar qualquer tipo de propriedade" de CSS, HTML ou JavaScript.
- `nodeValue`: suporte "desde o IE6, do Firefox 2, Chrome"; "todos os browsers suportam".
- `querySelector`: "o IE8 tem suporte parcial", limitado aos seletores CSS 2; 9, 10 e 11 já suportam total; Edge, Firefox, Chrome e Safari em todas as versões.

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na skill lang-dynamic para o DOM. Precisões `[external]` pelo DOM Standard e pela MDN; demos no Chrome 156 (página local).

1. **Números verificados:** `document.nodeType` 9, elemento 1, texto 3, comentário 8, `createDocumentFragment()` 11; o doctype é 10, que a aula não lista.
2. **As variáveis já existem.** O próprio navegador expõe `Node.ELEMENT_NODE` (1), `Node.TEXT_NODE` (3), `Node.COMMENT_NODE` (8), `Node.DOCUMENT_NODE` (9) e `Node.DOCUMENT_FRAGMENT_NODE` (11). Verificado: `Node.ELEMENT_NODE === 1`. É a recomendação da aula sem precisar criar nada ([[wiki/concepts/tipos-de-no-dom]]).
3. **`nodeValue` de elemento é `null`.** Verificado: `main.nodeValue` → `null`. Para o texto de um elemento usa-se `textContent`. Ler `nodeValue` do comentário devolve o texto com os espaços internos (`" comentário "`).
4. **`nodeName` em maiúsculas** para elementos HTML (verificado: `MAIN`, `SECTION`); `#document` para o documento; `html` para o doctype.
5. **A pergunta mudou de lado.** Tudo o que a aula mostra funciona em qualquer navegador atual; a ficha do IE8 só interessa como história. O Can I Use segue útil para APIs novas, e a seção "Browser compatibility" da MDN usa os mesmos dados de compatibilidade ([[wiki/entities/can-i-use]], [[wiki/entities/mdn-web-docs]]).
6. **Legenda.** Trocas principais: "o mundo onde está"/"nome de Itaipu"/"não de tais"/"2 tempo"→nodeType, "um Monte Velho"/"de velho"/"no velho estado"/"nome do beijo"→nodeValue, "não nem"/"nem"/"novo nome"→nodeName, "calmante"/"comente"→comment, "Tex"/"táxi"/"vizinha Tex"→text/hash text, "nexos simbólicos"/"nexo Discipline"→nextSibling, "Kinney usa ponto com"/"anda em uso ponto"→caniuse.com, "fitinhas"/"vítimas"/"fotos"→features, "quad core seleto colégio eleitoral"→querySelector e querySelectorAll, "iPad"→Edge, "iOS 8"/"ao 8"→IE8. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/can-i-use]]: o site de suporte indicado.
- [[wiki/entities/mdn-web-docs]]: mesma base de compatibilidade (precisão).
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/tipos-de-no-dom]]
- [[wiki/concepts/travessia-do-dom]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/naming]]

## Open Questions

- **"propriedades de DOM elements"** (legenda: "de dois elementos"), **"é 1"** (legenda: "é uma Itaipu"), **"3"** (legenda: "pra isso"), **"document.nodeType [...] é nove. E todos do tipo elementos"** (legenda: "documentos onde [...] e nós mande todo do"), **"main-content"** (legenda: "me encontrem", "uma incompetente", "meio ambiente", "inconsciente"), **"childNodes"** (legenda: "Tiago"), **"Porque isso aqui é um nó, não o firstChild"** (legenda: "um mal não o faz tarde"), **"o header era um elemento HTML"** (mantido "era uma amigo"), **"uma dica"** (legenda: "uma Dinei"), **"o IE8 tem suporte parcial"**: média.
- **"Quem não merece o que significa esses números"**, **"colocar até em main aqui para selecionar"**, **"até que main-content"**, **"deixar conteúdo dinâmico e liberdade. Está na nossa página"**, **"de vice eu consigo utilizar encadeado"**, **"do Facebook"**, **"ele é uma section aqui do HTML5"**, **"o tipo do... tipo, liberal, que ele suporta"**, **"o simples e o browser"**, **"É um pouco de dia"**: literais.

## Raw quotes

- "Você não vai gravar esses números de cabeça."
- "Eles também contam como nós dentro do HTML. Você pode pegar comentários."
- "Você consegue encadear as coisas assim, porque isso aqui é um nó."
