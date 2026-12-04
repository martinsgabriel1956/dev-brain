---
type: concept
title: "AJAX"
aliases: ['Asynchronous JavaScript and XML']
date_created: 2026-10-14
date_updated: 2026-12-04
source_count: 10
tags: [ajax, javascript, web, historia]
skill: tech-mentor-frontend
status: draft
---

# AJAX

Requisições assíncronas do navegador ao servidor sem recarregar a página. Garoto-propaganda: [[wiki/entities/gmail]] (2004). Base técnica das [[wiki/concepts/single-page-application|SPAs]]. [external] `XMLHttpRequest` foi criado pela Microsoft (IE5); o termo "AJAX" foi cunhado por Jesse James Garrett em 2005 (de memória, sem URL verificada). Ver [[wiki/concepts/historia-do-front-end]].

Em [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]], [[wiki/entities/nasser|Násser]] abre a lista de exemplos de JavaScript assíncrono com o AJAX, e a vantagem que dá é a dele: "carregar seção [...] sem precisar recarregar a página inteira" (o miolo do produto num e-commerce). Ver [[wiki/concepts/javascript-assincrono]].

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], [[wiki/entities/nasser|Násser]] define AJAX como "Asynchronous JavaScript XML [...] o uso do objeto XML HTTP request" e mostra na prática: `new XMLHttpRequest()`, `open`/`send` contra a API do GitHub, `onreadystatechange` e `JSON.parse(responseText)`. Vende como alternativa ao "clássico do F5". O nome completo tem "and", e a técnica não é "simplesmente o JavaScript assíncrono". Ver [[wiki/concepts/xmlhttprequest]].

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] abre a semana com o nome por extenso, "Asynchronous JavaScript and XML", e avisa que o XML ficou só no nome: a resposta "pode ser qualquer coisa" (texto, HTML, JSON). Serve para trazer dados "sem que você precise recarregar toda a tela", de preferência do mesmo domínio ou de outro servidor "que permita" ([[wiki/concepts/cors]]). Os vídeos seguintes cobrem o ciclo do [[wiki/concepts/xmlhttprequest|XHR]] ([[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]), a leitura da resposta ([[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]) e o `try/catch` para quando ela não é JSON ([[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]).

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] revisa o Ajax e o leva ao servidor: "normalmente nós vamos trabalhar com JSON", e a outra ponta é uma [[wiki/concepts/api-rest|API REST]] em [[wiki/entities/express|Express]]. Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], Ajax síncrono existe (terceiro parâmetro `false`), mas "a gente não deve utilizar nunca no browser": trava a thread principal ([[wiki/concepts/javascript-assincrono]]).

## Key sources

- [[wiki/sources/historia-do-front-end-akita-ep4]]
- [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]]: FrontPUSH, JavaScript aula 12: AJAX como primeiro exemplo de assíncrono
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: AJAX na prática com XHR
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
- [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]]: JavaScript Ninja, semana 32, vídeo 01: revisão do XHR e introdução a API REST
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST com setRequestHeader

## No React: The Complete Guide (Maximilian Schwarzmüller)

No roteiro de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]], o módulo de HTTP conecta o app React ao servidor "com requisições HTTP assíncronas (Ajax)", em SPA ou MPA ([[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-08-visao-geral-do-curso]]
