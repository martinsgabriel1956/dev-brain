---
type: source
title: "Encontrando erros lógicos com o Chrome DevTools e source maps (React: The Complete Guide, módulo 06, aula 03)"
aliases: ["Max React módulo 06 aula 03", "debugging-03-finding-logical-errors"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [react, debugging, erro-logico, source-map, breakpoint, devtools, curso, frontend]
skill: tech-mentor-frontend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/react-the-complete-guide-modulo-06-03-encontrando-erros-logicos.md"
source_url: ""
author: "Maximilian Schwarzmüller"
date_published: ""
date_ingested: 2026-12-04
---

# Encontrando erros lógicos com o Chrome DevTools e source maps (React: The Complete Guide, módulo 06, aula 03)

## TL;DR

Novo erro plantado: no `findIndex` do `nameChangedHandler`, `p.userId === id` em vez de `p.id`. Nada é lançado, porque comparar `undefined` é válido; só nenhuma pessoa casa, o nome não atualiza e o [[wiki/concepts/two-way-binding]] quebra em silêncio ([[wiki/concepts/erro-logico]]). Max abre a aba Sources do [[wiki/entities/chrome-devtools|Chrome DevTools]], acha o código original sob `localhost` → `src` graças aos [[wiki/concepts/source-map|source maps]] ("arquivos de tradução"), põe um [[wiki/concepts/breakpoint-de-depuracao|breakpoint]] no handler, digita, dá *step into* no `findIndex` e vê `p.id = 'asfa1'` enquanto `p.userId` é `undefined`.

## Key Claims

- Erro lógico não dá mensagem: "de algum jeito não está funcionando".
- Acessar propriedade inexistente devolve `undefined` sem lançar ([[wiki/concepts/null-e-undefined]]).
- Source maps deixam debugar "o código que você escreveu, mesmo que não seja o código rodando no navegador" (otimizado e empacotado pelo [[wiki/entities/webpack]]).
- Na pausa, o input já mostra o "i" digitado, porque é o comportamento padrão do elemento e o React ainda não sobrescreveu.
- Passar o mouse sobre o objeto mostra só `id`, nenhum `userId`.

## Entities

- [[wiki/entities/maximilian-schwarzmuller]], [[wiki/entities/react-the-complete-guide]], [[wiki/entities/chrome-devtools]], [[wiki/entities/webpack]]

## Concepts

- [[wiki/concepts/erro-logico]], [[wiki/concepts/source-map]], [[wiki/concepts/breakpoint-de-depuracao]], [[wiki/concepts/debugging]], [[wiki/concepts/two-way-binding]], [[wiki/concepts/null-e-undefined]]

## Precisões e tensões com a wiki

- **Concorda com o JavaScript Ninja:** mesma aba Sources, mesmo breakpoint no número da linha e step into de [[wiki/sources/javascript-ninja-debug-parte-3]]; o source map é o mesmo de [[wiki/sources/javascript-ninja-sourcemaps-e-uso-correto-do-ternario]], só que gerado pelo build do CRA em vez do UglifyJS.
- **Atalhos não usados na aula** `[external]`: breakpoint condicional (`p.userId === undefined`) ou logpoint evitariam pausar a cada tecla; `debugger` no handler faz o mesmo sem procurar o arquivo.
- **TypeScript de novo:** `p.userId` num tipo `Person` sem esse campo não compila `[skill: tech-mentor-frontend]`.
- **Source map em produção:** a skill recomenda `sourcemap: 'hidden'` e envio ao Sentry, não publicar o `.map` `[skill: tech-mentor-frontend]` (`frontend-devtools.md`).

## Continuação

- [[wiki/sources/react-the-complete-guide-modulo-06-04-trabalhando-com-o-react-developer-tools]]
