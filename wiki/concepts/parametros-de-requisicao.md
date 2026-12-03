---
type: concept
title: "Parâmetros de requisição (route, query e body)"
aliases: ["route params", "request params", "query params", "request body", "tipos de parâmetros"]
date_created: 2026-11-16
date_updated: 2026-12-03
source_count: 4
tags: [http, api, rest, express, backend]
skill: lang-dynamic
status: stub
---

# Parâmetros de requisição (route, query e body)

Os três lugares onde um cliente manda dados para uma rota HTTP, como [[wiki/entities/diego-fernandes]] os apresenta no dia 2 da NLW #1 ([[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]):

| Tipo | Onde | No Express | Para quê |
|---|---|---|---|
| **Route params** | no caminho, `/users/:id` | `request.params.id` | identificar um recurso; "99% das vezes [...] obrigatório" |
| **Query params** | depois do `?`, `?search=on&page=2` | `request.query.search` | filtro, paginação, ordenação; opcionais |
| **Request body** | no corpo (JSON) | `request.body`, com `app.use(express.json())` | dados para criar ou editar |

**O que a tabela não diz:**

- **Tudo chega como texto.** `:id` é string e query pode ser string, array ou ausente, então "o query pode vir qualquer coisa". `Number()` e `String()` só calam o TypeScript; o certo é validar com schema e responder 400 ([[wiki/concepts/validacao-de-entrada]]).
- **Query string fica gravada** em logs, histórico e cabeçalhos `Referer`. Dado sensível vai no body ou em header, sempre com HTTPS. Ver [[wiki/concepts/query-string]].
- **Headers são a quarta via,** para autenticação (`Authorization`), formato (`Content-Type`) e idioma.

Relacionado: [[wiki/concepts/recurso-rest]], [[wiki/concepts/metodos-http]], [[wiki/concepts/requisicao-http]], [[wiki/concepts/middleware]].

## Na NLW #2, dia 2 (Diego Fernandes)

Os três tipos: body (`express.json()`, senão `undefined`), route params (`/users/:id`, "para identificar [o] recurso") e query params (paginação, filtro, ordenação). A listagem do Proffy filtra por `week_day`, `subject` e `time` na query, com `as string` que ignora o caso de array. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], `/user/:username` e `req.params.username` substituem uma rota por usuário. Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], o POST manda no corpo, lido em `req.body` com body-parser: "no GET a gente pega o `req.params`; no body a gente pega `req.body`". Um objeto comum como tabela (`users[username]`) acha `constructor`; `Object.hasOwn` ou `Map` evitam.

## Key sources

- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: route params, query params e body no Insomnia e no Express
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: body, route e query params; filtros do Proffy
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
