---
type: source
title: "Ajax, parte 4: tratamento de erros com throw e try/catch (JavaScript Ninja, semana 28, vídeo 04)"
aliases: ["JS Ninja try catch", "JS Ninja throw new Error", "04 - Ajax - Parte 4, try-catch (semana 28)"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, ajax, try-catch, throw, error, syntaxerror, json-parse, tratamento-de-erros, mdn, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Ajax, parte 4: tratamento de erros com throw e try/catch (JavaScript Ninja, semana 28, vídeo 04)

## TL;DR

Quarto e último vídeo da semana 28 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 10 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], que lança o "desafio da semana 28". Um assunto em que "não vamos entrar muito a fundo": [[wiki/concepts/try-catch-javascript|throw e try/catch]].

- **O erro que já apareceu:** `JSON.parse` sobre o `data.xml` lança `SyntaxError` ("Unexpected token"), porque o primeiro caractere do XML não é JSON válido ([[wiki/concepts/json]]).
- **`throw new Error('mensagem')`** dispara um erro à mão; "é como se fosse um retorno", mas para disparar. Existem outros tipos (`SyntaxError` e companhia).
- **`try/catch`:** o código do `try` roda; se lançar, o `catch` recebe o objeto de erro e o erro não chega ao console do usuário, onde "pode parar a execução do código".
- **Padrão da aula:** `try { response = JSON.parse(ajax.responseText) } catch (e) { response = ajax.responseText }`. JSON vira objeto; XML fica texto.
- **Fecho:** tratamento de erro aparece mais no back-end (Node); a lista de tipos está na [[wiki/entities/mdn-web-docs|MDN]]. As duas últimas aulas do curso: modularização, design patterns e testes.

## Key Claims

### O SyntaxError do JSON.parse

- "Quando acontece algum erro, o JavaScript dispara esse erro [...] Um exemplo disso é lá na nossa requisição Ajax."
- Com o `data.json`: `JSON.parse(ajax.responseText).message` traz "somente a mensagem".
- Trocando a requisição para o `data.xml`: "o JSON.parse não conseguiu parsear o responseText [...] Ele vai dizer que tem um token que não é esperado, 'Unexpected token' [...] é o primeiro sinal de abertura aqui do XML."
- "Quando ele não consegue parseá-lo [...] Ele dispara um erro. Então ele disparou um erro de sintaxe, um SyntaxError [...] aqui dá uma dica de que tipo de erro está acontecendo."

### throw

- "Usando a palavra-chave throw, que vai disparar o erro. Aqui é como se fosse um retorno aqui, mas se ele serve para disparar."
- `throw new Error('...')`: "ele vai criar um novo objeto de erro e vai passar a mensagem."
- "Da mesma forma, se fosse um erro de sintaxe, eu poderia utilizá-lo [...] existem alguns outros tipos de erro também."

### try/catch

- "A gente pode utilizar o try/catch [...] Ele vai tentar fazer alguma coisa; se ele não conseguir [...] ele vai cair na cláusula catch, para resolver o problema do erro."
- "Vou utilizar [a] cláusula [try], que é como se fosse um if."
- "Quando tem uma cláusula [try], ele tenta executar o código que está aqui dentro. Se esse código disparar qualquer tipo de erro, ele pega esse erro [...] Ele manda esse objeto direto, no caso, para o catch, para que não dispare o erro aqui no browser do usuário [...] porque isso aqui pode parar a execução do código do usuário."
- Com `console.log(e)` no `catch`: "agora ele não disparou um erro [...] ele mostrou o objeto Error, mas ele não mostrou como erro mesmo."

### O fallback para o responseText

- Código, reconstruído pela fala:

```javascript
var response = '';
try {
  response = JSON.parse(ajax.responseText);
}
catch (e) {
  response = ajax.responseText;
}
console.log(response);
```

- "Se, por acaso, a resposta não for JSON, ele vai parar num erro. Ao invés de mostrar para o usuário o erro, ele vai cair na cláusula catch. E na cláusula catch, eu simplesmente passo esse responseText direto."
- Com JSON: "ele caiu no try e não respondeu nenhum erro. Então ele não entra no catch." Com XML: "ele entrou no catch [...] Eu simplesmente atribuo o responseText, e o responseText resolve o problema."

### Fecho

- "Talvez em JavaScript no browser a gente não vai utilizar muito isso [...] Talvez a gente utilize isso mais do lado do back-end [...] um curso específico de Node."
- "Procure por erros no MDN, que você vai ver os tipos de erro [...] vários tipos de exceções também que você pode usar."
- "O desafio da semana 28 já está lançado."
- "Nas próximas aulas [...] alguns assuntos mais avançados: modularização de código, está com design patterns e testes [...] Vamos aprender a testar."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic trata erros só em TypeScript/Node (hierarquia de classes de erro em `typescript-core.md`, Result/Either em `typescript-patterns.md`); nada sobre `try/catch` no navegador ES5. Precisões `[external]` pela especificação ECMAScript e pela MDN (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch), com checagens no Node 22.

1. **A mensagem de hoje.** Verificado no Node 22 (V8, o mesmo motor do Chrome): `JSON.parse('<?xml ...')` lança `SyntaxError: Unexpected token '<', "<?xml vers"... is not valid JSON`; resposta vazia dá "Unexpected end of JSON input".
2. **`try` não é um `if`.** O `if` escolhe um caminho por condição; o `try` executa tudo e desvia só se algo lançar. E só pega o que é lançado **durante** o `try`: um `try` em volta do `send()` não pega erro do handler, que roda depois, pelo [[wiki/concepts/event-loop-performance-js|event loop]]. Por isso o `try` da aula fica dentro do `onreadystatechange` ([[wiki/concepts/try-catch-javascript]]).
3. **Engolir todo erro.** O `catch` da aula troca qualquer exceção pelo texto cru, não só a de JSON inválido. Conferir o header antes (`ajax.getResponseHeader('Content-Type')`) evita adivinhar pelo erro; ver [[wiki/concepts/excecao-vs-erro]] e [[wiki/concepts/mascaramento-de-excecoes]].
4. **`throw` aceita qualquer valor**, mas só `Error` e subclasses trazem `stack` (verificado: `throw "string"` chega ao `catch` como string). Os construtores nativos são `Error`, `SyntaxError`, `TypeError`, `RangeError`, `ReferenceError`, `URIError`, `EvalError` e, desde o ES2021, `AggregateError` (todos presentes no Node 22).
5. **Faltou o `finally`**, que roda com ou sem erro, mesmo depois de `return` (verificado no Node 22). Desde o ES2019 o `catch` pode vir sem parâmetro (`catch { }`).
6. **No navegador também.** Com `async/await`, `try/catch` virou o jeito comum de tratar falha de requisição no front-end ([[wiki/concepts/async-await]], [[wiki/concepts/error-handling-estruturado]]).
7. **Legenda.** Trocas principais: "Tiny Michael só falando daquilo"→Ninja, eu sou o Fernando Daciuk; "jogo escrito"→JavaScript; "esse post"/"diz post"→responseText; "eu só um ponto fácil trapacear"/"o Direito é um ponto baixo"/"UM POUCO PAIS"→JSON.parse; "um ponto de vista"→um ponto JSON; "Mersch"→message; "toque"/"Tolkien"→token; "aspecto de Tolkien"→Unexpected token; "Dixon"/"dia"→JSON; "Show"→throw; "uniu"→new Error; "ticket"/"Ticket"→try/catch, try ou catch; "Quiet"/"quente"/"card"/"Twitter"/"jet set"/"Pocket"/"tiro"/"cliente"→catch; "chão"→try; "IP"→if; "conselho"→console.log; "Brasil"→browser; "B end"→back-end; "noite"→Node; "MD"/"MDL"→MDN; "modulares ação"→modularização; "de pedras"→patterns. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: onde procurar os tipos de erro.

## Concepts

- [[wiki/concepts/try-catch-javascript]]
- [[wiki/concepts/json]]
- [[wiki/concepts/xmlhttprequest]]
- [[wiki/concepts/ajax]]
- [[wiki/concepts/error-handling-estruturado]]
- [[wiki/concepts/excecao-vs-erro]]

## Open Questions

- **"vou comentar a escolha múltipla"** e **"fazer um vídeo desse cara aqui"**: o que foi comentado no código não é dito.
- **"o erro: 'Mensagem em dia'"**: a mensagem usada no `new Error` (talvez "Mensagem de erro"); literal.
- **"o chuveiro"** ("se ele não conseguir, o chuveiro"), **"quais walkie talkie"**, **"como vende para o consumidor"**: trocados por catch, try/catch e console quando o contexto deixa claro; ver o [[wiki/log]].
- **"destruindo o objeto JavaScript"**, **"Data de edição"**, **"um e um JSON isso"**, **"a escolha múltipla"**, **"Mensagem em dia"**, **"dica dizendo hoje"**, **"ou muito para um erro normal"**, **"alguém que tivesse"**, **"como dados para daqui"**, **"o teu rode"**, **"como pouco mais indicado"**, **"o programa de post"**, **"um bilhetinho"**, **"como mais tinha aqui"**, **"algo que vai lançar"**, **"da baixa do lado de TI"**, **"eu abro mais cedo"**, **"nos custos das duas últimas aulas"**: literais.

## Raw quotes

- "Aqui é como se fosse um retorno aqui, mas se ele serve para disparar."
- "Ao invés de mostrar para o usuário o erro, ele vai cair na cláusula catch."
- "O desafio da semana 28 já está lançado."
