---
type: source
title: "Funcionalidades da Web acessível (Rocketseat, módulo de acessibilidade, aula 03)"
aliases: ["Rocketseat acessibilidade aula 03", "funcionalidades da web acessível", "inspecionando acessibilidade"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [acessibilidade, a11y, aria, aria-hidden, aria-label, alt-text, contraste, devtools, svg, facebook, curso, frontend, react]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel.md"
source_url: ""
author: "Joseph Oliveira (inferido)"
date_published: ""
date_ingested: 2026-12-04
---

# Funcionalidades da Web acessível (Rocketseat, aula 03)

## TL;DR

Antes da parte prática, [[wiki/entities/joseph-oliveira|Joseph Oliveira]] inspeciona sites reais no [[wiki/entities/chrome-devtools|DevTools]] para mostrar acessibilidade em uso:

- **Site da [[wiki/entities/web-accessibility-initiative|WAI]]:**
  - `lang` no `<html>` (critério 3.1.1).
  - Logo em [[wiki/concepts/formato-svg|SVG]] com rótulo "W3C", sem "logo W3C" ou "imagem de W3C": "tome muito cuidado com a redundância". O mesmo vale para a logo da [[wiki/entities/rocketseat]]: "Rocketseat", não "foguete Rocketseat".
  - Contraste conferido no seletor de cor do DevTools: 7,13 com checkmark de AA ([[wiki/concepts/razao-de-contraste]]).
  - Ícone decorativo com `aria-hidden="true"` e sem foco ([[wiki/concepts/aria]]).
- **Foto de perfil no Facebook ([[wiki/entities/meta]]):** o link tem `aria-label` "Mark Zuckerberg", mas o `alt` da imagem é gerado por IA ("pode ser uma imagem de uma pessoa"). O nome não descreve a foto: "imagina se ele tivesse colocado uma foto de cachorrinho". Se você não sabe o que a imagem mostra, deixa o `alt` vazio ou usa IA ([[wiki/concepts/texto-alternativo]]).

Fecha com a dica de método: quem estuda acessibilidade "vai se pegar indo ver como outros sites implementaram".

## Key Claims

- O `lang` na tag `<html>` "é um dos critérios" e deve vir "já configurad[o]".
- O rótulo de uma logo é o que está escrito nela. Numa logo complexa demais para traduzir, use o nome da marca ou da página, "caso já não exista em outro lugar".
- Não aplique redundância: o leitor de tela já anuncia que é imagem, então "logo"/"imagem de" sobram.
- O DevTools mostra a razão de contraste e se passa no AA. Não dá para medir elemento com várias cores de uma vez.
- Ícone "só ilustrativo" leva `aria-hidden` `true`: "as tecnologias assistivas vão ignorar ele". Também não é focável.
- Em foto enviada pelo usuário, o nome da pessoa não é texto alternativo semântico.
- O `alt` vazio faz a imagem ser "ignorada"; a alternativa é gerar a descrição por IA. Exemplo: "pode ser uma imagem de uma ou mais pessoas e texto que diz STU".
- "Se eu não me engano, a Google e a Amazon" têm IA de leitura de imagem.

## Entities

- [[wiki/entities/joseph-oliveira]], [[wiki/entities/web-accessibility-initiative]], [[wiki/entities/w3c]], [[wiki/entities/rocketseat]], [[wiki/entities/meta]], [[wiki/entities/chrome-devtools]], [[wiki/entities/google]], [[wiki/entities/amazon-web-services|Amazon]] (citada pela IA de imagem; `[external]` provavelmente o Rekognition, da AWS).

## Concepts

- [[wiki/concepts/aria]], [[wiki/concepts/texto-alternativo]], [[wiki/concepts/razao-de-contraste]], [[wiki/concepts/tecnologia-assistiva]], [[wiki/concepts/formato-svg]], [[wiki/concepts/acessibilidade]].

## Precisões e tensões com a wiki

- **7,13 passa também no AAA.** Para texto normal, AA pede 4,5:1 e AAA pede 7:1 ([[wiki/concepts/razao-de-contraste]]). O seletor do DevTools mostra os dois checks; a aula só cita o AA.
- **`aria-hidden` e foco andam juntos.** `aria-hidden="true"` num elemento que recebe foco é erro: o teclado chega num lugar que o leitor de tela diz não existir. O ícone da WAI está certo por não ser focável. Em SVG inline, o padrão antigo `focusable="false"` era para o IE/Edge legado. `[skill: tech-mentor-frontend]` + `[external]` https://www.w3.org/TR/using-aria/#4thrule (confiança alta). Ver [[wiki/concepts/aria]].
- **`alt` vazio não é igual a deixar sem descrição.** A aula oferece o vazio para foto de conteúdo desconhecido. Isso esconde informação: para foto de perfil o vazio é aceitável só se o nome já estiver ao lado. A regra de [[wiki/concepts/texto-alternativo]] é vazio para decorativa, descrição para informativa.
- **O alt automático do Facebook** existe desde abr/2016 ("automatic alt text"). `[external]` https://engineering.fb.com/2016/04/04/ios/under-the-hood-building-accessibility-tools-for-the-visually-impaired-on-facebook/ (confiança média sobre a URL exata, alta sobre a data). A aula mostra o que é: um palpite rotulado "pode ser", não uma descrição.
- **"O React é mantido pelo Facebook [...] agora está na Meta":** datado. Desde out/2025 o React está na React Foundation, sob a Linux Foundation (confiança média, já registrada em [[wiki/sources/react-the-complete-guide-05-por-que-usar-react]]).
- **"Rocket City"** na transcrição é erro de ASR para Rocketseat (corrigido no raw).

## Open Questions

- A aula não mostra o leitor de tela anunciando nada. A demonstração é toda pelo DevTools (painel de elementos e seletor de cor), sem a árvore de acessibilidade.

## Raw quotes

- "Tome muito cuidado com a redundância, não aplique redundância nas coisas."

## Continuação

- Aula 04 do módulo (a prática: um site sem acessibilidade sendo corrigido), ainda não ingerida.
