---
type: concept
title: "Middleware"
aliases: ["middlewares", "pedágio da requisição"]
date_created: 2026-09-30
date_updated: 2026-12-15
source_count: 7
tags: [backend, http, middleware, autenticacao, validacao]
skill: tech-mentor-networking
status: stub
---

# Middleware

Camada entre a **rota** e o **controller** por onde a [[wiki/concepts/requisicao-http]] passa antes de chegar à regra de negócio — "um pedágio no meio do caminho". Verificações típicas:

- o token de autenticação é válido? ([[wiki/concepts/jwt]], [[wiki/concepts/autenticacao-e-autorizacao]])
- o usuário tem permissão para esta rota?
- o corpo está no formato esperado?

Se falhar, o servidor responde já ali ([[wiki/concepts/http-status-code|401/403]]), e o código do controller/service nunca executa — explicação comum para "a requisição parece certa mas não chega no meu código".

Fluxo: rota → middleware → controller → service → banco ([[wiki/concepts/arquitetura-em-3-camadas]]). Outros usos comuns [external]: logging, [[wiki/concepts/rate-limiting]], CORS ([[wiki/concepts/cors]]), parsing de body.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]], `app.use(express.json())` é "como se fosse [...] um plugin": sem ele, o `request.body` chega vazio. `cors()` e `express.static` também entram por `app.use`.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]], a rota encadeia `upload.single('image')`, `celebrate(...)` e o controller. A ordem importa: o Multer grava o arquivo antes da validação recusar o body.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], `app.use(cors())` antes das rotas. Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], `app.use(bodyParser.urlencoded({ extended: false }))`: o que é registrado com `use` roda "antes de bater na tua rota", então a ordem pode importar; entre `cors` e `body-parser`, não. O que importa é o parser vir antes da rota que lê `req.body` (skill lang-dynamic, `nap-frameworks.md`: middlewares executam em ordem de registro).

## Teste de middleware

Middleware customizado (ASP.NET) entra no bloco de infraestrutura de [[wiki/concepts/prioridade-de-teste-unitario-em-legado]]: depende de `HttpContext` e do pipeline, e costuma ser escrito uma vez e não mudar mais, então testá-lo rende pouco no começo. [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]

## Middleware de log com `debug`

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], um middleware do [[wiki/entities/express]] registra cada requisição no namespace `api:main` e chama `next()` para continuar o processo. Logar body e query, como no exemplo, pede cuidado com senha e token.

## Key sources
- [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] — middleware como pedágio
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: app.use como "plugin": express.json, cors, static
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: ordem upload → validação → controller
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: middleware que loga cada requisição e chama next

## Key sources (adição 2026-12-14)

- [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]: middleware como infraestrutura de baixa prioridade de teste
