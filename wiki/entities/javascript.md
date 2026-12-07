---
type: entity
title: "JavaScript"
aliases: ["JS", "Javascript"]
date_created: 2026-11-16
date_updated: 2026-12-07
source_count: 134
tags: [linguagem, javascript, ecmascript, frontend, backend, web]
skill: lang-dynamic
status: stub
---

# JavaScript

Linguagem de programação da web: a única que os navegadores executam de forma nativa (além do WebAssembly), e também usada fora deles, no servidor ([[wiki/entities/nodejs]]) e no mobile ([[wiki/entities/react-native]]). A especificação se chama [[wiki/concepts/ecmascript|ECMAScript]] (ECMA-262, mantida pelo comitê TC39 da Ecma International); "JavaScript" é o nome das implementações e marca registrada da Oracle. `[external]` https://tc39.es/ecma262/

- **Papel na página:** HTML dá o conteúdo ([[wiki/concepts/html-hipertexto]]), CSS dá o estilo ([[wiki/concepts/css]]), JavaScript dá o comportamento, manipulando o [[wiki/concepts/dom]] e reagindo a eventos.
- **Versões:** ES5 (2009); ES6/ES2015 (classes, módulos, `let`/`const`, arrow functions, promises); depois uma edição por ano (async/await no ES2017). Ver [[wiki/concepts/ecmascript]].
- **Tipos:** dinâmicos ([[wiki/concepts/tipos-primitivos-javascript]]); o [[wiki/entities/typescript]] acrescenta tipos estáticos e compila para JS.
- **Motores:** V8 (Chrome, Node, Deno), SpiderMonkey (Firefox), JavaScriptCore (Safari, Bun).

## No FrontPUSH

Em [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]], [[wiki/entities/nasser|Násser]] abre o módulo de JavaScript ES6+: JS é "linguagem de programação em si", ao contrário do HTML e do CSS, e "torna [...] uma página web dinâmica". Cresce porque a mesma linguagem serve no front-end, no back-end e no mobile. Antes do ES6 era "um pouco arcaico", o que explica o sucesso do [[wiki/concepts/jquery]].

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], [[wiki/entities/nasser|Násser]] dá a primeira aula de código do módulo: variáveis, `var`/`let`/`const`, case sensitive, tipos com `typeof`, concatenação, template string e operadores aritméticos.

Em [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]], a aula 03 cobre booleanos, truthy/falsy, comparadores, `==` × `===`, `if / else if / else`, `&&`/`||` e `switch case` ([[wiki/concepts/estruturas-condicionais-javascript]]).

Em [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]], a aula 04 cobre funções, parâmetro × argumento, `return` e as três formas de declarar, até a arrow com retorno implícito ([[wiki/concepts/arrow-functions]]).

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], a aula 05 trata objetos: literal com atributos e métodos, acesso por ponto, `this`, shorthand, mutação e a ideia de "tudo é objeto" com os métodos herdados de string e número ([[wiki/concepts/objetos-javascript]]).

Em [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]], a aula 06 cobre arrays (índices, aninhamento, `pop`, `push`, `length`) e as repetições `for` e `while` ([[wiki/concepts/estruturas-de-repeticao-javascript]]).

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], a aula 07 cobre callbacks, `forEach` e `map` ([[wiki/concepts/metodos-de-array-javascript]]).

Em [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]], a aula 08 abre o DOM: definição, eventos, `window`/`document` e `querySelector`, `innerText`, `classList`, `id` ([[wiki/concepts/dom]], [[wiki/concepts/window-e-bom]]).

Em [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]], a aula 09 cria elementos com `createElement`, `setAttribute`, `createTextNode` e `appendChild` ([[wiki/concepts/criacao-de-elementos-dom]]).

Em [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]], a aula 10 cobre eventos: `addEventListener`, callback por referência, `event.target` × `currentTarget`, `classList.toggle`, `keydown` e `resize` ([[wiki/concepts/propagacao-de-eventos-dom]]).

Em [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]], a aula 11 abre o JavaScript assíncrono com o JSON: "o J seja de JavaScript", mas o formato serve a qualquer linguagem; `JSON.parse` e `JSON.stringify` ([[wiki/concepts/json]]).

Em [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]], a aula 12 define síncrono ("ideia de ordem") e assíncrono (tarefas "no fundo da aplicação") e lista AJAX, Axios, Promises, Fetch e async/await ([[wiki/concepts/javascript-assincrono]]).

Em [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]], a aula 13 é conceitual: API, HTTP/HTTPS e os métodos GET, POST, PUT, DELETE e HEAD, preparando o AJAX ([[wiki/concepts/api]]).

Em [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]], a aula 14 é a primeira prática de requisição: `XMLHttpRequest`, `open`, `send`, `onreadystatechange` e `JSON.parse` contra a API do GitHub ([[wiki/concepts/xmlhttprequest]]).

Em [[wiki/sources/frontpush-promises-resolve-reject-then-catch]], a aula 15 cobre Promises: `new Promise`, `resolve`, `reject`, `then`, `catch` e o `pending` no console ([[wiki/concepts/promise-javascript]]).

Em [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]], a aula 16 troca a Promise com XHR por `axios.get(url).then(...)`, com o Axios carregado por CDN ([[wiki/entities/axios]]).

Em [[wiki/sources/frontpush-modules-js-import-export-default]], a aula 17 cobre ES Modules no navegador: `type="module"`, `export`, `import` e `export default` ([[wiki/concepts/modulos-nodejs]]).

Em [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]], a aula 18 cobre desestruturação de objeto, de parâmetro e de array ([[wiki/concepts/desestruturacao-javascript]]).

## Motion para web (FrontPUSH, motion aula 01)

Em [[wiki/sources/frontpush-introducao-motion-design-css-animations-grade-do-curso]], JavaScript é uma das três tecnologias do motion para web, e as bibliotecas JavaScript de animação têm módulo próprio no mini curso ([[wiki/concepts/motion-design]]).

## "Consegue mandar no CSS" (FrontPUSH, motion aula 04)

Em [[wiki/sources/frontpush-bibliotecas-js-vs-css-puro-otimizacao-vs-facilidade]]: JS é "linguagem propriamente dita de programação" e, pelo DOM, "consegue mandar no CSS", com condições, laços e matemática. Lapso: diz que JS "já não é só uma linguagem de marcação ou de estilo". Precisão: JS anima também o que o CSS não alcança (canvas, WebGL, física, controle de reprodução) ([[wiki/concepts/css-puro-vs-biblioteca-de-animacao]]).

## Manipula o SVG pelo DOM (FrontPUSH, propriedades SVG aula 01)

Em [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: como o SVG "possui árvore no DOM", "eu posso manipular ele com JavaScript também" (só inline).

## No JavaScript Ninja, aula 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]], curso [[wiki/entities/javascript-ninja|JavaScript Ninja]], de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]: variáveis com `var` e os tipos de dados no REPL do Node.

## No JavaScript Ninja, aula 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-aritmeticos]], expressões, os quatro aritméticos, `++`/`--` e `+=`, no REPL do Node.

## No JavaScript Ninja, aula 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]], igualdade com e sem tipo, conversão de tipos e os relacionais.

## No JavaScript Ninja, aula 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-funcoes]], funções: declaração, invocação, escopo, `return` e parâmetros.

## No JavaScript Ninja, semana 2, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-logicos]], operadores lógicos `&&`, `||` e `!` ([[wiki/concepts/operadores-logicos-javascript]]).

## No JavaScript Ninja, semana 2, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-unarios]], operadores unários `+`, `-`, `++` e `--`, e o `+` como concatenação ([[wiki/concepts/operadores-unarios-javascript]]).

## No JavaScript Ninja, semana 2, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], estrutura léxica: case sensitive, comentários, literais, identificadores e palavras reservadas ([[wiki/concepts/estrutura-lexica-javascript]], [[wiki/concepts/identificadores-javascript]]).

## No JavaScript Ninja, semana 2, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]], `if`, `else` e `else if` ([[wiki/concepts/estruturas-condicionais-javascript]]).

## No JavaScript Ninja, semana 3, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]], primitivos × objetos, objeto literal e funções como objetos de primeira classe ([[wiki/concepts/objetos-javascript]], [[wiki/concepts/funcoes-de-primeira-classe]]).

## No JavaScript Ninja, semana 3, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto]], métodos de objeto e a diferença entre reatribuir o objeto e acrescentar propriedade com ponto ([[wiki/concepts/objetos-javascript]]).

## No JavaScript Ninja, semana 3, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]], revisão de propriedade × método e o desafio da semana 3; o resto do vídeo é git ([[wiki/concepts/fork-e-upstream]]).

## No JavaScript Ninja, semana 4, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-truthy-e-falsy]], truthy e falsy: os valores que viram `false` na conversão para booleano e o `!!` para ver essa conversão.

## No JavaScript Ninja, semana 4, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-condicional-ternario]], o operador ternário: sintaxe, atribuição direta e uso só em verificações pequenas ([[wiki/concepts/operador-ternario-javascript]]).

## No JavaScript Ninja, semana 4, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]], escopo global × local, a global implícita sem `var` e o garbage collection; o global é "um erro de design da linguagem" ([[wiki/concepts/poluicao-do-escopo-global]]).

## No JavaScript Ninja, semana 6, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-virgula-e-switch]], operador vírgula e `switch` ([[wiki/concepts/operador-virgula-javascript]], [[wiki/concepts/estruturas-condicionais-javascript]]).

## No JavaScript Ninja, semana 6, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]], a estrutura de repetição `while` ([[wiki/concepts/estruturas-de-repeticao-javascript]]).

## No JavaScript Ninja, semana 8, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], funções como objetos com a propriedade `name`, e a regra de nomeá-las para o debug. A demonstração do `name` vazio é anterior ao ES2015.

## No JavaScript Ninja, semana 8, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]], JavaScript é apresentado como linguagem que permite o estilo funcional porque funções são cidadãos de primeira classe, ao contrário de Java (da época anterior ao Java 8).

## No JavaScript Ninja, semana 8, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], JavaScript permite retornar funções de funções por ter funções de primeira classe e closures ([[wiki/concepts/closure-javascript]], [[wiki/concepts/currying]]).

## No JavaScript Ninja, semana 8, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], função passada como argumento, o último uso de função de primeira classe ([[wiki/concepts/funcao-de-ordem-superior]]).

## No JavaScript Ninja, semana 9, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-funcoes]], funções aninhadas e escopo de função, e o primeiro contato do curso com hoisting ([[wiki/concepts/hoisting-javascript]]).

## No JavaScript Ninja, semana 9, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-hoisting]], hoisting de declarações de função e de `var` ([[wiki/concepts/hoisting-javascript]]).

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a IIFE, padrão da era ES5 para isolar escopo ([[wiki/concepts/iife]]).

## No JavaScript Ninja, semana 10, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-wrapper-objects]], wrapper objects e conversão com `String()`, `Number()` e `Boolean()` ([[wiki/concepts/wrapper-objects-javascript]]).

## No JavaScript Ninja, semana 10, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-typeof]], o [[wiki/concepts/typeof-javascript|typeof]] e o bug histórico de `typeof null`.

## No JavaScript Ninja, semana 11, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-lacos-loops]], `do...while`, `for` e [[wiki/concepts/for-in-javascript|for...in]], com o operador `in`.

## No JavaScript Ninja, semana 11, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-saltos]], [[wiki/concepts/break-e-continue-javascript|break e continue]] e o `return` como saltos.

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], [[wiki/concepts/valor-e-referencia-javascript|referência de objetos]] e [[wiki/concepts/prototipos-javascript|cadeia de protótipos]].

## No JavaScript Ninja, semana 12, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-object-create]], `Object.create`, [[wiki/concepts/prototipos-javascript|herança prototípica]] e `hasOwnProperty`.

## No JavaScript Ninja, semana 12, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]], `Object.keys`, `isPrototypeOf`, [[wiki/concepts/json|JSON]] e `push`/`pop`.

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], `Array.prototype.join`, `reverse` e `sort`, e quais deles mudam o array.

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], `Array.prototype.toString`, `concat`, `unshift` e `shift`.

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], `Array.prototype.slice` e `Array.prototype.splice`.

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], `Array.prototype.forEach`, `every` e `some`.

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], `Array.prototype.map`, `filter` e o encadeamento de métodos.

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], `reduce` e `reduceRight` (ES5) reduzem o array a um valor com uma função acumuladora.

## No JavaScript Ninja, semana 14, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]], `indexOf`/`lastIndexOf` e `Array.isArray` (ES5).

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], o curso passa da linguagem para o navegador: a tag `script`, a ordem de carregamento e o global compartilhado entre arquivos ([[wiki/concepts/carregamento-de-scripts]]).

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], `this` ([[wiki/concepts/this-javascript]]) e funções construtoras com `new` ([[wiki/concepts/funcao-construtora-javascript]]), na versão ES5, sem modo estrito nem `class`.

## No JavaScript Ninja, semana 15, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-arguments]], o `arguments` ([[wiki/concepts/arguments-javascript]]), na versão ES5, sem rest parameter.

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o modo estrito ([[wiki/concepts/modo-estrito-javascript]]), na versão ES5, aplicado por função dentro de uma IIFE.

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], `with` ([[wiki/concepts/with-javascript]]) e o `this` de função solta no modo estrito ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], o operador `delete` ([[wiki/concepts/operador-delete-javascript]]) e as restrições do modo estrito para nomes duplicados ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], os métodos do objeto `String` ([[wiki/concepts/metodos-de-string-javascript]]), na versão ES5, sem `includes` nem `replaceAll`.

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], mais métodos de string ([[wiki/concepts/metodos-de-string-javascript]]) e encadeamento de métodos ([[wiki/concepts/encadeamento-de-metodos]]).

## No JavaScript Ninja, semana 17, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-1]], regex em JavaScript: literal `/.../`, objeto `RegExp`, `String.prototype.match`, flags `g` e `i` ([[wiki/concepts/regex-expressao-regular]]).

## No JavaScript Ninja, semana 17, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-2]], atalhos `\w` e `\d`, classes, alternância e intervalos em regex de JavaScript; `match` devolve `null` sem resultado ([[wiki/concepts/classe-de-caracteres-regex]]).

## No JavaScript Ninja, semana 17, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-regex-parte-3]], `String.prototype.replace` com regex, `g`, [[wiki/concepts/grupo-de-captura-regex|grupos de captura]] e função de substituição.

## No JavaScript Ninja, semana 23 (Fernando Daciuk)

Semana de debug no navegador: [[wiki/concepts/breakpoint-de-depuracao]] e [[wiki/concepts/console-api]] ([[wiki/sources/javascript-ninja-debug-parte-1]] a [[wiki/sources/javascript-ninja-debug-parte-4]]). A aula põe `debugger` fora da linguagem; está no ECMAScript desde o ES5. O `console` é que não está: vem do Console Standard do WHATWG `[external]`.

## No JavaScript Ninja, semana 25 (Fernando Daciuk)

Semana de eventos do DOM: [[wiki/concepts/operador-void-javascript]], [[wiki/concepts/eventos-inline-html]], `useCapture` ([[wiki/concepts/propagacao-de-eventos-dom]]), `removeEventListener` e [[wiki/concepts/eventos-de-formulario-e-teclado]] ([[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]). A aula chama JavaScript de "fracamente tipado" por ter tipagem dinâmica; são eixos diferentes ([[wiki/concepts/sistema-de-tipos]]).

## No JavaScript Ninja, semana 26 (Fernando Daciuk)

A API do [[wiki/concepts/dom]] não é parte do ECMAScript: é especificada pelo WHATWG em Web IDL, e a aula lembra que ela "não serve somente para JavaScript" ([[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]). Do lado da linguagem: `class` como palavra reservada (o motivo do `className`) e `parseFloat`/`parseInt(_, 10)` para converter strings de atributos ([[wiki/sources/javascript-ninja-dom-atributos]]).

## No JavaScript Ninja, semana 27 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]], a posição dos scripts e os eventos `DOMContentLoaded` e `load` ([[wiki/concepts/domcontentloaded-e-load]]). Em [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]], copiar arrays com `slice`/`map`/`slice.call` e o tipo real com [[wiki/concepts/object-prototype-tostring-javascript|Object.prototype.toString.call]].

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Semana de [[wiki/concepts/ajax|Ajax]]: [[wiki/concepts/xmlhttprequest|XMLHttpRequest]] ([[wiki/sources/javascript-ninja-introducao-ao-ajax]], [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]), `responseText`/`JSON.parse`/`responseXML` ([[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]) e [[wiki/concepts/try-catch-javascript|try/catch e throw]] ([[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]).

## No JavaScript Ninja, semana 29 (Fernando Daciuk)

Modularização da era ES5: [[wiki/concepts/module-pattern|module pattern]] com IIFE e `window` ([[wiki/sources/javascript-ninja-module-pattern]]) e [[wiki/concepts/revealing-module-pattern|revealing module pattern]] com [[wiki/concepts/closure-javascript|closure]] ([[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]).

## No JavaScript Ninja, semana 30 (Fernando Daciuk)

[[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: escopo léxico e closure (contador privado com IIFE); CSS pelo DOM com `style` e `classList`.

## No JavaScript Ninja, semana 31 (Fernando Daciuk)

[[wiki/sources/javascript-ninja-innerhtml]], [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]], [[wiki/sources/javascript-ninja-insertadjacenthtml]]: HTML como string no DOM ([[wiki/concepts/innerhtml]], [[wiki/concepts/insertadjacenthtml]]) e XSS. [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]] e [[wiki/sources/javascript-ninja-objeto-math]]: objetos nativos [[wiki/concepts/objeto-date-javascript|Date]] e [[wiki/concepts/objeto-math-javascript|Math]].

## No JavaScript Ninja, semana 32 (Fernando Daciuk)

[[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]], [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: o resto do [[wiki/concepts/xmlhttprequest|XHR]] (síncrono, `abort`, POST com `setRequestHeader`). [[wiki/sources/javascript-ninja-api-rest-com-express]], [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]], [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]], [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript no servidor com [[wiki/entities/nodejs|Node]] e [[wiki/entities/express|Express]]; sem IIFE, porque cada arquivo tem escopo de módulo ([[wiki/concepts/modulos-nodejs]]); `some` e `filter` para buscar no array ([[wiki/concepts/metodos-de-array-javascript]]).

## No JavaScript Ninja, semana 33 (Fernando Daciuk)

A semana de testes revisita armadilhas da linguagem pelo `sum`: função sem `return` devolve `undefined`; `'a' + 'b'` concatena em vez de dar erro; `0` falsy derruba `!num1`; `typeof new Number(9)` é `'object'`; `isNaN('9')` é `false` por coerção ([[wiki/sources/javascript-ninja-red-green-blue]], [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]).

## Na aula bônus do JavaScript Ninja

Em [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]], a linha do tempo contada pelo curso: ES3 com problemas, ES5 com `use strict` para corrigi-los sem quebrar o legado, e ES6 (ECMAScript 2015) que "não remove a funcionalidade de nada". Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], a linguagem como multiparadigma (orientada a objeto, estruturada, funcional). Precisões: a especificação é decidida pelo TC39, e o ES2015 inaugurou edições anuais `[external]`.

## Key sources

- [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]]: FrontPUSH, módulo de JavaScript, aula 01: o que é JS e o que é ES6+
- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: variáveis, tipos e operadores
- [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]]: FrontPUSH, JavaScript aula 03: condicionais
- [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]]: FrontPUSH, JavaScript aula 04: funções e arrow functions
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: objetos
- [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]]: FrontPUSH, JavaScript aula 06: arrays e loops
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: forEach e map
- [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]]: FrontPUSH, JavaScript aula 08: DOM parte 1
- [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]]: FrontPUSH, JavaScript aula 09: criar elementos
- [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]]: FrontPUSH, JavaScript aula 10: eventos
- [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]]: FrontPUSH, JavaScript aula 11: JSON
- [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]]: FrontPUSH, JavaScript aula 12: JavaScript assíncrono
- [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]]: FrontPUSH, JavaScript aula 13: API e HTTP
- [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]]: FrontPUSH, JavaScript aula 14: AJAX com XHR
- [[wiki/sources/frontpush-promises-resolve-reject-then-catch]]: FrontPUSH, JavaScript aula 15: Promises
- [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]]: FrontPUSH, JavaScript aula 16: Axios
- [[wiki/sources/frontpush-modules-js-import-export-default]]: FrontPUSH, JavaScript aula 17: Modules JS
- [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]]: FrontPUSH, JavaScript aula 18: desestruturação
- [[wiki/sources/frontpush-intro-modulo-reactjs]]: FrontPUSH, React aula 01: o módulo de JS como base do de React
- [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]]: FrontPUSH, React aula 02: o mínimo de JS para o React; "sempre vai ser a mesma base"
- [[wiki/sources/frontpush-introducao-motion-design-css-animations-grade-do-curso]]: FrontPUSH, mini curso de CSS Animations, aula 01: bibliotecas JS de animação no mini curso
- [[wiki/sources/frontpush-bibliotecas-js-vs-css-puro-otimizacao-vs-facilidade]]: FrontPUSH, mini curso de CSS Animations, aula 04: JS manda no CSS; o que só JS faz
- [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]]: FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 01: JS manipula o SVG inline
- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: JavaScript Ninja, aula 01: variáveis e tipos de dados
- [[wiki/sources/javascript-ninja-operadores-aritmeticos]]: JavaScript Ninja, aula 02: operadores aritméticos
- [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]]: JavaScript Ninja, aula 03: igualdade e relacionais
- [[wiki/sources/javascript-ninja-funcoes]]: JavaScript Ninja, aula 04: funções
- [[wiki/sources/javascript-ninja-operadores-logicos]]: JavaScript Ninja, semana 2, vídeo 01: operadores lógicos
- [[wiki/sources/javascript-ninja-operadores-unarios]]: JavaScript Ninja, semana 2, vídeo 02: operadores unários
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: estrutura léxica
- [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]]: JavaScript Ninja, semana 2, vídeo 04: instruções condicionais
- [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]]: JavaScript Ninja, semana 3, vídeo 01: tipos de dados e objetos
- [[wiki/sources/javascript-ninja-metodos-de-objeto]]: JavaScript Ninja, semana 3, vídeo 02: métodos de objeto
- [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]]: JavaScript Ninja, semana 3, vídeo 03: propriedade × método; desafio 3
- [[wiki/sources/javascript-ninja-truthy-e-falsy]]: JavaScript Ninja, semana 4, vídeo 01: truthy e falsy
- [[wiki/sources/javascript-ninja-condicional-ternario]]: JavaScript Ninja, semana 4, vídeo 02: operador ternário
- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: JavaScript Ninja, semana 4, vídeo 03: escopo e global implícita
- [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 01: função retornando array e objeto
- [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 02: array e objeto como argumento de função
- [[wiki/sources/javascript-ninja-operador-virgula-e-switch]]: JavaScript Ninja, semana 6, vídeo 01: operador vírgula e switch
- [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]]: JavaScript Ninja, semana 6, vídeo 02: while
- [[wiki/sources/javascript-ninja-operador-modulo]]: JavaScript Ninja, semana 7, vídeo 01: operador %
- [[wiki/sources/javascript-ninja-arrays-propriedade-length]]: JavaScript Ninja, semana 7, vídeo 02: array.length
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: push e for
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: Function.name
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: JavaScript Ninja, semana 8, vídeo 02: funções de primeira classe e estilo funcional
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: retorno de funções, closure e currying
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: função como parâmetro
- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: JavaScript Ninja, semana 9, vídeo 01: escopo de funções e hoisting
- [[wiki/sources/javascript-ninja-hoisting]]: JavaScript Ninja, semana 9, vídeo 02: hoisting
- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: IIFE
- [[wiki/sources/javascript-ninja-wrapper-objects]]: JavaScript Ninja, semana 10, vídeo 01: wrapper objects
- [[wiki/sources/javascript-ninja-typeof]]: JavaScript Ninja, semana 10, vídeo 02: typeof
- [[wiki/sources/javascript-ninja-lacos-loops]]: JavaScript Ninja, semana 11, vídeo 01: laços
- [[wiki/sources/javascript-ninja-saltos]]: JavaScript Ninja, semana 11, vídeo 02: saltos
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: criação de objetos
- [[wiki/sources/javascript-ninja-object-create]]: JavaScript Ninja, semana 12, vídeo 02: Object.create
- [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]]: JavaScript Ninja, semana 12, vídeo 03: métodos de objeto e JSON
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: join, reverse e sort
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: toString, concat, unshift e shift
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice e splice
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: forEach, every e some
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: map e filter
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce e reduceRight
- [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]]: JavaScript Ninja, semana 14, vídeo 02: indexOf, lastIndexOf e isArray
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: JS no browser
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: o objeto this
- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: objeto arguments
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: with e this undefined
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: JavaScript Ninja, semana 16, vídeo 03: delete, objetos e funções
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: objeto String
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: JavaScript Ninja, semana 16, vídeo 05: objeto String, parte 2
- [[wiki/sources/javascript-ninja-regex-parte-1]]: JavaScript Ninja, semana 17, vídeo 01: regex parte 1
- [[wiki/sources/javascript-ninja-regex-parte-2]]: JavaScript Ninja, semana 17, vídeo 02: regex parte 2
- [[wiki/sources/javascript-ninja-regex-parte-3]]: JavaScript Ninja, semana 17, vídeo 03: regex parte 3
- [[wiki/sources/javascript-ninja-continuacao-de-regex]]: JavaScript Ninja, semana 18, vídeo 01: continuação de regex
- [[wiki/sources/javascript-ninja-regex-negacao]]: JavaScript Ninja, semana 18, vídeo 02: regex, negação
- [[wiki/sources/javascript-ninja-regex-repetidores]]: JavaScript Ninja, semana 18, vídeo 03: regex, repetidores
- [[wiki/sources/javascript-ninja-outros-simbolos-regex]]: JavaScript Ninja, semana 19, vídeo 01: outros símbolos da regex
- [[wiki/sources/javascript-ninja-metodos-de-string-com-regex]]: JavaScript Ninja, semana 19, vídeo 02: métodos de string com regex
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: o objeto RegExp
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: window, alert, with, prompt e if sem chaves
- [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]]: JavaScript Ninja, semana 20, vídeo 02: confirm, DOM e HTMLCollection
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: querySelector/querySelectorAll e coleções vivas
- [[wiki/sources/javascript-ninja-js-no-browser-formularios-e-eventos]]: JavaScript Ninja, semana 20, vídeo 04: value, getter/setter, addEventListener e preventDefault
- [[wiki/sources/javascript-ninja-sync-vs-async]]: JavaScript Ninja, semana 21, vídeo 01: síncrono × assíncrono, thread única e event loop no navegador
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: timers do ambiente (setTimeout, setInterval) e reagendamento recursivo
- [[wiki/sources/javascript-ninja-settimeout-vs-setinterval]]: JavaScript Ninja, semana 21, vídeo 03: setTimeout recursivo × setInterval e cancelamento pelo id
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-1]]: JavaScript Ninja, semana 22, vídeo 01: funções como objetos (length, name, toString, call)
- [[wiki/sources/javascript-ninja-propriedades-e-metodos-de-funcoes-parte-2]]: JavaScript Ninja, semana 22, vídeo 02: call e apply
- [[wiki/sources/javascript-ninja-prototype]]: JavaScript Ninja, semana 22, vídeo 03: herança por prototype em construtores
- [[wiki/sources/javascript-ninja-array-like-e-editorconfig]]: JavaScript Ninja, semana 22, vídeo 04: array-like e métodos genéricos de Array.prototype
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: depurador do navegador, Call Stack e Scope
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: reduce acompanhado no depurador
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: step into/out e a instrução debugger
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: console.time e console.table
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: void e javascript: URLs
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: useCapture
- [[wiki/sources/javascript-ninja-mais-eventos-por-elemento]]: JavaScript Ninja, semana 25, vídeo 03: removeEventListener e eventos de formulário
- [[wiki/sources/javascript-ninja-dom-o-que-e-e-como-percorrer-a-arvore]]: JavaScript Ninja, semana 26, vídeo 01: o que é DOM; parentNode, childNodes, first/lastChild, siblings
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: nodeType, nodeValue, nodeName; Can I Use
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: children, propriedades só de elementos, childElementCount, hasAttribute(s)
- [[wiki/sources/javascript-ninja-dom-metodos-parte-1]]: JavaScript Ninja, semana 26, vídeo 04: appendChild, insertBefore, cloneNode, hasChildNodes
- [[wiki/sources/javascript-ninja-dom-metodos-parte-2]]: JavaScript Ninja, semana 26, vídeo 05: removeChild, replaceChild, createTextNode, createElement
- [[wiki/sources/javascript-ninja-dom-atributos]]: JavaScript Ninja, semana 26, vídeo 06: className, getAttribute, setAttribute, parseFloat/parseInt
- [[wiki/sources/javascript-ninja-eventos-domcontentloaded-e-load]]: JavaScript Ninja, semana 27, vídeo 01: DOMContentLoaded e load
- [[wiki/sources/javascript-ninja-tecnicas-ninja-copiar-arrays-e-tipo-real]]: JavaScript Ninja, semana 27, vídeo 02: copiar arrays; toString.call
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-ajax-parte-3-responsetext-json-e-responsexml]]: JavaScript Ninja, semana 28, vídeo 03: isRequestOk, responseText com JSON.parse e responseXML
- [[wiki/sources/javascript-ninja-ajax-parte-4-tratamento-de-erros-throw-e-try-catch]]: JavaScript Ninja, semana 28, vídeo 04: SyntaxError do JSON.parse, throw e try/catch
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: module pattern
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: revealing module pattern e closure
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: closure e manipulação de CSS
- [[wiki/sources/javascript-ninja-innerhtml]]: JavaScript Ninja, semana 31, vídeo 01: innerHTML
- [[wiki/sources/javascript-ninja-innerhtml-problemas-de-seguranca]]: JavaScript Ninja, semana 31, vídeo 02: innerHTML e XSS
- [[wiki/sources/javascript-ninja-insertadjacenthtml]]: JavaScript Ninja, semana 31, vídeo 03: insertAdjacentHTML
- [[wiki/sources/javascript-ninja-objeto-date-propriedades-e-metodos]]: JavaScript Ninja, semana 31, vídeo 05: objeto Date
- [[wiki/sources/javascript-ninja-objeto-math]]: JavaScript Ninja, semana 31, vídeo 06: objeto Math
- [[wiki/sources/javascript-ninja-ajax-revisao-e-introducao-a-api-rest]]: JavaScript Ninja, semana 32, vídeo 01: revisão do XHR e introdução a API REST
- [[wiki/sources/javascript-ninja-api-rest-com-express]]: JavaScript Ninja, semana 32, vídeo 02: API REST com Express e app.get
- [[wiki/sources/javascript-ninja-api-rest-cors-e-parametros-de-rota]]: JavaScript Ninja, semana 32, vídeo 03: cors(), req.params e status 404
- [[wiki/sources/javascript-ninja-ajax-sincrono-abort-e-post]]: JavaScript Ninja, semana 32, vídeo 04: XHR síncrono, abort e POST
- [[wiki/sources/javascript-ninja-ajax-post-na-pratica-e-body-parser]]: JavaScript Ninja, semana 32, vídeo 05: app.post, body-parser, some e filter
- [[wiki/sources/javascript-ninja-ajax-post-cadastro-em-memoria]]: JavaScript Ninja, semana 32, vídeo 06: cadastro em memória; desafio 32
- [[wiki/sources/javascript-ninja-red-green-blue]]: JavaScript Ninja, semana 33, vídeo 03: baby steps (return 10), testes de erro com return new Error
- [[wiki/sources/javascript-ninja-escrevendo-mais-testes]]: JavaScript Ninja, semana 33, vídeo 04: isNumber com toString.call, refactor, testes como documentação
- [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]]: JavaScript Ninja, aula bônus, vídeo 01: ES3 → ES5 → ES6; recursos depreciados
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: JavaScript multiparadigma

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

O módulo 02 de [[wiki/entities/react-the-complete-guide]] revisa o JS moderno usado em React (let/const, arrow, módulos, classes, spread/rest, desestruturação, referência, métodos de array): "ainda é JavaScript, só usando alguns recursos mais modernos" ([[wiki/sources/react-the-complete-guide-modulo-02-01-introducao]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-01-introducao]]

## No Curso Java COMPLETO (Nelio Alves)

Classificada como interpretada, com PHP e Python ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]). Nos motores atuais, o V8 interpreta bytecode e compila JIT, o que a põe mais perto da abordagem híbrida ([[wiki/concepts/modelos-de-execucao]], [[wiki/concepts/compilador]]).

### Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-03-linguagem-de-programacao-lexica-sintatica]]
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]
- [[wiki/sources/curso-java-completo-cap-02-slides-conceitos-de-programacao]]
