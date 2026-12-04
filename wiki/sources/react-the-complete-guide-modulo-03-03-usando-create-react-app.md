---
type: source
title: "Usando o create-react-app (React: The Complete Guide, módulo 03, aula 03)"
aliases: ["Max React módulo 03 aula 03", "base-syntax-03-using-create-react-app"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, create-react-app, npm, nodejs, react-scripts, dev-server, scaffolding, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-03-03-usando-create-react-app.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Usando o create-react-app (React: The Complete Guide, módulo 03, aula 03)

## TL;DR

Aula prática de 6 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]):

1. **[[wiki/entities/nodejs|Node.js]]** de nodejs.org (8.5 na gravação; 6.11 ou a LTS do momento, se der problema). Não se escreve Node no curso: ele só fornece o [[wiki/entities/npm|npm]] e o servidor de desenvolvimento.
2. **Instalação global:** `npm install create-react-app -g` (`sudo` no Mac/Linux, se der erro de permissão).
3. **Criar:** na pasta de destino (com `cd`), `create-react-app react-complete-guide --scripts-version 1.1.5`. A versão fixa do `react-scripts` só garante a mesma estrutura de pastas do vídeo; o React instalado é o mais recente. Os avisos da instalação podem ser ignorados.
4. **Rodar:** `cd react-complete-guide` e `npm start` (ele mostra `yarn start` porque tem o yarn instalado). Abre `localhost:3000`. O processo deve ficar rodando: ele observa os arquivos e recarrega a página a cada mudança; `Ctrl+C` encerra.

## Key Claims

- O create-react-app é "mantido basicamente pelo Facebook ou por uma comunidade em torno do Facebook, então é a ferramenta oficialmente recomendada para criar projetos React".
- "Você não precisa saber Node.js; só precisamos dele para usar seu gerenciador de pacotes e também para esse servidor de desenvolvimento."
- `--scripts-version 1.1.5` "não impacta a versão do React que você está usando [...] simplesmente impacta a estrutura do projeto".
- "Enquanto ele se mantiver rodando [...] está observando seus arquivos [...] esta página vai recarregar automaticamente e refletir as mudanças mais recentes."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]].
- [[wiki/entities/create-react-app]], [[wiki/entities/nodejs]], [[wiki/entities/npm]], [[wiki/entities/meta]] (Facebook).

## Concepts

- [[wiki/concepts/bundler]]

## Precisões e tensões com a wiki

- **Descontinuado.** O create-react-app foi descontinuado em 14/02/2025; o time do React recomenda um framework (Next.js, React Router) ou um build tool (Vite, Parcel, Rsbuild) `[external]` (https://react.dev/blog/2025/02/14/sunsetting-create-react-app). O equivalente hoje é `npm create vite@latest`. Confiança alta.
- **Instalação global era desaconselhada já no próprio CRA.** A partir de 2017 o padrão virou `npx create-react-app` (npm 5.2), e versões posteriores recusavam rodar com uma instalação global antiga `[external]`. Confiança média-alta.
- **Node 8.5 e 6.11** são de 2017; o Node atual é a linha 22/24 LTS. O papel descrito (gerenciador de pacotes + servidor de desenvolvimento) continua o mesmo.
- **"Recarrega a página"**: o CRA 1.x fazia live reload (página inteira). Vite e Next fazem HMR/Fast Refresh, que troca só o módulo e preserva o estado ([[wiki/concepts/bundler]]). `[skill: tech-mentor-frontend]`

## Open Questions

- A legenda desta aula é a mais degradada do módulo (ASR); correções no [[wiki/log]]. "Você provavelmente vai rodar" traduz "You will all will who run", lido como "you will probably run".

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-03-04-entendendo-a-estrutura-de-pastas]]
