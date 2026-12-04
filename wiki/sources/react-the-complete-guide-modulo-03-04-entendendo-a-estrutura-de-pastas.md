---
type: source
title: "Entendendo a estrutura de pastas (React: The Complete Guide, módulo 03, aula 04 + PDF de editor)"
aliases: ["Max React módulo 03 aula 04", "base-syntax-04-understanding-the-folder-structure", "ide-setup.pdf", "estrutura do create-react-app"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, create-react-app, react-scripts, package-json, node-modules, public, src, index-html, pwa, service-worker, vscode, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas.md"
source_file_2: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-04-anexo-configuracao-do-editor.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Entendendo a estrutura de pastas (React: The Complete Guide, módulo 03, aula 04 + PDF de editor)

## TL;DR

Tour de 8 min por [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) no projeto gerado pelo [[wiki/entities/create-react-app]], aberto no [[wiki/entities/visual-studio-code|VS Code]].

- **Raiz:** lock files (ignoráveis) e `package.json` com três dependências: `react` (um release candidate do 16), `react-dom` e `react-scripts`, que traz o build, o servidor de desenvolvimento e o suporte a JS moderno. Scripts: `npm start` (servidor, compila e observa, tudo em memória) e `npm run build` (código otimizado numa pasta, para deploy).
- **`node_modules`:** dependências e subdependências, geradas pelo `npm install`; não se edita.
- **`public`:** a raiz servida. `index.html` é **a** página única ([[wiki/concepts/single-page-application]]); os scripts são injetados pelo build, por isso não há `<script>`. A `div#root` é onde o app é montado. Projeto multipágina seria vários projetos CRA ([[wiki/concepts/multi-page-application]]). `manifest.json` vem porque o CRA gera um PWA básico.
- **`src`:** o app. `index.js` pega o `#root` e chama `render` com o `App` importado de `./App` (sem `.js`, o build completa). `App.js` é o único componente. Ele troca o conteúdo por `<h1>Hi, I'm a React App</h1>`, apaga `logo.svg` e deixa só a classe `.App` em `App.css`, que é **global**, apesar do nome. `index.css` também é global (o `body`). `registerServiceWorker.js` pré-armazena os scripts em cache. `App.test.js` fica para o módulo de testes.

**PDF anexo (`ide-setup.pdf`):** VS Code (não confundir com o Visual Studio, pago e menos adequado para JS), tema Dark+ (padrão), ícones Material Icon Theme. Alternativas: WebStorm (pago), Sublime Text (avaliação ilimitada), Atom (gratuito).

## Key Claims

- "Nunca vamos adicionar mais páginas HTML neste projeto; se você estiver criando um projeto de várias páginas, você criaria vários projetos assim."
- "O create-react-app nos dá um progressive web app de fábrica, um bem básico pelo menos."
- Sobre `App.css`: "esses não ficam com escopo neste arquivo; ainda são estilos globais".
- "Agora você não vai ver seu código compilado em lugar nenhum aqui, tudo acontece em memória."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].
- [[wiki/entities/create-react-app]], [[wiki/entities/visual-studio-code]] (criada neste ingest), [[wiki/entities/npm]], [[wiki/entities/react]].
- WebStorm, Sublime Text, Atom: alternativas citadas, sem página.

## Concepts

- [[wiki/concepts/single-page-application]], [[wiki/concepts/multi-page-application]]
- [[wiki/concepts/css]]: CSS importado é global
- [[wiki/concepts/modulos-nodejs]]: import sem extensão

## Precisões e tensões com a wiki

- **O service worker virou opt-in.** O CRA 2 (out/2018) passou a gerar `serviceWorker.unregister()` por padrão, porque o cache agressivo deixava usuários presos em versões velhas `[external]`. A NLW apagava esse arquivo na limpeza ([[wiki/entities/create-react-app]]). Confiança média-alta.
- **O `render` do `index.js`** é o `ReactDOM.render`, removido no React 19; hoje é `createRoot(document.getElementById('root')).render(<App />)` ([[wiki/sources/react-the-complete-guide-04-escrevendo-nosso-primeiro-codigo-react]]). `[skill: tech-mentor-frontend]`
- **Atom** foi descontinuado pelo GitHub em dez/2022 `[external]`. O VS Code segue o editor mais usado. Confiança alta.
- **Multipágina "= vários projetos CRA"** era limitação do CRA, não do React. Frameworks como Next.js têm várias rotas, com HTML por rota no servidor ([[wiki/concepts/renderizacao-ssr-vs-csr]]). Inferência.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-05-entendendo-o-basico-de-componentes]]
