---
type: concept
title: "Janelas Quebradas (Não Conviva com Janelas Quebradas)"
aliases: ["broken windows", "teoria das janelas quebradas", "don't live with broken windows", "dica 5 pragmatic programmer", "feche com tapumes", "board it up"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [pragmatic-programmer, entropia-de-software, tech-debt, cultura-de-engenharia, qualidade-de-codigo]
skill: tech-mentor-leadership
status: draft
---

# Janelas Quebradas

**Dica 5** de [[wiki/entities/the-pragmatic-programmer]]: *Não Conviva com Janelas Quebradas*. Uma janela quebrada é um design ruim, uma decisão errada ou um trecho de código mal escrito deixado sem conserto. O efeito que importa é psicológico: a primeira falha ignorada sinaliza que ninguém se importa, e a equipe passa a aceitar a próxima. É o gatilho cultural da [[wiki/concepts/entropia-de-software]]. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]

## O mecanismo

O livro pega a analogia da criminologia urbana: um prédio com uma janela quebrada por muito tempo atrai outras, depois lixo, pichação e dano estrutural, até o abandono virar fato. No software, o equivalente é o "todo o resto desse código é uma porcaria, vou seguir a maré". Os autores dizem que a negligência acelera o apodrecimento mais do que qualquer outro fator e que a desesperança é contagiosa. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]

## O que fazer

1. Conserte assim que descobrir.
2. Sem tempo para consertar direito, **feche com tapumes** (*board it up*): comente o trecho problemático, mostre "Não Implementado", troque por dados fictícios. A ideia é conter o dano e mostrar que alguém está no controle.
3. **Primeiro, não cause danos.** Os bombeiros que estendem um tapete antes de entrar com as mangueiras: mesmo em crise de prazo, não seja o primeiro a sujar um código limpo.

## Diferença para o sapo fervido

Nas janelas quebradas a equipe *percebe* a degradação e desiste porque acha que ninguém liga. No [[wiki/concepts/sapo-fervido]] ninguém percebe a mudança. O primeiro é problema de cultura; o segundo, de atenção ao quadro geral. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]

## Ressalvas

- `[external, não verificado nesta ingest]` A teoria das janelas quebradas (Wilson e Kelling, 1982) é contestada como política de segurança pública, e o experimento do carro abandonado (Zimbardo, 1969) não é um estudo controlado. A dica se sustenta como heurística de cultura de equipe, não como lei.
- Em software há evidência de mecanismo parecido por outro caminho: [[wiki/concepts/cruft]] cresce onde o código muda sem cuidado ([[wiki/sources/technical-debt-martin-fowler]]) e a [[wiki/concepts/complexidade-incremental]] é soma de pequenas concessões aceitas uma a uma ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]).
- "Feche com tapumes" é parente do registro explícito de dívida da skill tech-mentor-leadership (*debt register*, *Boy Scout Rule*): a janela continua quebrada, mas fica visível e contida `[skill: tech-mentor-leadership]`.

## Conexões

[[wiki/concepts/entropia-de-software]] · [[wiki/concepts/tech-debt]] · [[wiki/concepts/refatoracao]] · [[wiki/concepts/sapo-fervido]] · [[wiki/concepts/programador-pragmatico]]

## Key Sources

- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]
