---
type: source
title: "Ajax, parte 2: onreadystatechange, readyState e status (JavaScript Ninja, semana 28, vídeo 02)"
aliases: ["JS Ninja readyState", "JS Ninja onreadystatechange", "02 - Ajax - Parte 2 (semana 28)"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, ajax, xmlhttprequest, xhr, readystate, onreadystatechange, status-code, http-headers, devtools, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Ajax, parte 2: onreadystatechange, readyState e status (JavaScript Ninja, semana 28, vídeo 02)

## TL;DR

Segundo vídeo da semana 28 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Como saber em que pé está a requisição do [[wiki/concepts/xmlhttprequest|XHR]]: o evento `readystatechange`, a propriedade `readyState` (0 a 4) e a propriedade `status`.

- **`onreadystatechange`** dispara "quando o estado [...] mudou". Pode ser `ajax.onreadystatechange = function () {...}` (um handler só) ou `ajax.addEventListener(...)` ([[wiki/concepts/event-listener-javascript]]).
- **Três chamadas para uma requisição:** o `console.log` aparece três vezes, mas a Network mostra um `xhr` só. São as mudanças 2, 3 e 4.
- **`readyState`:** 0 (não enviado, antes do `open`), 1 (conexão aberta), 2 (headers recebidos), 3 (carregando o corpo), 4 (concluído). Demonstra 0 e 1 com `console.log` antes e depois do `open`.
- **Headers** na aba Net: `Content-Type: text/html` para a raiz, `application/javascript` e `Content-Length: 316` para o `main.js`, data, última modificação, servidor ([[wiki/concepts/http-headers]]).
- **Arquivo que não existe** também passa por 2, 3 e 4. Quem diz se deu certo é `ajax.status`: 404 ali, 200 na raiz ([[wiki/concepts/http-status-code]]).

## Key Claims

### O evento

- Recapitulação dos três passos: instanciar `XMLHttpRequest`, abrir "enviando o protocolo, ou melhor, o método HTTP [...] GET ou POST, passando a URL", e "chamo send sem passar parâmetro nenhum, ou null".
- "A gente tem um evento chamado onreadystatechange, que ele vai ver quando o estado mudou."
- Duas formas: "através do evento ajax.onreadystatechange [...] passando uma função [...] anônima. Lembrando que essa é aquela forma que a gente [...] consegue [...] passar um único evento para esse cara", ou "ajax.addEventListener", que "vai funcionar de forma normal".
- "Essa função anônima, que não recebe nenhum parâmetro."
- "Você percebe que ele entrou três vezes [...] Mas aqui ele fez uma única requisição [...] Porque o evento onreadystatechange, ele verifica exatamente quando o estado mudou."

### readyState

- "O primeiro estado é 0. 0 significa não enviado, ou seja, a requisição não foi feita. Por algum motivo deu algum problema [...] ele não vai cair [...] naquele nosso evento [...] ele acontece quando o open não é chamado."
- Demo: `console.log(ajax.readyState)` antes e depois do `open`: 0, depois 1, "a conexão foi aberta".
- "O 2 significa que os headers foram recebidos, ou seja, os cabeçalhos, que é a primeira coisa que é recebida de uma conexão [...] Para dizer o tipo de arquivo."
- "O 3, enquanto está fazendo o load: então ele está carregando o corpo [...] da requisição."
- "4 é quando o conteúdo está concluído com sucesso, ou seja, se a gente chegar na linha de 4, significa que concluiu a requisição com sucesso."
- Logo depois, pedindo um arquivo inexistente: "Ele faz ele, que são 2, 3 e 4 [...] Ou seja, ele consegue chegar até o final."

### Headers e status

- Na aba Net, para a raiz: "Content-Type como text/html [...] a data que está sendo feita a requisição; a última modificação desse arquivo é o tipo de servidor [...] Dependendo do servidor, ele pode enviar mais informações de header ou menos."
- Para o `main.js`: "o Content-Length dele, 316 [...] o Content-Type, ele mudou pra application/javascript [...] dizendo que é uma aplicação em JavaScript."
- "Quando termina a requisição [...] você consegue verificar também o status [...] através do atributo, da propriedade de status."
- "Você pode passar ajax.status [...] status 404 [...] o arquivo não foi encontrado. Se eu passar ao aqui, ele vai mostrar o status 200, que foi uma requisição OK."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência para XHR na skill lang-dynamic. Precisões `[external]` pela especificação XMLHttpRequest do WHATWG (https://xhr.spec.whatwg.org/#states) e pela MDN (https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState), de memória, sem fetch nem demo no navegador.

1. **4 não é "com sucesso".** `DONE` quer dizer que a requisição terminou, com qualquer status: 404, 500, ou 0 em falha de rede ou CORS. A própria aula mostra o arquivo inexistente chegando ao 4. Por isso o vídeo 03 testa `readyState === 4 && status === 200` ([[wiki/concepts/xmlhttprequest]]). O mesmo deslize está no FrontPUSH, aula 14.
2. **0 não é "deu problema".** `UNSENT` só quer dizer que o `open` ainda não foi chamado. Uma falha de rede leva ao 4 com `status` 0 e dispara o evento `error`.
3. **Por que três chamadas e não quatro.** `open()` já muda para 1 e dispara `readystatechange` na hora. Como o handler é atribuído depois do `open`, essa mudança passa batido e sobram 2, 3 e 4. Em respostas grandes o 3 pode disparar várias vezes.
4. **Eventos mais diretos.** O XHR é um `EventTarget` com `load`, `error`, `timeout` e `loadend`; `onload` dispensa testar `readyState` (o status continua precisando de teste).
5. **"204"** na lista dos "mais conhecidos" existe (No Content), mas o contexto pede 200; ficou literal ([[wiki/concepts/http-status-code]]).
6. **`application/javascript`.** A RFC 9239 (2022) tornou `text/javascript` o tipo recomendado e marcou `application/javascript` como obsoleto; os navegadores aceitam os dois ([[wiki/concepts/http-headers]]). Os headers também saem por código: `getResponseHeader('Content-Type')` e `getAllResponseHeaders()`, disponíveis a partir do estado 2.
7. **Status não é header.** O "status" vem na linha de status da resposta, não num header ([[wiki/concepts/http-status-code]]).
8. **Legenda.** Trocas principais: "ou ele está ciente"/"ou ele está cheio"/"no início deste ano"/"Ponto com isso quem está"→onreadystatechange; "de existente"/"incidente"/"Jacques construírem tente"→readyState; "o outro"/"ontem"/"o app"→open; "colecção"→conexão; "R2"/"e-readers"→headers; "seu esposo"→Response; "Quanto à entidade como teste HTML"→Content-Type como text/html; "só contente lá"→Content-Length; "Application Description"→application/javascript; "o Word"→o load; "6h"/"HL"/"x HL"→xhr; "adiante expondo o status"→ajax.status; "4004"→404. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/chrome-devtools]]: aba Network e headers.

## Concepts

- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/ajax]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/http-headers]]
- [[wiki/concepts/debug-de-requisicao-http]]

## Open Questions

- **"A propriedade o... dá pra saber qual a propriedade atual que está pronta"**: o nome que ficou mudo na legenda é `readyState`, dito logo depois.
- **"Tem gente comum, como no caso aqui"** na hora do `addEventListener`: o nome do evento (`readystatechange`) não aparece na legenda; o código exato não é visível.
- **"dois pontos JS"** (o arquivo inexistente), **"eu escrevi a bicicleta"** (talvez "é JavaScript"), **"o tamanho do Red, 146"**, **"13 de 16 bits"**: literais.
- **"explica, padrão"**, **"ir pessoalmente passar"**, **"caia nessa"**, **"uma lei aqui"**, **"se objetar"**, **"estou chocada"**, **"o utilizador já disputou"**, **"por todo o site"**, **"Você disse: eu testei de baixo"**, **"Ele radar é 4, x e 4 modelo"**, **"buscar o Zé"**, **"GD de status"**, **"de posse de quadro"**, **"passar ao aqui"**, **"Do que a pouca gente"**, **"da Record"**: literais.

## Raw quotes

- "O evento onreadystatechange, ele verifica exatamente quando o estado mudou."
- "Ele faz ele, que são 2, 3 e 4 [...] Ou seja, ele consegue chegar até o final."
- "Você pode passar ajax.status, que você vai conseguir visualizar qualquer status da requisição."
