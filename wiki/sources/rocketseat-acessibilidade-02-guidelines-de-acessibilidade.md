---
type: source
title: "Guidelines de acessibilidade (Rocketseat, módulo de acessibilidade, aula 02)"
aliases: ["Rocketseat acessibilidade aula 02", "guidelines de acessibilidade", "WAI e WCAG"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [acessibilidade, a11y, wcag, wai, w3c, pour, criterios-de-sucesso, alt-text, contraste, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/rocketseat-acessibilidade-02-guidelines-de-acessibilidade.md"
source_url: ""
author: "Joseph Oliveira (inferido)"
date_published: ""
date_ingested: 2026-12-04
---

# Guidelines de acessibilidade (Rocketseat, aula 02)

## TL;DR

[[wiki/entities/joseph-oliveira|Joseph Oliveira]] percorre a segunda metade do documento de apoio ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]). A sequência é esta:

- **Quem faz as regras:** a [[wiki/concepts/wcag]] é da [[wiki/entities/web-accessibility-initiative|WAI]], que é do [[wiki/entities/w3c|W3C]] (1997). O site da WAI traz as guidelines atuais, as futuras e as antigas, "seguidas por alguns governos".
- **POUR com exemplos:** legenda ou transcrição para quem é surdo; teclado e voz para o operável; linguagem simples; leitores de tela para o robusto.
- **Números:** 61 critérios na 2.0, 78 na 2.1; 30 no nível A e mais 20 no AA.
- **Alguns critérios do documento**, com destaque para a imagem decorativa: um círculo de fundo não leva descrição, leva `alt` vazio, "para que ela seja completamente ignorada" ([[wiki/concepts/texto-alternativo]]).
- **Critério audiovisual 1.4.7:** fundo musical desligável ou 20 dB abaixo da voz, por causa de pessoas autistas e de quem tem perda auditiva.
- **Onde achar tudo:** a WAI (Standards → Guidelines → WCAG Overview), a referência "Understanding" e o quickref "How to meet". Na época da gravação, a 2.2 era rascunho.

## Key Claims

- "Em alguns países, você precisa seguir essas guidelines para poder publicar sites governamentais ou alguns tipos de sites específicos."
- Cada nível acima "é ou mais complexo ou [depende] de mais adaptações do layout ou da estrutura do site".
- "Todo o website que atingiu o nível AA já atingiu o nível A." O AA "já altera o design", como no contraste especificado.
- Cada critério a mais "é um grupo a mais de pessoas que ele vai atingir".
- Imagem decorativa com texto alternativo "vai ser anunciad[a] através do leitor de tela [...], o que não vai ser legal para o usuário".
- [[wiki/entities/radix-ui]] é citada como "a biblioteca [...] que a gente vai falar nesse curso".
- Mensagens de status (sucesso, erro) "devem ser anunciadas corretamente para os usuários quando elas acontecerem".

## Entities

- [[wiki/entities/joseph-oliveira]], [[wiki/entities/web-accessibility-initiative]], [[wiki/entities/w3c]], [[wiki/entities/radix-ui]], [[wiki/entities/rocketseat]].

## Concepts

- [[wiki/concepts/wcag]], [[wiki/concepts/acessibilidade]], [[wiki/concepts/texto-alternativo]], [[wiki/concepts/razao-de-contraste]], [[wiki/concepts/tecnologia-assistiva]], [[wiki/concepts/navegacao-por-teclado]], [[wiki/concepts/aria]].

## Precisões e tensões com a wiki

- **Troca de nível na fala:** "Com o nível AA, nem sempre você vai atingir todos os critérios e ele não é obrigatório." O documento na tela diz isso do **AAA**; o AA é justamente o nível que leis cobram. Provável lapso (ou ASR de "triplo A"); o raw mantém o que foi dito.
- **"Seguidas por alguns governos"** é o mesmo ponto de [[wiki/concepts/wcag]]: a WCAG é recomendação e vira obrigação pela lei (no Brasil, LBI, art. 63; na União Europeia, o European Accessibility Act, em vigor desde jun/2025 para produtos e serviços cobertos). `[skill: tech-mentor-frontend]`
- **Datado:** a 2.2 saiu em out/2023 e a 3.0 continua rascunho, sem a data de 2024 que a aula repete. Detalhes em [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]].
- **`alt=""` e não ausência de `alt`:** a aula diz "uma alt vazia", o certo; omitir o atributo faz alguns leitores lerem o nome do arquivo ([[wiki/concepts/texto-alternativo]]).
- **Concorda** com [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] em que a WCAG é grande demais para ler de uma vez e cobrir o máximo é o objetivo. **Completa** aquela aula com a ressalva da imagem decorativa, que ela não fazia.

## Open Questions

- A aula diz que o documento tem "links, linkando para a própria guideline". São os três links da 2.1 (TR, Understanding, quickref); hoje há versões 2.2 de todos.

## Raw quotes

- "Esse tipo de imagem você nunca vai descrever, porque senão ele pode confundir a pessoa que usa tecnologias assistivas."

## Continuação

- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]].
