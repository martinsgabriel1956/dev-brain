---
type: source
title: "innerHTML: getter e setter (JavaScript Ninja, semana 31, vídeo 01)"
aliases: ["JS Ninja innerHTML", "01 - DOM - innerHTML (semana 31)", "JS Ninja innerHTML x textContent"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, dom, innerhtml, textcontent, getter-setter, es5, tech-mentor-frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-innerhtml.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# innerHTML: getter e setter (JavaScript Ninja, semana 31, vídeo 01)

## TL;DR

Primeiro vídeo da semana 31 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 12 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Começa pelo projeto final (a "loja de carros", agora com correção individual) e passa a [[wiki/concepts/innerhtml|innerHTML]].

- **Projeto final:** o desafio 30 organizou o código do desafio 29 num repositório. Daqui em diante, "não tem certo e errado", só dicas; "pense sempre [...] nos outros devs que vão mexer no seu projeto" e publique o código.
- **Getter:** `div.innerHTML` é propriedade, não função, e devolve uma string (confirmado com [[wiki/concepts/object-prototype-tostring-javascript|Object.prototype.toString]]).
- **Setter:** `div.innerHTML = '<h2>Título 2</h2>'` substitui o conteúdo, e a string vira HTML.
- **textContent:** o mesmo texto aparece literal, com as tags à mostra.
- **Uma linha × três:** `innerHTML` evita o trio `createElement` + `textContent` + `appendChild` ([[wiki/concepts/criacao-de-elementos-dom]]).
- **`+=`:** concatena ao que já existe. "Tem alguns probleminhas", tema do vídeo seguinte.

## Key Claims

### O projeto final

- "Nós já vamos dar início ao nosso desafio final, que é criar a nossa loja de carros." O desafio 30 era "criar um repositório [...] organizar tudo o que a gente já tinha feito no desafio da semana 29".
- "O desafio, a partir de agora, vai ser individual. Eu não vou mais fazer a correção aqui online."
- "Sempre que você for escrever um projeto, pense sempre nas outras pessoas [...] que vão mexer no seu projeto depois de você. Não tenha vergonha de disponibilizar o teu código online."

### innerHTML como getter

- "Essa propriedade innerHTML é um getter e um setter [...] quando você utiliza ela como um getter, ela vai te retornar a string" ([[wiki/concepts/getter-e-setter-javascript]]).
- O `console.log(div)` mostra o elemento; `Object.prototype.toString` "vai trazer o tipo correto", um elemento HTML. "Não é uma função, é uma propriedade, então você vê que não tem um parênteses."
- "O resultado do retorno que o innerHTML traz é de fato uma string."

### innerHTML como setter

- "Eu faço `div.innerHTML` igual, e aqui eu vou passar a minha string, que vai ser [...] o HTML que vai ser colocado dentro da div." O `h2` substitui o parágrafo.
- "Quando você atribui alguma coisa para ele, você transforma aquela stringzinha [...] em um elemento HTML."

### innerHTML × textContent

- Com `div.textContent = '<h2>título</h2>'`, a página mostra as tags: ele "não seja de fato uma abertura e fechamento de tag, para que isso aqui seja mostrado literalmente".
- O caminho sem `innerHTML` são "três linhas": `document.createElement('h2')`, `h2.textContent = 'título 2'` e anexar à div. Com `innerHTML`, "uma única linha".

### Manter o conteúdo com +=

- "Simplesmente posso fazer a atribuição [...] o operador de atribuição abreviada, que é a mesma coisa que fazer `div.innerHTML = div.innerHTML`" mais o novo trecho. "Como o innerHTML é uma string, eu posso concatenar."

```javascript
(function () {
  'use strict';
  var div = document.querySelector('[data-js="main"]');
  console.log(typeof div.innerHTML);            // 'string' (getter)
  div.innerHTML = '<h2>Título 2</h2>';          // setter: vira um h2
  div.textContent = '<h2>Título 2</h2>';        // aparece literal, um nó de texto
  div.innerHTML += '<p>mais um</p>';            // div.innerHTML = div.innerHTML + ...
})();
```

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para a API do DOM (lacuna já registrada na semana 26); a parte de DOM é do domínio de tech-mentor-frontend, secundário nas tags. Precisões `[external]` pela MDN e pelo HTML Standard, de memória, sem fetch. Verificado no navegador embutido (Chrome 156, página servida em 127.0.0.1): `Object.prototype.toString.call(div)` → `'[object HTMLDivElement]'`; `typeof div.innerHTML` → `'string'`; depois de `textContent = '<h2>t</h2>'` a div tem um único nó de texto (`nodeType` 3) e o `innerHTML` lê `&lt;h2&gt;t&lt;/h2&gt;`; um listener num botão some depois de `div.innerHTML += '<p>novo</p>'` (0 cliques contados).

1. **O `+=` não é inofensivo.** `el.innerHTML += x` serializa o conteúdo, junta a string e analisa tudo de novo: os nós antigos são destruídos e recriados. Perdem listeners, foco, valor digitado em inputs e referências guardadas em variáveis. Para acrescentar, `insertAdjacentHTML('beforeend', x)` não toca no que já existe ([[wiki/concepts/insertadjacenthtml]]). O teste acima confirma: o listener morre com `+=` e sobrevive com `insertAdjacentHTML`.
2. **textContent não "converte para ASCII".** Ele cria um nó de texto com o conteúdo literal. Os `&lt;`/`&gt;` só aparecem quando o HTML é serializado (no `innerHTML` ou no DevTools). Por isso é a forma segura de pôr texto de fora na página ([[wiki/concepts/xss]]).
3. **O getter devolve o HTML serializado, não o que foi escrito.** O navegador normaliza: aspas, atributos, tags fechadas automaticamente.
4. **innerHTML nasceu no IE4** (Microsoft, 1997) e entrou no padrão com o HTML5 e a especificação DOM Parsing `[external]`, confiança média. O vídeo 02 diz "desde o IE6".

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/innerhtml]]
- [[wiki/concepts/getter-e-setter-javascript]]
- [[wiki/concepts/criacao-de-elementos-dom]]
- [[wiki/concepts/object-prototype-tostring-javascript]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/xss]]

## Open Questions

- **"dar início agora ao de número 31"**: aula ou semana 31; literal.
- **"Abriu um pouco antes de mandar para mim a alteração"**, **"Por eu ter o desafio, ele vai servir como um site"**: literais.
- **"Que tenho uma ideia em branco [...] pegar mais bikes em branco aqui [...] meu, meu ponto"**: provavelmente um HTML e um `index.html` em branco e o `main.js`; literais.
- **"Então tem um blog, HTML, JavaScript"**: literal.
- **"você tenho uma com como atletas"**, **"da terra sem lei"**, **"título de um bebê, que vai ser deparar"**: a div com classe, o `data-js`, um `h1` e um parágrafo; literais.
- **"a minha diretora bonitinha, que acontece penando aqui no HTML 5"**: literal.
- **"como mudou element [...] está offline [...] porque ela não é limite"**, **"como Deus desse método visto"** (o `.call(div)`?), **"lembra que eu tenho piloto"**, **"isso não é bullying"**: literais.
- **"me substituiu quando eu disse"**, **"uma promessa"**, **"esses bacanas"**, **"Bata até título 2"**, **"como uma tela e mesmo"**, **"Para um passatempo"**, **"ideia aqui que iria fazer de conta frente h2"** (o `appendChild`?), **"La h2 ainda que HTML"**, **"passar esse HTML como bem"**: literais.
- **"Ou então a gente vai falar um pouquinho mais"**: talvez "Hoje, então"; literal.

## Raw quotes

- "Essa propriedade innerHTML é um getter e um setter."
- "Pense sempre nas outras pessoas [...] que vão mexer no seu projeto depois de você."
