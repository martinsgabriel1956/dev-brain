---
type: source
title: "JS no browser, parte 3: getElementsByName, querySelector e querySelectorAll (JavaScript Ninja, semana 20, vídeo 03)"
aliases: ["JavaScript Ninja querySelector e querySelectorAll", "JS Ninja coleções dinâmicas e estáticas", "03 - JS no browser - parte 3 - Selecionando elementos do DOM"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, dom, getelementsbyname, queryselector, queryselectorall, htmlcollection, nodelist, colecao-viva, efeito-colateral, seletores-css, formulario, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# JS no browser, parte 3: getElementsByName, querySelector e querySelectorAll (JavaScript Ninja, semana 20, vídeo 03)

## TL;DR

Terceiro vídeo da semana 20 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha as formas de selecionar elementos do [[wiki/concepts/dom|DOM]]; o próximo vídeo começa a manipulá-los.

- **`getElementsByName`:** um [[wiki/concepts/formulario-html|formulário]] com `method="get"`, um input `username` (text), um `pass` e um botão submit; `getElementsByName('username')` traz o campo.
- **Convenção `$`:** variável que guarda elemento do DOM começa com `$` (`$inputs`).
- **Métodos "dinâmicos":** `getElementsByClassName`, `getElementsByTagName` e `getElementsByName` devolvem coleções que se atualizam: com um input novo na página, `$inputs.length` vai de 2 a 3 sem nova atribuição ([[wiki/concepts/htmlcollection-e-nodelist]]).
- **Isso é "efeito colateral":** numa aplicação grande, uma variável muda "sem você saber" ([[wiki/concepts/efeito-colateral]]).
- **`querySelector` e `querySelectorAll`:** selecionam com sintaxe de seletor CSS (`input`, `.input`, `#username`, `[type="text"]`); o primeiro devolve só o primeiro elemento, o segundo todos. São estáticos: para ver o input novo, "eu preciso reatribuir" ([[wiki/concepts/seletores-css]]).
- **Regra do curso:** "a partir de agora a gente vai utilizar somente eles".
- **Suporte "desde o IE8"**, com a restrição de que o seletor CSS usado precisa existir no navegador ([[wiki/concepts/compatibilidade-entre-navegadores]]).

## Key Claims

### Revisão e getElementsByName

- Já vistos: por id, `getElementsByClassName`, `getElementsByTagName` e a HTMLCollection ([[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]). Falta "o getElementsByName".
- O HTML: um form com "method GET" ("depois eu vou falar um pouquinho sobre isso"), um input `type text` com `name` `username`, outro input com `name` `pass` e um botão submit "Enviar".
- "É basicamente o mesmo esquema que a gente fez quando a gente pegou pela tag", trocando "Name ao invés de TagName": o console mostra o campo `username`. Manipular valores fica para depois.

### O prefixo $

- "Quando a gente vai se referir a elementos do DOM, a gente utiliza a variável iniciando com $": `$inputs`. Com `length`, sabe "quanto se tem": 2.

### Coleções dinâmicas

- Com `getElementsByTagName('input')` guardado em `$inputs`, ele acrescenta um terceiro input (`username2`) e, "sem fazer a atribuição novamente", `length` dá 3: "esse valor é mutável [...] cada vez que você adicionar um novo input ele vai colocar [nessa] variável".
- "O getElementsByClassName, getElementsByTagName e o getElementsByName [...] todos esses valores são dinâmicos."
- "Em alguns momentos isso pode ser interessante, mas [...] numa aplicação grande, pode ser bem complicado", porque adicionar campos "acaba modificando valores de variáveis que você não queria modificar".
- "Isso é um efeito colateral [...] quando você modifica o valor sem você saber": "aquela variável tem dois itens, e depois aquela variável [é] automaticamente alterada."

### querySelector e querySelectorAll

- "Eles fazem uma seleção de elementos a partir de uma estrutura CSS"; "exatamente como é o seletor no CSS".
- `document.querySelector('input')` "vai selecionar somente o primeiro elemento que ele achar"; `querySelectorAll('input')` traz os dois.
- "A diferença deles para os outros métodos é que eles não causam um efeito colateral": com um input novo, `$inputs.length` "vai continuar sendo 2". "Como faço para atualizar? Eu preciso reatribuir novamente."
- "A partir de agora a gente vai utilizar somente eles pra selecionar esses elementos."

### Suporte e seletores

- "Suporte desde o IE8." A "única [...] restrição": "se o seletor de CSS não estiver disponível para aquele navegador, o querySelector e o querySelectorAll não funciona".
- Seletor de atributo: `[type="text"]`, "colocaria os colchetes", seleciona os dois inputs de texto.
- Classe: os inputs ganham `class="input"`; `document.querySelectorAll('.input')`, "com o pontinho". Id: `#username` com `querySelector`.
- `querySelectorAll('#username')` daria "um array com um único item"; "eu não preciso utilizar o All, porque eu tenho só uma na tela".
- `querySelector` traz um elemento; `querySelectorAll`, "um array-like de elementos, ou HTMLCollection de elementos" (ver Precisões 2). "Eles não são dinâmicos [...] são estáticos."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de DOM; as precisões vêm da MDN, marcadas `[external]`, e foram conferidas no painel de navegador do app (Chromium) com um `form.html` local que reproduz o da aula.

1. **`getElementsByName` devolve NodeList, não HTMLCollection.** Verificado: `[object NodeList]`, viva como as outras (o segundo `name="username"` inserido aparece sem nova chamada). A aula junta os três métodos como HTMLCollection ([[wiki/concepts/htmlcollection-e-nodelist]]).
2. **`querySelectorAll` também devolve NodeList.** Verificado: `[object NodeList]`, com `forEach`, estática (fica em 2 com o input novo; uma nova chamada dá 3). Na fala final, "ou HTMLCollection de elementos" vale só para os `getElementsBy*` de classe e tag.
3. **"Efeito colateral" no sentido largo.** `[external]` A variável não muda: ela guarda sempre o mesmo objeto, e esse objeto é uma vista viva do DOM. Em programação funcional, efeito colateral é a função mudar estado fora dela ([[wiki/concepts/efeito-colateral]]). O problema que a aula aponta é real: o tamanho muda por baixo do código, e remover elementos dentro de um `for` sobre a coleção pula itens. A recomendação (estático por padrão) bate com a prática atual.
4. **Estático não é cópia viva dos elementos.** `[external]` A NodeList de `querySelectorAll` não ganha nem perde itens, mas os elementos dentro dela são os mesmos nós do DOM: mudar `value` ou `class` de um item aparece na página. Um elemento removido continua na lista, mas fora da página.
5. **`querySelector` sem resultado e seletor inválido.** Verificado: `querySelector('.nada')` dá `null`, e `querySelector('input[')` lança `SyntaxError`. A "restrição" da aula é essa: seletor que o navegador não entende lança erro, não devolve vazio.
6. **IE8.** `[external]` O IE8 implementou `querySelector`/`querySelectorAll` só com seletores do CSS 2.1 (sem `:nth-child`, `:not`, `:last-child`); por isso a ressalva do seletor "disponível". Hoje a questão some: Baseline e [[wiki/entities/can-i-use|Can I use]] mostram suporte universal ([[wiki/concepts/compatibilidade-entre-navegadores]]).
7. **O `$` é convenção, não sintaxe.** `[external]` `$` é caractere válido em identificador ([[wiki/concepts/identificadores-javascript]]); o prefixo veio da era jQuery, para distinguir variável que guarda elemento (ou objeto jQuery) de valor comum. Não tem relação com o `$` do jQuery nem com o `$` do console do DevTools.
8. **`document.forms[0].elements`** é outra coleção viva, uma `HTMLFormControlsCollection` (verificado), e dá acesso aos campos por `name`: `form.elements.username` ([[wiki/concepts/formulario-html]]).
9. **Legenda.** Trocas principais: "gatinho/gatilho/Gate/garante elementos [...]"→getElements(By*), "bicicletas"/"Clécio nem"→ByClassName, "Bailey Shinobi"/"baixei me"→ByName, "quarto seletor"/"Selecta"/"código Select ele"/"aquário Selecta"→querySelector, "quarto ou"/"quarto Alex"/"Core Select ou"/"Liquid Select"→querySelectorAll, "imposto"/"impulso"/"Putz"→inputs, "leite"/"lei"/"Levy Fidelix"→length, "e usa/uso/usei nem"/"usineiro"→username, "game"/"Enem"→name, "US$ 1"→$, "dia 8"→IE8, "Audi"→id, "uma Relay"/"uma Rei light"→um array-like, "retribuir"→reatribuir. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.
- [[wiki/entities/can-i-use]]: onde conferir suporte de seletor.

## Concepts

- [[wiki/concepts/dom]]
- [[wiki/concepts/htmlcollection-e-nodelist]]
- [[wiki/concepts/seletores-css]]
- [[wiki/concepts/efeito-colateral]]
- [[wiki/concepts/formulario-html]]
- [[wiki/concepts/compatibilidade-entre-navegadores]]
- [[wiki/concepts/identificadores-javascript]]

## Open Questions

- **"A partir de um id"** (legenda: "1 de maio") e **"o method GET"** (legenda: "o macho um gato"): reconstruções de confiança média.
- **"Um input lá no type text"** (legenda: "no estado do Texas"), **"submit"** (legenda: "vômitos"): média. **"O input do tipo de ações"** (provavelmente `password`), **"peço ID"** (talvez "pass, id"): literais.
- **"o getElementById, getElementsByClassName, metal"** (legenda: "garante ele mente de gatinha vai Clécio nem metal"): o primeiro nome é reconstrução média; `getElementById` não devolve coleção, então não entra nos "dinâmicos" (a própria aula lista só os três `getElementsBy*` depois).
- **"TagName ou ByName"** (legenda: "Terminei Let Me ou baixei me"), **"querySelector e querySelectorAll não funciona"** (legenda: "o usuário Seletor é o quarto seletor ou uma persona"): média.
- **"Vai ter ideia"**, **"o link aqui"**, **"Putz, vou copiar o código que não conseguem qualificar global"**, **"quem não tem documentos"**, **"com um ele muito baixo"**, **"E os n m e os N m2"** (talvez soletrando `username2`), **"a diferença do qual que procurado pela Interpol é que eu conheci electro"**, **"usariam o LaTeX"**, **"o estilo do selo"**, **"uma clássica"**, **"peço a ele vc peça onde"**, **"tornei me peça onde pude"**, **"Se eu utilizar Quad"**, **"input Document eleitoral, e eu utilizo a net"** (talvez o `#`), **"o conhecê la mais um elemento, o excelente"**, **"leitura era intelectual"**, **"quem te viu"**: literais.
- O vídeo seguinte é [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]] (semana 20, vídeo 04): `value`, getter/setter e os primeiros eventos.

## Raw quotes

- "esse valor é mutável"
- "isso é um efeito colateral que [a] gente chama"
- "a partir de agora a gente vai utilizar somente eles pra selecionar esses elementos"
