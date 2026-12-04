---
type: source
title: "Exports e imports (React: The Complete Guide, módulo 02, aula 04)"
aliases: ["Max React módulo 02 aula 04", "next-gen-javascript-04-exports-and-imports", "export default vs named export"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es6, esm, es-modules, import, export, export-default, named-export, curso, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-02-04-exports-e-imports.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Exports e imports (React: The Complete Guide, módulo 02, aula 04)

## TL;DR

Aula de 4,5 min, só com slide, de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]). Já dava para dividir JS em arquivos, mas a ordem dos `<script>` no HTML é que resolvia; com módulos, "os próprios arquivos JavaScript conhecem suas dependências" ([[wiki/concepts/modulos-nodejs]]).

- `person.js`: `const person = {...}; export default person`. Importa-se com qualquer nome: `import person from './person.js'` ou `import prs from ...`.
- `utility.js`: `export const clean = () => {...}` e `export const baseData = 10`, exports **nomeados**. Importa-se pelo nome exato, entre chaves: `import { clean } from ...`, ou `{ baseData, clean }` numa linha.
- **Alias:** `import { clean as c }`.
- **Tudo:** `import * as bundled from './utility.js'`, depois `bundled.baseData` e `bundled.clean`.
- O mais comum é `import { algo } from`.

Os navegadores (de 2017) não rodam isso; o próximo módulo monta um projeto que compila para "JavaScript da geração atual".

## Key Claims

- Com módulos, "dentro de um arquivo JavaScript, podemos importar conteúdo de outro arquivo, para que os próprios arquivos JavaScript conheçam suas dependências".
- "A palavra-chave default simplesmente significa que, se só importarmos algo daquele arquivo, vai ser sempre o nosso export padrão."
- "Se você tem um export nomeado, você na verdade tem que usar o nome exato definido no arquivo com a palavra-chave export."
- "Nem os navegadores mais modernos suportam todos os recursos que vamos usar neste projeto."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/babel]] (o compilador do próximo módulo, não nomeado aqui).

## Concepts

- [[wiki/concepts/modulos-nodejs]]: ES Modules × CommonJS
- [[wiki/concepts/bundler]]
- [[wiki/concepts/transpilador]]
- [[wiki/concepts/poluicao-do-escopo-global]]

## Precisões e tensões com a wiki

- **ES Modules rodam nativos desde 2017–2018.** Chrome 61, Safari 10.1, Firefox 60 e Edge 16 suportam `<script type="module">` `[external]` (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules). Na época da gravação, o suporte era parcial; hoje é universal. O motivo atual de passar por [[wiki/concepts/bundler|bundler]] é desempenho (menos requisições, tree shaking) e resolução de pacotes do npm (`import React from 'react'` não é um caminho), não falta de suporte. Confiança alta.
- **`import * as` não dá um objeto comum.** É um *module namespace object*: congelado, sem protótipo, com *live bindings* (se o módulo reatribui um export, quem importou vê o valor novo). `bundled.x = 1` falha ([[wiki/concepts/modulos-nodejs]]). `[skill: lang-dynamic]` Confiança alta.
- **Import nomeado não é desestruturação**, apesar das chaves: renomeia com `as` (não `:`), não aceita valor padrão e o vínculo é vivo. Ver [[wiki/concepts/desestruturacao-javascript]]. Confiança alta.
- **Extensão de arquivo:** no navegador e no Node em ESM, o caminho precisa ser completo (`'./utility.js'`); bundlers e `moduleResolution: "bundler"` do TypeScript aceitam sem extensão `[skill: lang-dynamic]`.
- **Um default por arquivo**, misturável com nomeados: dito no PDF do módulo ([[wiki/sources/react-the-complete-guide-modulo-02-11-encerramento]]), não na aula.
- **Default × nomeado no React de hoje:** componentes costumam ser export nomeado em bases grandes (renomear quebra o import, o editor acha referências); `React.lazy` exige default. Convenção, não regra `[skill: lang-dynamic]`.

## Open Questions

- Os arquivos do slide não aparecem escritos; o código acima segue a narração (valor de `baseData` não é dito, "guarda um número").

## Raw quotes

- "Para o JavaScript saber exatamente para o que estamos apontando, precisamos dar a ele o nome exato."

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-02-05-classes]]
