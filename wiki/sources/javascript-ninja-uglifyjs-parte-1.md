---
type: source
title: "UglifyJS, parte 1 (JavaScript Ninja, aula bônus, vídeo 02)"
aliases: ["JS Ninja UglifyJS parte 1", "02 - Uglify.js - parte 1 (aula bônus)", "JS Ninja minificação"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, minificacao, uglifyjs, terser, compress, iife, operador-unario, npm, instalacao-global, http-server, editorconfig, devtools, performance, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-uglifyjs-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# UglifyJS, parte 1 (JavaScript Ninja, aula bônus, vídeo 02)

## TL;DR

Segundo vídeo da aula bônus do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Instala o [[wiki/entities/uglifyjs|UglifyJS]] e minifica uma IIFE de exemplo em dois passos ([[wiki/concepts/minificacao-de-codigo]]).

- **Instalação:** pelo npm, global (`sudo npm install -g uglify-js`, porque o npm dele não tem permissão para instalar global sem `sudo`) ou local, com npm scripts. Versão usada: 2.6.2 ([[wiki/concepts/instalacao-global-vs-local]]).
- **Projeto:** um `.editorconfig` ("sempre utilize", [[wiki/concepts/editorconfig]]), um `main.js` com uma IIFE que chama `init()` e faz `console.log('hey')`, e um `index.html` com o script no fim do body, servido com `http-server` na porta 9001. Na aba Sources do DevTools aparecem os arquivos carregados ([[wiki/entities/chrome-devtools]]).
- **Passo 1, só `uglifyjs main.js`:** tira espaços e quebras de linha e imprime no terminal. Para gravar: `--output` e o arquivo depois de `--`, gerando `main.min.js`. 99 → 71 bytes; o HTML passa a carregar o `.min.js`.
- **Passo 2, `--compress`:** 71 → 70 bytes. O byte ganho: `(function(){...})()` virou `!function(){...}()`. Os parênteses só servem para transformar a declaração em expressão, e o `!` faz o mesmo com um caractere ([[wiki/concepts/iife]], [[wiki/concepts/expressao-javascript]]).
- **Por que vale:** "um arquivo, por exemplo, de 100 K [...] se consegue deixar ele com 20 K".
- O vídeo seguinte encolhe mais (o mangle).

## Key Claims

- "Basicamente, [a] gente vai usar uma biblioteca chamada de UglifyJS, que você pode encontrar no npm."
- "Ou você pode instalá-lo de forma local para usar um npm script [...] mais pra facilitar, a gente vai lá globalmente."
- "Quando eu fiz a instalação do npm, eu não coloquei permissão para o meu usuário poder instalar pacote globalmente. Então eu preciso utilizar o `sudo`."
- "Ele simplesmente enfeou o nosso código. Ele removeu os espaços em branco."
- "Quando você passa parâmetros aqui pro UglifyJS, você precisa passar dois tracinhas aqui antes de passar o nome do arquivo."
- "Uma função literal eu não consigo executá-la diretamente. Eu preciso transformar alguma expressão [...] Eu posso colocá-la entre parênteses."
- "A exclamação [...] transforma também [em] uma expressão [...] ele removeu dois parênteses e colocou uma exclamação."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/typescript-config-build.md` (o tsup não minifica bibliotecas; "consumers fazem isso") e `references/nap-tooling.md` (ferramentas de build atuais). Reproduzi a aula no scratchpad com Node 22.23, `uglify-js@3.19.3` e `terser@5.51.4`, numa IIFE equivalente (125 bytes).

1. **UglifyJS 3 mudou a CLI e a saída.** Sem flags, `uglifyjs main.js` faz o mesmo que na aula (125 → 93 bytes). Mas `-c` agora trata a entrada como **módulo ES** por padrão: saiu `(win=>{console.log(win,"hey")})(window);`, com arrow function, sem o `'use strict'` (módulo já é estrito), com a variável não usada removida e o `init` embutido. Com `--no-module` volta o `!function(win){...}(window)` da aula (conferido).
2. **O `--` não é exigência da v3:** `uglifyjs main.js -c -m -o main.min.js` funciona com o arquivo antes das opções (conferido).
3. **O `!` é operador unário,** como a própria aula corrige em seguida ("operador unário de uma IIFE"); a primeira menção diz "binário" ([[wiki/sources/javascript-ninja-operadores-unarios]]). O valor da expressão vira `true`/`false` e é descartado, por isso só serve quando o retorno da IIFE não interessa.
4. **Quem minifica hoje é o bundler.** Terser (fork do UglifyJS com suporte a ES2015+; `npx terser main.js -c -m` deu `!function(o){"use strict";console.log(o,"hey")}(window);`), esbuild ou SWC, chamados pelo Vite, webpack ou Rspack no build de produção ([[wiki/concepts/bundler]]) `[external]`.
5. **Menor não roda mais rápido.** O ganho está no download e no parse. Na rede, compressão gzip/Brotli pesa tanto quanto a minificação, e as duas se somam `[external]`.
6. **`sudo npm install -g` é desaconselhado:** a doc do npm recomenda um gerenciador de versões (nvm, mise) ou mudar o prefixo global; e o caminho recomendado é o que a aula pulou, dependência local com npm script ou `npx` ([[wiki/concepts/instalacao-global-vs-local]]) `[external]`.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/uglifyjs]]: o minificador.
- [[wiki/entities/chrome-devtools]]: aba Sources.
- [[wiki/entities/nodejs]]: npm e `http-server`.

## Concepts

- [[wiki/concepts/minificacao-de-codigo]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/expressao-javascript]]
- [[wiki/concepts/instalacao-global-vs-local]]
- [[wiki/concepts/editorconfig]]
- [[wiki/concepts/bundler]]

## Open Questions

- **"como é que você encerra o seu código com o Benfica, ele está ali, FAI Intel Core com"**: literal ("pódio" → código corrigido por contexto).
- **"Você vai, ele teme que npm até que ponto com"**: provavelmente o site npmjs.com; reconstruído só em parte.
- **"`npm install -g uglify-js`"** ("Venice to be fale é esse mesmo jeito"; depois "o sub ele me Install menos jeito de fazer Tracy"): reconstruído pelo comando da doc.
- **"`uglifyjs -V`"** ("Que são menos V"), **"`npm install -g http-server`"** ("ele é um pai ou menos Game Symbol HTTP certo") e **"`ls -la`"** ("merece menos. Aliás"): reconstruídos pelo contexto.
- **"com relação a ele pelo de Estado [...] a gente pode fazer um Renault, vai fazer um mouse específico"**, **"vários fosse Jain em português"**: literais.
- **"no curso, de crime aqui"** (provavelmente IIFE), **"E uso e uso isso"** (provavelmente `'use strict'`): literais.
- **"menu dos meus olhos"** (provavelmente `--output`), **"um ponto no iPod.js"**, **"uma importante fonte.js"**, **"o meu tio me ineficazes"**, **"na nossa meninice"**, **"o meio me incomodo.js"**: literais.
- **"Só que ele sai daqui dois dos dois Brasis. Você pode passar pra cima entrassem no compress"**: literal; a flag é `--compress` (`-c`).
- **"ganhar mais um bit"**: dito assim; é um byte.

## Raw quotes

- "Ele simplesmente enfeou o nosso código."
- "Ele removeu dois parênteses e colocou uma exclamação."
