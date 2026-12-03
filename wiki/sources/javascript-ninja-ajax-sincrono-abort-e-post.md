---
type: source
title: "Ajax: requisição síncrona, abort e POST (JavaScript Ninja, semana 32, vídeo 04)"
aliases: ["JS Ninja XHR síncrono", "04 - Ajax - sync - POST (semana 32)", "JS Ninja abort", "JS Ninja setRequestHeader"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, ajax, xmlhttprequest, xhr-sincrono, abort, post, content-type, form-urlencoded, query-string, addeventlistener, main-thread, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-sincrono-abort-e-post.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Ajax: requisição síncrona, abort e POST (JavaScript Ninja, semana 32, vídeo 04)

## TL;DR

Quarto vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Três recursos do [[wiki/concepts/xmlhttprequest|XHR]] que faltavam.

- **Terceiro parâmetro do `open`:** `false` torna a requisição síncrona. Não precisa de evento (o status e a resposta estão prontos na linha seguinte), mas trava a interface como o `for` gigante das aulas de assíncrono, e o Chrome avisa. "A gente não deve utilizar nunca no browser" ([[wiki/concepts/javascript-assincrono]]).
- **Assíncrono lido na linha seguinte** dá status 0: a resposta ainda não chegou.
- **`onreadystatechange` × `addEventListener('readystatechange')`:** a propriedade aceita uma função só; com listener, tira-se o `on`.
- **`abort()`:** cancelar quando só os headers interessam (`readyState` 2), sem baixar um corpo grande; depois do abort, o 4 chega com status 0.
- **POST:** mesmo fluxo do GET com o verbo trocado, mais `setRequestHeader('Content-Type', 'application/x-www-form-urlencoded')` antes do `send` ([[wiki/concepts/http-headers]]).
- **Dados no `send`, não na URL**, no formato de [[wiki/concepts/query-string|query string]] (`chave=valor&chave2=valor2`): senha não vai na URL, e o GET "tem limite" ("se eu não me engano 256 caracteres").
- **Ideia do POST:** mandar dados para o servidor guardar; "no máximo" ele responde "beleza, eu consegui salvar" ([[wiki/concepts/metodos-http]]).

## Key Claims

### XHR síncrono

- "Esse terceiro parâmetro [...] a gente nunca vai utilizar [...] no browser de forma normal [...] mas é interessante você conhecer."
- "Se a gente passar [...] esse terceiro parâmetro aqui como falso, a gente está dizendo que eu não quero que essa requisição seja assíncrona."
- "Você não precisa desse evento aqui [...] Você só vai verificar se [o] `ajax.status` está igual a 200."
- "O Chrome [...] iria dar um warning [...] dizendo que a requisição síncrona está na thread principal [...] porque isso causa efeitos colaterais na experiência do usuário."
- Com `true`, lendo logo depois do `send`, "ele vai mostrar zero aqui. Porque não tem nenhum status".
- "Se a requisição demorar muito tempo [...] a interface do usuário vai ficar travada [...] aquele for gigante [...] bloqueia completamente o acesso do usuário."

### Uma função ou várias

- "Dessa forma aqui [a propriedade] você só atribui uma única função [...] Se você precisar de [mais], você pode utilizar aquele método `addEventListener` [...] você tir[a o on], fica só o `readyState[change]`."

### abort

- "Imagine [...] você quer buscar somente os headers [...] o corpo da resposta pode ser algo gigantesco [...] Hora que os headers estiverem prontos [...] que é o número 2 [...] você não quer que a requisição continue."
- No teste: no `readyState` 2, `console.log('headers ok')` e `ajax.abort()`. "Quando ele chegou no quatro [...] não trouxe o `responseText`. Ele trouxe o status somente como zero."

### POST

- "A única diferença é que a gente vai passar no lugar do verbo GET, a gente vai passar POST."
- "A gente precisa mandar um header para dizer [...] `Content-Type` [...] `application/x-www-form-urlencoded`. Isso significa que você está enviando um conteúdo de um formulário."
- "Esse palavrão gigantesco aqui só vai dizer que a gente vai mandar os dados para o servidor no formato de query string."
- "Valores, por exemplo, de nome de usuário e senha [...] você não pode mandar na URL, porque, primeiro, método GET tem limite [...] se eu não me engano 256 caracteres [...] o método POST, você consegue mandar muito mais."
- "Chave igual valor. O e comercial, [...] chave 2 [...] igual valor 2."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de XHR; precisões `[external]` pela especificação XHR e Fetch do WHATWG, pela RFC 9110 e pela MDN, de memória, sem fetch. Conferido no navegador embutido (Chrome, `127.0.0.1:9301` → API Node em `127.0.0.1:3301`): XHR síncrono devolve `readyState` 4 e status 200 na linha seguinte ao `send`; assíncrono lido na linha seguinte está em `readyState` 1, status 0; `abort()` no `readyState` 2 gera os eventos `[2, 200]` e depois `[4, 0]` e dispara `onabort`. O aviso de XHR síncrono não apareceu na leitura do console pela ferramenta (o Chrome manda deprecações para o painel Issues). Node 22: `http.maxHeaderSize` = 16384.

1. **O GET não tem limite de 256 caracteres.** O HTTP não fixa limite de URL; a RFC 9110 recomenda aceitar ao menos 8.000 octetos. Os limites são de cada navegador e servidor (o Node aceita até 16 KB de cabeçalhos, URL incluída). O motivo forte para não pôr senha na URL é outro: ela fica em histórico, logs de servidor e proxy e no `Referer` ([[wiki/concepts/query-string]]).
2. **"O POST não espera valor de volta" é simplificação.** Um POST que cria recurso costuma responder 201 com o recurso criado (e `Location`). O próprio vídeo 05 devolve dados no POST.
3. **XHR síncrono está obsoleto na thread principal**, não proibido: ainda roda (conferido), e nos Web Workers é aceito. `timeout` e `responseType` não funcionam com ele na janela.
4. **Para só os headers, há o método HEAD** (o servidor manda só os cabeçalhos) ou `getResponseHeader` no `readyState` 2. O `abort` não para o servidor, que já pode ter processado e enviado; e, ao abortar, o `readyState` passa por 4 com status 0 antes de voltar a 0 (o 4 da aula é esse).
5. **`setRequestHeader` só entre `open` e `send`**; fora disso lança `InvalidStateError`. A ordem da aula está certa.
6. **Valores precisam de encoding:** espaço, `&` e `=` dentro do valor quebram o formato. `encodeURIComponent`, ou `send(new URLSearchParams({username, age}))`, que já põe o `Content-Type` certo.
7. **`application/x-www-form-urlencoded` não dispara preflight de CORS** (é um dos três tipos "simples"); `application/json` dispararia. O método POST também é simples: a skill (`nodejs-fastify-advanced.md`) lista "POST" entre os que geram `OPTIONS`, o que só vale com outro `Content-Type` ou cabeçalho customizado ([[wiki/concepts/cors]]).
8. **`addEventListener` é a forma preferida** mesmo com uma função só: não sobrescreve outro handler. Hoje, `fetch` substitui o XHR, e `AbortController` faz o papel do `abort` ([[wiki/concepts/fetch-api]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chrome-devtools]]: o aviso e a aba Network.

## Concepts

- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/ajax]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/http-headers]]
- [[wiki/concepts/query-string]]
- [[wiki/concepts/cors]]
- [[wiki/concepts/fetch-api]]

## Open Questions

- **"o verbo HTTP quem tiver passado"**, **"Só quem pode ainda passar"**, **"Testado pessoas normais"**: literais.
- **"coisas sobre o Wiki"**: tema que o curso não cobre e que usaria XHR síncrono (Web Workers? Node?); literal.
- **"esse evento o diferente onde ele vai ficar"**, **"verificação em TI"**, **"o Ajax construídos templos"**, **"dos status clientes"**, **"fale de 200, sobre o porquê. Harris responde que ele tinha mais uns 10"**, **"em vários graus da Ordem"**: literais.
- **"sobre cinco, no dia 5"**: talvez "sobre síncrono"; literal.
- **"que é igual foi enxotado"** (function?), **"o ID aí"** (o `on...`?), **"o único clube que presta"** (callback?), **"um mês"**, **"uma mão"**: literais. O `[o on]` foi inserido uma vez.
- **"Quem não para o método"**, **"já que se sintam assim"**, **"que aquele que você me deu vai mandar"**, **"Eu sei que isso"**, **"quando o usuário estiver pronto"**: literais.
- **"ele mostrou a realidade aqui"**, **"Ele trouxe os registros"**, **"dando origem a pontos abaixo"**, **"Como vc aqui vai pressionar"**, **"a gente não determinou a requisição"**: literais.
- **"ter um rei do Estado, então vai usar o metro"**, **"o jogo Maker"**, **"quando eu te mando um pouquinho"**, **"os browsers do Estado"**: literais.
- **"O novamente lhe mandou um valor"**, **"Postigo espera que o servidor levou"**, **"Sei que você vai mandar"**, **"aliado"**: literais.

## Raw quotes

- "A gente não deve utilizar nunca no browser esse formato aqui."
- "O corpo da resposta pode ser algo gigantesco."
