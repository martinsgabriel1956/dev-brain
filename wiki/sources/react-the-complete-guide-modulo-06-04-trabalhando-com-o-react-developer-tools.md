---
type: source
title: "Trabalhando com o React Developer Tools (React: The Complete Guide, módulo 06, aula 04)"
aliases: ["Max React módulo 06 aula 04", "debugging-04-working-with-the-react-developer-tools", "React DevTools"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, debugging, react-devtools, devtools, props, state, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Trabalhando com o React Developer Tools (React: The Complete Guide, módulo 06, aula 04)

## TL;DR

Para ver o estado atual do app sem garimpar o DevTools comum, Max instala a extensão gratuita [[wiki/entities/react-developer-tools|React Developer Tools]] (Chrome Web Store, código no GitHub). Depois de reiniciar o Chrome, o DevTools ganha as abas **Components** e **Profiler**. Components mostra a árvore de componentes renderizados, com as [[wiki/concepts/props-react|props]] que cada um recebe, o state que gerencia e quem o renderizou. Dá para logar o componente no console, pular para o nó no Elements ou para o código na aba Sources, selecionar um elemento na página e cair no componente responsável, e **editar** props (`age` vira 30) e state (`showPersons: false` equivale a clicar no botão).

## Key Claims

- O React DevTools é para quando o DevTools comum é "inconveniente" para ler o estado do app.
- Components lista props e state de cada componente e quem o renderiza.
- Editar props e state ali testa cenários "sem precisar fixar nada no seu código".
- As configurações padrão "devem estar ok".

## Entities

- [[wiki/entities/react-developer-tools]], [[wiki/entities/chrome-devtools]], [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]]

## Concepts

- [[wiki/concepts/debugging]], [[wiki/concepts/props-react]], [[wiki/concepts/setstate]], [[wiki/concepts/breakpoint-de-depuracao]]

## Precisões e tensões com a wiki

- **Aula regravada:** as abas Components e Profiler são da v4 da extensão (2019); o resto do módulo é da época do React 16.0 (anexo com `react ^16.0.0-rc.3`) `[external]`. Confiança média quanto à data.
- **Profiler, não coberto aqui:** grava commits e mostra por que cada componente renderizou; é a ferramenta da skill para investigar re-renders `[skill: tech-mentor-frontend]` (`frameworks/react-performance.md`), ligada a [[wiki/concepts/react-memo]] e [[wiki/concepts/reconciliacao]].
- **Também para hooks:** em componentes de função, a aba mostra e edita os valores de cada hook (`useState`) `[external]`; ligação com [[wiki/concepts/useState]].
- `[external]` O componente selecionado fica disponível no console como `$r`.

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-06-05-usando-error-boundaries]]
