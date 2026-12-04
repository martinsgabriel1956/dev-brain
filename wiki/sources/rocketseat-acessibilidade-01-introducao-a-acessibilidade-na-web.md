---
type: source
title: "Introdução à acessibilidade na Web (Rocketseat, módulo de acessibilidade, aula 01)"
aliases: ["Rocketseat acessibilidade aula 01", "introdução à acessibilidade na web", "o mouse quebrado"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [acessibilidade, a11y, wcag, tecnologia-assistiva, teclado, impedimento-temporario, curso, frontend, react]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web.md"
source_url: ""
author: "Joseph Oliveira (inferido)"
date_published: ""
date_ingested: 2026-12-04
---

# Introdução à acessibilidade na Web (Rocketseat, aula 01)

## TL;DR

Primeira aula do módulo de [[wiki/concepts/acessibilidade]] de um curso de React da [[wiki/entities/rocketseat]] (o nome do curso não aparece nos arquivos). O instrutor, [[wiki/entities/joseph-oliveira|Joseph Oliveira]] (inferido: ele diz "que eu escrevi para vocês" sobre o documento do Notion, assinado por Joseph), apresenta o documento de apoio ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]) e lê a definição: o site deve ser usável por qualquer público, "principalmente" pessoas com deficiência.

Dois exemplos sustentam a aula:

- **Pessoa cega:** não lê o conteúdo, mas "deve ter a possibilidade de ouvir" e ainda interagir e contribuir ([[wiki/concepts/tecnologia-assistiva]]).
- **O mouse quebrado:** o instrutor chegou ao site pelo teclado, mas "não conseguia saber onde que eu tava" nem controlar a página; saiu correndo para comprar um mouse ([[wiki/concepts/navegacao-por-teclado]]).

A conclusão: "você não necessariamente precisa ter uma deficiência ou transtorno para necessitar de acessibilidade". Um impedimento temporário (mouse ou óculos quebrados) já basta. Recomenda ler o documento até o vídeo da WAI, *Web Accessibility Perspectives*, antes da aula 02.

## Key Claims

- Acessibilidade é o quanto o site é acessível "para todos os tipos de público, principalmente para pessoas com deficiência".
- A pessoa, com deficiência "de fala, visual, auditiva, cognitiva, neurológica ou física", deve "entender, navegar e interagir e contribuir com a web".
- Sem acessibilidade de teclado, chegar ao site não basta: sem saber onde está o foco, a pessoa não opera a página.
- Impedimentos temporários (mouse quebrado, óculos quebrado) também criam necessidade de acessibilidade; aumentar a fonte resolve o caso do óculos.
- A acessibilidade permite consumir o conteúdo por [[wiki/concepts/tecnologia-assistiva|ferramentas assistivas]] ou "outras formas de transmitir esse conteúdo do que é visto na tela".

## Entities

- [[wiki/entities/joseph-oliveira]], [[wiki/entities/rocketseat]], [[wiki/entities/web-accessibility-initiative]] (o vídeo recomendado).

## Concepts

- [[wiki/concepts/acessibilidade]], [[wiki/concepts/tecnologia-assistiva]], [[wiki/concepts/navegacao-por-teclado]], [[wiki/concepts/wcag]] (anunciada para a aula 02).

## Precisões e tensões com a wiki

- **O caso do mouse é a falha de dois critérios:** 2.1.1 Teclado (nível A) e 2.4.7 Foco visível (AA). "Não saber onde eu estava" é o sintoma de foco invisível, o mesmo problema de `outline: none` já registrado em [[wiki/concepts/indicador-de-foco]]. `[skill: tech-mentor-frontend]` (`a11y/wcag-sdlc.md`).
- **Permanente, temporária, situacional:** a ideia da aula é o "espectro de persona" do Inclusive Design Toolkit da Microsoft (um braço, braço quebrado, segurando um bebê). `[external]` https://inclusive.microsoft.design/ (confiança média sobre a origem; a aula não cita).
- **Concorda** com [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] ("nós não somos quem vai utilizar aquele produto"), mas puxa o argumento para o lado oposto: qualquer um pode ser o usuário com limitação.

## Open Questions

- Nome do curso e data de gravação. Pelo documento de apoio (WCAG 2.2 ainda rascunho, 3.0 "até 2024") e pela aula 03 (React "agora está na Meta"), a gravação é de entre out/2021 e out/2023.

## Raw quotes

- "Eu tive que sair correndo de casa para ir comprar um mouse e então voltar e acessar aquele site."

## Continuação

- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]].
