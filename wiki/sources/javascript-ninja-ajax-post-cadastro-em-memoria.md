---
type: source
title: "Ajax: POST e cadastro de usuários em memória (JavaScript Ninja, semana 32, vídeo 06)"
aliases: ["JS Ninja cadastro em memória", "06 - Ajax - POST - Parte 3 (semana 32)", "JS Ninja users.push", "desafio da semana 32"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, express, post, push, idempotencia, dados-em-memoria, api-rest, contrato-de-api, json, desafio, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-post-cadastro-em-memoria.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Ajax: POST e cadastro de usuários em memória (JavaScript Ninja, semana 32, vídeo 06)

## TL;DR

Sexto e último vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 9 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], que lança o "desafio da semana 32". O POST do vídeo 05 passa a cadastrar de fato.

- **Antes:** GET de Roberto dá 404.
- **`users.push({ username, name, age })`** com os dados do `req.body` e `res.json(users)`: o front mostra João, Maria e Roberto.
- **Em memória:** "porque o servidor está em pé, ele vai manter em memória esse valor"; reiniciar "pode limpar a memória" ([[wiki/concepts/dados-em-memoria-vs-persistencia]]).
- **Duplicado a cada recarga:** cada atualização da página manda o POST de novo e cadastra outro Roberto. Correção: a mesma checagem do GET (`some`) e o `push` dentro de um `if` invertido ([[wiki/concepts/metodos-http]]).
- **Depois do cadastro, o GET de Roberto (e de Fernando, 27) funciona.**
- **Desafio 32:** continuação do projeto final (salvar os carros e consultá-los com GET e POST), com um back-end pronto do curso, ou o seu próprio.
- **Ideia do REST:** se o back-end "respeitar esse [...] modelo de sempre responder uma rota e sempre devolver um JSON", trocar a linguagem do back-end não muda o front ([[wiki/concepts/contrato-de-api]]).
- **Fecho:** "estamos quase, quase no fim [...] Não chore."

## Key Claims

### Cadastro com push

- "Dar um exemplo bem simples, bem básico, e colocar direto nesse array users aqui, o próprio objeto que tá vindo aqui do front."
- "Ao invés de só enviar direto aqui, eu vou pegar e vou dizer que eu `users.push` [...] vou criar um objeto que vai ser o novo usuário."
- "Olha só que legal, o usuário cadastrado [...] mostrou que o usuário João, a Maria, e ele mostrou também o Roberto."
- "Ele sempre vai cadastrar mais um Roberto, que eu não estou verificando se o usuário já existe ou não [...] porque o servidor está em pé, ele vai manter em memória esse valor."

### Sem duplicar

- "A gente pode verificar se o usuário estiver cadastrado [...] essa mesma verificação [...] de user."
- "Posso simplesmente não duplicar o código: colocar esse cara aqui dentro do if, inverter o if, dizendo: se não tem usuário [...] Aí ele adicionou usuário, e depois já mandou no final todos os usuários."
- "Reinicia o servidor, ele vai limpar a memória e cadastrou Roberto. Se atualizar, pode ver [que] não vai cadastrar de novo."

### Desafio e REST

- "O desafio da semana 32 [...] é a continuação do nosso desafio final [...] eu vou deixar um servidor pronto [...] Mas, se você quiser, você pode utilizar o teu próprio servidor."
- "É bacana a ideia do REST: é que você, independente da linguagem de back-end que você está utilizando, você consegue manter o mesmo front-end."
- "Se você estiver utilizando qualquer outro back-end, PHP, Python, e ele respeitar esse [...] modelo de sempre responder uma rota e sempre devolver um JSON como resultado [...] o front-end não precisa mudar."
- "Subi o servidor para que você possa salvar os carros [...] e poder consultar ele [...] utilizando o método GETzinho, método do POST."
- "Estamos quase, quase no fim. Agora falta bem pouco."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nap-frameworks.md` (Express, `res.status(...).json`). A API de teste do vídeo 03 (Node sem dependências) usou o mesmo `some` antes do `push`: o POST cadastrou e o GET seguinte achou o usuário; o POST repetido não foi testado. Precisões `[external]` pela RFC 9110, de memória.

1. **O cadastro duplicado é o POST não ser idempotente.** Recarregar a página reenvia o POST; o caso clássico é o *refresh* depois de um formulário, que o padrão [[wiki/concepts/post-redirect-get]] resolve. Checar existência no servidor, como a aula faz, é a defesa certa: o cliente não garante nada ([[wiki/concepts/confiar-no-frontend]]).
2. **"Já existe" merece 409 Conflict,** não 200 com texto. E um POST que cria responde 201 com o recurso criado, não a lista inteira ([[wiki/concepts/http-status-code]]).
3. **Em memória só serve para exemplo:** some no restart e não é compartilhado entre processos ou réplicas. A wiki já registra o mesmo limite com o array da NLW #2 e do JStack ([[wiki/concepts/dados-em-memoria-vs-persistencia]]).
4. **"Trocar o back-end sem mudar o front"** vale enquanto o contrato (rotas, verbos, formato, status) for mantido; é a ideia de [[wiki/concepts/contrato-de-api]], não uma garantia do REST em si.
5. **Checar e inserir não é atômico em geral,** mas aqui é: o Node roda o handler inteiro numa thread sem `await` no meio, então duas requisições não intercalam entre o `some` e o `push`. Com banco, a garantia vem de uma restrição `UNIQUE`.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/express]]: framework.
- [[wiki/entities/nodejs]]: runtime.

## Concepts

- [[wiki/concepts/dados-em-memoria-vs-persistencia]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/post-redirect-get]]
- [[wiki/concepts/contrato-de-api]]
- [[wiki/concepts/api-rest]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/metodos-de-array-javascript]]

## Open Questions

- **"e já disse que o Ninja, já mandou Fernando Daciuk"**: a abertura "JavaScript Ninja, meu nome é" está irreconhecível; só "Ninja" e "Daciuk" foram corrigidos.
- **"HBO empolgou no último vídeo"** (eu me empolguei?), **"no perceber"**, **"história"**: literais.
- **"dizem que por enquanto"**, **"onde ele soube"**, **"Já falou com o Roberto para encher ali"**, **"e você nem me pareceu e nem ele vai ser o age, e hoje vai ser avaliado"**, **"feriado e uso"**, **"quanto vale"** (`req.body`?), **"São os 3 para muito"**, **"nem me queixo"**, **"estado"**: literais.
- **"Roberto Alencar"**, **"vagas em aberto"**, **"porque eu quero usar o Roberto através de um POST"**: literais.
- **"está chamando o Rio de Janeiro"**, **"as fotos do dinheiro users"**, **"um lanche"** (push?), **"Wi users"** (`res.json(users)`?), **"um ponto passo para tirar esse cara"** (`JSON.parse`?): literais.
- **"Semana de 22"** (duas vezes, contra "semana 32" três vezes): ato falho ou legenda; mantido. **"salvar os cavalos"** (carros?), **"você vou o `node index`"**: literais.
- **"abro mão no ramo e comento, estou um pouco et la comentando que reconhece"**: provavelmente issue no repositório e comentário no pull request; literal. **"rumo ao nível de beleza"** (nível ninja?): literal.

## Raw quotes

- "Porque o servidor está em pé, ele vai manter em memória esse valor."
- "O front-end não muda, continua sempre o mesmo."
