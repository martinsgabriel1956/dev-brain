---
type: concept
title: "Same-Origin Policy"
aliases: ["same-origin policy", "sop", "política de mesma origem", "cross-origin read", "cross-origin write"]
date_created: 2026-11-03
date_updated: 2026-12-11
source_count: 8
tags: [same-origin-policy, navegador, seguranca, origem, cross-origin]
skill: tech-mentor-security
status: draft
---

# Same-Origin Policy

Política do navegador que limita como uma origem interage com outra. Duas URLs têm a mesma origem quando protocolo, domínio e porta são iguais ([[wiki/sources/csrf-cross-site-request-forgery]], [[wiki/sources/browser-security]]).

## Os três cenários

| Cenário | Exemplos | Padrão |
|---|---|---|
| **Cross-origin write** | envio de formulário, redirect | geralmente permitido |
| **Cross-origin embedding** | imagem, style sheet, iframe | geralmente permitido |
| **Cross-origin read** | ler a resposta de uma requisição | bloqueado |

[external] A classificação é a da [MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy), que faz duas ressalvas: alguns pedidos exigem preflight, e o embedding vaza parte da informação, como as dimensões de uma imagem incorporada.

## O que a política não impede

A escrita passa. A [[wiki/entities/portswigger|PortSwigger]] descreve o CSRF como um contorno "parcial" da política, que existe para impedir que sites interfiram uns nos outros ([[wiki/sources/csrf-portswigger-web-security-academy]]). Não contradiz a outra fonte: ninguém lê a resposta. É por isso que [[wiki/concepts/csrf]] funciona sem violar a política: a requisição autenticada chega ao servidor, e o atacante não precisa ler a resposta ([[wiki/sources/csrf-cross-site-request-forgery]]). [external] A própria MDN indica um token imprevisível para bloquear escritas entre origens ([[wiki/concepts/csrf-token]]).

## Origem não é site

Origem compara protocolo, domínio e porta. [[wiki/concepts/samesite-cookie|`SameSite`]] compara **site**, que é mais amplo: `app.exemplo.com` e `blog.exemplo.com` são origens diferentes, mas o mesmo site. [external] Definição em [PortSwigger](https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions). A MDN também avisa que cookies usam uma definição própria de origem.

## Relação com outros conceitos

- [[wiki/concepts/cors]] — relaxa a política de forma controlada, a partir do servidor
- [[wiki/concepts/cors-misconfiguration]] — quando esse relaxamento é amplo demais
- [[wiki/concepts/xss]] — o script injetado roda na própria origem da vítima, então a política não o contém `[external — conhecimento geral]`

Em [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]], o React em `localhost:3000` chamando a API em `localhost:3333` é uma origem diferente (outra porta), daí o CORS.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], o Ajax serve para requisições "de preferência na mesma URI [...] no mesmo domínio que você está", ou "em outro servidor que permita". A permissão é o [[wiki/concepts/cors|CORS]] do servidor de destino.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-api-rest-com-express]] e [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], a mesma máquina com portas diferentes (front `:9000`, API `:3000`) já é outra origem; "problema de CORS é um problema de origem". Bloqueado, o servidor ainda recebe e processa a requisição (conferido); o navegador só nega a resposta ao script.

## Na MDN: requisição simples e site × origem

[[wiki/sources/csrf-mdn-web-docs]] explica por que a escrita passa: o `<form>` gera [[wiki/concepts/requisicao-simples-cors|requisição simples]], permitida entre origens por compatibilidade; requisições não simples não são enviadas entre origens por padrão. E confirma "origem não é site" com fonte primária: `foo.example.org` e `bar.example.org` são o mesmo site e origens diferentes, o que limita [[wiki/concepts/samesite-cookie|`SameSite`]] e a aceitação de `same-site` no [[wiki/concepts/fetch-metadata]].

## Key sources

- [[wiki/sources/csrf-cross-site-request-forgery]] — os três cenários e por que CSRF não quebra a política
- [[wiki/sources/browser-security]] — a política como base da segurança do navegador (scheme + host + port)
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: porta diferente = origem diferente
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-api-rest-com-express]]: JavaScript Ninja, semana 32, vídeo 02: API REST com Express, app.get e o primeiro erro de CORS
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/csrf-portswigger-web-security-academy]]: CSRF como contorno parcial da política
- [[wiki/sources/csrf-mdn-web-docs]]: requisição simples passa entre origens; site × origem
