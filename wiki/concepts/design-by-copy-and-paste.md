---
type: concept
title: "Design by Copy & Paste"
aliases: ["design by copy and paste", "copy-paste components", "componentes copiáveis", "modelo shadcn/ui", "shadcn/ui"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 1
tags: [frontend, component-library, shadcn-ui, react, design-system]
skill: tech-mentor-ai
status: stub
---

# Design by Copy & Paste

Estratégia de distribuição de componentes de UI popularizada pelo **shadcn/ui**. Em vez de publicar um pacote no npm que o usuário instala e consome como dependência, a biblioteca oferece o código-fonte de cada componente para ser **copiado para dentro do projeto**. Em geral isso é feito por um CLI (`init`, depois `add <componente>`), que também instala as dependências de baixo nível, como os primitivos do [[wiki/entities/radix-ui|Radix]] ([[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]).

## O trade-off

- **Ganha:** a produtividade de componentes prontos e acessíveis "sem abrir mão da personalização". O código é seu: muda estilo e comportamento direto no arquivo, sem lutar contra a API de customização de uma biblioteca. Exemplo: [[wiki/entities/diego-fernandes]] trocou a cor da barra de progresso para roxo direto no componente copiado.
- **Perde (inferência):** atualizações não chegam por `npm update`. Cada componente copiado vira código mantido por você, e correções upstream precisam ser trazidas à mão. Isso é [[wiki/concepts/fork-e-upstream|fork]] em escala de componente.

## Onde fica entre os tipos de biblioteca

Fica entre a biblioteca **headless** (Radix: comportamento sem estilo) e a **estilizada empacotada** (MUI: estilo e comportamento como dependência). Entrega o estilo pronto, mas como código do projeto. Ver [[wiki/concepts/component-library]].

## Key Sources

- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: explicação do conceito, instalação via CLI, `components.json` e customização no projeto Jupiter.
