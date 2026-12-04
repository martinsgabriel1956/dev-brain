---
type: concept
title: "Linter"
aliases: ["linters", "lint", "linting", "análise estática de estilo", "code style checker", "JSCS", "JSHint", "JSLint"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 2
tags: [javascript, linter, eslint, estilo-de-codigo, qualidade-de-codigo, tooling]
skill: lang-dynamic
status: stub
---

# Linter

Ferramenta que lê o código sem executá-lo e aponta erros prováveis (variável não usada, comparação suspeita) e desvios de estilo (aspas, espaços, ponto e vírgula), a partir de regras configuradas no projeto. Formatador (Prettier) é parente próximo: em vez de avisar, reescreve.

## No JavaScript Ninja

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] parte de que espaço antes de parêntese ou no `=` é "irrelevante [pro] JavaScript" (o minificador tira tudo), logo é estilo, e estilo se fixa com ferramenta: JSCS (avisa "deveria ter um espaço entre o `if` e os parênteses"), JSHint e [[wiki/entities/eslint|ESLint]], ou o [[wiki/entities/standard-js|Standard JS]], que vem com regras prontas e não negociáveis. "Se você quer realmente manter a qualidade do código, você deve utilizar, sim, essas ferramentas."

## Hoje

- JSCS se fundiu ao ESLint em 2016 (o npm marca o pacote como depreciado, conferido em 2026-12-04). JSHint segue publicado; ESLint é o padrão (10.16).
- Divisão comum: Prettier formata, ESLint aponta problemas. Alternativas numa ferramenta só: Biome; oxlint como linter rápido ao lado do ESLint (skill lang-dynamic, `references/nap-tooling.md`, `references/nodejs-tooling-runtime.md`).
- O [[wiki/concepts/editorconfig]] cobre só o básico do editor (indentação, fim de linha) e convive com o linter.

## Key sources

- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: JSCS, JSHint, ESLint, Standard e semistandard

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

Linting como recurso "não estritamente necessário, mas legal" de um fluxo de build: "uma ferramenta que te avisa se você está escrevendo código subótimo" ([[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]). O aviso de mutação direta do state na aula 15 provavelmente vem do ESLint do CRA.

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-02-o-fluxo-de-build]]
