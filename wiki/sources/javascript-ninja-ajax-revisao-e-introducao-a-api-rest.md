---
type: source
title: "Ajax: revisão e introdução a API REST (JavaScript Ninja, semana 32, vídeo 01)"
aliases: ["JS Ninja Ajax revisão", "01 - Ajax (semana 32)", "JS Ninja introdução a API REST"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, ajax, xmlhttprequest, readystate, http, status-code, api-rest, nodejs, nodemon, repl, es5, tech-mentor-backend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-revisao-e-introducao-a-api-rest.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Ajax: revisão e introdução a API REST (JavaScript Ninja, semana 32, vídeo 01)

## TL;DR

Primeiro vídeo da semana 32 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Não há desafio novo nesta abertura: o desafio agora "está sendo feito baseado em cima do nosso desafio final", com correção individual. O vídeo revisa o [[wiki/concepts/xmlhttprequest|XHR]] da semana 28 e prepara o lado do servidor: uma [[wiki/concepts/api-rest|API REST]] com [[wiki/entities/express|Express]] sobre [[wiki/entities/nodejs|Node.js]].

- **Revisão do Ajax:** "Asynchronous JavaScript and XML", mas na prática "nós vamos trabalhar com JSON" ([[wiki/concepts/json]]). Passos: `new XMLHttpRequest()`, `open` com o verbo (GET) e a URL, `send`, e ouvir `onreadystatechange`.
- **`readyState` de 0 a 4** (não enviada, aberta, headers recebidos, carregando o corpo, concluída) e **status** 200, 403, 404, 500 ([[wiki/concepts/http-status-code]]). Resposta por `responseText` (string) ou `responseXML` (objeto XML).
- **"Verbo", não "método":** chama GET de verbo "para não confundir com o método de objeto do JavaScript" ([[wiki/concepts/metodos-http]]).
- **API REST:** responde "através de URLs e através de verbos HTTP"; a mesma URL com GET e com POST pode dar respostas diferentes. Exemplo: o CEP que devolvia o endereço.
- **Montagem:** dois diretórios, front e API, servidos separados "como se [...] em dois servidores diferentes"; `index.js` e `package.json` no back-end.
- **Ferramentas:** só o Node resolve; o `nodemon` é opcional e reinicia o servidor a cada alteração ([[wiki/concepts/setup-live-reload-debug-testes]]); `node index.js` roda um arquivo, `node` sozinho abre o REPL.

## Key Claims

### Revisão do XHR

- "A gente sabe que Ajax significa Asynchronous JavaScript and XML, mas praticamente não vai trabalhar com isso [...] normalmente nós vamos trabalhar com JSON."
- "Pra fazer uma requisição Ajax a gente precisa utilizar o objeto [...] XMLHttpRequest [...] que a gente tem no browser."
- O `readyState` "vai ser zero se ainda não foi enviada [...] um logo após o `open` [...] dois, significa que [...] os headers da requisição foram recebidos [...] em três, significa que está carregando o corpo [...] em 4, significa que está concluída".
- Status: "200 para ok, 403 para não permitido, 404 não encontrado, 500 [...] quando deu algum problema de servidor".

### O lado do servidor

- "O nosso foco não é o servidor [...] Mas eu vou mostrar para vocês um exemplo de uma API REST utilizando Express."
- Qualquer back-end serve: "se você conhece alguma linguagem de back-end, de PHP, Python [...] a arquitetura REST".
- A API REST "responde através de URLs e através de verbos HTTP [...] Se você usar o POST com a mesma URL, ele pode te dar uma resposta diferente."

### Node e nodemon

- "O Node.js já resolve o problema." O nodemon "é um daemon [...] mantém a aplicação sempre rodando. Se você atualizar, ele automaticamente [...] sobe de novo."
- "O comando que você vai utilizar para subir o servidor é `node index.js`." O REPL "consegue fazer alguns comandos em JavaScript, e ele traz para a gente um retorno".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência de XHR (lacuna já registrada na semana 28); precisões `[external]` pela MDN e pela especificação XHR do WHATWG, de memória, sem fetch. O comportamento do XHR foi conferido no navegador embutido (Chrome, página em `127.0.0.1:9301` chamando uma API Node em `127.0.0.1:3301`): um 404 chega ao `readyState` 4 com `status` 404, e um XHR lido logo após o `send` está em `readyState` 1 com `status` 0.

1. **`readyState` 4 não é sucesso.** A revisão diz "concluída", e está certo; a semana 28 chegou a chamar o 4 de "concluído com sucesso". Sucesso é `status` 2xx ([[wiki/concepts/xmlhttprequest]]).
2. **403 é "Forbidden"** (proibido: o servidor sabe quem você é e nega); "não autenticado" é 401. A aula diz "não permitido", que serve.
3. **"Verbo" e "método" são a mesma coisa** no HTTP: a RFC 9110 chama de *method*. A escolha da aula é didática, para separar do método de objeto.
4. **nodemon não é um daemon** no sentido de serviço do sistema: é um processo que observa arquivos e reinicia o `node` filho. Desde o Node 18.11, `node --watch index.js` faz o mesmo sem pacote `[external]`.
5. **REST não é "URL + verbo".** É um estilo de arquitetura (Fielding, 2000) com recursos, representações e restrições; a aula pega a parte prática, a mesma que [[wiki/concepts/api-rest]] já registra.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/express]]: o framework do exemplo.
- [[wiki/entities/nodejs]]: o runtime do servidor.

## Concepts

- [[wiki/concepts/ajax]]
- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/api-rest]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/json]]
- [[wiki/concepts/setup-live-reload-debug-testes]]

## Open Questions

- **"que é bom: não temos previsão para fazer hoje"**: provavelmente "não temos desafio para fazer hoje"; literal.
- **"fazer show"**, **"crio baixo no bloco"**, **"Ajax devia ser Ajax no Ajax"** (talvez "Ajaj"), **"com a condição de que foi melhor"**: literais.
- **"que me chama de verbo"**, **"consultar só nele"**, **"o formato. 2."**, **"em checa a propriedade"**: literais.
- **"Eu estive aí abrindo [...] se vê que o STF"**, **"Eu vou morrer aqui"**, **"o mesmo está escrito em branco"** (o `main.js`?): literais.
- **"Acredito que esse arquivo diz paraquedismo mod precisa"**: provavelmente o `package.json`, "que o Node precisa"; literal.
- **"as mães e pais que"** (as APIs?), **"o chip"** (a API?), **"aquele dinheiro dentro da web chips"**, **"aplicação informática"**, **"%1 Modiano"**, **"No início lado"**, **"o novo editor"** (o Node?), **"eu achei esse vídeo vai ficar sempre bem"**: literais.

## Raw quotes

- "Normalmente nós vamos trabalhar com JSON."
- "Ela responde através de URLs e através de verbos HTTP."
