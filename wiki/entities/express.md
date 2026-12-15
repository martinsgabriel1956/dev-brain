---
type: entity
title: "Express"
aliases: ["Express.js", "express", "ExpressJS"]
date_created: 2026-11-16
date_updated: 2026-12-15
source_count: 17
tags: [nodejs, backend, framework, http, javascript]
skill: lang-dynamic
status: stub
---

# Express

Framework HTTP minimalista para o [[wiki/entities/nodejs|Node.js]]. O básico:
- `const app = express()` cria o servidor.
- `app.get/post(rota, (req, res) => ...)` define rotas.
- `app.use(...)` encadeia middlewares, como `express.static`, `express.json()` e `express.urlencoded()`.
- `app.listen(porta)` liga o servidor.

`[skill: lang-dynamic]` O Express 5 é a versão `latest` do npm (Node 18 ou mais novo). Ele repassa rejeições de handlers async para o `next(err)`, usa curingas nomeados nas rotas e deixa `req.body` como `undefined` sem parser. A skill compara: o Express tem o maior ecossistema, e o Fastify é 2 a 3 vezes mais rápido, com validação nativa. Para projetos novos, a skill recomenda Fastify.

## Na NLW #1, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] cria o servidor do Ecoleta:
- **Instalar e ligar:** `npm install express`, `require("express")`, `const server = express()` e `server.listen(3000)`. "Acredita que você criou um servidor com apenas três linhas de código?"
- **Rotas GET:** `server.get("/", (req, res) => ...)` para `/`, `/create-point` e `/search`, com `res.send`, depois `res.sendFile(__dirname + ...)` e por fim `res.render` do [[wiki/entities/nunjucks]].
- **Estáticos:** `server.use(express.static("public"))` serve CSS, scripts e imagens "como se as pastas já estivessem disponíveis aqui na raiz".
- **Alternativa:** dava para fazer o servidor "com o Node puro", mas "seria um arquivo muito grande".

Ver [[wiki/concepts/metodos-http]] e [[wiki/concepts/requisicao-http]].

## Na NLW #1, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] adiciona `server.post("/savepoint", ...)`, `server.use(express.urlencoded({ extended: true }))` (sem ele, `req.body` vem `undefined`), `req.query.search` para a busca e respostas dentro dos callbacks do banco. `[skill: lang-dynamic]` No Express 5, `urlencoded` passa a ter `extended: false` por padrão.

Na NLW #1 com [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]), o Express é "um micro framework para lidar com rotas", agora em TypeScript: `@types/express -D`, `app.get('/users')`, `response.json([...])` e `app.listen(3333)`.

Na API de [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]): `express.Router()` em `routes.ts`, `app.use(express.json())` para ler o body, `express.static` para `/uploads`, `cors()`, e handlers `async` em controllers. `[skill: lang-dynamic]` No Express 4, erro em handler async não chega ao tratador e deixa a requisição pendurada; o Express 5 resolve.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: `upload.single('image')` (Multer) e `celebrate(...)` como middlewares encadeados na rota `POST /points`, mais `app.use(errors())` para devolver 400 com as mensagens do Joi.

## Na NLW #2, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]], o Proffy usa `const server = express()`, `server.use(express.static("public"))`, rotas `get` com `(req, res)`, `res.send`, `res.sendFile(__dirname + ...)`, `res.render` e `res.redirect("/study")`, `req.query` para os filtros e `listen(5500)`. Tensão: `express.static("public")` é relativo ao diretório de onde o processo roda.

## Na NLW #2, dia 5 (Mayk Brito)

Em [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]], `server.use(express.urlencoded({ extended: true }))` habilita o `req.body`, e `server.post("/save-classes", saveClasses)` recebe o cadastro. O fim é `res.redirect("/study" + queryString)`. Os handlers viram `async`; no `catch`, só `console.log`, e a requisição fica sem resposta.

## Na NLW #2, dia 2 (Diego Fernandes)

"Micro framework": `express()`, `app.listen(3333)`, `express.json()`, `express.Router()` em `routes.ts`, `Request`/`Response` tipados no controller e `cors()`. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]].

## No JStack, aula 04

Em [[wiki/sources/jstack-criando-o-servidor-http]]: "o Express não implementa nada de novo dentro do Node. Ele é só um framework"; "tudo o que a gente faz com o Express a gente conseguiria fazer também com o Node puro. Obviamente, com mais trabalho". O curso faz a primeira API só com `http` antes de usá-lo. O "mais trabalho" é o roteamento, middleware e parsing que o Express implementa em JavaScript.

## "Cannot GET" (JStack, aula 05)

Em [[wiki/sources/jstack-criando-a-primeira-rota-da-api]], o 404 imita "aquele formatinho que o Express usa muito": "Cannot GET /asd". O Express gera isso no handler final, com o texto escapado em HTML.

## Servidor de um Encurtador de URL em JS Puro

No MVP de [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]], o Express serve `POST /api/shorten` e `GET /:shortUrl` com `cors` e `express.json`. O autor nota que num Lambda com o framework Serverless o Express seria dispensável e que usá-lo é só conveniência local. `res.redirect` responde 302 por padrão `[external, não verificado nesta sessão]`.

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-api-rest-com-express]], `npm install --save express`, `var app = express()`, `app.get('/', (req, res) => res.send(...))` e `app.listen(3000)`; `require('express')` acha o pacote em `node_modules`; rota inexistente dá 404. Em [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], `app.use(cors())`, rota dinâmica `/user/:username` com `req.params`, `res.json` e `res.status(404).json(...)`. Em [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], `app.post` e `req.body` com `body-parser` (`urlencoded({ extended: false })`); tudo em `app.use` roda antes das rotas. Em [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]], `users.push` em memória com checagem de duplicado. Desde o Express 4.16, `express.urlencoded()`/`express.json()` dispensam o body-parser; o Express 5 muda `extended` para `false` e deixa `req.body` `undefined` sem parser (skill lang-dynamic, `nodejs-platform-2026.md`).

## Fetch Metadata na MDN

[[wiki/sources/csrf-mdn-web-docs]] usa um `app.post("/transfer", ...)` em Express para mostrar a defesa anti-CSRF por [[wiki/concepts/fetch-metadata]]: lê `req.headers["sec-fetch-site"]` e só altera estado com `same-origin` ou `same-site`.

## Logs internos com `DEBUG`

Em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]], rodar a aplicação com `DEBUG=*` mostra os logs internos do Express (rotas, dados da requisição). Ele usa o pacote [[wiki/entities/debug-npm|debug]] como dependência; a versão 5.3.0 declara `debug ^4.4.0` ([external](https://registry.npmjs.org/express/latest)). Para usar o `debug` no seu código, declare-o no seu `package.json`.

## Key sources

- [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]]: servidor, rotas GET, `express.static` e integração com Nunjucks (Express 4, 2020)
- [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]]: POST, urlencoded, req.body, req.query
- [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]: Express com TypeScript e @types/express, response.json
- [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]]: Router, express.json, express.static, cors, controllers
- [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]]: Multer e celebrate como middlewares de rota
- [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]]: NLW #2, dia 4: static, rotas, req.query, redirect
- [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]]: NLW #2, dia 5: urlencoded, post, redirect filtrado
- [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]]: NLW #2, Diego, dia 2: API do Proffy
- [[wiki/sources/jstack-criando-o-servidor-http]]: Express como framework sobre o http; curso começa sem ele
- [[wiki/sources/jstack-criando-a-primeira-rota-da-api]]: formato "Cannot GET /" imitado
- [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]]: API do encurtador com cors/express.json; dispensável no Lambda
- [[wiki/sources/javascript-ninja-api-rest-com-express]]: JavaScript Ninja, semana 32, vídeo 02: API REST com Express, app.get e o primeiro erro de CORS
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e res.status(404).json
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser e some/filter
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: users.push em memória, cadastro duplicado e desafio 32
- [[wiki/sources/csrf-mdn-web-docs]]: handler Express que checa `Sec-Fetch-Site`
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: logs internos ligados por `DEBUG`; `debug` como dependência
