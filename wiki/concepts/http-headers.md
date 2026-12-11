---
type: concept
title: "Headers HTTP"
aliases: ["http headers", "cabeçalhos http", "authorization header", "content-type"]
date_created: 2026-09-30
date_updated: 2026-12-11
source_count: 11
tags: [http, headers, api, metadados]
skill: tech-mentor-networking
status: stub
---

# Headers HTTP

**Metadados da comunicação** numa [[wiki/concepts/requisicao-http]] ou resposta — informação *sobre* a mensagem, não o conteúdo (que vai no body). Analogia: etiqueta da encomenda vs. conteúdo da caixa.

| Header | Diz |
|---|---|
| `Content-Type` | formato do conteúdo enviado (ex.: `application/json`) |
| `Accept` | formatos de resposta aceitos pelo cliente |
| `Authorization` | credenciais (ex.: `Bearer <token>`, ver [[wiki/concepts/jwt]]) |
| `Cookie` | dados de sessão ([[wiki/concepts/sessoes-http-cookies]]) |
| `User-Agent` | origem: navegador, app ou bot |
| `Cache-Control` | se a resposta pode ser guardada/reaproveitada ([[wiki/concepts/http-caching]]) |

## Referer como defesa

Algumas aplicações checam o `Referer` para barrar [[wiki/concepts/csrf]], aceitando só pedidos do próprio domínio. É menos eficaz que o token ([[wiki/concepts/validacao-por-referer]], [[wiki/sources/csrf-portswigger-web-security-academy]]).

## Armadilhas de depuração

Um 401 pode vir de erro trivial: header com nome errado, esquecer `Bearer` ou o espaço depois dele, token expirado ([[wiki/concepts/debug-de-requisicao-http]]). Headers também participam de [[wiki/concepts/cors]] (`Access-Control-Allow-Origin` etc.).

## No JStack, aula 02

Em [[wiki/sources/jstack-http-e-apis-rest]]: headers são "chave e valor separados por dois pontos", case-insensitive (`content-type` = `Content-Type`), vão na request e na response; `authorization: Bearer usertoken` leva o [[wiki/concepts/jwt]]. Custom headers "sempre começam com X", como `X-Org-ID: 1123` para a organização selecionada.

**Correção:** a RFC 6648 (2012) desaconselha o prefixo `X-` em headers novos `[external]` https://www.rfc-editor.org/rfc/rfc6648. E um header de organização vindo do cliente precisa ser validado no servidor ([[wiki/concepts/multi-tenancy]]).

## Na NLW #2, dia 2 (Diego Fernandes)

Descritos como o que define se a mensagem quer "criar [...] uma lista [...] editar, deletar": quem faz isso é o método. Os cabeçalhos levam `Content-Type`, `Authorization`, `Accept`. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## No JStack, aula 04

Em [[wiki/sources/jstack-criando-o-servidor-http]], os headers da resposta vão num objeto, segundo argumento do `writeHead`: `{ 'Content-Type': 'text/html' }`. Falta o `charset=utf-8` ([[wiki/concepts/charset]]).

Em [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]], o método HEAD "vem de puxar o cabeçalho", para quando "você precisa dos metadados de alguma coisa". O HEAD devolve os mesmos cabeçalhos do GET (`Content-Type`, `Content-Length`, `Last-Modified`) sem o corpo.

Em [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]], o console mostra "o cache control, ou seja, meio que são as configurações de metadata". No Axios ele está em `response.headers` (cabeçalhos da resposta), não no `config` da requisição.

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]], o `readyState` 2 é "os headers foram recebidos [...] a primeira coisa que é recebida". Na aba Net: `Content-Type: text/html` na raiz, `application/javascript` e `Content-Length: 316` no `main.js`, data, última modificação e servidor. `[external]` Pelo código, `getResponseHeader()`/`getAllResponseHeaders()` a partir do estado 2; `text/javascript` é o tipo recomendado desde a RFC 9239.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]], `setRequestHeader('Content-Type', 'application/x-www-form-urlencoded')` diz ao servidor como ler o corpo do POST; só vale entre `open` e `send`. Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], a falta do `Access-Control-Allow-Origin` na resposta é o que o navegador acusa no erro de CORS.

## Headers como Defesa Anti-CSRF (MDN)

[[wiki/sources/csrf-mdn-web-docs]] usa headers em duas das três defesas principais: [[wiki/concepts/fetch-metadata|`Sec-Fetch-Site`]], posto pelo navegador, e um header customizado qualquer (ou `Content-Type: application/json`), que torna a requisição [[wiki/concepts/requisicao-simples-cors|não simples]]. Os headers de resposta `Access-Control-Allow-Origin` + `Access-Control-Allow-Credentials` desfazem a segunda. Não fala em `Referer` nem `Origin`.

## Key sources
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — headers como frases da conversa
- [[wiki/sources/jstack-http-e-apis-rest]]: case-insensitive, Authorization Bearer, X-Org-ID (prefixo X- desaconselhado pela RFC 6648)
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: headers × método
- [[wiki/sources/jstack-criando-o-servidor-http]]: headers no writeHead; text/html sem charset
- [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]]: FrontPUSH, JavaScript aula 13: HEAD e cabeçalhos como metadados
- [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]]: FrontPUSH, JavaScript aula 16: cache-control em response.headers
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST com setRequestHeader
- [[wiki/sources/csrf-portswigger-web-security-academy]]: `Referer` como defesa anti-CSRF
- [[wiki/sources/csrf-mdn-web-docs]]: `Sec-Fetch-Site`, header customizado e ACAO/ACAC no contexto de CSRF
