---
type: source
title: "CSS Modules (React: The Complete Guide, módulo 05, aula 10)"
aliases: ["Max React módulo 05 aula 10", "styling-10-css-modules", "npm run eject", "localIdentName"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, css-modules, webpack, create-react-app, eject, escopo, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-05-10-css-modules.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# CSS Modules (React: The Complete Guide, módulo 05, aula 10)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) prefere CSS em arquivos `.css` (JS menos inchado, melhor autocompletar) e mostra **CSS Modules**:

1. **Problema:** mover o botão para uma classe global `.Button` em `App.css` dá hover, mas qualquer `.Button` do app pega o estilo.
2. **Configuração (react-scripts 1):** `npm run eject` (pede commit se houver mudanças no Git) cria `config/` e `scripts/`. Em `webpack.config.dev.js` e `webpack.config.prod.js`, nas opções do `css-loader`: `modules: true` e `localIdentName: '[name]__[local]__[hash:base64:5]'`.
3. **Uso:** `import classes from './App.css'`. Cada classe vira propriedade do objeto com um nome único gerado (`App__Button__xxxxx`): `className={classes.App}`, `classes.red`, `classes.bold`. O antigo array vira `assignedClasses` para evitar o conflito de nome.
4. **Dinâmico:** adiciona `.Button.Red` (e `:hover` com salmon) e faz `btnClass.push(classes.Red)`, com `btnClass.join(' ')`.
5. **Variante final (anexo):** `.App button` e `.App button.Red`; `btnClass = ''` e vira `classes.Red` quando as pessoas aparecem.

## Key Claims

- "Não sou o maior fã desta mistura de CSS e JavaScript, já que ela incha um pouco os arquivos JavaScript."
- O build "transforma cada nome de classe aqui num único [...] e nos retorna um mapa destes nomes de classe únicos gerados".
- "Isto tem garantia de ser único só neste componente."
- Em react-scripts 2 ou superior há outra forma, sem ejetar (aula 11).

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]
- [[wiki/entities/create-react-app]], [[wiki/entities/webpack]], [[wiki/entities/chrome-devtools]], [[wiki/entities/styled-components]]

## Concepts

- [[wiki/concepts/css-modules]], [[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/classname-dinamico-react]], [[wiki/concepts/seletores-css]], [[wiki/concepts/hashing]], [[wiki/concepts/bundler]]

## Precisões e tensões com a wiki

- **Eject é sem volta:** a configuração passa a ser sua para manter, e o projeto perde as atualizações do `react-scripts` `[external]`. Confiança alta.
- **Configuração datada:** nas versões novas do `css-loader`, `localIdentName` fica dentro de `modules: { ... }` `[external]`. O CRA foi descontinuado em 14/02/2025 ([[wiki/entities/create-react-app]]); o Vite aceita `*.module.css` sem configuração `[skill: tech-mentor-frontend]` (`frontend-build.md`).
- **O escopo é por arquivo, não por componente:** quem importar o mesmo `App.css` como módulo recebe os mesmos nomes. E só classes (e ids, animações) ganham hash; seletores de tag como `.App button` continuam alcançando todo `button` dentro do elemento `.App`, inclusive de componentes filhos. Confiança alta.
- **Aula em texto citada** (configs com outra aparência) não veio nos arquivos.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-05-11-mais-sobre-css-modules]]
