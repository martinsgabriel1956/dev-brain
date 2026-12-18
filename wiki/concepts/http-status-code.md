---
type: concept
title: "Status Code HTTP"
aliases: ["status code", "códigos de status http", "401 vs 403", "200 404 500"]
date_created: 2026-09-30
date_updated: 2026-12-17
source_count: 19
tags: [http, api, status-code, erros]
skill: tech-mentor-networking
status: stub
---

# Status Code HTTP

Número na resposta que **comunica o resultado da intenção** do cliente. Pergunta certa: "o que o servidor está me dizendo?", e não "deu 200?".

| Código | Significado | Observação |
|---|---|---|
| 200 OK | processada com sucesso | |
| 201 Created | recurso criado | típico de POST |
| 301 Moved Permanently | mudou de endereço definitivamente | [[wiki/concepts/http-redirect-301-302]] |
| 400 Bad Request | requisição inadequada | |
| 401 Unauthorized | autenticação ausente/inválida | na prática, "não autenticado" — [[wiki/concepts/autenticacao-e-autorizacao]] |
| 403 Forbidden | sei quem você é, mas não tem permissão | autorização |
| 404 Not Found | recurso não existe | |
| 429 Too Many Requests | estourou o [[wiki/concepts/rate-limiting]] | |
| 500 Internal Server Error | algo quebrou no servidor | |

[[wiki/concepts/middleware]] costuma responder 401/403 antes de a requisição chegar ao controller — por isso o código do negócio "nunca é executado".

[external] Famílias: 1xx informativo, 2xx sucesso, 3xx redirecionamento, 4xx erro do cliente, 5xx erro do servidor (RFC 9110 §15, https://www.rfc-editor.org/rfc/rfc9110#name-status-codes).

## 429 Too Many Requests

Definido pela RFC 6585 (2012), com `Retry-After` opcional. Ver [[wiki/concepts/http-429-too-many-requests]].

Em [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]], "ponto não encontrado" responde 400, mas o código certo é 404. 400 é requisição malformada, como um `id` que não é número.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], o `errors()` do celebrate responde 400 com `message` e as chaves inválidas. Sem imagem, o controller quebra com 500.

## No JStack, aula 02

Em [[wiki/sources/jstack-http-e-apis-rest]], as famílias pelo primeiro dígito e os principais: 200, 201, 204, 400, "401/403: Unauthorized", 404, 405, 409, 500. Duas imprecisões: 401 (não autenticado) e 403 (sem permissão) não são a mesma coisa, e o status não é um header; no HTTP/2 ele aparece como o pseudo-header `:status` ([[wiki/concepts/http2]]).

## Na NLW #2, dia 2 (Diego Fernandes)

201 no `POST /classes` e no `POST /connections`; 400 para filtros ausentes (certo) e para "erro inesperado" ao gravar, que seria 500. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## No JStack, aula 04

Em [[wiki/sources/jstack-criando-o-servidor-http]], `response.writeHead(200, {...})`: o status é o primeiro argumento, e 200 "porque a gente não tem regra de negócio nenhuma". No Node também dá para usar `response.statusCode = 201`.

## No JStack, aula 05

Em [[wiki/sources/jstack-criando-a-primeira-rota-da-api]]: 200 na listagem e 404 para "Cannot GET /asd". 405 Method Not Allowed é citado para "a rota users existe, mas [...] um post" e descartado; o 405 deve vir com o header `Allow`.

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], o painel Network mostra "statusCode [...] deu 200", mas o código testa só `readyState == 4` ("quando der certo"). 4 é `DONE` e também acontece com 404 ou 500; o teste certo inclui `XHR.status` ([[wiki/concepts/xmlhttprequest]]).

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], a aula corrige a anterior: `readyState` 4 "não significa que deu certo", e só `status == 200` resolve a Promise. A URL do GitHub com "uns caracteres a mais" volta 404 e cai no `catch`.

Em [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]], o Axios "já tem todos os tratamentos": rejeita quando o status sai de 2xx, ao contrário do fetch. Mas a aula não põe o `.catch`, e um 404 ficaria sem tratamento.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], a aba Network mostra "Status Code: 200 OK", e a aula lista 200, 404, 500 e "403 Forbidden, ou Now, não autorizado" (403 não é o "não autorizado"; esse é o 401). Em [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]], um arquivo inexistente chega ao `readyState` 4 com `ajax.status` 404: o 4 não diz se deu certo. Em [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]], `isRequestOk()` exige `status === 200`; o resto da família 2xx ficaria de fora.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], o erro "usuário não cadastrado" chega com 200 até a aula pôr `res.status(404)` antes do `json`; aí o `ajax.status` do front lê 404. Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], POST sem rota no Express dá `Cannot POST` com 404 (o 405 seria o código certo para "URL existe, verbo não"). Em [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]], "já cadastrado" volta com 200 e texto; o convencional seria 409, e 201 para o cadastro criado.

## 402 Payment Required

Reservado para uso futuro na RFC 9110, mas já usado para cobrar de robôs e agentes ([[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]). Ver [[wiki/concepts/http-402-payment-required]].

## Key sources
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — lista comentada de status e mudança de pergunta
- [[wiki/sources/rate-limit-arquitetura-onde-aplicar-estado-compartilhado-bernardo-lobato]] — 429 e RFC 6585
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: 400 usado para not found (deveria ser 404)
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: 400 do celebrate; 500 por req.file ausente
- [[wiki/sources/jstack-http-e-apis-rest]]: famílias e principais códigos; 401/403 juntos e status como "header" (corrigidos)
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: 201 e 400; 400 no lugar de 500
- [[wiki/sources/jstack-criando-o-servidor-http]]: 200 no writeHead do Node
- [[wiki/sources/jstack-criando-a-primeira-rota-da-api]]: 404 de fallback; 405 citado e descartado
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: 200 no painel, readyState no código
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: 200 resolve, o resto rejeita
- [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]]: FrontPUSH, JavaScript aula 16: Axios rejeita fora de 2xx
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: 200 OK e 404 na aba Network do DevTools
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: users.push em memória, cadastro duplicado e desafio 32
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: 402 no Pay Per Crawl da Cloudflare
