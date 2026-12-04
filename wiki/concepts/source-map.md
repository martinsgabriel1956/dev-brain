---
type: concept
title: "Source map"
aliases: ["source maps", "sourcemap", "sourcemaps", "mapa de código-fonte", "sourceMappingURL", ".map", "ECMA-426"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 4
tags: [javascript, source-map, debugging, minificacao, devtools, build]
skill: lang-dynamic
status: stub
---

# Source map

Arquivo JSON que liga cada posição do código gerado (minificado, transpilado, empacotado) à posição correspondente no fonte original, com os nomes originais. O DevTools usa o mapa para mostrar o fonte, parar breakpoints no lugar certo e dar stack traces legíveis, enquanto o browser executa o arquivo minificado.

## Formato

Gerado com `uglify-js@3.19.3` (conferido em 2026-12-04): o `.min.js` ganha no fim `//# sourceMappingURL=main.min.js.map`, e o `.map` traz `version: 3`, `sources`, `names` e `mappings`. O `mappings` é a "sequência de valores [...] que o browser entende" da aula: posições relativas codificadas em Base64 VLQ `[external]`. Desde dezembro de 2024 o formato é padrão Ecma, ECMA-426 `[external]`.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] gera o mapa com `--source-map` no [[wiki/entities/uglifyjs|UglifyJS]]: o erro passa a apontar para `main.js`, o [[wiki/entities/chrome-devtools|DevTools]] avisa que detectou o mapa e mostra os nomes que o mangle trocou. É a resposta ao problema levantado em [[wiki/sources/javascript-ninja-uglifyjs-parte-2]] ([[wiki/concepts/minificacao-de-codigo]], [[wiki/concepts/debugging]]).

## Produção

A aula diz que o mapa não precisa ir para produção, "no servidor de teste" basta. Há meio-termo: gerar o mapa sem publicá-lo e enviá-lo só ao rastreador de erros, para os stack traces de produção virem com nomes originais `[external]`. No Node, `--enable-source-maps` aplica o mapa aos stack traces; a skill lang-dynamic (`references/nodejs-platform-2026.md`) prefere JS compilado com source maps explícitos na imagem de produção.

## Key sources

- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: `--source-map`, o JSON e o DevTools
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: o problema de debugar código minificado

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]], os source maps gerados pelo build do [[wiki/entities/create-react-app]] ("arquivos de tradução") mostram a pasta `src` original na aba Sources sob `localhost`, e o breakpoint para no código como foi escrito, embora o navegador rode o bundle otimizado. Recapitulado em [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]. Mesmo papel do `--source-map` do UglifyJS no JavaScript Ninja, sem configuração. A skill recomenda `sourcemap: 'hidden'` + envio ao Sentry em produção `[skill: tech-mentor-frontend]` (`frontend-devtools.md`).

### Key sources (adição 2026-12-04, módulo 06)

- [[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]
- [[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]
