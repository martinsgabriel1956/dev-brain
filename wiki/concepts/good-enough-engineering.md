---
type: concept
title: "Good Enough Engineering (Software Bom o Bastante)"
aliases: ["software bom o bastante", "good-enough software", "bom o bastante", "faça da qualidade uma questão de requisitos", "dica 8 pragmatic programmer", "make quality a requirements issue"]
date_created: 2026-09-22
date_updated: 2026-12-14
source_count: 3
tags: [good-enough-engineering, pragmatic-programmer, qualidade, requisitos, trade-off, over-engineering]
skill: tech-mentor-leadership
status: draft
---

# Good Enough Engineering

Fazer software bom o bastante para o uso real, em vez de perseguir a perfeição. A fonte mais antiga na wiki é o Tópico 5 de [[wiki/entities/the-pragmatic-programmer]], "Software Bom o Bastante", que se apoia no artigo de Ed Yourdon *When good-enough software is best* (IEEE Software, 1995) [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]. As fontes da Listen Notes aplicam a ideia a startups: não over-engenheirar antes de ter usuários.

## O que "bom o bastante" é e não é

- **Não é** código desleixado. Todo sistema precisa atender aos requisitos dos usuários e a padrões básicos de desempenho, privacidade e segurança. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]
- **É** deixar os usuários participarem da decisão de quando o que foi produzido basta para eles. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]
- Depende do contexto: marca-passo, piloto automático ou biblioteca de baixo nível muito usada têm requisitos rígidos e pouca margem. Produto novo tem outras restrições (promessas do marketing, planos dos usuários, caixa).

## Dica 8: Faça da Qualidade uma Questão de Requisitos

Escopo e qualidade entram na conversa de requisitos ([[wiki/concepts/triade-escopo-tempo-custo-qualidade]]). Muitos usuários preferem algo com arestas hoje a uma versão polida daqui a um ano, que pode nem atender mais. Feedback cedo leva a uma solução final melhor. Os dois extremos são antiprofissionais: ignorar prazos e caixa para polir mais uma vez, e prometer prazo impossível cortando o básico de engenharia. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]

## Saiba a hora de parar

Como numa pintura, camadas demais estragam o trabalho. O programa nunca será perfeito; deixe-o se sustentar sozinho por um tempo. Ver [[wiki/concepts/perfeccionismo-em-devs]] e [[wiki/concepts/over-engineering]]. Os desafios do livro ligam o tema a *feature bloat* (cada recurso a mais traz bugs e vulnerabilidades) e perguntam se módulos fracamente acoplados chegam mais rápido à qualidade exigida do que um monólito acoplado. [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]

## Contexto das citações anteriores

- Em [[wiki/sources/listen-notes-good-enough-engineering]]: princípio de não over-engenheirar antes de ter usuários.
- Em [[wiki/sources/listen-notes-one-person-startup]]: não over-engenheirar antes de ter usuários.

## Conexões

[[wiki/concepts/over-engineering]] · [[wiki/concepts/yagni]] · [[wiki/concepts/perfeccionismo-em-devs]] · [[wiki/concepts/triade-escopo-tempo-custo-qualidade]] · [[wiki/concepts/programador-pragmatico]]

## Key sources

- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — Tópico 5 e Dica 8; fonte primária do conceito na wiki
- [[wiki/sources/listen-notes-good-enough-engineering]]
- [[wiki/sources/listen-notes-one-person-startup]]
