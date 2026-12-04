---
type: concept
title: "Tecnologia assistiva (leitor de tela, text-to-speech, controle por voz)"
aliases: ["tecnologias assistivas", "ferramentas assistivas", "assistive technology", "leitor de tela", "screen reader", "text-to-speech", "controle por voz"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 4
tags: [acessibilidade, a11y, leitor-de-tela, screen-reader, text-to-speech, wcag, frontend]
skill: tech-mentor-frontend
status: stub
---

# Tecnologia assistiva

Software ou hardware que a pessoa usa para consumir e operar a interface de outro jeito: leitor de tela, text-to-speech, controle por voz, ampliador de tela, teclado no lugar do mouse. O princípio **robusto** da [[wiki/concepts/wcag]] existe para que o conteúdo funcione com "diversos tipos de tecnologia assistivas" ([[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]).

## O que ela lê

Ela não "vê" a tela; lê a árvore de acessibilidade que o navegador monta a partir do HTML. Daí as regras vistas na wiki:

- **Idioma** pelo `lang`, para a voz pronunciar certo (critério 3.1.1).
- **Imagens** pelo [[wiki/concepts/texto-alternativo]]; decorativas com `alt=""` somem da leitura.
- **Nomes, estados e ocultação** pelo [[wiki/concepts/aria]].
- **Estrutura** por [[wiki/concepts/html-semantico]] (landmarks, títulos, listas).

Sem esses sinais, o leitor anuncia lixo: o nome do arquivo, "imagem", ou um círculo decorativo descrito como conteúdo ([[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]).

## Na Rocketseat

- A pessoa cega "não consegue ler esse conteúdo, mas [...] deve ter a possibilidade de ouvir esse conteúdo" e ainda interagir e contribuir ([[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]]).
- Sobre a logo da WAI: "um leitor de tela ou alguma ferramenta assistiva entenderia que [...] esse SVG, ele se traduz para W3C" ([[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]).
- Controle por voz aparece no princípio operável, ao lado do teclado ([[wiki/concepts/navegacao-por-teclado]]).

## Testar com leitor de tela

`[skill: tech-mentor-frontend]` (`a11y/a11y-wcag3-motion-screenreaders.md`):

- **Combinações usuais:** NVDA + Firefox/Chrome no Windows; VoiceOver + Safari no macOS/iOS; TalkBack no Android.
- **Limite da automação:** ferramentas como o axe cobrem cerca de 30 a 40% dos problemas WCAG. O resto só aparece percorrendo o fluxo com o leitor ligado.

## Key Sources

- [[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]]: ouvir o conteúdo; "ferramentas assistivas"
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: princípio robusto; screen readers e text-to-speech no 3.1.1
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: leitores de tela e controle por voz; decorativa anunciada confunde
- [[wiki/sources/rocketseat-acessibilidade-03-funcionalidades-da-web-acessivel]]: logo SVG traduzida para "W3C"; `aria-hidden` ignorado
