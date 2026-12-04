---
type: concept
title: "ARIA (WAI-ARIA: aria-label, aria-hidden, aria-live)"
aliases: ["WAI-ARIA", "ARIA", "aria-label", "aria-hidden", "aria-live", "role", "atributos ARIA", "live region"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [acessibilidade, a11y, aria, html, leitor-de-tela, wcag, frontend]
skill: tech-mentor-frontend
status: stub
---

# ARIA

Atributos HTML (`role`, `aria-*`) que dizem à [[wiki/concepts/tecnologia-assistiva]] o que um elemento é, como se chama e em que estado está, quando o HTML sozinho não diz. A especificação é a WAI-ARIA, da [[wiki/entities/web-accessibility-initiative|WAI]]. `[external]` https://www.w3.org/TR/wai-aria/

## Os três atributos que aparecem na wiki

- **`aria-label`:** dá nome acessível a um elemento sem texto visível. No Facebook, o link da foto de perfil tem `aria-label` "Mark Zuckerberg" ([[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]).
- **`aria-hidden="true"`:** tira o elemento da árvore de acessibilidade. No site da WAI, o ícone "só ilustrativo" usa isso: "as tecnologias assistivas vão ignorar ele" (mesma fonte).
- **`role="status"` / `aria-live`:** anuncia mudanças sem mover o foco. É o meio do critério 4.1.3 (mensagens de status), que o documento da Rocketseat descreve sem dizer como fazer ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]).

## Regras práticas

`[skill: tech-mentor-frontend]` (`a11y/wcag-sdlc.md`, `a11y/a11y-wcag3-motion-screenreaders.md`) e `[external]` Using ARIA (https://www.w3.org/TR/using-aria/):

1. **HTML nativo primeiro.** `<button>` já é botão e já é focável. `<div role="button">` sem eventos de teclado é "perigoso", e `<button role="button">` é redundante. Liga com [[wiki/concepts/html-semantico]].
2. **Nunca `aria-hidden` em elemento focável.** O teclado chega a um lugar que o leitor de tela diz não existir. O ícone da WAI está certo por não receber foco.
3. **Live region já presente no DOM.** O contêiner `aria-live` precisa existir antes da mensagem; inserir o contêiner junto com o texto costuma não ser anunciado. `polite` para status, `assertive`/`role="alert"` só para o urgente.
4. **Ícone decorativo:** `aria-hidden="true"`. **Ícone que é o único conteúdo de um botão:** o botão precisa de `aria-label` (o caso do "botão de voltar sem rótulo" em [[wiki/concepts/acessibilidade]]).

## Ligações

- [[wiki/concepts/texto-alternativo]]: `alt` é o nome acessível da `<img>`; `aria-label`/`aria-labelledby` cobrem SVG inline e elementos sem texto.
- [[wiki/concepts/wcag]]: 4.1.2 (nome, função, valor) e 4.1.3 (mensagens de status) são os critérios que o ARIA atende.

## Key Sources

- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]: `aria-hidden` no ícone da WAI; `aria-label` no Facebook
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: critério 4.1.3, mensagens de status
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: mensagens de sucesso e erro "anunciadas corretamente"
