---
type: source
title: "API REST: CORS e parâmetros de rota (JavaScript Ninja, semana 32, vídeo 03)"
aliases: ["JS Ninja CORS", "03 - REST Api - Cors (semana 32)", "JS Ninja req.params", "JS Ninja res.json e status"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, express, cors, same-origin-policy, req-params, json, status-code, api-rest, seguranca, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-api-rest-cors-e-parametros-de-rota.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# API REST: CORS e parâmetros de rota (JavaScript Ninja, semana 32, vídeo 03)

## TL;DR

Terceiro vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Libera o [[wiki/concepts/cors|CORS]] no [[wiki/entities/express|Express]], troca rotas fixas por parâmetro de rota e responde JSON com status.

- **`npm install --save cors`** e `app.use(cors())` antes das rotas: "todo request [...] tá liberado pra qualquer outra [...] origem".
- **CORS é "problema de origem"**; quem libera é o back-end: o front pede "eu preciso que você libere", e o back libera "se a aplicação fizer sentido" ([[wiki/concepts/same-origin-policy]]).
- **O primeiro erro era outro:** faltava o `http://` na URL. Comentando o `app.use(cors())`, aparece o erro de CORS de verdade ("Access-Control-Allow-Origin").
- **Rota dinâmica:** em vez de uma rota por usuário, `/user/:username`, lido em `req.params.username` ([[wiki/concepts/parametros-de-requisicao]]).
- **`res.json(users[username])`** com um objeto de pessoas (João 30, Maria 22, Fernando 20); usuário inexistente volta "objeto em branco".
- **Status:** sem tratar, o erro "usuário não cadastrado" chega com **200**; com `res.status(404)` antes do `json`, o `ajax.status` do front lê 404 ([[wiki/concepts/http-status-code]]).
- **Aviso:** "você não vai colocar em produção uma API da forma como ele está fazendo aqui": falta verificação de acesso e proteção contra quem derrube ou roube dados.

## Key Claims

### Liberando o CORS

- "A gente vai utilizar um módulo chamado cors [...] `npm install --save cors`." Uso: "Antes de usar do método GET, vai fazer `app.use(cors)` executado".
- "Isso aqui vai dizer para nossa aplicação que todo request que foi feita na nossa aplicação tá liberado pra qualquer outra, outra origem fazer request."
- "Problema de CORS é um problema de origem, ou seja, uma origem diferente está fazendo um request no nosso servidor, e, obviamente, por questão de segurança, você não vai deixar qualquer pessoa pegar qualquer coisa do servidor."
- "A gente precisa simplesmente falar para o cara do back-end [...] eu preciso que você libere [...] Se a aplicação fizer sentido liberar o CORS, então o cara de back-end vai liberar."
- "Na verdade, que o problema é outro: problema é que eu esqueci de colocar o `http://`." Sem o `cors()`: "não tenho Access-Control-Allow-Origin header presente".

### req.params

- "No meu back-end eu precisaria ficar criando uma rota para cada usuário [...] Mas eu posso deixar isso aqui dinâmico [...] você coloca dois pontos, que você colocou o nome de uma variável."
- "Ele tem um objeto chamado `params` [...] o parâmetro que você passar depois de barra user, ele vai entender como esse parâmetro username."

### res.json e status

- "Express tem esse método JSON, que eu posso usar no response." Com Maria, volta "o nome Maria, idade 22"; com José, "um objeto em branco, porque não existe".
- Com a verificação, o erro "usuário não cadastrado" ainda vem "200. Na verdade, o usuário não foi encontrado."
- "Eu posso mandar o [...] status antes do JSON [...] 404 [...] vai me trazer o status que vem [d]o servidor, que é o 404."

### Segurança

- "Numa API REST de verdade, você vai fazer o tratamento de segurança [...] a verificação [...] para ver se realmente a pessoa pode acessar [...] alguém pode conseguir roubar os dados do seu servidor [...] alguém consegue derrubar o [teu] servidor."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-fastify-advanced.md` (CORS em profundidade: allowlist dinâmica, `credentials: true` proíbe `origin: '*'`, `maxAge` do preflight) e `references/nap-frameworks.md` (`res.status(404).json(...)`). Conferido no navegador embutido (Chrome, front em `127.0.0.1:9301`, API Node sem dependências em `127.0.0.1:3301`): sem cabeçalho CORS, o GET **chega ao servidor** (aparece no log) e o XHR termina com `readyState` 4, `status` 0 e `onerror`; com `Access-Control-Allow-Origin: *`, o mesmo GET dá 200; um 404 com cabeçalho chega ao front como `status` 404. Node 22: `({joao: {}})['constructor']` é truthy.

1. **Quem bloqueia é o navegador, não o servidor.** O servidor processa e responde; o navegador só não entrega a resposta ao script. "Não deixar qualquer pessoa pegar qualquer coisa do servidor" não é o que o CORS faz: curl e Postman leem tudo. A tensão já está em [[wiki/concepts/cors]] (NLW #1 e #2).
2. **`cors()` sem opções manda `Access-Control-Allow-Origin: *`.** Serve para API pública sem cookie; com credenciais o navegador recusa `*`, e o certo é allowlist de origens (skill, `nodejs-fastify-advanced.md`) ([[wiki/concepts/cors-misconfiguration]]).
3. **`users[username]` num objeto comum tem armadilha:** `/user/constructor` acha `Object.prototype.constructor` e passa no teste de existência. `Object.hasOwn(users, username)` ou um `Map` evitam ([[wiki/concepts/objetos-javascript]]).
4. **Status 200 com corpo de erro** é o anti-padrão que a aula corrige no ato. O 404 cabe aqui; listas vazias continuam 200.
5. **Ordem `res.status(404).json(...)`:** o status vai antes porque o `json` envia a resposta. O Express 4 ainda aceitava `res.json(obj, status)` (deprecado); o Express 5 removeu (skill, `nodejs-platform-2026.md`).
6. **"Verificação com um fecho"** é provavelmente "token": autenticação é outra camada, que o CORS não substitui ([[wiki/concepts/confiar-no-frontend]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/express]]: framework.
- [[wiki/entities/nodejs]]: runtime.

## Concepts

- [[wiki/concepts/cors]]
- [[wiki/concepts/same-origin-policy]]
- [[wiki/concepts/parametros-de-requisicao]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/http-headers]]
- [[wiki/concepts/json]]
- [[wiki/concepts/api-rest]]
- [[wiki/concepts/middleware]]
- [[wiki/concepts/cors-misconfiguration]]

## Open Questions

- **"JS. Então, nossa aplicação de back-end aqui, na nossa mexe aí"**, **"E a gente não tinha que isso"**, **"no início"**: literais.
- **"vou dar um encaixe nele, porque vai ser igual caia fora"**: provavelmente `var cors = require('cors')`; literal. **"está cuidando de `node_modules`"**: literal.
- **"se você for permite isso"**, **"você acerta algumas configurações. Quando você tem um que isso está mais no front"**: literais.
- **"Se você sabe users"**: provavelmente "se você acessa"; literal (também em "Se você sabe Fernando", "Se você sabe, por exemplo, barra João").
- **"ele conseguiu acessar a web e localhost 3 mil"**, **"a linha de uso do código"**, **"no meu esforço"** (resource), **"Se eu comentar"** (descomentar): literais.
- **"tem essa onde ele usa uma palestra que arroz aqui no Vale utilizado utilizar"**, **"estava copiar essa rota"**, **"só um sei indicar um texto"**, **"user do Breaking"**, **"baixou o nome de uma variável"**: literais.
- **user / users / username**: a legenda alterna "e uso", "e usa", "e usei", "José", "Zé" para user, users e username; as escolhas por contexto estão no log. **"José"** também é um nome de verdade no exemplo ("username como José").
- **"para medir o username"**, **"que poderia se medir"**, **"a id"**: literais.
- **"vai o objeto colocar que bipolar"**, **"meu nome João, Jardim 30"** (idade?), **"Fernanda, nome Fernando"**, **"o pai dele que o diga Maria"**, **"e possível acessar José"**: literais.
- **"esse post"**, **"socio enquanto estiver pronto"**, **"esse ponto de não retorno [...] o meu dinheiro e uso esse que usa o Enem"**, **"o fraldinha"**: literais.
- **"com um fecho"** (token?), **"um boleto"/"o boleto servidor"** (o teu servidor?): literais.

## Raw quotes

- "Problema de CORS é um problema de origem."
- "Você não vai colocar em produção uma API da forma como ele está fazendo aqui."
