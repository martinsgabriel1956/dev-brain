---
type: source
title: "Introdução ao Ajax: XMLHttpRequest e a aba Network (JavaScript Ninja, semana 28, vídeo 01)"
aliases: ["JS Ninja Ajax", "JS Ninja introdução ao Ajax", "01 - Introdução à Ajax (semana 28)"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, ajax, xmlhttprequest, xhr, http, metodos-http, status-code, devtools, network, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-introducao-ao-ajax.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Introdução ao Ajax: XMLHttpRequest e a aba Network (JavaScript Ninja, semana 28, vídeo 01)

## TL;DR

Primeiro vídeo da semana 28 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Abre o assunto [[wiki/concepts/ajax|Ajax]] ("não é aquele negócio de limpar"), apresenta o [[wiki/concepts/xmlhttprequest|XMLHttpRequest]] e mostra, na aba Network, que a requisição feita por script aparece com o tipo `xhr`.

- **Ajax = Asynchronous JavaScript and XML.** Assíncrono é não deixar "uma operação que demanda muito consumo de recurso" travar a tela, como eventos e `setTimeout` ([[wiki/concepts/javascript-assincrono]]). O XML ficou só no nome: a resposta "pode ser qualquer coisa" (texto, HTML, JSON).
- **Para quê:** requisições "de preferência [...] no mesmo domínio", ou em outro servidor "que permita", que trazem dados "sem que você precise recarregar toda a tela" ([[wiki/concepts/same-origin-policy]]).
- **Três passos:** `new XMLHttpRequest()` (global, dispensa o `window.`); `open(método, URL)`; `send()` com os dados, ou vazio/`null` num GET.
- **Métodos:** GET, POST, PUT, DELETE e outros valem se navegador e servidor suportarem; GET e POST são os que funcionam em qualquer lugar ([[wiki/concepts/metodos-http]]). A aula diz "protocolo"; o vídeo 02 corrige para "método".
- **Aba Network:** documento, script e a requisição Ajax, cada uma com Request Method e Status Code (200, 404, 500, 403) ([[wiki/concepts/http-status-code]], [[wiki/concepts/debug-de-requisicao-http]]). Pedir `js/main.js` por Ajax baixa o arquivo de novo, agora como `xhr`.

## Key Claims

### O que é Ajax

- "Ajax é aquele negócio de limpar [...] Só que, no nosso caso, nós vamos falar sobre Asynchronous JavaScript and XML."
- "Você tem duas formas de trabalhar com JavaScript: de forma síncrona e de forma assíncrona. Assíncrona, quando você não deixa uma operação que demanda muito consumo de recurso bloquear [...] para que você possa manter a tela principal liberada para o usuário." Exemplos: eventos e "temporizadores, setTimeout".
- "O XML [...] ficou como o nome porque [...] a ideia do Ajax se iniciou com o XML. Mas você consegue, na verdade, utilizar qualquer tipo de conteúdo com Ajax."
- Uso: "fazer requisições de preferência na mesma URI [...] no mesmo domínio que você está. E essas requisições vão trazer informações sem que você precise recarregar toda a tela." Também "em outro servidor que permita você fazer essa requisição".
- "Essa resposta pode ser um XML [...] um documento de texto, pode ser um HTML, pode ser um JSON [...] qualquer coisa."

### Os três passos

- "O objeto chamado XMLHttpRequest [...] é um objeto do window, que precisa ser instanciado para fazer a requisição Ajax."
- "Ele é um objeto de window, você não precisa passar o window ponto [...] porque ele é objeto global."
- Segundo passo: "abrir uma conexão [...] e vai dizer o tipo de protocolo e a URL que deverá acessar." GET, POST, PUT, DELETE: "Qualquer protocolo HTTP é válido, contanto que o teu navegador [...] suporte, e o servidor [...] suporte." "Preferencialmente, os que vão funcionar para qualquer tipo de navegador [...] vai ser um dos protocolos GET e POST."
- "O GET serve para obter informações."
- Terceiro passo: "enviar os dados que você precisa para o servidor, se tiverem dados. Se não tiver, você não vai enviar dados nenhum."

### As requisições na aba Network

- Ao carregar a página: "uma requisição GET [...] Request Method: GET, o Status Code: 200 OK." "Os mais conhecidos [...] o 200, que [é] OK; o 404, não encontrado; o 500, quando tem algum [erro no] servidor; 403 Forbidden, ou Now, não autorizado."
- O `main.js` incluído na página "cria também uma requisição GET [...] se ele encontra o arquivo, ele vai trazer o status de 200". Com um nome que não existe: "404 significa que o arquivo não foi encontrado: 'Failed to load resource'".
- "Você precisa saber o status que ele está retornando para saber se está ou não com sucesso, ou se retornou com o erro."

### A primeira requisição

- Código mostrado:

```javascript
var ajax = new XMLHttpRequest();
ajax.open('GET', '/');
ajax.send(); // "eu posso mandar o null normalmente pra requisições GET"
```

- Grafia: "o XML todo maiúsculo, o H do Http maiúsculo e o R do Request maiúsculo."
- Na Network: "a primeira requisição [...] foi o tipo document [...] A segunda [...] de script, que chamou o main.js [...] o tipo da requisição foi xhr, que significa XMLHttpRequest."
- Com `ajax.open('GET', 'js/main.js')`: "Você já baixou duas vezes o main.js: a primeira através de um script, a segunda através de um objeto X[HR]."
- Promessa: "no próximo vídeo [...] como manipular esses dados".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para XHR, Ajax ou DevTools. Precisões `[external]` pela especificação XMLHttpRequest do WHATWG (https://xhr.spec.whatwg.org/) e pela MDN (https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest), de memória, sem fetch nem demo no navegador.

1. **GET e POST são métodos, não protocolos.** O protocolo é o HTTP; GET, POST, PUT e DELETE são métodos ([[wiki/concepts/metodos-http]]). A aula diz "protocolo" o tempo todo e se corrige no início do vídeo 02 ("o protocolo, ou melhor, o método HTTP").
2. **"Tela secundária" não é uma thread de JavaScript.** O JavaScript da página roda numa thread só. Com XHR assíncrono, quem espera a rede é o navegador; o handler volta pela fila do [[wiki/concepts/event-loop-performance-js|event loop]] ([[wiki/concepts/javascript-assincrono]]). "Tela" pode ser erro de legenda para "thread"; ficou literal.
3. **"Em outro servidor que permita" é o CORS.** Do mesmo domínio vale a [[wiki/concepts/same-origin-policy]]; de outra origem, o servidor precisa responder com `Access-Control-Allow-Origin` ([[wiki/concepts/cors]]).
4. **`send()` num GET.** O corpo é ignorado em GET e HEAD, então `send()`, `send(null)` e `send('')` dão o mesmo. `open` tem um terceiro parâmetro, `async`, `true` por padrão; XHR síncrono na thread principal está obsoleto.
5. **403 não é "não autorizado".** 403 Forbidden é "sei quem você é, mas não pode"; "não autorizado" é o nome do 401 (Unauthorized), que na prática quer dizer "não autenticado" ([[wiki/concepts/http-status-code]]). O "ou Now" da legenda talvez fosse o 401.
6. **`XMLHttpRequest` é construtor.** A aula o chama de "método" e de "objeto"; é uma função construtora global, por isso `new`.
7. **Na aba Network de hoje,** a coluna Type mostra `xhr` (ou `fetch`) e o filtro se chama "Fetch/XHR" ([[wiki/entities/chrome-devtools]]). O console do Chrome escreve "Failed to load resource: the server responded with a status of 404 (Not Found)".
8. **Legenda.** Trocas principais: "ninguém jogando"/"Line já"→Ninja; "Fernando da Silva"→Fernando Daciuk; "há cinco anos já JavaScript ele é meu"→Asynchronous JavaScript and XML; "cinco"/"síncrono"→assíncrono; "7 de cetim"→setTimeout; "XML HTTP equestre"/"encaixe"/"Gold"→XMLHttpRequest; "uniu"/"meu"→new; "distanciar"→instanciar; "Jacques"/"já que"→Ajax; "baguete"/"Gartner"/"Yet"/"Gate"/"grande"/"periguete"/"de arte"→GET; "post-it"→POST; "parte"→PUT; "beliche"→DELETE; "Raiders"→headers; "meio"/"homem"→main; "local hoje 9 mil"/"low cost"/"local Rush"→localhost; "falha no ato de fraude"→Failed to load; "X H&M"/"X HL"→xhr; "barramento"→barra main; "Brasil"→browser. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/chrome-devtools]]: aba Network.

## Concepts

- [[wiki/concepts/ajax]]
- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/http-status-code]]
- [[wiki/concepts/debug-de-requisicao-http]]
- [[wiki/concepts/same-origin-policy]]
- [[wiki/concepts/xml-extensible-markup-language]]

## Open Questions

- **"Eu posso usar objetos expostos à rede"**, na lista de métodos depois de DELETE: talvez OPTIONS ou HEAD; ficou literal.
- **"ou Now, não autorizado"** depois do 403: talvez o 401; literal.
- **"tela secundária"/"tela principal"** e **"bloquear todo tipo de principal"**: talvez "thread"; literais.
- **"o local de 2001"** (o servidor estava na 9000, segundo a própria aula) e **"buscar alguém dois"** (o arquivo inexistente; talvez `main2.js`): literais.
- **"aquele ar de fazer limpeza"**, **"em moeda externa e externa"**, **"chamar de lado"**, **"objetos expostos à rede"**, **"TI era só um método"**, **"guerra de bolsista"**, **"mas com o estatuto dos eleitos"**, **"você chama para o pacote uma qualquer coisa"**, **"baixar trabalho"**, **"corra alguma coisa"**, **"Se vai encarregar minha parte dele"**, **"eu não tenho lengalenga"**, **"Aquela."**: literais.
- **"Eu nem tinha... sabe o que é... mentira, sabe o que, eu já disse, que é assíncrono"** foi reconstruído a partir de "eu nem tinha sabe o que é mentira sabe o que eu já disse que ele tinha cinco": média.

## Raw quotes

- "Você consegue, na verdade, utilizar qualquer tipo de conteúdo com Ajax."
- "Essas requisições vão trazer informações sem que você precise recarregar toda a tela."
- "Você precisa saber o status que ele está retornando para saber se está ou não com sucesso."
