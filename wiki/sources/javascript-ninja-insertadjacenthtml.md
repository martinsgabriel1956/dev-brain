---
type: source
title: "insertAdjacentHTML (JavaScript Ninja, semana 31, vídeo 03)"
aliases: ["JS Ninja insertAdjacentHTML", "03 - DOM - insertAdjacentHTML (semana 31)", "JS Ninja outerHTML", "JS Ninja console.dir"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, dom, insertadjacenthtml, outerhtml, innerhtml, console-dir, es5, tech-mentor-frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-insertadjacenthtml.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# insertAdjacentHTML (JavaScript Ninja, semana 31, vídeo 03)

## TL;DR

Terceiro vídeo da semana 31 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Apresenta [[wiki/concepts/insertadjacenthtml|insertAdjacentHTML]], que faz o mesmo que o [[wiki/concepts/innerhtml|innerHTML]] escolhendo onde inserir.

- **Assinatura:** `el.insertAdjacentHTML(posicao, html)`; método de todo `HTMLElement`.
- **Quatro posições**, num `<p>foo</p>`: `beforebegin` (antes da abertura), `afterbegin` (logo depois da abertura, como o `insertBefore` com o `firstChild`), `beforeend` (antes do fechamento), `afterend` (depois do fechamento).
- **Demo** com `<h1>Meu formulário</h1>` nas quatro posições de um `form`.
- **Mesmos riscos do innerHTML:** "as medidas de segurança que você tomaria para utilizar o innerHTML" valem aqui ([[wiki/concepts/xss]]).
- **Elemento não é string:** passar o próprio `form` vira `[object HTMLFormElement]`, pelo `toString`.
- **`console.dir`** mostra o elemento como objeto e revela o `outerHTML`, a representação em string do elemento com a própria tag.

## Key Claims

### Assinatura e posições

- "Ele vai basicamente fazer o que o innerHTML faz. Só que você vai poder escolher uma posição."
- "O primeiro parâmetro [...] é a posição onde você quer inserir o teu HTML. E o segundo parâmetro é o próprio texto, o próprio HTML."
- "Imagine uma tag p, que tenha um texto foo dentro [...] beforebegin, ele vai colocar o teu HTML antes da abertura da p."
- "Se você colocar afterbegin, ele vai colocar [...] logo depois da abertura da tag p [...] A mesma coisa que você usar o insertBefore" ([[wiki/concepts/criacao-de-elementos-dom]]).
- "O beforeend: ele vai adicionar no final da tag, antes do fechamento dela. E [o afterend] [...] logo após o fechamento dela."

### Demo no formulário

- Um IIFE com `'use strict'`, `form.insertAdjacentHTML('beforebegin', '<h1>meu formulário</h1>')`, depois as outras três posições; o resultado aparece antes, no começo, no fim e depois do `form`.

```javascript
(function () {
  'use strict';
  var form = document.querySelector('[data-js="form"]');
  form.insertAdjacentHTML('beforebegin', '<h1>Meu formulário</h1>'); // irmão anterior
  form.insertAdjacentHTML('afterbegin',  '<h1>Meu formulário</h1>'); // primeiro filho
  form.insertAdjacentHTML('beforeend',   '<h1>Meu formulário</h1>'); // último filho
  form.insertAdjacentHTML('afterend',    '<h1>Meu formulário</h1>'); // irmão seguinte
})();
```

### Os mesmos problemas do innerHTML

- "Ele tem exatamente os mesmos problemas do innerHTML [...] lembrando sempre [...] as medidas de segurança que você tomaria para utilizar o innerHTML."
- "A vantagem de se utilizar o insertAdjacentHTML é que você consegue setar um lugar específico."

### Elemento × string: console.dir e outerHTML

- "Se você tentar, no lugar de string, você colocar o próprio elemento [...] Ele vai dar um toString no elemento, que vai virar [...] `HTMLFormElement`."
- "Uma forma prática de você [...] visualizar as propriedades de um certo elemento é [...] utilizar o `console.dir`." O `console.log` mostra "a própria tag HTML do elemento"; o `console.dir` traz "o HTML como um objeto mesmo".
- "Aqui tenho innerHTML, que é o texto dentro, e ele tem [...] uma propriedade chamada outerHTML [...] que é a representação string desse elemento." Com `form.outerHTML` no segundo parâmetro, o HTML entra.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de DOM. Precisões `[external]` pela MDN e pelo HTML Standard, de memória, sem fetch. Verificado no navegador embutido (Chrome 156, 127.0.0.1): as quatro posições num `form` deram `I(beforebegin) | FORM[afterbegin, INPUT, beforeend] | I(afterend)`; `String(form)` → `'[object HTMLFormElement]'`; um listener sobrevive a `insertAdjacentHTML('beforeend', ...)` e morre com `innerHTML +=`.

1. **A vantagem que a aula não diz:** `insertAdjacentHTML` não reanalisa o conteúdo existente. Para acrescentar HTML, é melhor que `innerHTML +=`, que recria todos os nós e perde listeners e estado ([[wiki/concepts/innerhtml]]).
2. **`beforebegin` e `afterend` exigem pai.** Num elemento solto (fora do DOM, sem `parentNode`), essas posições lançam `NoModificationAllowedError` `[external]`, confiança média.
3. **`outerHTML` copia, não move.** Inserir `form.outerHTML` cria um segundo formulário a partir do texto: sem listeners, sem valores digitados que não estão em atributo, com `id` duplicado se houver. Para mover ou inserir o próprio nó, existem `insertAdjacentElement(posicao, el)` e `insertAdjacentText`, da mesma família, e os modernos `before`, `prepend`, `append`, `after` ([[wiki/concepts/criacao-de-elementos-dom]]).
4. **O equivalente de `afterbegin`** é `el.insertBefore(novo, el.firstChild)`; o "o que me foi" da legenda é provavelmente o `firstChild`.
5. **Origem:** também do IE4; o Firefox só implementou na versão 8 (2011) `[external]`, confiança média.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/insertadjacenthtml]]
- [[wiki/concepts/innerhtml]]
- [[wiki/concepts/criacao-de-elementos-dom]]
- [[wiki/concepts/xss]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/iife]]

## Open Questions

- **"que é bom"** (abertura), **"um novo elemento, que chama"**: literais.
- **"Está, então, para qualquer HTML"**: talvez "qualquer HTMLElement"; literal.
- **"Lá, quem tinha isso era o que me foi"**: provavelmente o `firstChild` do `insertBefore`; literal.
- **"Vou criar minha variável livre aqui"**, **"Então eu tinha que medir"**, **"na minha mente"**, **"Obrigado"**: literais.
- **"ele vai roubar"** (rodar?), **"Eu mudei a forma? Não mudei"**: literais.
- **"adicionar hotel, hotel ou HTML no formato, disse ele irritado"**: talvez "o HTML no formato string"; literal.
- **"vai ver como ele tinha esse aqui"**: literal.
- **"O console controlado remotamente"**: talvez "o console.log"; literal.
- **"para utilizar a máquina, objeto de uma ideia que ele tem aqui"**: literal.
- **"Estão se lixando pra"**: literal.

## Raw quotes

- "Ele vai basicamente fazer o que o innerHTML faz. Só que você vai poder escolher uma posição."
- "Ele tem exatamente os mesmos problemas do innerHTML."
