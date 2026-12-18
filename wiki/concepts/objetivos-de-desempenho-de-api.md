---
type: concept
title: "Objetivos de Desempenho de API"
aliases: ["API KPIs", "métricas de API", "cinco objetivos de desempenho", "sucesso de API management"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [api-management, metricas, slo, analytics, developer-experience]
skill: tech-mentor-backend
status: draft
---

# Objetivos de Desempenho de API

Cinco perguntas para decidir o que é sucesso num programa de APIs, propostas em [[wiki/sources/o-que-e-api-management-red-hat]]. Analytics diz o que aconteceu; o objetivo diz se foi bom.

| Objetivo | O que a fonte diz | O que medir (leitura da wiki) |
|---|---|---|
| Confiabilidade | A API está disponível? Cita tempo fora do ar e cota | Disponibilidade e taxa de erro contra um [[wiki/concepts/slo]] |
| Flexibilidade | Opções do desenvolvedor; mais opções, mais custo | Difícil de medir; tempo para integrar, pedidos não atendidos |
| Qualidade | Comportamento conforme o esperado; satisfação | Quebras de [[wiki/concepts/contrato-de-api\|contrato]], chamados, pesquisa |
| Velocidade | Latência e throughput | p95 e p99 por endpoint |
| Custo | Melhor valor; recebe efeito dos outros quatro | Custo por chamada e por consumidor |

## Cuidados

- **Cota não é métrica de confiabilidade.** É uma política de [[wiki/concepts/rate-limiting]]. Ajuda a manter a API de pé, mas quem mede isso é a disponibilidade.
- **Throttling não deixa a API mais rápida para quem é limitado.** Protege a latência dos demais. Cache, sim, reduz a latência.
- **Os objetivos competem.** Mais flexibilidade custa mais; a própria fonte diz isso. Escolher dois ou três que importam é mais útil do que perseguir os cinco `[inferência]`.

## De onde vem a lista

Os cinco nomes (qualidade, velocidade, confiabilidade, flexibilidade e custo) são os objetivos de desempenho clássicos da administração de operações, do livro de Nigel Slack e coautores `[external]` ([capítulo](https://sk.sagepub.com/book/mono/embed/operations-management/chpt/operations-performance-objectives)), lido só por resumo de busca. A página da Red Hat não cita a origem; a ligação é inferência da wiki.

Comparar com o RED Method de [[wiki/concepts/observabilidade]], que cobre só confiabilidade e velocidade, porém com métricas prontas.

## Key Sources

- [[wiki/sources/o-que-e-api-management-red-hat]] — os cinco objetivos e as métricas sugeridas
