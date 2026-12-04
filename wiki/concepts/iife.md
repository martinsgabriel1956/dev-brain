---
type: concept
title: "IIFE (Immediately-Invoked Function Expression)"
aliases: ["IIFE", "IIFEs", "função autoexecutável", "função auto executável", "função autoinvocada", "expressão de função invocada imediatamente", "self-invoking function"]
date_created: 2026-11-26
date_updated: 2026-12-04
source_count: 12
tags: [javascript, funcoes, iife, escopo, function-expression, module-pattern]
skill: lang-dynamic
status: stub
---

# IIFE (Immediately-Invoked Function Expression)

Uma função escrita como **expressão** e chamada no mesmo lugar em que é definida `[external]` (https://developer.mozilla.org/en-US/docs/Glossary/IIFE):

```js
(function () {
  var privado = 1;   // não vaza para fora
})();

(function () { /* ... */ }());  // mesma coisa, chamada dentro dos parênteses
(() => { /* ... */ })();        // com arrow function
;(function () { /* ... */ })(); // ; na frente, para código sem ponto e vírgula
```

- **Por que os parênteses:** em início de instrução, `function` é lido como declaração, e a declaração não aceita `()` depois (`SyntaxError`). Os parênteses, ou `!`, `void` e `+`, forçam contexto de expressão ([[wiki/concepts/expressao-javascript]]).
- **Para que serve:** criar um escopo de função descartável, para que as variáveis não vão para o global ([[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/escopo-javascript]]). Devolvendo um objeto com algumas funções internas, vira o *module pattern*: as funções são [[wiki/concepts/closure-javascript|closures]] sobre o estado privado ([[wiki/concepts/encapsulamento]]).
- **Hoje:** módulos ES têm escopo próprio por arquivo, e `let`/`const` num bloco `{ }` criam escopo sem função. A IIFE sobra para scripts clássicos, para `(async () => { await ... })()` fora de módulo e no código que bundlers geram.
- **Armadilha:** sem `;` na linha anterior, `(function...)()` é lido como chamada do valor da linha de cima (`TypeError: 1 is not a function`, verificado no Node 22).

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a IIFE é "uma expressão [de] função invocada imediatamente, ou uma função auto executável". O caminho até ela: uma função só se invoca pelo nome, pela variável ou pela propriedade de objeto; a declaração seguida de `()` dá "um erro sintático"; envolvida em parênteses, ela vira "uma expressão de função" e executa "a partir do momento em que ele termina de fazer a leitura". A vantagem é que "você fecha um escopo local". A partir daí, todos os desafios do curso vêm dentro de uma IIFE.

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], a IIFE vira a regra para o navegador: "quem for trabalhar no browser [...] a gente vai sempre trabalhar dentro de uma IIFE". Para compartilhar algo entre arquivos, "a gente vai exportar esse cara como global", prometido para depois. `[external]` É o padrão de pendurar um único objeto em `window` de dentro da IIFE; módulos ES substituem as duas coisas.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], a IIFE ganha `'use strict'` como primeira linha, e o curso passa a usar as duas sempre juntas. O motivo de não pôr a diretiva no topo do arquivo: ela valeria para todo o escopo global e poderia quebrar "códigos de terceiros". `[external]` É o problema da concatenação de arquivos da era ES5; a IIFE limita a diretiva ao próprio código ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], a IIFE ganha parâmetros: quando o código precisa de "um objeto global, ou algo que está fora do nosso alcance local", ele entra pelos parênteses do fim, "da mesma forma que a gente executa". A demonstração caiu num buraco de 5 minutos da legenda. `[external]` O padrão da época é `(function (win, doc, undefined) { ... })(window, document)`, do jQuery: o minificador encurta `win`, a dependência fica explícita, e o `undefined` não recebido é confiável (no ES3 o global `undefined` era reatribuível). Módulos ES tornam o padrão desnecessário.

## No JavaScript Ninja, semana 25, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], o script de eventos começa como de costume: "Lembrando sempre: a IIFE e o use strict no início do teu código".

## No JavaScript Ninja, semana 27, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], "quem está usando várias vezes o document pode adicionar aqui no nosso IIFE, que passa aqui como doc, para que a gente utilize ele de forma local".

## No JavaScript Ninja, semana 29, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]], a IIFE vira o envoltório de cada arquivo: a lib `DOM` vai para um `DOM.js` com IIFE e `'use strict'`, e o isolamento aparece como erro, `DOM is not defined`, porque "nenhum código de fora consegue acessar". A saída é exportar só o necessário (`window.DOM = DOM`) e receber `window.DOM` como parâmetro da IIFE do consumidor, o padrão da semana 20 agora entre arquivos. `[external]` Uma IIFE que retorna um objeto é a forma clássica do [[wiki/concepts/module-pattern|module pattern]]; a aula usa uma função `app` declarada e chamada depois.

## No JavaScript Ninja, semana 30, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], `var increment = (function () { ... })()`: "ao invés de receber uma função, a gente vai fazer ela receber uma IIFE", que roda "antes de atribuir o valor para increment" e deixa um `counter` privado. Cada IIFE cria o seu: com duas, os contadores são independentes.

## Na aula bônus do JavaScript Ninja (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-1]], o compress do UglifyJS troca `(function(){})()` por `!function(){}()`: o `!` também transforma a função em expressão, com um caractere a menos. Em [[wiki/sources/javascript-ninja-uglifyjs-parte-2]], passar `window` como parâmetro da IIFE deixa o mangle renomear o global. Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], a IIFE é o lugar das variáveis no browser, contra o garbage collector travado pelo `window`, e o `;` antes do `(` protege da ASI. `[external]` O UglifyJS 3, por padrão, converte a IIFE em arrow function; módulos ES substituem a IIFE como escopo.

## Key sources

- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: declaração × expressão; parênteses; escopo local; desafios dentro de IIFE
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: IIFE em todo script no browser; exportar como global de propósito
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict dentro da IIFE, nunca no global
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: parâmetros da IIFE para objetos globais (window)
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: a demo começa com a IIFE e o use strict de sempre
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: IIFE e use strict no início do script
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: document passado ao IIFE como doc
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: IIFE por arquivo; window.DOM exportado e recebido como parâmetro
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: IIFE que devolve o contador
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: `!function(){}()` no compress
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: window como parâmetro para o mangle
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: IIFE contra global e GC; `;` antes do parêntese
