---
type: concept
title: "Tech Debt"
aliases: []
date_created: 2026-09-22
date_updated: 2026-12-11
source_count: 7
tags: [tech-debt]
skill: tech-mentor-leadership
status: stub
---

# Tech Debt

Stub criado durante sweep de lint (links quebrados) a partir de referências em 2 página(s) da wiki — conteúdo completo pendente de ingest dedicado.

## Contexto das citações

- Em [[wiki/concepts/ciclo-da-desgraca-software]]: [[wiki/concepts/tech-debt]] — dívida técnica como causa raiz do ciclo
- Em [[wiki/concepts/complexidade-como-estrategia]]: [[wiki/concepts/tech-debt]] — complexidade artificial acumula como dívida técnica

## Pendências

Página não nasceu de um ingest próprio; TL;DR acima é reconstruído apenas a partir do texto das páginas que a citam. Precisa de fonte dedicada para virar `draft`/`stable`.

## Caso: ACL que sobrevive à migração

[[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]]: camada anticorrupção que vira débito técnico após a migração; caso do job + tabela de DW. Ver [[wiki/concepts/acl-permanencia-como-debito-tecnico]].

## Até onde a analogia vale: a design payoff line

Em [[wiki/sources/design-stamina-hypothesis-martin-fowler]], Fowler chama a dívida técnica de "analogia fantástica", mas impõe um limite: negligenciar design economiza tempo agora e acumula dívida que desacelera depois, e contrair dívida só vale abaixo da [[wiki/concepts/design-stamina-hypothesis|design payoff line]]. Acima dela é como pegar um empréstimo e demorar tanto a usar o principal que os juros já passaram do ganho. Dois testes, então: o valor entregue supera os juros? A entrega está abaixo da linha?

## Key sources

- [[wiki/concepts/ciclo-da-desgraca-software]]
- [[wiki/concepts/complexidade-como-estrategia]]
- [[wiki/sources/3-erros-que-minam-confianca-como-dev-andre-casciotti]] — entregar com dívida é aceitável se for decisão consciente e alinhada com o time; correr por medo do prazo acumula dívida e bugs
- [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] — expor dívida ao chefe com impacto concreto (1h vira 5h) e sinalizar ao time o que ficou faltando ao entregar
- [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] — Caso: ACL que sobrevive à migração

- [[wiki/sources/como-acabar-com-inseguranca-ao-entregar-codigo-andre-casciotti]] — Gambiarra por pressa só é aceitável se consciente e reportada ([[wiki/concepts/escolhas-conscientes-sob-pressao]])
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]] — a gambiarra "para limpar depois" como falácia da lebre; posição mais dura que a de dívida consciente
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software]] — priorizar só comportamento gasta o valor maior, a estrutura; ver [[wiki/concepts/dois-valores-do-software]]
- [[wiki/sources/design-stamina-hypothesis-martin-fowler]] — fonte primária de Fowler sobre o limite da metáfora: dívida só compensa abaixo da design payoff line
