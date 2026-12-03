---
type: source
title: "API REST com Express (JavaScript Ninja, semana 32, vídeo 02)"
aliases: ["JS Ninja API REST", "02 - REST Api (semana 32)", "JS Ninja Express app.get"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, express, api-rest, npm, nodemon, require, roteamento-http, status-code, xmlhttprequest, cors, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-api-rest-com-express.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# API REST com Express (JavaScript Ninja, semana 32, vídeo 02)

## TL;DR

Segundo vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 14 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Monta a primeira [[wiki/concepts/api-rest|API]] com [[wiki/entities/express|Express]], faz o front chamá-la por [[wiki/concepts/xmlhttprequest|XHR]] e termina no primeiro erro de [[wiki/concepts/cors|CORS]].

- **Instalação:** `npm install nodemon -g` (no Linux, com `sudo`); `package.json` com `{}`; `npm install --save express` grava a dependência ([[wiki/concepts/package-json]], [[wiki/concepts/gerenciador-de-pacotes]]).
- **No Node não precisa de IIFE:** "não tem problema de criar variáveis globais"; para algo ficar global "você precisa forçar".
- **`require('express')`** procura em `node_modules/express` e inclui o `index.js` de lá ([[wiki/concepts/modulos-nodejs]]).
- **`app.get('/', (req, res) => res.send(...))`** e **`app.listen(3000)`**: callback com request (o que vem do front) e response; abreviar para `req`/`res` é padrão no Node ([[wiki/concepts/roteamento-http]]).
- **Toda URL digitada no navegador é um GET**; a aba Network mostra o document com status 200. Rota inexistente dá **404**.
- **`rs`** no terminal reinicia o nodemon à mão.
- **Front em `:9000`, API em `:3000`:** o XHR para `localhost:3000/users` falha, e a aula chama de "problema de CORS"; resolver "precisa ser [...] no back-end".

## Key Claims

### npm e nodemon

- "Se você tiver no Windows [...] `npm install nodemon -g` para instalar globalmente [...] Se você estiver usando Linux, provavelmente vai precisar utilizar o sudo."
- "Só coloca o objeto em branco no teu `package.json` [...] porque isso não vai dar problema na hora de instalar os pacotes."
- "Usando `--save` [...] é para ele poder salvar no `package.json` a informação da dependência."
- A pasta `node_modules` "é onde ficam todos os módulos quando você instala através do npm".

### Node sem IIFE

- "O Node não tem problema de criar variáveis globais, então a gente não precisa utilizar IIFE [...] Existe até o escopo global, só que para alguma coisa ficar no escopo global você precisa forçar [...] Aí é só [...] no front."

### require e app.get

- Com `require('express')` sem caminho, "ele vai procurá-la na pasta `node_modules`, se tem um diretório chamado `express`, e dentro do diretório [...] existe um arquivo `index.js` [...] que está sendo incluído".
- `app.get('/')`: "quando eu receber uma requisição GET [...] na barra, que é a raiz, [...] ele vai executar essa função de callback [...] que recebe dois parâmetros [...] request e o response."
- "Normalmente, isso aqui fica abreviado para `req` e `res` [...] não é legal abreviar o nome de variáveis, mas como no Node é padrão esses nomes [...] fica fácil entender."
- "Sempre que você acessa uma URL através da [barra] do browser, você está enviando uma requisição [GET]." Na aba Network: "O status dessa requisição é 200."
- "Se eu colocar uma rota que não existe [...] ele vai retornar para o status 404 [...] not found."

### Front chamando a API

- O `main.js` faz `open('GET', 'localhost:3000/users')`, `send` e, no `onreadystatechange`, testa `readyState` 4 e status 200 antes do `console.log(ajax.responseText)`.
- O front sobe em outro servidor, na porta 9 mil. O console diz que o XHR não carrega e que "cross origin requests somente são suportados pelo protocolo HTTP, data".
- "Esse problema se chama CORS [...] quando você está tentando fazer a requisição de uma origem [...] localhost na porta 9 mil [...] para [...] o localhost na porta 3 mil [...] precisa ser resolvido no back-end."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nap-frameworks.md` (Express, cadeia de middlewares, `res.status(404).json`, "Para projetos novos, prefira Fastify") e `references/nodejs-platform-2026.md` (Express 5 é a linha `latest` do npm). Precisões `[external]` pela documentação do Node e do npm, de memória. Conferido no navegador embutido (Chrome, `127.0.0.1:9301` → `127.0.0.1:3301`): o XHR para `localhost:3301/...` **sem `http://`** dá exatamente "Cross origin requests are only supported for protocol schemes: [...] data, http, https"; com `http://` e sem cabeçalho CORS, a mensagem muda para "No 'Access-Control-Allow-Origin' header is present on the requested resource".

1. **O primeiro erro não era de CORS, era de URL.** Sem `http://`, `localhost:` vira o *esquema* da URL, e o navegador recusa esquema que não seja http/https/data. A aula percebe no vídeo 03 ("eu esqueci de colocar o HTTP"); o erro de CORS de verdade vem depois. Com `127.0.0.1:3301/...` sem esquema, a URL vira caminho relativo e vai para o próprio front (conferido: devolveu o HTML do front).
2. **"O Node não tem variáveis globais" é quase isso.** No CommonJS cada arquivo roda embrulhado numa função, então `var` no topo fica no escopo do módulo; o global é `global`/`globalThis`. Esquecer o `var` em modo não estrito ainda cria global no Node, e é por isso que `'use strict'` continua útil no CommonJS (ESM já é estrito) ([[wiki/concepts/modo-estrito-javascript]], [[wiki/concepts/poluicao-do-escopo-global]]).
3. **`--save` é padrão desde o npm 5 (2017)**; `npm install express` já grava em `dependencies`. `npm init -y` cria o `package.json` em vez de `{}` à mão.
4. **`require` não lê só `index.js`:** procura `node_modules/express/package.json` e usa o campo `main` (ou `exports`); só cai no `index.js` se não houver. No Express, os dois apontam para o mesmo lugar.
5. **"`response` é a resposta que você vai devolver para o servidor"**: para o cliente.
6. **Nodemon é opcional hoje:** `node --watch index.js` (Node 18.11+) reinicia sem pacote global; `-g` com `sudo` é desaconselhado (prefira `npx` ou devDependency) `[external]`.
7. **Express hoje:** a skill recomenda Fastify para projeto novo; Express 5 é o `latest` desde 2024 e muda rotas e `req.body` ([[wiki/entities/express]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/express]]: o framework.
- [[wiki/entities/nodejs]]: o runtime.

## Concepts

- [[wiki/concepts/api-rest]]
- [[wiki/concepts/roteamento-http]]
- [[wiki/concepts/package-json]]
- [[wiki/concepts/gerenciador-de-pacotes]]
- [[wiki/concepts/modulos-nodejs]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/cors]]
- [[wiki/concepts/same-origin-policy]]
- [[wiki/concepts/setup-live-reload-debug-testes]]

## Open Questions

- **"você viu uma definição do que eu quero e achei piada"** (do que é API REST?), **"Você consegue estar no G1"** (instalar com `-g`?), **"No vídeo montado com o mouse instalado"**, **"de demo pra você"**: literais.
- **"você já pode mudar de ideia e deixá-lo ouvindo"**: provavelmente `nodemon index`; literal (no fim do bloco, "Podemos já `nodemon index.js`" foi corrigido).
- **"faz mal estar aqui no servidor"**, **"ataque nosso `package.json`"**, **"optar por ele funcionar"**, **"Avisa que ele criou"**: literais.
- **"no nosso ponto JS aqui, na nossa frente"**, **"dentro de chip e Pichai, vai fazer o que eu sei"** (`'use strict'`?): literais.
- **"vai receber esse processo"**, **"que já que demitiu uma vez"**, **"só no momento `express`"**, **"Espécie"**: literais.
- **"responder o volume [...] com um nome [...] trouxe [...] o nome"**: talvez a palavra "home" respondida na raiz; literal.
- **"Você só pode ter 3 mil que você sai do servidor"**, **"esse órgão onde está"**, **"Aí o copo responde do ponto seguinte"**, **"muitas vezes uma só noite no dia em que aconteceu o teste"**, **"um mundo novo"**: literais.
- **A rota "você"/"a voz"/"arroz"**: a rota criada para corrigir o 404 tem nome incerto na legenda ("barra a voz", "a rota você", "um arroz", "ele só arrota arroz"); literal.
- **"aí já estava XMLHttp... Ajax. Ponto."** (`var ajax = new XMLHttpRequest`?), **"isso lecionando"**, **"Tem gente aqui falando"** (`onreadystatechange = function`?), **"foram ignorados antes"**: literais.
- **"subir do servidor local volto de barra com 9 mil"**, **"em abril"**, **"frontalmente"**: literais.

## Raw quotes

- "Sempre que você acessa uma URL através da [barra] do browser, você está enviando uma requisição."
- "Precisa ser resolvido no back-end."
