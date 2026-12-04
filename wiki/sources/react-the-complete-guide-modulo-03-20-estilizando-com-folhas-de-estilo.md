---
type: source
title: "Adicionando estilo com folhas de estilo (React: The Complete Guide, módulo 03, aula 20)"
aliases: ["Max React módulo 03 aula 20", "base-syntax-19-adding-styling-with-stylesheets", "Person.css", "import de CSS no webpack"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, css, webpack, import-css, css-global, autoprefixer, classname, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-20-estilizando-com-folhas-de-estilo.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Adicionando estilo com folhas de estilo (React: The Complete Guide, módulo 03, aula 20)

## TL;DR

[[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) transforma cada `Person` num cartão, a primeira de duas formas de estilo:

1. **`Person.css`** ao lado do `Person.js`, com a classe `.Person`: `width: 60%`, `margin: 16px auto` (o 16px vertical entra no fim), `border: 1px solid #eee`, `box-shadow: 0 2px 3px #ccc`, `padding: 16px`, `text-align: center`. O CSS é **global**; usar o nome do componente na classe evita colisão.
2. **`className="Person"`** na `div` raiz.
3. **Nada acontece**: nenhum arquivo entra no build se não for importado. `import './Person.css'` no `Person.js`, com extensão (só `.js` pode ser omitida).
4. **Webpack:** o import de CSS não mescla os arquivos; o [[wiki/entities/webpack]] fica ciente dele e injeta tags `<style>` no `<head>` em tempo de execução, que não estão no `public/index.html`. O CSS injetado sai com [[wiki/concepts/prefixo-de-fornecedor|prefixos automáticos]].

## Key Claims

- "Qualquer código CSS que eu escrever aqui não tem escopo neste componente Person.js; é código CSS global."
- "Por padrão, nenhum arquivo é incluído no seu projeto, no código que é criado pelo fluxo de build. Você sempre tem que importar arquivos."
- Graças ao webpack, "podemos de fato importar CSS em JavaScript, embora ele não vá realmente mesclar os dois arquivos".
- "As tags style são injetadas dinamicamente pelo webpack."
- "Podemos escrever o código CSS mais curto possível [...] e ele vai prefixá-lo automaticamente."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/webpack]], [[wiki/entities/chrome-devtools]].

## Concepts

- [[wiki/concepts/css]]
- [[wiki/concepts/cascata-css]]: global, por isso o nome único
- [[wiki/concepts/prefixo-de-fornecedor]]
- [[wiki/concepts/bundler]]
- [[wiki/concepts/jsx]]: `className`

## Precisões e tensões com a wiki

- **`<style>` injetado é o modo dev.** No `npm run build`, o CRA extrai o CSS para um arquivo `.css` com hash, ligado por `<link>`; o `style-loader` (injeção em runtime) é só do desenvolvimento `[external]`. Confiança média-alta.
- **O "caminho do meio" prometido** é CSS Modules (`Person.module.css`, classes com escopo por hash), suportado nativamente pelo CRA 2+ e pelo Vite; também Tailwind e CSS-in-JS ([[wiki/sources/react-the-complete-guide-modulo-03-21-entendendo-estilos-inline]]). `[skill: tech-mentor-frontend]` (`frontend-css-architecture.md`). Confiança alta.
- **Prefixos manuais quase acabaram:** a maioria das propriedades modernas não precisa mais deles; o Autoprefixer (via PostCSS) segue usando o browserslist ([[wiki/concepts/prefixo-de-fornecedor]]). Confiança média-alta.
- **Ordem:** VTT `19`, aula 20 nesta wiki.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-21-entendendo-estilos-inline]]
