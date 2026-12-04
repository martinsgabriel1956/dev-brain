---
type: entity
title: "UglifyJS"
aliases: ["uglify-js", "uglifyjs", "Uglify", "UglifyJS 2", "UglifyJS 3", "uglify-es"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [javascript, minificacao, ferramenta, npm, build]
skill: lang-dynamic
status: stub
---

# UglifyJS

Minificador de JavaScript (pacote `uglify-js`, comando `uglifyjs`): remove espaços, reescreve o código por equivalência (*compress*), renomeia nomes locais (*mangle*) e gera [[wiki/concepts/source-map|source maps]]. Versão atual 3.19.3 (npm, 2026-12-04). O fork `uglify-es` foi absorvido de volta na 3.13; o Terser é o fork mais usado pelos bundlers ([[wiki/concepts/minificacao-de-codigo]]).

## No JavaScript Ninja

Na aula bônus, [[wiki/entities/fernando-daciuk|Fernando Daciuk]] usa a versão 2.6.2, instalada global:

- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: `uglifyjs main.js`, `--output`, `--compress` (`(function(){})()` → `!function(){}()`).
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: mangle; `window` direto não é renomeado, passado como parâmetro é; variável não usada descartada.
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: `--source-map`; `--screw-ie8` na doc.

## Mudanças da v2 para a v3 (conferidas)

- `--source-map` recebe opções: `--source-map "url='main.min.js.map'"`.
- `--screw-ie8` foi removido (`invalid option`); IE8 virou opt-in com `--ie8`.
- `-c` trata a entrada como módulo ES por padrão: IIFE vira arrow e o `'use strict'` sai; `--no-module` restaura a saída antiga.
- `--warn` reativa o aviso "Dropping unused variable".

## Key sources

- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: instalação, output e compress
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: mangle e código morto
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: source map
