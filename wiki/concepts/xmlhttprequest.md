---
type: concept
title: "XMLHttpRequest (XHR)"
aliases: ["XHR", "XMLHttpRequest", "readyState", "onreadystatechange", "responseText"]
date_created: 2026-11-16
date_updated: 2026-12-11
source_count: 12
tags: [javascript, web-api, xhr, ajax, http, assincrono, readystate, lang-dynamic]
skill: lang-dynamic
status: stub
---

# XMLHttpRequest (XHR)

A Web API original do navegador para fazer requisições HTTP por script, base do [[wiki/concepts/ajax|AJAX]]. Apesar do nome, trafega qualquer formato (hoje quase sempre [[wiki/concepts/json]]). Foi substituída na prática pela [[wiki/concepts/fetch-api|Fetch API]], mas continua por baixo de bibliotecas como o [[wiki/entities/axios|Axios]] no navegador.

`[external]` (MDN, especificação XHR do WHATWG), sem referência na skill lang-dynamic.

## Uso básico

```javascript
const xhr = new XMLHttpRequest()
xhr.open("GET", "https://api.github.com/users/octocat") // 3º parâmetro async = true por padrão
xhr.onload = function () {
  if (xhr.status >= 200 && xhr.status < 300) {
    console.log(JSON.parse(xhr.responseText))
  }
}
xhr.onerror = function () {
  console.log("falha de rede")
}
xhr.send() // o argumento é o corpo (null/vazio num GET)
```

## readyState

| Valor | Constante | Significado |
|---|---|---|
| 0 | `UNSENT` | criado, `open` ainda não chamado |
| 1 | `OPENED` | `open` chamado |
| 2 | `HEADERS_RECEIVED` | cabeçalhos e status recebidos |
| 3 | `LOADING` | corpo chegando |
| 4 | `DONE` | terminou, **com sucesso ou não** |

`onreadystatechange` dispara a cada mudança. `readyState === 4` não basta: é preciso conferir `status` ([[wiki/concepts/http-status-code]]); falha de rede dá `status` 0. `onload`, `onerror` e `responseType = "json"` simplificam.

## Pontos de atenção

- XHR síncrono (`async = false`) bloqueia a página e está obsoleto na thread principal ([[wiki/concepts/javascript-assincrono]]).
- O handler é um [[wiki/concepts/callback-javascript|callback]] de evento: roda quando o [[wiki/concepts/event-loop-performance-js|event loop]] entrega a resposta.
- Requisições para outra origem seguem as regras de [[wiki/concepts/cors]].
- No DevTools, a aba Network filtra por "Fetch/XHR" ([[wiki/concepts/debug-de-requisicao-http]]).

## No FrontPUSH, JavaScript aula 14

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], [[wiki/entities/nasser|Násser]] instancia `new XMLHttpRequest()` (a primeira "classe" do curso), faz `open('GET', <API do GitHub>)` e `send(null)`, e no `onreadystatechange` testa `readyState` 4 ("quando der certo") antes de `JSON.parse(XHR.responseText)`. Falta conferir o `status`.

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], o mesmo XHR vai para dentro de uma Promise e ganha o teste que faltava: dentro do `readyState == 4`, `if (XHR.status == 200)` resolve, senão rejeita. "O estado de pronto não significa que deu certo." Embrulhar uma API de callback numa Promise é *promisificar*.

Em [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]], o Axios é "um encapsulamento do XML HTTP request": no navegador ele usa XHR por baixo (`response.request` é o XHR), e no Node o módulo `http`.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Quatro vídeos sobre o XHR na era ES5. Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], os três passos (`new XMLHttpRequest()`, `open('GET', '/')`, `send()`) e a requisição aparecendo como `xhr` na aba Network. Em [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]], `onreadystatechange` dispara três vezes (2, 3, 4) porque o handler foi atribuído depois do `open`; a aula chama o 4 de "concluído com sucesso", mas mostra um 404 chegando ao 4. Em [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]], o teste certo vira `isRequestOk()` (`readyState === 4 && status === 200`), e entram `responseText` + `JSON.parse` e `responseXML` (só com resposta XML; senão `null`). Em [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]], `try/catch` em volta do `JSON.parse` para cair no `responseText` cru ([[wiki/concepts/try-catch-javascript]]).

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]], a revisão: `open` com verbo e URL, `send`, `onreadystatechange`, `readyState` 0 a 4, `status`, `responseText` e `responseXML`. Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], o terceiro parâmetro do `open` (`false` = síncrono: sem evento, mas trava a interface e o Chrome avisa), `onreadystatechange` (uma função) × `addEventListener('readystatechange')` (várias), e o `abort()` no `readyState` 2 para pegar só os headers. Conferido no navegador embutido: síncrono devolve `readyState` 4 e 200 na linha seguinte; assíncrono lido logo após o `send` está em 1 com status 0; o abort no 2 gera `[4, 0]` e `onabort`. Para só cabeçalhos, o método HEAD é o caminho direto. Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]] e [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], o POST: `setRequestHeader('Content-Type', 'application/x-www-form-urlencoded')` entre `open` e `send`, corpo `username=Roberto&age=32`. Em [[wiki/sources/javascript-ninja-api-rest-com-express]], o XHR do front em `:9000` para a API em `:3000` falha primeiro por falta de `http://` na URL.

## Defesa Anti-CSRF

A mesma regra do `fetch()` vale para o XHR: requisições que alteram estado não devem ser [[wiki/concepts/requisicao-simples-cors|simples]]; um `setRequestHeader` com header customizado ou `Content-Type: application/json` basta, enquanto o CORS não liberar a origem com credenciais ([[wiki/sources/csrf-mdn-web-docs]]).

## Key sources

- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: XHR com open, send, readyState e responseText
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: XHR promisificado, com status 200
- [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]]: FrontPUSH, JavaScript aula 16: Axios como embrulho do XHR
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
- [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]]: JavaScript Ninja, semana 32, vídeo 01: revisão do XHR e introdução a API REST
- [[wiki/sources/javascript-ninja-api-rest-com-express]]: JavaScript Ninja, semana 32, vídeo 02: API REST com Express, app.get e o primeiro erro de CORS
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST com setRequestHeader
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
- [[wiki/sources/csrf-mdn-web-docs]]: XHR com requisição não simples como defesa anti-CSRF
