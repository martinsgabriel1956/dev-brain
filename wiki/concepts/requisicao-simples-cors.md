---
type: concept
title: "Requisição Simples (CORS)"
aliases: ["simple request", "requisicao simples", "requisição não simples", "non-simple request", "preflight", "evitar requisições simples"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_count: 3
tags: [cors, preflight, csrf, fetch, xmlhttprequest, navegador, seguranca]
skill: tech-mentor-security
status: draft
---

# Requisição Simples (CORS)

O navegador separa as requisições HTTP em **simples** e as demais. As simples, como o envio de um `<form>`, saem entre origens sem bloqueio, porque formulários fazem isso desde o começo da web e a compatibilidade precisa ser mantida ([[wiki/sources/csrf-mdn-web-docs]]). As não simples, como uma requisição com header customizado, não são enviadas entre origens por padrão.

`[external]` Pela [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS#simple_requests), simples é GET, HEAD ou POST, só com headers da lista segura e `Content-Type` igual a `application/x-www-form-urlencoded`, `multipart/form-data` ou `text/plain`. O resto passa antes por um preflight `OPTIONS`.

## Como defesa contra CSRF

Para sites que emitem as requisições que alteram estado com [[wiki/concepts/fetch-api|`fetch()`]] ou [[wiki/concepts/xmlhttprequest|`XMLHttpRequest`]], a MDN propõe garantir que elas **nunca sejam simples** ([[wiki/sources/csrf-mdn-web-docs]]):

- `Content-Type: application/json`; ou
- um header customizado qualquer (`X-MY-BANK-ANTI-CSRF: 1`), cuja presença o servidor confere.

Assim um formulário de outro site não consegue reproduzir a requisição. Para `<form>`, a defesa é o [[wiki/concepts/csrf-token]].

Inferência da wiki: a variante JSON só funciona se o servidor **recusar** outros `Content-Type`. Um formulário consegue mandar JSON como `text/plain`, que é simples. A MDN só diz explicitamente que o servidor confere o header customizado.

## O CORS desfaz a defesa

[[wiki/concepts/cors|CORS]] serve para relaxar essa restrição. A MDN avisa: se a resposta trouxer `Access-Control-Allow-Origin` com a origem do atacante **e** `Access-Control-Allow-Credentials`, o site fica vulnerável a [[wiki/concepts/csrf]] a partir dela. É o caso de [[wiki/concepts/cors-misconfiguration]] com reflexo da origem.

## Visto na prática

Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], um POST `application/x-www-form-urlencoded` foi gravado pela API mesmo com o CORS bloqueando a resposta, porque requisição simples não passa por preflight. Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], esse `Content-Type` aparece como um dos tipos simples (ver [[wiki/concepts/cors]]).

## Relação com outros conceitos

- [[wiki/concepts/same-origin-policy]] — bloqueia a leitura, não a escrita; a requisição simples é essa escrita
- [[wiki/concepts/fetch-metadata]] — a outra defesa que não depende de token
- [[wiki/concepts/http-headers]]

## Key Sources

- [[wiki/sources/csrf-mdn-web-docs]] — evitar requisição simples como defesa principal para `fetch()`/XHR; o furo do CORS com credenciais
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]] — POST simples gravado mesmo bloqueado
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]] — `x-www-form-urlencoded` como tipo simples
