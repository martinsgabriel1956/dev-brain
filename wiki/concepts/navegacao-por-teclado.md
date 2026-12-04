---
type: concept
title: "Navegação por teclado (WCAG 2.1.1 e 2.1.3)"
aliases: ["acessibilidade de teclado", "keyboard navigation", "operável por teclado", "2.1.1 Teclado", "2.1.3 Teclado sem exceções"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 3
tags: [acessibilidade, a11y, teclado, foco, wcag, frontend, radix-ui]
skill: tech-mentor-frontend
status: stub
---

# Navegação por teclado

Toda função da página deve funcionar só com o teclado (Tab, Shift+Tab, Enter, Espaço, setas, Esc). É o centro do princípio **operável** da [[wiki/concepts/wcag]]:

- **2.1.1 Teclado (A):** todo conteúdo operável "por meio de um teclado sem necessitar de um timing específico para uso das teclas". A exceção é o que depende do caminho do movimento do usuário.
- **2.1.3 Teclado sem exceções (AAA):** o mesmo, sem essa exceção.

Fonte: [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]].

## Quem depende disso

Pessoas cegas, que não usam mouse; pessoas com baixa visão, que perdem o cursor; e quem tem tremor nas mãos (mesma fonte). Também quem está com o mouse quebrado: em [[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]], [[wiki/entities/joseph-oliveira|Joseph Oliveira]] chegou ao site pelo teclado, "mas o site não era nada acessível e eu não conseguia saber onde que eu tava".

## Teclado sem foco visível não basta

"Não saber onde estava" é falta de [[wiki/concepts/indicador-de-foco]] (2.4.7, AA). Chegar ao elemento e não ver onde se está dá o mesmo resultado prático que não chegar.

## Como quebra na wiki

- `div` ou `li` com `onClick` não recebe foco nem responde a Enter ([[wiki/concepts/acessibilidade]], seções da NLW e do FrontPUSH).
- `outline: none` sem substituto ([[wiki/concepts/indicador-de-foco]]).
- `order` do Flexbox e áreas do Grid mudam a ordem visual, mas o Tab segue a ordem do HTML.

## Componentes prontos

O documento da Rocketseat dá de "bônus" a [[wiki/entities/radix-ui]]: componentes React "que possuem navegação por teclado já implementadas". `[skill: tech-mentor-frontend]` Bibliotecas headless (Radix, React Aria, Headless UI) seguem os padrões de teclado do ARIA Authoring Practices Guide da [[wiki/entities/web-accessibility-initiative|WAI]]. Exemplos: setas num menu, Esc fecha o diálogo, foco preso no modal e devolvido ao fechar.

## Key Sources

- [[wiki/sources/rocketseat-acessibilidade-01-introducao-a-acessibilidade-na-web]]: o mouse quebrado
- [[wiki/sources/rocketseat-acessibilidade-01-anexo-documento-acessibilidade]]: 2.1.1 (A), 2.1.3 (AAA) e a Radix UI
- [[wiki/sources/rocketseat-acessibilidade-02-guidelines-de-acessibilidade]]: operável = teclado ou controle por voz
