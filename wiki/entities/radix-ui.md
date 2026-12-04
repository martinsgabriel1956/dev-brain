---
type: entity
title: "Radix UI"
aliases: ["radix", "@radix-ui", "radix primitives"]
date_created: 2026-06-11
date_updated: 2026-12-04
source_count: 4
tags: [frontend, component-library, headless, acessibilidade, design]
skill: tech-mentor-frontend
status: stable
---

# Radix UI

Biblioteca de componentes headless (sem estilo) para React, focada em acessibilidade e composabilidade. Co-criada por [[wiki/entities/pedro-duarte]]. Adquirida pela WorkOS.

É a fundação sobre a qual o **Shadcn/UI** é construído — o que tornou Radix a base indireta de grande parte dos projetos React modernos.

---

## Headless = Sem Estilo, Com Comportamento

Radix entrega o comportamento correto (keyboard navigation, ARIA attributes, focus management) sem impor estilo. O dev aplica o CSS/Tailwind por cima.

**Vantagem:** controle total sobre o visual  
**Desvantagem:** requer mais trabalho inicial de estilização

---

## Stitches (descontinuado)

Biblioteca CSS-in-JS criada pela mesma equipe. Descontinuada após a aquisição pela WorkOS.

---

## Relação com Outros Conceitos

- [[wiki/concepts/component-library]] — Radix é um dos exemplos mais influentes de headless library
- [[wiki/entities/pedro-duarte]] — co-criador
- [[wiki/concepts/design-engineer]] — Radix é ferramenta frequente em projetos de Design Engineers

## Base do shadcn/ui num Tutorial de Chatbot

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], o Radix aparece como "componentes não estilizados que trazem funcionamento", instalado automaticamente quando o CLI do shadcn/ui copia um componente ([[wiki/concepts/design-by-copy-and-paste]]).

## Bônus de acessibilidade (Rocketseat)

O documento de apoio do módulo de acessibilidade a recomenda "para programadores ReactJS": componentes prontos "que possuem navegação por teclado já implementadas" ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]). Na aula 02, é "a biblioteca [...] que a gente vai falar nesse curso" ([[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]). Ver [[wiki/concepts/navegacao-por-teclado]].

## Key Sources

- [[wiki/sources/design-first-vs-code-first-referencias]]
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: instalado por baixo do shadcn/ui
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: Rocketseat, documento do Notion: bônus para React, teclado pronto
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: Rocketseat, aula 02: anunciada para o curso
