---
type: entity
title: "Istanbul"
aliases: ["istanbul", "Istanbul.js", "istanbul cover", "nyc"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [javascript, nodejs, testes, cobertura, code-coverage, ferramenta, descontinuado]
skill: tech-mentor-testing
status: stub
---

# Istanbul

Ferramenta de [[wiki/concepts/cobertura-de-codigo|cobertura de código]] para JavaScript. A CLI original (`istanbul cover`) está descontinuada: `npm view istanbul deprecated` responde "This module is no longer maintained, try this instead: npm i nyc" (conferido em 2026-12-03). O **nyc** é a CLI atual do projeto Istanbul; o **c8** faz o mesmo com a cobertura nativa do V8 `[external]`.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]] (semana 33, vídeo 06), [[wiki/entities/fernando-daciuk|Fernando Daciuk]] instala com `npm install -g istanbul` e roda `istanbul cover node_modules/.bin/_mocha` (o [[wiki/entities/mocha|Mocha]] local, porque o comando `mocha` antigo abria um processo filho que o Istanbul não instrumentava `[external]`). O resultado: resumo de statements, branches, functions e lines no terminal e relatório HTML na pasta `coverage`.

Hoje o equivalente é `nyc mocha` ou `c8 mocha`; o `_mocha` não existe mais no Mocha 12.

## Key sources

- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: `istanbul cover _mocha`, as quatro métricas e o relatório HTML
