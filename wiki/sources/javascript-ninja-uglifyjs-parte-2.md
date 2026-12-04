---
type: source
title: "UglifyJS, parte 2 (JavaScript Ninja, aula bônus, vídeo 03)"
aliases: ["JS Ninja UglifyJS parte 2", "03 - Uglify.js - parte 2 (aula bônus)", "JS Ninja mangle"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, minificacao, uglifyjs, mangle, compress, dead-code-elimination, escopo-global, iife, window, debugging, pretty-print, devtools, performance, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-uglifyjs-parte-2.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# UglifyJS, parte 2 (JavaScript Ninja, aula bônus, vídeo 03)

## TL;DR

Terceiro vídeo da aula bônus do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Continua o [[wiki/entities/uglifyjs|UglifyJS]]: renomear variáveis, por que globais não encolhem, código morto e o problema de debugar código minificado ([[wiki/concepts/minificacao-de-codigo]]).

- **Mangle:** o nome de uma função local (`init`) pode ser qualquer coisa, desde que declaração e chamada batam; o mangle troca por uma letra. Mangle e compress juntos: 99 → 70 → 65 → 64 bytes.
- **Por que minificar:** usuário em 3G/4G, com franquia de dados; arquivo menor "vai baixar mais rápido". Você mantém o fonte indentado e gera o *bundle* minificado no fim.
- **Global não é renomeada:** `window` usado direto fica `window`, porque o minificador "não sabe se foi você que criou ou se ela é global". Passado à IIFE como parâmetro (`win`), vira `n`. É o mesmo padrão de [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], agora com um segundo motivo ([[wiki/concepts/poluicao-do-escopo-global]]).
- **Código morto:** a variável `var a = 1` que ninguém usa some com o compress, que avisa no terminal. Usada num `console.log`, fica, e o compress muda a ordem das declarações.
- **O problema:** um erro (`desconhecido is not defined`) aponta para a "linha 1" de um arquivo de uma linha só. O *pretty print* do DevTools reformata, mas os nomes continuam trocados ([[wiki/concepts/debugging]], [[wiki/entities/chrome-devtools]]). A resposta, no vídeo seguinte, é o [[wiki/concepts/source-map|source map]].

## Key Claims

- "Ela podia ser lá, lá, podia ser chinelo, podia ser batata frita [...] eu só preciso que ela tem o mesmo nome quando foi criada e quando ela for executada."
- "Isso aqui não vai afetar nada no teu código."
- "Quanto mais você reduz o teu arquivo, melhor fica [...] Porque, além de executar mais rápido, ele vai baixar mais rápido esse arquivo."
- "No final do desenvolvimento, você gera esse bundle [...] minificado, uglificado."
- "Ele não pode modificar uma variável que ele não sabe se foi você que criou ou se ela é global."
- "Se você passa o global como local [...] ele sabe que ele pode modificar, desde que ele mantenha o mesmo nome."
- "Ele remove aquilo que não está sendo utilizado, inclusive variáveis não utilizarmos."
- "Como é que você vai debugar, sendo que ele vai colocar tudo numa linha só?"

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-diagnostics.md` (diagnóstico de erro em produção) e `references/nap-tooling.md` (minificação dentro do build). Conferido com `uglify-js@3.19.3` no scratchpad.

1. **O aviso de variável descartada existe, mas virou opt-in:** com `--warn`, o v3 imprime `WARN: Dropping unused variable a [main.js:4,6]` (conferido). Sem a flag, descarta calado.
2. **Mangle só mexe no que é local.** Globais, propriedades de objeto e nomes exportados ficam, porque outro arquivo pode depender deles. Renomear propriedades existe (`--mangle-props`), mas quebra quem acessa por string `[external]`.
3. **"A variável local funciona muito mais rápido"** (lembrado da semana 20) era argumento da era ES5; nos motores atuais a diferença de lookup é desprezível. O ganho que sobra é o de tamanho, que este vídeo mostra `[external]`.
4. **"Executa mais rápido porque o arquivo está menor"** mistura download e execução: o código minificado roda igual; o que encolhe é a transferência e o parse ([[wiki/concepts/minificacao-de-codigo]]).
5. **Os números da aula batem com a reprodução na ordem, não no valor:** aqui, 125 bytes → 61 com `-c --no-module` → 57 com `-c -m --no-module` (conferido).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/uglifyjs]]: mangle e compress.
- [[wiki/entities/chrome-devtools]]: pretty print.

## Concepts

- [[wiki/concepts/minificacao-de-codigo]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/source-map]]

## Open Questions

- **"Existe uma chamada de falha s"**: literal; o assunto é a opção mangle (`-m`).
- **"Mengo"/"Mengão"/"menu"** → mangle, **"complexo"** → compress: correções por contexto, recorrentes.
- **"o nosso bem alto Minho até JS"**, **"Desculpando no interior. No geral, discutir aqui pra ver minha foto.js"**, **"desculpou o que disse ter qualidade.js"**: literais (nomes de arquivo `.min.js` mal ouvidos).
- **"Ele estava com 60"**: dito assim; o número anterior era 70.
- **"de uma botnet, via celular"**, **"faço o boletim"**, **"no caso do neném"**: literais.
- **"Eles gera um banco, bug"** ("banco bandido"), **"Como é que eu vou ser burro esse código? Quem te viu não soube de Bangui"**, **"colocar a bola de comer"**: "bug" e "debugar" por contexto; o resto literal.
- **"Digamos que eu mais suportar essa função `init` um ídolo. Ponto igualmente, certo? Suportei que o meu metro do índice do metro do window"**, **"o Windows Phone Wine"**, **"Estou usando o wi-fi aqui como um parâmetro [...] esse wiki"**: literais; o código é a IIFE recebendo `window` como `win`.
- **"ele dá uma ordem, dizendo que ele durou pouco"**: literal; o compress avisa que descartou a variável.
- **A passagem da variável usada no `console.log`** ("essa malhado", "um outro elimina ficar", "minha variada gama", "um corte no meu imposto me", "o roxo depois da função"): literal.
- **"andou 'is not defined'"**: literal; o erro é `desconhecido is not defined`.
- **"source map"** ("esse método", "este método"): correção por contexto (o vídeo seguinte se chama "Sourcemaps").

## Raw quotes

- "Podia ser chinelo, podia ser batata frita."
- "Ele não pode modificar uma variável que ele não sabe se foi você que criou."
