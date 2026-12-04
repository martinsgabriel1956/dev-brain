---
type: concept
title: "Minificação de código (minify, uglify)"
aliases: ["minificação", "minify", "minification", "uglify", "uglificar", "código minificado", ".min.js", "mangle", "compress", "dead code elimination"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [javascript, minificacao, uglifyjs, terser, build, bundler, performance, mangle, compress]
skill: lang-dynamic
status: stub
---

# Minificação de código

Transformar o código-fonte numa versão equivalente e menor para entregar ao usuário: o browser baixa e analisa menos bytes. O fonte legível continua sendo o que se edita; o `.min.js` é artefato de build. Em [[wiki/sources/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados]], *uglify* "significa feio": é "enfear o código", tirar o que a máquina não precisa ler.

## As três camadas

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-1]] e [[wiki/sources/javascript-ninja-uglifyjs-parte-2]], com o [[wiki/entities/uglifyjs|UglifyJS]], uma IIFE de 99 bytes desce em degraus:

1. **Espaços e quebras de linha** (99 → 71).
2. **Compress:** reescreve por equivalência. `(function(){})()` vira `!function(){}()` (um byte a menos, [[wiki/concepts/iife]]); variável não usada é descartada (eliminação de código morto); declarações mudam de ordem (→ 70).
3. **Mangle:** renomeia nomes **locais** para uma letra (→ 65, e 64 com os dois juntos). Global fica como está, porque o minificador "não sabe se foi você que criou"; passar `window` como parâmetro da IIFE deixa o nome renomeável ([[wiki/concepts/poluicao-do-escopo-global]]).

## O custo: debug

Código de uma linha com nomes de uma letra é ruim de debugar; o *pretty print* do DevTools reformata mas não devolve os nomes. A solução é o [[wiki/concepts/source-map]] ([[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]).

## Hoje

- Minificação é etapa do build de produção, feita pelo [[wiki/concepts/bundler]] (Vite, webpack, Rspack) com Terser, esbuild ou SWC `[external]`. Bibliotecas publicadas normalmente não se minificam: quem consome minifica (skill lang-dynamic, `references/typescript-config-build.md`).
- O UglifyJS 3 trata a entrada como módulo ES por padrão e chega a converter a IIFE em arrow function; `--no-module` volta ao comportamento antigo (conferido em 2026-12-04, [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]).
- Minificar não acelera a execução; reduz transferência e parse. Na rede, gzip/Brotli entram por cima `[external]`.

## Key sources

- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: espaços e compress; `!function`
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: mangle, globais e código morto
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: source map como contrapartida
