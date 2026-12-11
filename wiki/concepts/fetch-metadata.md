---
type: concept
title: "Fetch Metadata (Sec-Fetch-*)"
aliases: ["fetch metadata", "sec-fetch-site", "sec-fetch headers", "resource isolation policy"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_count: 2
tags: [fetch-metadata, sec-fetch-site, csrf, http-headers, browser-security, seguranca]
skill: tech-mentor-security
status: draft
---

# Fetch Metadata (Sec-Fetch-*)

Conjunto de headers de requisição que o **navegador** adiciona sozinho, descrevendo o contexto da requisição. O servidor usa esses headers para aceitar ou recusar a requisição ([[wiki/sources/csrf-mdn-web-docs]]). Como a página não consegue defini-los, servem de sinal confiável vindo de navegadores atuais.

## `Sec-Fetch-Site` contra CSRF

É o header mais relevante para [[wiki/concepts/csrf]]: diz se a requisição é `same-origin`, `same-site`, `cross-site` ou `none` (iniciada pelo usuário, como digitar a URL). A [[wiki/entities/mdn-web-docs|MDN]] mostra um handler [[wiki/entities/express|Express]] que só altera estado com `same-origin` ou `same-site` e põe Fetch Metadata entre as três defesas principais, ao lado do [[wiki/concepts/csrf-token|token]] e de [[wiki/concepts/requisicao-simples-cors|evitar requisições simples]]. No checklist, deve ser considerado "seja qual for o mecanismo" usado para emitir requisições.

`[skill: tech-mentor-security]` `security/browser-security.md` lista os outros headers (`Sec-Fetch-Mode`, `Sec-Fetch-Dest`, `Sec-Fetch-User`) e um middleware de *Resource Isolation Policy* que também libera navegações top-level entre sites. [[wiki/sources/browser-security]] resume: permite rejeitar no servidor requisições não esperadas.

## Cuidados

- **Header ausente:** navegadores antigos e clientes não-navegador não mandam o header. O exemplo da MDN nega; o middleware da skill deixa passar. [external] O [cheat sheet da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) pede fallback (ver [[wiki/concepts/csrf]]).
- **`same-site` confia nos subdomínios:** aceitar `same-site` tem o mesmo limite que a MDN aponta no [[wiki/concepts/samesite-cookie|`SameSite`]] (site ≠ origem, [[wiki/concepts/same-origin-policy]]). Inferência da wiki: aceitar só `same-origin` é o mais estrito.
- A [[wiki/entities/portswigger|PortSwigger]] não o inclui entre as defesas comuns ([[wiki/sources/csrf-portswigger-web-security-academy]]).

## Relação com outros conceitos

- [[wiki/concepts/validacao-por-referer]] — outra checagem de contexto, baseada em header que pode faltar ou ser filtrado
- [[wiki/concepts/http-headers]] — os headers `Sec-` são proibidos para scripts `[external — conhecimento geral]`
- [[wiki/concepts/defense-in-depth]]

## Key Sources

- [[wiki/sources/csrf-mdn-web-docs]] — `Sec-Fetch-Site` como uma das três defesas principais; exemplo em Express
- [[wiki/sources/browser-security]] — Fetch Metadata para rejeitar requisições não esperadas
