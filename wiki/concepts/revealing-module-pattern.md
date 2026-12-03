---
type: concept
title: "Revealing module pattern (JavaScript)"
aliases: ["revealing module pattern", "padrão módulo revelador", "revealing module"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [javascript, revealing-module-pattern, module-pattern, design-patterns, closure, encapsulamento, es5]
skill: lang-dynamic
status: stub
---

# Revealing module pattern (JavaScript)

Variante do [[wiki/concepts/module-pattern]] descrita por Christian Heilmann em 2007: todas as variáveis e funções são declaradas como privadas, e o `return` do fim só "revela" as escolhidas, apontando para elas `[external]` (https://www.patterns.dev/vanilla/module-pattern).

```js
var app = (function () {
  var total = 0;
  function add(n) { total += n; }
  function get() { return total; }
  return { add: add, total: get };   // nomes públicos podem diferir
})();
```

- **Vantagem:** a interface pública fica legível num só lugar, no fim; as funções internas chamam umas às outras pelo nome, sem `this`.
- **Custo:** o objeto público só tem ponteiros. Sobrescrever `app.add` de fora não muda as chamadas internas, que continuam na função privada; isso dificulta *patch* e *mock* em testes.
- Funciona por [[wiki/concepts/closure-javascript|closure]]: as funções reveladas mantêm vivo o escopo onde nasceram ([[wiki/concepts/encapsulamento]]).
- **Hoje:** é o que `export { add, get as total }` faz num módulo ES ([[wiki/concepts/modulos-nodejs]]).

## No JavaScript Ninja, semana 29, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]], "mais conhecido como o revealing module pattern [...] Porque ele vai revelar somente os métodos que a gente precisa". A função `app` do desafio devolve `{ getMessage: getMessage, replaceCEP: replaceCEP }`; com `window.app = app()`, o global já é o objeto, e quem usa não alcança o resto. `replaceCEP` lê o `$inputCEP` privado mesmo chamado do console, e a aula usa isso para apresentar closure.

## Key sources

- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: return com getMessage e replaceCEP; window.app = app()
