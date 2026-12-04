---
type: source
title: "Source maps e o uso correto do ternário (JavaScript Ninja, aula bônus, vídeo 04)"
aliases: ["JS Ninja source maps", "04 - Sourcemaps (aula bônus)", "JS Ninja uso correto do ternário"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, source-map, minificacao, uglifyjs, debugging, devtools, operador-ternario, expressoes, ie8, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-sourcemaps-e-uso-correto-do-ternario.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# Source maps e o uso correto do ternário (JavaScript Ninja, aula bônus, vídeo 04)

## TL;DR

Quarto vídeo da aula bônus do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Dois assuntos: [[wiki/concepts/source-map|source maps]] e quando usar o [[wiki/concepts/operador-ternario-javascript|ternário]].

- **Source map:** recurso dos browsers modernos (Firefox, Chrome) que mapeia o código minificado de volta ao original, inclusive os nomes que o mangle trocou. "Ninguém" desiste do mangle por causa do debug: o source map resolve.
- **Como gerar:** o mesmo comando do [[wiki/entities/uglifyjs|UglifyJS]] com `--source-map` e o nome do arquivo. Sai um JSON com o arquivo de origem, os nomes e "uma sequência de valores [...] que o browser entende".
- **No browser:** o erro aponta para `main.js`, não para o `.min.js`; o DevTools avisa que detectou o source map e mostra o código com os nomes originais, e o breakpoint para no lugar certo ([[wiki/entities/chrome-devtools]], [[wiki/concepts/breakpoint-de-depuracao]]). Não precisa ir para produção: um servidor de teste basta.
- **Economia:** `main.js` 163 → 135 bytes; um arquivo maior, 5,4 K → 2,89 K, "praticamente pela metade".
- **Doc do UglifyJS:** muitos parâmetros; o `--screw-ie8` corta compatibilidade com IE8 e encolhe mais.
- **Ternário:** "não é `if`". É expressão, devolve um valor. Usos corretos: atribuir a uma variável, retornar de uma função, passar como argumento (`console.log(num === 1 ? ... : ...)`). Errado: usá-lo solto, como um `if` com `console.log` em cada ramo ([[wiki/concepts/expressao-javascript]]).

## Key Claims

- "Você já imaginou se tivesse uma forma de você mandar um código [...] minificado pro teu usuário [...] você conseguindo debugar ele de forma fácil? [...] Se chama source maps."
- "Não faz sentido não utilizar o mangle."
- "Você não precisa colocar em produção isso. Você pode colocar no servidor de teste."
- "Nesse map, ele disse pro browser quais são as variáveis que ele modificou."
- "A ideia do source map é facilitar o debug desse código."
- "Ternário não é isso [`if`]. Ele funciona de forma parecida com isso, mas não é."
- "Ele é uma expressão [...] ele não é uma estrutura condicional. Ele retorna um valor para você."
- "São as duas únicas formas que você deve utilizar o ternário: quando você atribui [a] uma variável [...] ou quando você usa, retorna ela como o valor de uma função."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-platform-2026.md` (source maps explícitos no build) e `references/nodejs-diagnostics.md`. Gerado com `uglify-js@3.19.3` no scratchpad.

1. **A CLI do v3 é outra:** `uglifyjs main.js -c -m --source-map "url='main.min.js.map'" -o main.min.js` gera o `.map` e acrescenta ao `.min.js` o comentário `//# sourceMappingURL=main.min.js.map`, que é como o browser acha o mapa. O JSON tem `version: 3`, `sources`, `names` e `mappings` (conferido).
2. **A "sequência de valores" é o campo `mappings`:** posições codificadas em Base64 VLQ, relativas umas às outras, para o mapa ficar pequeno `[external]`.
3. **Source map virou padrão:** ECMA-426, aprovado em dezembro de 2024; antes era um documento informal do Google e da Mozilla `[external]`. Safari também lê.
4. **Produção tem meio-termo:** gerar o mapa e não publicá-lo (*hidden source map*), enviando-o só ao rastreador de erros (Sentry e parecidos) para os stack traces de produção virem com nomes originais `[external]`. O Node também usa source maps nos stack traces com `--enable-source-maps`.
5. **`--screw-ie8` não existe mais:** no v3 dá `ERROR: invalid option --screw-ie8` (conferido). O IE8 deixou de ser o padrão; quem ainda precisa liga `--ie8`.
6. **"Duas formas" são três** na própria aula: atribuição, retorno e argumento, todos o mesmo princípio (o valor é usado). O ternário solto com efeito colateral é legal na linguagem; o ESLint o pega com `no-unused-expressions` `[external]`.
7. **"Funciona parecido com uma função"** é só analogia: é um operador, e só um dos ramos é avaliado ([[wiki/concepts/operador-ternario-javascript]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/uglifyjs]]: gera o source map.
- [[wiki/entities/chrome-devtools]]: lê o source map.

## Concepts

- [[wiki/concepts/source-map]]
- [[wiki/concepts/minificacao-de-codigo]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/breakpoint-de-depuracao]]
- [[wiki/concepts/operador-ternario-javascript]]
- [[wiki/concepts/expressao-javascript]]

## Open Questions

- **"source maps"** ("6 metros"), **"feature dos browsers"** ("má feitio dos brasões"), **"`--source-map`"** ("seu traço no Mac", "Tracy Tracy Tracy MAC"): correções por contexto.
- **"que é um Mac Mini, que basicamente é um mapa do tamanho de uma fonte"**: literal; parece a tradução de *source map* como "mapa da fonte".
- **"só vai carregar esse time pra fingir depois"**, **"Eu me importo"**, **"uma variável chamada Amor"**, **"no teu código genético"**: literais.
- **"me impondo sobre esse ponto Mac"**, **"Você deu um Quiet aqui"** (provavelmente `cat`), **"ele é basicamente um JSON"** ("um gay só"): o JSON por contexto; o resto literal.
- **"vai uma escala de Mercalli modificada"**, **"Ele Mac mini fica pra você"**, **"vai fazer um guri filho ter o código do Uglify [...] um guri faltar do teu código"**, **"o valor de NAND"**: literais.
- **"você pegou o grande aqui para baixar, baixar o Grande"**, **"Um exemplo é saliva [...] uma mídia Jacques, que ele sabe que eu criei"**, **"cinco pontos era quadro"**, **"no S do Series"**: literais; o arquivo do exemplo de 5,4 K não é identificável (jQuery é bem maior).
- **"`--screw-ie8`"** ("seus mestres Bush excluiu 8") e **"IE8"** ("iOS 8"): reconstruídos pela flag da doc do UglifyJS 2.
- **"na página do evento"**: literal.
- **O exemplo do ternário** ("final igual um superior e 4 iguais em número igual", "o numeral", "no buraquinho melhores", "o número é o start up", "assina um `console.log`, logo não sinal", "o telhado", "Killzone", "essa historinha com o numeral"): literal; o código é `var num = 1; if (num === 1) ... else ...` e o ternário equivalente.
- **"É um abraço entre elas"**: literal.

## Raw quotes

- "Ternário não é isso. Ele funciona de forma parecida com isso, mas não é."
- "A ideia dele é sempre retornar um valor para você."
