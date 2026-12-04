---
type: entity
title: "Chrome DevTools"
aliases: ["DevTools", "Inspecionar", "console do Chrome", "editor de cubic-bezier do Chrome"]
date_created: 2026-11-20
date_updated: 2026-12-04
source_count: 20
tags: [ferramenta, chrome, devtools, css, debug, frontend]
skill: tech-mentor-frontend
status: stub
---

# Chrome DevTools

Ferramentas de desenvolvedor do Google Chrome (botão direito → Inspecionar). No FrontPUSH, [[wiki/entities/nasser|Násser]] chama tudo de "console", inclusive o painel Elements/Styles.

## No mini curso de CSS Animations

- Testar valores de `transform` ao vivo, mudando o ângulo pelas setas do teclado no painel de estilos ([[wiki/sources/frontpush-propriedade-transform-parte-2-transform-origin-transform-style-preserve-3d]]): "clicar com o botão direito no Chrome, vir em inspecionar [...] você clica no objeto e ele vai aparecer aqui o CSS do objeto". O modo responsivo emula toque, e o hover vira clique.
- **Editor de curvas:** um ícone ao lado de valores de `transition`/`animation-timing-function` abre o "Open cubic bezier editor", com presets (`ease`, `ease-in-out`, *out sine*, *out back*...), pontos de controle arrastáveis e uma prévia em movimento ([[wiki/sources/frontpush-propriedade-animation-parte-2-curvas-cubic-bezier-editor-chrome]], [[wiki/concepts/easing]]).

`[external]` O painel Animations (Mais ferramentas → Animations) grava, desacelera e reproduz animações CSS da página, útil para inspecionar keyframes e curvas ([[wiki/concepts/keyframes-css]]). Confiança alta.

## Do console ao keyframe (FrontPUSH, básico CSS aula 05)

Em [[wiki/sources/frontpush-propriedade-animation-pratica-keyframes-parent-box-varias-animacoes]], os giros que antes eram testados "pelo próprio console" viram `@keyframes`.

## No JavaScript Ninja, semana 23 (Fernando Daciuk)

Toda a semana usa o DevTools para debugar JavaScript:
- **Console:** cada mensagem com `arquivo:linha` e link para o código; `Esc` abre o console embaixo de qualquer painel; numa pausa, ele avalia no escopo do frame ([[wiki/sources/javascript-ninja-debug-parte-1]], [[wiki/sources/javascript-ninja-debug-parte-2]]).
- **Network:** status, método, tipo, initiator, tamanho, tempo, timeline e preview de cada arquivo baixado.
- **Sources:** árvore de arquivos, `Ctrl+P` para abrir pelo nome, [[wiki/concepts/breakpoint-de-depuracao|breakpoints]] no número da linha, Call Stack, Scope, continuar (F8), step over (F10), step into, step out e "Deactivate breakpoints" ([[wiki/sources/javascript-ninja-debug-parte-3]]).
- **[[wiki/concepts/console-api]]:** `console.time`/`timeEnd` e `console.table` ([[wiki/sources/javascript-ninja-debug-parte-4]]).

`[external]` O Edge usa o mesmo DevTools desde que passou ao Chromium (2020).

## No JavaScript Ninja, semana 28 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-ao-ajax]], a aba Network mostra o tipo de cada requisição (`document`, `script`, `xhr`), Request Method e Status Code; o console avisa "Failed to load resource" no 404. Em [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]], os headers da resposta na mesma aba.

## No JavaScript Ninja, aula bônus

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-1]], a aba Sources lista os arquivos carregados. Em [[wiki/sources/javascript-ninja-uglifyjs-parte-2]], o pretty print reformata o código minificado, mas não devolve os nomes. Em [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]], o DevTools detecta o [[wiki/concepts/source-map]] e mostra o fonte original, com breakpoints no lugar certo.

## Contraste e atributos de acessibilidade (Rocketseat, acessibilidade aula 03)

Em [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]], o painel de elementos mostra `lang`, `aria-hidden` e `alt`, e o seletor de cor mostra a razão de contraste (7,13) com o check de AA ([[wiki/concepts/razao-de-contraste]]). `[skill: tech-mentor-frontend]` O painel Accessibility mostra a árvore de acessibilidade e o nome computado, que a aula não usa.

## Key sources

- [[wiki/sources/frontpush-propriedade-transform-parte-2-transform-origin-transform-style-preserve-3d]]: FrontPUSH, mini curso de CSS Animations, básico CSS aula 02: inspecionar e editar o CSS ao vivo
- [[wiki/sources/frontpush-propriedade-animation-parte-2-curvas-cubic-bezier-editor-chrome]]: FrontPUSH, mini curso de CSS Animations, básico CSS aula 04: editor de cubic-bezier
- [[wiki/sources/frontpush-propriedade-animation-pratica-keyframes-parent-box-varias-animacoes]]: FrontPUSH, mini curso de CSS Animations, básico CSS aula 05: do teste no console ao @keyframes
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: console, Network, Sources e breakpoints
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: continuar e console no escopo da pausa
- [[wiki/sources/javascript-ninja-debug-parte-3]]: JavaScript Ninja, semana 23, vídeo 03: step into/out e desativar breakpoints
- [[wiki/sources/javascript-ninja-debug-parte-4]]: JavaScript Ninja, semana 23, vídeo 04: console.time e console.table
- [[wiki/sources/javascript-ninja-introducao-ao-ajax]]: JavaScript Ninja, semana 28, vídeo 01: Ajax, os três passos do XHR e a aba Network
- [[wiki/sources/javascript-ninja-ajax-parte-2-onreadystatechange-readystate-e-status]]: JavaScript Ninja, semana 28, vídeo 02: onreadystatechange, readyState 0 a 4 e status
- [[wiki/sources/javascript-ninja-uglifyjs-parte-1]]: JavaScript Ninja, aula bônus, vídeo 02: aba Sources
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: pretty print de código minificado
- [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]]: JavaScript Ninja, aula bônus, vídeo 04: source map detectado
- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]: Rocketseat, acessibilidade aula 03: contraste no seletor de cor, atributos ARIA

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

Inspecionar o DOM revela que `createElement('div', null, 'h1', '...')` gera dois nós de texto, não um `h1`; mais tarde, as tags `<style>` injetadas pelo webpack ([[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-06-entendendo-jsx]]

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

- Aulas 08 e 09: inspecionar as classes geradas pelo styled-components e as tags `<style>` no `<head>`, e ver a classe trocar com a prop ([[wiki/sources/react-the-complete-guide-modulo-05-08-mais-sobre-styled-components]], [[wiki/sources/react-the-complete-guide-modulo-05-09-conteudo-dinamico-em-styled-components]]).
- Aula 10: a classe `App__Button__<hash>` do CSS Modules ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).

## No React: The Complete Guide, módulo 06 (Maximilian Schwarzmüller)

- Aula 03: aba Sources com o `src` original sob `localhost` via [[wiki/concepts/source-map]], breakpoint no handler e step into no `findIndex` ([[wiki/sources/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos]]).
- Aula 04: a extensão [[wiki/entities/react-developer-tools]] adiciona as abas Components e Profiler e liga componentes ao Elements e ao Sources ([[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]).
- Aula 06: recapitulação ([[wiki/sources/react-the-complete-guide-modulo-06-06-encerramento]]).
