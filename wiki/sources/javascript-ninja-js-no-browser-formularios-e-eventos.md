---
type: source
title: "JS no browser, parte 4: formulários e eventos (JavaScript Ninja, semana 20, vídeo 04)"
aliases: ["JavaScript Ninja formulários e eventos", "JS Ninja value, getter e setter, addEventListener, preventDefault", "04 - JS no browser - parte 4 - Formulários e eventos"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, dom, formulario, value, getter, setter, query-string, metodo-get, eventos, addeventlistener, callback, preventdefault, submit, click, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-js-no-browser-formularios-e-eventos.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# JS no browser, parte 4: formulários e eventos (JavaScript Ninja, semana 20, vídeo 04)

## TL;DR

Quarto e último vídeo da semana 20 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Primeira manipulação de [[wiki/concepts/formulario-html|formulário]] e primeira aula de eventos; fecha com o desafio da semana 20.

- **`value`:** lê e escreve o valor de um input selecionado com `querySelector` (por `[name="username"]`, por id ou por classe).
- **Getter e setter:** `input.value` sozinho é getter ("estou pegando o valor"); `input.value = '...'` é setter ("estou setando um valor"). Nomes começados com `get` obtêm; com `set`, atribuem ([[wiki/concepts/getter-e-setter-javascript]]).
- **O script no fim do body** troca os valores iniciais do HTML ("Fernando", "123") antes de o usuário ver ([[wiki/concepts/carregamento-de-scripts]]).
- **`method="get"`** manda os campos na URL, como [[wiki/concepts/query-string]]: `?username=...&pass=...` ([[wiki/concepts/metodos-http]]).
- **Eventos:** `elemento.addEventListener('click', callback, false)`: o tipo, a função de [[wiki/concepts/callback-javascript|callback]] e um terceiro parâmetro "falso por enquanto" ([[wiki/concepts/event-listener-javascript]]).
- **O objeto de evento:** o callback recebe `event` (ou `evt`, o nome é livre), "relacionado ao evento do botão".
- **`event.preventDefault()`** no click do botão impede o envio e o reload; o log "clique no botão" aparece ([[wiki/concepts/propagacao-de-eventos-dom]]).
- **`submit`** também existe, mas a aula usa o click, porque "o submit é depois do envio" (ver Precisões 4).
- **Qualquer elemento ouve eventos:** um input, o próprio `document` (um `alert` em qualquer clique).
- Desafio da semana 20; na semana 21, mais eventos e manipulação do [[wiki/concepts/dom|DOM]].

## Key Claims

### value

- "Vamos conhecer agora o método value, que é o método de input de formulário que vai trazer o valor pra gente dos inputs" (ver Precisões 1).
- Seleção com `querySelector`, "padrão nos navegadores": pode chamar por id ou "aquele formato que a gente pega no CSS de atributo", `[name=username]`; "para [classe] também pode utilizar esse formato". "Por enquanto [...] pegar por id, só para manter a ideia, mas depois a gente vai ver uma forma melhor."
- Com `value="Fernando"` e `value="123"` no HTML, `inputUsername.value` e o `.value` da senha trazem esses valores.

### Getter e setter

- "Esse parâmetro value, ele serve [...] como um getter e como o setter." "Get. Na tradução mais básica do inglês, significa pegar e obter. Então tudo que começou com get significa que está pegando algum dado"; "set [...] você está atribuindo o valor".
- `inputUsername.value = 'Fernando Daciuk'` e a senha com `'minha senha'`: "quando eu uso a atribuição [...] eu estou utilizando ele como setter".
- O script "está sendo carregado logo após": o campo nasce com "Fernando" e "123" do HTML e o JavaScript troca na hora. Sem o script, ficam os valores do HTML.

### GET e query string

- O form usa `method="get"`: os parâmetros vão "através da minha URL, através de um formato chamado query string": "a interrogação e username igual o valor", "e comercial para o próximo parâmetro", "pass é igual". Com 123 nos dois campos, a URL mostra `username=123` e `pass=123`.

### addEventListener

- "Uma introdução rápida de eventos": clique, "scroll", duplo clique, clique com o botão direito, "pressionar uma tecla". "Por enquanto [...] somente o evento click."
- O botão ganha `id="button"` e é pego com `doc.querySelector`.
- "Elemento. Ponto. addEventListener [...] vai receber três parâmetros": o evento (`'click'`); "uma função de callback, que vai ser executada quando eu clicar"; o terceiro, "falso. Por enquanto, a gente vai ver depois".
- "As funções aqui de callback de evento, ela recebe um objeto chamado event, que eu posso nomear como eu quiser [...] evt": "um objeto relacionado ao evento do botão".

### preventDefault

- "O comportamento padrão de um botão de envio de formulário" é submeter: "vai dar o reload na tela e vai enviar as informações via query string".
- "Eu vou utilizar o objeto de evento e [...] o método chamado preventDefault [...] Ele vai prevenir o evento padrão [...] do botão": o form "não envia", e o console mostra "clique no botão".

### submit

- "Eu posso utilizar também o evento de submit", disparado "quando ele faz a submissão do formulário". Mas "o submit é depois do envio", então a aula fica com "o clique aqui para eu poder fazer alguma coisa antes dele [...] submeter meu formulário".

### Qualquer elemento

- "Eu posso colocar [o listener] em qualquer elemento que eu quiser": um click no input do usuário dá um aviso "clicou no input"; no campo de senha, nada.
- "Eu posso colocar no próprio documento": "em qualquer lugar dentro do documento que eu clicar, ele vai mostrar o alert" ([[wiki/concepts/alert-confirm-prompt]]).

### Encerramento

- "O desafio [...] da semana 20 já está lançado." Dúvidas por e-mail. Na semana seguinte, "tratamento de eventos, sobre o envio do formulário" e "manipulação de elementos [do] DOM".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de DOM nem de eventos; as precisões vêm da MDN, marcadas `[external]`, e foram conferidas no painel de navegador do app (Chromium) com um `ev.html` local que reproduz o form da aula.

1. **`value` é propriedade de acesso, não método.** Verificado: `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')` tem `get` e `set` funções, e o input não tem `value` próprio. É um getter/setter de verdade no protótipo, o que confirma a explicação da aula ([[wiki/concepts/getter-e-setter-javascript]]). Chamar de "método" ou "parâmetro" é só vocabulário.
2. **Atributo × propriedade.** `[external]` Verificado: depois de `input.value = 'Fernando Daciuk'`, `getAttribute('value')` continua `'Fernando'` e `defaultValue` também. O atributo do HTML é só o valor inicial; o que o usuário digita e o que o JavaScript escreve vão para a propriedade. `value` é sempre string, mesmo em `type="number"` (verificado: `typeof` dá `'string'`).
3. **Senha por GET.** `[external]` Com `method="get"`, a senha vai na URL (verificado: `username=Fernando+Daciuk&pass=minha+senha`, com espaço virando `+`). A URL fica no histórico, nos logs do servidor e no header `Referer`. Formulário com senha usa `method="post"` ([[wiki/concepts/metodos-http]], [[wiki/concepts/query-string]]). A aula usa o GET só para mostrar a query string.
4. **click antes de submit.** Verificado: um `button.click()` com listeners nos dois dispara `click` e depois `submit`; `preventDefault()` no `click` impede o `submit`. A frase "o submit é depois do envio" está errada: o evento `submit` dispara **antes** do envio, e `preventDefault()` nele cancela o envio. `[external]` O `submit` é o lugar certo: pega também o Enter dentro de um campo, que não passa pelo click do botão (envio implícito). O click no botão perde esse caso. Exceção: `form.submit()` chamado no JavaScript não dispara o evento; `form.requestSubmit()` dispara (verificado).
5. **O terceiro parâmetro é a captura.** `[external]` `false` (o padrão) escuta na fase de borbulha; `true`, na captura. Verificado: com listeners no `document` em captura e em borbulha e um no input, a ordem é `doc-capture > input > doc-bubble`. Hoje o terceiro parâmetro costuma ser um objeto (`{ capture, once, passive }`) ([[wiki/concepts/propagacao-de-eventos-dom]]).
6. **O objeto de evento.** Verificado: o callback do click recebe um `MouseEvent` com `type` `'click'` e `target` no botão. `[external]` `event.target` é onde o clique nasceu; `event.currentTarget`, onde o listener está ([[wiki/concepts/propagacao-de-eventos-dom]]).
7. **Por id "para manter a ideia".** A aula promete "uma forma melhor" de obter elementos. `[external]` Para formulário, `form.elements.username` (uma `HTMLFormControlsCollection`) e `new FormData(form)` evitam um `querySelector` por campo ([[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]], precisão 8).
8. **`alert` no clique do documento** é demonstração; com o [[wiki/concepts/alert-confirm-prompt|alert]] bloqueante, cada clique trava a página.
9. **Legenda.** Trocas principais: "velho"/"Porto Velho"→value/.value, "guerreiro"/"guerra"/"gari"→getter, "cérebro"/"sério"/"ser tarde"→setter, "GATT"/"Gates"→get, "sete"→set, "acertando"/"aceitando"→setando, "quais Selecta"/"quadro Select"/"conheço Selecta"/"eu conheci alerta"→querySelector, "peço"/"peça"→pass, "uso eu nem"/"Zé nem"/"usei me"/"Enemy"→username, "quartinho"/"Carlo string"→query string, "pele"/"RL"→URL, "Evangelista"→addEventListener, "Couber"/"cabeca de vento"→callback (de evento), "de Fault"→preventDefault, "de foto"→default, "link"/"List"/"a Alice"→listener, "iPod"→input, "público"→click, "escuro"→scroll, "relógio"→reload, "Wallet"→alert. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/formulario-html]]
- [[wiki/concepts/getter-e-setter-javascript]]
- [[wiki/concepts/carregamento-de-scripts]]
- [[wiki/concepts/query-string]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/callback-javascript]]
- [[wiki/concepts/propagacao-de-eventos-dom]]
- [[wiki/concepts/dom]]
- [[wiki/concepts/alert-confirm-prompt]]

## Open Questions

- **"querySelectorAll"** (legenda: "o conhecimento ou"), **"o querySelector"** (legenda: "eu conheci alerta"), **"do DOM, está"** (legenda: "do bom estado"), **"por id"** (legenda: "por diz"): reconstruções de confiança média.
- **"um event"** (legenda: "chamado Estado"), **"esse event"** (legenda: "esse ambiente"), **"o objeto de evento"** (legenda: "objeto de estudo"), **"colocar false aqui"** (legenda: "colocar fotos"): média.
- **"link"/"List"/"a Alice"→listener** (média): a aula parece falar "listener" o tempo todo; uma ou outra ocorrência pode ser "link" mesmo.
- **"Eu usei o ponto de vista"**: provavelmente `$username.addEventListener` ou parecido; literal. **"Quando eu clicar no Disney"** (provavelmente o campo `username`), **"dizendo que quando eu pude"**: literais.
- **"sim pontos em branco"**, **"os animo e pass a Estado"**, **"esse laptop"**, **"tão indisciplinado"**, **"largamente utilizada set"**, **"muito bem técnico"**, **"o juiz"**, **"uma conversa com o Nei Mendes"** (talvez `name=`), **"para tal alguém pode pegar"**, **"para clássico"**, **"pegar um animal"**, **"input and doc"**, **"o processo onde"**, **"ninguém que está usando ele"**, **"uma peça digital impede que tem onde peças"**, **"o value três"**, **"o campo disse o value"**, **"o input mínimo, o valor do campo Seneme"**, **"o valor que eu comprei"**, **"Sem carregar"**, **"metade do script"**, **"Fernando e assim"** (talvez "Fernando Daciuk" ou "Fernando e a senha"), **"a partir do dia que"**, **"quando se submeter a só"**, **"o preço é um parâmetro"**, **"e nem o valor dele"**, **"pass hoje"**, **"a partir do dia que de foi visto"**, **"O nome do lado do ouvido do método [...] chama ela n tal"** (talvez a explicação de "listener", "ouvinte"), **"na próxima onde"**, **"na próxima lente"**, **"Ele tem uma coisa mudou aqui"**, **"evento de rua lateral do mouse"** (talvez "roda"), **"uma lista de eventos"** (talvez "um listener"), **"é diferente como falsidade"**, **"Posso cair para colocar evt, as colocações"**, **"Eu peço a eles"**, **"a mensagem [...] um vai logado"**, **"Vou remover o não interessa"**, **"encerramento de clique"**, **"o evento submetido"**, **"quando eu clicar em ficar"**, **"dê um flash"** (talvez o alert), **"já estava errado"**, **"pode criar mais fulano tirando"** (talvez "uma issue no repositório"), **"o Apple Watch"**: literais.
- Os quatro vídeos da pasta "JS no browser" estão ingeridos. A semana 21 promete eventos e manipulação do DOM. O primeiro vídeo da semana 21 volta um passo para explicar sync × async: [[wiki/sources/javascript-ninja-sync-vs-async]].

## Raw quotes

- "esse parâmetro value, ele serve [...] como um getter e como o setter"
- "o método chamado preventDefault [...] vai prevenir o evento padrão"
- "eu posso colocar em qualquer elemento que eu quiser"
