---
type: source
title: "Ajax: POST na prática e body-parser (JavaScript Ninja, semana 32, vídeo 05)"
aliases: ["JS Ninja body-parser", "05 - Ajax - POST - Parte 2 (semana 32)", "JS Ninja app.post req.body", "JS Ninja some e filter"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, express, post, body-parser, req-body, middleware, form-urlencoded, metodos-de-array, some, filter, api-rest, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-post-na-pratica-e-body-parser.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Ajax: POST na prática e body-parser (JavaScript Ninja, semana 32, vídeo 05)

## TL;DR

Quinto vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 19 min, "já passou muito do nosso tempo"), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. O front manda um POST e o [[wiki/entities/express|Express]] aprende a lê-lo.

- **No front:** a ordem importa: instanciar, `open('POST', 'http://localhost:3000/user')`, `setRequestHeader('Content-Type', 'application/x-www-form-urlencoded')`, `send('username=Roberto&age=32')` ([[wiki/concepts/xmlhttprequest]]).
- **Sem rota POST,** a API responde que não há `POST /user`: a mesma URL com outro verbo é outra rota ([[wiki/concepts/roteamento-http]]).
- **Premissa REST da aula:** a API "sempre vai retornar um JSON" (`res.json`) ([[wiki/concepts/api-rest]]).
- **`app.post`** recebe `req`/`res`; os dados não estão na URL, estão no corpo: `req.body`, que precisa de um *parser*.
- **`npm install --save body-parser`** e `app.use(bodyParser.urlencoded({ extended: false }))`; sem o `extended`, aparece um aviso de deprecação ([[wiki/concepts/middleware]]).
- **Ordem dos `app.use`:** tudo que é registrado com `use` roda "antes de bater na tua rota"; entre `cors` e `body-parser` a ordem não importa.
- **`req.params` no GET, `req.body` no POST** ([[wiki/concepts/parametros-de-requisicao]]).
- **Usuários num array de objetos**, busca com `some` (booleano) e depois com `filter(...)[0]` (o objeto); um teste errado (`users.username` no lugar de `user.username`) depurado com `console.log` no servidor ([[wiki/concepts/metodos-de-array-javascript]]).

## Key Claims

### O POST no front

- "Lembrando que a ordem [...] importa. Então, primeiro você precisa instanciar o objeto. Você abr[e] a conexão. No caso do POST, você seta o header [...] E depois, por último, você faz [o] send."
- Sem rota: "ele não pode mandar um POST para barra users. Essa é a resposta que eu tenho, porque eu não tenho ainda o método [...] POST."

### A rota POST

- "Uma ou outra das premissas também do REST, eu não comentei aqui, que ele sempre vai retornar um JSON."
- "Você vê que a mesma rota daqui é `app.get`, só vê diferença aqui que o verbo está mudando."
- "Eu não estou mandando na URL [...] eu vou precisar pegar esses dados no corpo da requisição [...] O `req.body`, ele precisa de um parser para passar isso aqui para o objeto."

### body-parser e a ordem dos middlewares

- Instalação com `--save`; configuração `bodyParser.urlencoded`. "Ele disse que [...] eu preciso utilizar o `extended` como falso." Explicação da aula: com isso, "ele não vai [...] aceitar outros tipos de formatos. Ele só vai aceitar basicamente texto e JSON."
- "São coisas que, antes de bater na tua rota, ele vai passar por aqui [...] Então a ordem deles pode importar. No caso do body-parser, do cors, não vai importar."
- "O body-parser, ele vai parsear o urlencoded, e quando vier com esse cabeçalho [...] ele já vai parsear para o objeto."
- "Lembra que [no GET] a gente pega o `req.params`; no body a gente pega `req.body`."

### some e filter

- "Posso passar um array de usuários [...] o usuário vai se chamar array de objetos."
- Com `some`: "se tiver pelo menos um desses valores aqui, ele vai retornar [...] como true."
- "Para a gente retornar o nome de usuário daquele cara [...] a gente pode fazer um filtro." O `filter` "trouxe um array [...] Se eu quiser retornar [...] só, eu posso [...] retornar ao primeiro [item] diretamente."
- O bug: "Olha só, besteira: users, o próprio objeto. Eu tenho que utilizar [...] user ponto."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-platform-2026.md` (Express 5: `express.urlencoded` com `extended: false` por padrão; `req.body` `undefined` quando não parseado; conferir `body-parser` na migração) e `references/nap-frameworks.md` (middlewares "executa[m] em ordem de registro"; `app.use(express.json())`). Precisões `[external]` pela documentação do Express e do body-parser, de memória. Conferido na API de teste (Node, `querystring.parse`): `username=roberto&age=32` vira `{ username: 'roberto', age: '32' }`, com a idade em string.

1. **`extended` não escolhe "texto e JSON".** No `urlencoded`, `extended: false` usa o `querystring` do Node (valores planos) e `true` usa a biblioteca `qs` (objetos e arrays aninhados, `a[b]=1`). JSON é outro parser (`bodyParser.json`). O aviso era porque o body-parser 1.x exigia escolher explicitamente.
2. **body-parser não é mais necessário:** desde o Express 4.16, `express.urlencoded()` e `express.json()` vêm embutidos; no Express 5, `extended` é `false` por padrão e `req.body` fica `undefined` sem parser (skill).
3. **"REST sempre retorna JSON" não é premissa do REST.** O estilo fala em representações; JSON é convenção. O ponto de fundo (front que só depende do formato) é o do vídeo 06 ([[wiki/concepts/contrato-de-api]]).
4. **Ordem dos middlewares:** a do `body-parser` só importa em relação às rotas (tem de vir antes de quem lê `req.body`); entre `cors` e `body-parser`, a aula acerta.
5. **`filter(...)[0]` é o `find`** do ES2015, que para no primeiro e devolve `undefined` se não achar. O curso é ES5, mas `some` e `filter` já existiam (ES5).
6. **Tudo chega como string** pelo urlencoded: `age` é `'32'`. Validar e converter na entrada é tarefa do servidor ([[wiki/concepts/validacao-de-entrada]]).
7. **"Mandar um POST para uma rota sem handler"** no Express dá 404 `Cannot POST /user`, não 405; o 405 seria o certo para "URL existe, verbo não" ([[wiki/concepts/http-status-code]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/express]]: framework.
- [[wiki/entities/nodejs]]: runtime.

## Concepts

- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/middleware]]
- [[wiki/concepts/parametros-de-requisicao]]
- [[wiki/concepts/roteamento-http]]
- [[wiki/concepts/api-rest]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/validacao-de-entrada]]
- [[wiki/concepts/http-status-code]]

## Open Questions

- **"que estavam lá para Ajax, new `XMLHttpRequest`"** (`var ajax = new ...`), **"O método do governo"**, **"ocupação em username, que o cliente mal me deu"**, **"tive que tirar daqui a pouco"**: literais.
- **"uma peça chamada Ajax"**, **"você faz hoje aquele ponto. Nós já dispondo send, cliente vai mandar"**: literais.
- **"manter o padrão da CDU"** (da API?), **"o melhor do mundo todo em inglês"**, **"O name, idade vai ser quente"** (32?), **"a idade vc tá aí"**, **"baixos 8 13 minha porta"**, **"é uma coisa esse time"**: literais.
- **"está no YouTube aquele mesmo que só ele retornou"**, **"um parecer de quatro"** (404?), **"Ponto esse ponto"**, **"aquela onde ele está"**: literais.
- **"quem se interessar por não é interesse de aprender"**, **"dia pedir aprender"**, **"uma API REST de Fabio F."** (de verdade?), **"meu esposo users"** (`res.json(users)`?), **"o objeto que o abriu"**, **"eu adquiriu a Portuguese"**: literais.
- **"vai ser igual em qualquer parte"** (`require('body-parser')`?), **"o que se chama noite"** (middleware?), **"tanto GET como você"** (POST?): literais.
- **"que é para baixar esse tipo de aplicação"**, **"Ele está ali para editar"**, **"ele decretou"** (deprecated), **"um vídeo até aqui"**, **"não vai baixar estendeu"**, **"do que tiramos dele"**: literais.
- **"Eu usei mil aí"**, **"e vai até que ponto vale ponto"** (`var age = req.body.age`?), **"o Zé Roberto"**, **"no Minha"**, **"lembra que não é velha"** (no GET?), **"nego que ponto baixo ponto"** (`req.body.age`?): literais.
- **"tão um bom banho"**, **"Leite 22"** (age?), **"de senhas de user"**, **"ao cargo que passar aqui hoje"**: literais.
- **"7 mil `XMLHttpRequest`"** (`var get = new`?), **"HTTP 2 ponto na barra"**, **"GET Simple, vizinha"**, **"série tinha sido, está, moço"**, **"V foi aqui"**, **"o Yusuf Islam"** (user/João?), **"imitar"**, **"no blog"** (no Node?), **"Não fosse ele contou logo"**, **"toda a diversidade"**: literais.
- **"Milão"** foi lido como João (média); **"retornou um array"** por "retornou à ruína" (média).

## Raw quotes

- "O `req.body`, ele precisa de um parser para passar isso aqui para o objeto."
- "Antes de bater na tua rota, ele vai passar por aqui."
