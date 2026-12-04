---
type: concept
title: "try/catch e throw em JavaScript"
aliases: ["try/catch", "try catch", "throw", "throw new Error", "SyntaxError", "finally"]
date_created: 2026-12-02
date_updated: 2026-12-04
source_count: 2
tags: [javascript, try-catch, throw, error, excecoes, tratamento-de-erros, lang-dynamic]
skill: lang-dynamic
status: stub
---

# try/catch e throw em JavaScript

`throw` lança um valor e interrompe o fluxo; `try { } catch (e) { } finally { }` intercepta o que foi lançado dentro do `try`. Sem `catch` em nenhum ponto da pilha, o erro aparece no console como "Uncaught" e o script atual para ali.

```javascript
try {
  var data = JSON.parse(texto);  // pode lançar SyntaxError
}
catch (e) {
  console.log(e.name, e.message); // "SyntaxError", "Unexpected token '<' ..."
}
finally {
  // roda com ou sem erro, mesmo depois de return
}
```

`[external]` (ECMAScript, MDN https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch). Verificado no Node 22: a mensagem do `JSON.parse` com XML, `throw "string"` chegando ao `catch` como string, `finally` rodando depois de `return`.

## Pontos de atenção

- **Lance `Error`.** `throw` aceita qualquer valor, mas só `Error` e subclasses trazem `name`, `message` e `stack`. Nativos: `Error`, `SyntaxError`, `TypeError`, `RangeError`, `ReferenceError`, `URIError`, `EvalError`, `AggregateError` (ES2021).
- **Só pega o que é síncrono dentro do `try`.** Callback de evento, `setTimeout` e handler de [[wiki/concepts/xmlhttprequest|XHR]] rodam depois, pelo [[wiki/concepts/event-loop-performance-js|event loop]]; o `try` tem que estar dentro deles. Com Promise, `.catch()`; com [[wiki/concepts/async-await]], `try/catch` em volta do `await`.
- **`catch` genérico engole bug.** Trocar qualquer exceção por um valor padrão esconde erros que não eram o esperado; prefira testar a condição antes ou relançar o que não for seu ([[wiki/concepts/mascaramento-de-excecoes]], [[wiki/concepts/excecao-vs-erro]]).
- **`catch` sem parâmetro** (`catch { }`) existe desde o ES2019.
- No back-end, o tratamento estruturado (classes de erro, handler global) está em [[wiki/concepts/error-handling-estruturado]].

## No JavaScript Ninja, semana 28, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] parte do `SyntaxError` que o `JSON.parse` lança ao receber um XML, mostra `throw new Error('...')` ("como se fosse um retorno [...] mas [...] para disparar") e usa `try/catch` para cair no texto cru quando a resposta não é JSON: `try { response = JSON.parse(ajax.responseText) } catch (e) { response = ajax.responseText }`. Chama o `try` de "como se fosse um if" e acha que o recurso serve mais ao back-end. Não mostra `finally`.

## Key sources

- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw new Error e try/catch como fallback

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

`try/catch` não pega erro lançado durante o render de um filho, porque o React chama o componente depois, fora do bloco. Para isso existe o [[wiki/concepts/error-boundary]], o "catch" declarativo da árvore ([[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]). O critério de Max (capturar só o que foge ao controle) é o mesmo de usar `try/catch` com parcimônia.

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
