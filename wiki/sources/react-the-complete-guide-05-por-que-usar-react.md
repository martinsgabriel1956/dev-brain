---
type: source
title: "Por que devemos usar React? (React: The Complete Guide, módulo 01, aula 05)"
aliases: ["Max React aula 05", "getting-started-06-looking-at-alternatives (arquivo trocado)", "Why should we choose React"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, estado-da-ui, dom, query-selector, jquery, ecossistema, ui-declarativa, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-05-por-que-usar-react.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Por que devemos usar React? (React: The Complete Guide, módulo 01, aula 05)

## TL;DR

Aula de 2 min de [[wiki/entities/maximilian-schwarzmuller|Maximilian Schwarzmüller]] ([[wiki/entities/react-the-complete-guide]]) com três motivos para usar [[wiki/entities/react|React]].

1. **O estado da UI fica difícil de gerenciar com JS puro.** Selecionar elementos à mão com `querySelector` quebra quando a estrutura do HTML muda; [[wiki/concepts/jquery|jQuery]] facilita percorrer o DOM, mas o problema continua. Com elementos adicionados e removidos dinamicamente (o Burger Builder adiciona e remove ingredientes) "vai ser um pesadelo". O React torna o gerenciamento de estado da UI "um não problema" e deixa focar na lógica de negócio ([[wiki/concepts/ui-declarativa]], [[wiki/concepts/travessia-do-dom]]).
2. **Comunidade grande mantém o React**, então o código dele seria "mais bem escrito do que jamais conseguiríamos" e, "portanto", eficiente e rápido.
3. **Ecossistema enorme**: para quase todo problema há uma solução ou pacote.

## Key Claims

- "O React nos ajuda com um problema que vamos encontrar com JavaScript normal: o estado da UI fica difícil de gerenciar."
- "Se então mudar a estrutura do seu código HTML, há chances de que vá precisar mudar a forma como selecionou seus elementos, porque usou querySelector."
- "Ele nos permite focar na nossa lógica de negócio em vez de impedir que nossa aplicação exploda."
- "Há chances de que o código do React seja mais bem escrito do que jamais conseguiríamos escrever. Portanto, ele é altamente eficiente e rápido."

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/react]].

## Concepts

- [[wiki/concepts/ui-declarativa]]
- [[wiki/concepts/estado]]
- [[wiki/concepts/travessia-do-dom]]
- [[wiki/concepts/jquery]]

## Precisões e tensões com a wiki

- **O motivo 1 é o argumento declarativo, sem o nome.** Em vez de dizer *como* mexer no DOM (selecionar, criar, remover), descreve-se a UI para um estado e o React calcula as mudanças ([[wiki/concepts/ui-declarativa]]). É o mesmo problema que a wiki registra no JavaScript Ninja, em que o DOM é manipulado à mão. A aula 06 diz o nome: "declarar o que você vê". Confiança alta.
- **"Mantido por uma grande comunidade" é impreciso.** O núcleo é mantido por um time da [[wiki/entities/meta|Meta]]; desde outubro de 2025 a governança passou para a React Foundation, sob a Linux Foundation `[external]` (anúncio na React Conf 2025; não reverificado nesta sessão, confiança média). A comunidade faz o ecossistema.
- **"Bem escrito, portanto rápido" não se sustenta.** O React adiciona trabalho (comparar árvores) e ganha de manipulações ingênuas, mas perde de atualizações manuais bem feitas e de frameworks sem Virtual DOM; o objetivo é tornar o modelo declarativo barato o bastante. Já registrado em [[wiki/concepts/virtual-dom]]. `[skill: tech-mentor-frontend]` Confiança alta.
- **"Um não problema" é forte.** O estado local fica fácil; estado compartilhado, estado do servidor e efeitos continuam sendo problemas, e o curso dedica módulos inteiros a eles (Redux, HTTP). ([[wiki/concepts/estado-compartilhado]], [[wiki/concepts/server-state]]).

## Open Questions

- **Arquivo trocado:** esta aula veio no arquivo `getting-started-06-looking-at-alternatives.vtt`. O conteúdo é o da aula 5 do módulo ("por que usar React"); a partir daqui os nomes dos arquivos estão uma aula adiantados. Não há arquivo `05`.

## Raw quotes

- "Se você escrever isso com código JavaScript normal, vai ser um pesadelo."

## Continuação

- [[wiki/sources/react-the-complete-guide-06-alternativas-ao-react]]
