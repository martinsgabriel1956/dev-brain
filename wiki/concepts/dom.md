---
type: concept
title: "DOM — Document Object Model"
aliases: ["Document Object Model"]
date_created: 2026-07-28
date_updated: 2026-12-03
source_count: 36
tags: [browser, dom, html-parsing, rendering-pipeline, frontend-frameworks]
skill: tech-mentor-frontend
status: draft
---
# DOM — Document Object Model

Árvore de nós que representa a estrutura do HTML: cada tag vira um nó, cada texto vira um nó, cada atributo fica acessível. É construída pelo parser de HTML em etapas: bytes → caracteres (decodificados via a codificação declarada, geralmente UTF-8) → tokens (tags de abertura/fechamento, atributos, texto) → nós → árvore, organizada pela hierarquia de abertura/fechamento das tags.

**Parsing incremental**: o parser não espera o documento inteiro chegar — constrói o DOM conforme os bytes chegam pela rede. É por isso que páginas grandes renderizam de cima para baixo.

**Tolerância a erros**: o parser de HTML nunca falha. Tags não fechadas são fechadas automaticamente; elementos mal aninhados (ex. `<div>` dentro de `<p>`) são reorganizados segundo o algoritmo de parsing do HTML5.

**Limitação**: o DOM sozinho não sabe aparência — cor, tamanho, posição. Isso vem do [[wiki/concepts/cssom]], que é combinado com o DOM para formar a [[wiki/concepts/render-tree]]. Ver o pipeline completo em [[wiki/concepts/critical-rendering-path]].

## Por que os frameworks de UI existem: o custo de tocar o DOM

Cada mutação de DOM tem custo real — o navegador pode precisar recalcular estilos, recalcular layout ([[wiki/concepts/reflow-layout]]) e repintar pixels. Uma mudança isolada é barata; várias em sequência descontrolada deixam o navegador lento. Essa é a motivação declarada por trás de praticamente todo mecanismo interno de React/Vue/Angular: [[wiki/concepts/virtual-dom]] e [[wiki/concepts/signals]] existem para decidir *o que* mudou sem recalcular tudo, [[wiki/concepts/reconciliacao]] decide *como* aplicar a mudança mínima necessária, e [[wiki/concepts/batching]] agrupa várias mudanças de estado numa única passada de DOM em vez de uma por mudança.

## Ver também

- [[wiki/concepts/virtual-dom]]
- [[wiki/concepts/reconciliacao]]
- [[wiki/concepts/hydration]] — como o DOM gerado no servidor é conectado a comportamento no cliente

## ID e classe como ganchos

Em [[wiki/sources/classes-e-ids-no-css]], classe e ID são "um gancho" para aplicar estilo e função, usados no CSS e no JavaScript. `[external]` `getElementById` devolve só o primeiro elemento com aquele ID; com IDs duplicados o script age no elemento errado sem erro, que é o "conflito" silencioso da aula: https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById.
## Seletores andam pela árvore

Os [[wiki/concepts/seletores-css|seletores CSS]] descendente (`div p`), filho (`div > p`) e adjacente (`ul + p`) são relações da árvore do DOM: ancestral, pai e irmão anterior ([[wiki/sources/seletores-e-pseudo-elements-css]]). `[external]` A aula ilustra o filho direto com um `<p>` dentro de outro `<p>`, mas o parser fecha o primeiro ao abrir o segundo e os dois viram irmãos: o DOM não é o HTML escrito.

## Na NLW #1, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] apresenta `document` como "um formato que a gente chama de objeto", com propriedades e funcionalidades (`write`). Usa `document.querySelector("select[name=uf]")` e `querySelectorAll("input")` (uma NodeList) com a sintaxe de seletor do CSS, e `innerHTML +=` para inserir options. `document.write` no console apaga a página inteira.

## Na NLW #1, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] esbarra em um bug clássico: `querySelectorAll` devolve uma NodeList, e "não consigo colocar numa lista o add event listener [...] ele funciona num elemento". Também tira o `querySelector` de dentro da função, para não buscar o elemento "toda hora". Ver [[wiki/concepts/classlist-javascript]] e [[wiki/concepts/atributos-data-html]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]], o "View Page Source" mostra só a `div#root`, enquanto o inspetor mostra o `h1`: a DOM é "uma árvore de elementos em tempo real", montada pelo `react-dom`.

## Na NLW #2, dia 3 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]], o primeiro contato com o DOM na NLW #2: `document` é "o objeto que eu tenho disponível para acessar a página"; `querySelector` devolve um elemento com `.style`; o DOM é uma árvore de nós ("Document Object Model"), por isso `cloneNode` e `appendChild`. Mayk separa a linguagem das APIs do navegador: essas funcionalidades não são "do JavaScript, é do JavaScript no browser".

## Na NLW #2, dia 1 (Diego Fernandes)

O `react-dom` é o renderizador que diz ao React que a interface "é com a DOM", "a árvore de elementos do HTML"; no React Native o alvo é a interface nativa. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]].

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], "DOM e os seus principais eventos" é um dos blocos do módulo de JavaScript do FrontPUSH: o JS "vai justamente manipular" HTML e CSS. O DOM é API da plataforma web, não parte do [[wiki/concepts/ecmascript]].

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], métodos de string e número são chamados de "API, porque é uma conversa entre o JavaScript e o browser". Esses vêm da linguagem; a API do navegador é o DOM (e `fetch`, `localStorage`). O `lastChild` que aparece na lista é propriedade de nó do DOM, não de string.

## No FrontPUSH, módulo de JavaScript, aula 08 (Násser)

Em [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]], o DOM é "uma interface que representa o HTML [...] por meio de objetos", a definição certa. Pelo painel Elements, a aula conclui que ele é "a árvore de conteúdo de tag de HTML e as propriedades CSS"; os estilos são do [[wiki/concepts/cssom]]. Também chama de "árvore" a cadeia `window.location...`, que é o BOM ([[wiki/concepts/window-e-bom]]). Na prática: `document.querySelector('h1')` com seletor de CSS, `innerText`, `classList` (um `DOMTokenList`) e `id`.

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], a parte 2 cria nós: `createElement('a')`, `setAttribute('href', ...)`, `createTextNode` + `appendChild` e o link anexado a `div#app` ([[wiki/concepts/criacao-de-elementos-dom]]).

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], a parte 3 liga eventos a mudanças no DOM: clique e tecla trocando classes da `.box` ([[wiki/concepts/propagacao-de-eventos-dom]]).

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], `document.documentElement` (o elemento `<html>`) recebe o listener de `mousemove` "para poder ele executar sem ser em cima de algum outro elemento, a própria página".

## DOM grande (FrontPUSH, otimização aula 06)

Em [[wiki/sources/frontpush-relatorio-pagespeed-imagens-render-blocking-dom-regra-80-20]], o aviso "Evite DOMs muito grandes" é ligado a muitos ícones e a "um SVG que está com mil camadas de gradiente". O Lighthouse avisa acima de cerca de 800 nós e falha acima de cerca de 1.400 (também profundidade > 32, > 60 filhos; confiança média-alta). O custo é de estilo, layout, memória e INP, não de download. SVG inline conta cada `<path>`/`<stop>`; em `<img>` é um nó só.

## JS manda no CSS pelo DOM (FrontPUSH, motion aula 04)

Em [[wiki/sources/frontpush-bibliotecas-js-vs-css-puro-otimizacao-vs-facilidade]]: o JavaScript "consegue manipular a árvore DOM de elementos do HTML, consequentemente, ele consegue englobar o CSS". Bibliotecas de animação fazem isso a cada quadro, escrevendo estilos inline ([[wiki/concepts/css-puro-vs-biblioteca-de-animacao]]).

## SVG inline "possui árvore no DOM" (FrontPUSH, propriedades SVG aula 01)

Em [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: o SVG "possui árvore no DOM", então o JavaScript também o manipula; vale só inline ("precisa estar no estilo inline"). Cada `<path>`/`<g>` vira nó: a tensão com o DOM grande da aula 06 de otimização continua.

## Só o inline entra no DOM (FrontPUSH, propriedades SVG aula 02)

Em [[wiki/sources/frontpush-como-usar-svg-img-background-object-inline]]: `<img>` e background ficam "sem edição no DOM"; o inline "permite a edição no DOM, na árvore de elementos", com CSS em cada parte ([[wiki/concepts/formas-de-inserir-svg]]).

## No JavaScript Ninja, semana 20, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]], o DOM é o HTML "apresentado em formato de objeto, e não no formato de string", com a imagem clássica da árvore (Document, root element `html`, `head`, `body`, `title`, `a` "My link", `h1` "My header") e cada elemento ou texto como nó. Os três seletores antigos: `getElementById` (um elemento; com id duplicado, o primeiro, verificado no navegador), `getElementsByClassName` e `getElementsByTagName` (uma [[wiki/concepts/htmlcollection-e-nodelist|HTMLCollection]] viva). `[external]` Quem monta o DOM é o parser HTML do navegador, não o JavaScript; e a quebra de linha entre tags vira nó de texto (`document.body.firstChild` é `#text`), que a imagem não mostra.

## No JavaScript Ninja, semana 20, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]], fecham as formas de selecionar: `getElementsByName` (campo pelo `name`) e `querySelector`/`querySelectorAll`, com sintaxe de seletor CSS (`input`, `.input`, `#username`, `[type="text"]`). O curso adota só os dois últimos, por serem estáticos ([[wiki/concepts/htmlcollection-e-nodelist]]). Convenção: variável que guarda elemento começa com `$`. `[external]` `querySelector` sem resultado dá `null`; seletor inválido lança `SyntaxError` (verificado no navegador).

## No JavaScript Ninja, semana 20, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]], a primeira manipulação: `input.value` lido e escrito, e eventos com `addEventListener` em botão, input e no próprio `document`. A semana 21 promete "manipulação de elementos [do] DOM". `[external]` `value` é getter/setter no protótipo de `HTMLInputElement` (verificado no navegador).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

A semana inteira é a API do DOM. Em [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]], o DOM é o documento "em formato de objeto", com API neutra de linguagem, e cada elemento "vira um nó" numa "árvore genealógica"; a travessia por `parentNode`, `childNodes` e irmãos esbarra nos nós de texto em branco ([[wiki/concepts/travessia-do-dom]]). [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]] classifica os nós ([[wiki/concepts/tipos-de-no-dom]]); [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]] traz as propriedades só de elementos; [[wiki/sources/javascript-ninja-dom-metodos-parte-1]] e [[wiki/sources/javascript-ninja-dom-metodos-parte-2]] mudam a árvore (`appendChild` move o nó, `cloneNode`, `replaceChild`, `createElement`) ([[wiki/concepts/criacao-de-elementos-dom]]); [[wiki/sources/javascript-ninja-dom-atributos]] separa atributo de propriedade ([[wiki/concepts/atributos-vs-propriedades-dom]]). `[external]` Não é só elemento que vira nó: o doctype também é filho do `document` (verificado, `nodeType` 10); e o padrão do DOM hoje é o living standard do WHATWG.

## No JavaScript Ninja, semana 27, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], o DOM só existe até onde o parser leu: no `head`, `document.body` é `null`. O [[wiki/concepts/domcontentloaded-e-load|DOMContentLoaded]] avisa quando a árvore inteira está lá, sem esperar imagens.

## No JavaScript Ninja, semana 30, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], o CSS pelo DOM de três jeitos: `element.style.propriedade` (inline, "não é uma boa prática"), `setAttribute('style', ...)` e `classList`, o recomendado ([[wiki/concepts/classlist-javascript]]).

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-innerhtml]], HTML como string: [[wiki/concepts/innerhtml|innerHTML]] (getter e setter) × `textContent`; em [[wiki/sources/javascript-ninja-insertadjacenthtml]], [[wiki/concepts/insertadjacenthtml|insertAdjacentHTML]] nas quatro posições, `console.dir` e `outerHTML`.

## Key sources
- [[wiki/sources/pipeline-de-renderizacao-do-browser-url-ate-pixel]]
- [[wiki/sources/10-conceitos-internos-frameworks-frontend]]
- [[wiki/sources/classes-e-ids-no-css]] — ID único como gancho do JavaScript; duplicado não dá erro
- [[wiki/sources/seletores-e-pseudo-elements-css]] — combinadores CSS como relações da árvore; `<p>` dentro de `<p>` vira irmão
- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: document como objeto; querySelector; innerHTML
- [[wiki/sources/frontpush-css-classes-e-ids-seletores-link-style-css]]: classe e ID como etiquetas para o JavaScript "puxar e manipular esses elementos"
- [[wiki/sources/frontpush-seletores-css-filho-irmao-atributo-nth-child-pseudo-elements]]: selecionar no CSS "é muito similar ou deveras igual" ao JavaScript (`querySelector`); pseudo-elements não estão no DOM
- [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]]: querySelectorAll x querySelector; cache do elemento
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: DOM em tempo real x HTML de origem
- [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]]: NLW #2, dia 3: document, querySelector, cloneNode, appendChild
- [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]]: NLW #2, Diego, dia 1: react-dom como renderizador
- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, JavaScript aula 01: manipular HTML e CSS pelo DOM
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: built-ins da linguagem × APIs do navegador
- [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]]: FrontPUSH, JavaScript aula 08: interface que representa o HTML por objetos; DOM × CSSOM × BOM
- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: criar e anexar elementos
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: eventos que mudam o DOM
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: documentElement como alvo
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: manipulação do DOM no checklist; o React substitui esse hábito imperativo
- [[wiki/sources/frontpush-relatorio-pagespeed-imagens-render-blocking-dom-regra-80-20]]: FrontPUSH, otimização aula 06: tamanho do DOM, ícones e SVG inline
- [[wiki/sources/frontpush-bibliotecas-js-vs-css-puro-otimizacao-vs-facilidade]]: FrontPUSH, mini curso de CSS Animations, aula 04: JS manipula o CSS via DOM
- [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 01: árvore do SVG inline manipulável por JS
- [[wiki/sources/frontpush-como-usar-svg-img-background-object-inline]]: FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 02: img/background fora do DOM; inline dentro
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: árvore do DOM; getElementById, getElementsByClassName, getElementsByTagName
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: getElementsByName, querySelector e querySelectorAll; prefixo $
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: value e addEventListener
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: listener de click no document como exemplo de assíncrono
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: o que é DOM; parentNode, childNodes, first/lastChild, siblings
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: nodeType, nodeValue, nodeName; Can I Use
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: children, propriedades só de elementos, childElementCount, hasAttribute(s)
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: appendChild, insertBefore, cloneNode, hasChildNodes
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]: JavaScript Ninja, semana 26, vídeo 05: removeChild, replaceChild, createTextNode, createElement
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className, getAttribute, setAttribute, parseFloat/parseInt
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: document.body null no head; DOMContentLoaded
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: style, setAttribute e classList
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: innerHTML como getter e setter; textContent
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: insertAdjacentHTML; console.dir; outerHTML
