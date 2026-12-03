---
type: concept
title: "Module pattern (JavaScript)"
aliases: ["module pattern", "padrão módulo", "padrão de módulo", "module pattern JavaScript"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 3
tags: [javascript, module-pattern, design-patterns, iife, closure, escopo, encapsulamento, es5]
skill: lang-dynamic
status: stub
---

# Module pattern (JavaScript)

Uma função que guarda estado e funções no próprio escopo e devolve um objeto só com o que deve ser público. Os métodos devolvidos são [[wiki/concepts/closure-javascript|closures]] sobre esse escopo, então continuam usando o estado privado, que ninguém de fora alcança. Foi o jeito de ter módulos e privacidade em JavaScript antes do ES2015 `[external]` (https://www.patterns.dev/vanilla/module-pattern).

```js
var counter = (function () {   // IIFE: roda uma vez
  var count = 0;               // privado
  function log() { console.log(count); }
  return {
    increment: function () { count++; log(); },
    reset: function () { count = 0; }
  };
})();
counter.increment(); // 1
counter.count;       // undefined
```

- **Peças:** [[wiki/concepts/iife|IIFE]] (escopo de função descartável) + objeto retornado (interface) + closure (acesso ao estado). Com a IIFE, sai um único objeto, um [[wiki/concepts/singleton-pattern|singleton]]; uma função comum chamada várias vezes gera instâncias independentes.
- **Exportação:** o objeto costuma ser pendurado num único global (`window.App = ...`), e dependências entram como parâmetros da IIFE (`(function ($, doc) {...})(jQuery, document)`). Reduz a [[wiki/concepts/poluicao-do-escopo-global|poluição do global]] a um nome, mas a ordem dos `<script>` vira dependência implícita.
- **Variante:** [[wiki/concepts/revealing-module-pattern]], em que tudo é declarado privado e o `return` só aponta para as funções escolhidas.
- **Custos:** privado não é testável nem estendível de fora; trocar algo de público para privado exige mexer em todos os usos.
- **Hoje:** ES Modules dão escopo por arquivo, `export` explícito e dependências declaradas com `import`; CommonJS faz o mesmo no Node ([[wiki/concepts/modulos-nodejs]]). Classes têm campos `#privados` desde o ES2022. O padrão sobrevive em código legado e no que bundlers geram ([[wiki/concepts/encapsulamento]]).

## No JavaScript Ninja, semana 29, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]], o caminho tem dois passos. Primeiro a lib `DOM` vai para um `DOM.js` em IIFE, carregado antes do script principal; o `DOM is not defined` que aparece leva a `window.DOM = DOM` no fim do arquivo e a `window.DOM` como parâmetro da IIFE do consumidor ("exportar [...] somente aquilo que a gente precisa"). Depois, o código do desafio vira uma função `app` que retorna `{ init: function () {...} }`, chamada com `app().init()`. O tropeço da aula ilustra o padrão: variáveis declaradas dentro do `init` não existem nos outros métodos, e sobem para o escopo de `app`. `[external]` A aula usa uma função declarada, não uma IIFE; e chama de module pattern também a parte do arquivo separado, que é o namespace global que acompanha o padrão.

## No JavaScript Ninja, semana 29, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]], `app` passa a devolver `getMessage` e `replaceCEP`, e `window.app = app()` exporta direto o objeto. A aula dá nome ao mecanismo: `replaceCEP` chamado de fora lê o `$inputCEP` privado por closure ([[wiki/concepts/revealing-module-pattern]]).

## No JavaScript Ninja, semana 30, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], a aula para o module pattern para explicar closure, "para que a gente possa voltar a falar sobre o module pattern em breve". O contador privado com IIFE é o padrão em miniatura, com uma função no lugar do objeto.

## Key sources

- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: lib DOM em arquivo próprio, window.DOM, função app com init
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: revealing module pattern, window.app = app(), closure
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: closure como pré-requisito
