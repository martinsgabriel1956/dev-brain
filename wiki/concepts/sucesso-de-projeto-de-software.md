---
type: concept
title: "Sucesso de Projeto de Software"
aliases: ["fracasso de projeto de software", "project success", "project failure", "definição de sucesso de projeto"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 1
tags: [gestao-de-projetos, estimativas, metricas, roi, negocio]
skill: tech-mentor-leadership
status: draft
---

# Sucesso de Projeto de Software

**TL;DR:** Cumprir prazo, custo e escopo mede se o plano estava certo, não se o projeto valeu a pena. Para [[wiki/entities/martin-fowler]], sucesso é valor para o negócio em relação ao custo, mesmo que isso não se meça com precisão [[wiki/sources/what-is-failure-martin-fowler]].

## Duas perguntas diferentes

| Pergunta | O que mede | Quem falha se der errado |
|---|---|---|
| Saiu no prazo, no custo e com o escopo previsto? | Acerto do plano | A [[wiki/concepts/estimativas-de-software\|estimativa]] |
| Valeu mais do que custou? | Valor de negócio | O projeto |

As respostas são independentes. O Windows 95 falhou na primeira e venceu na segunda [[wiki/sources/what-is-failure-martin-fowler]]. O caso inverso também existe: projetos dentro do prazo, do custo e do escopo que não devolvem valor, relatados pelo próprio [[wiki/entities/standish-group]] em 2015 `[external]` ([InfoQ](https://www.infoq.com/articles/standish-chaos-2015)).

## Por que o primeiro critério domina

Prazo e custo são fáceis de contar. O retorno sobre o investimento seria a medida certa, mas quase nunca se consegue calcular; sobra um julgamento de satisfação relativa ao custo [[wiki/sources/what-is-failure-martin-fowler]]. É o mesmo desvio de [[wiki/concepts/output-vs-outcome]]: usa-se o número disponível no lugar do que importa.

## Como ler "X% dos projetos fracassam"

1. **Procure a definição.** No CHAOS de 2001, *failed* era só o projeto cancelado ou nunca implantado (23%); o entregue com atraso ou custo maior era *challenged* (49%) `[external]` ([Extreme CHAOS](https://www.cin.ufpe.br/~gmp/docs/papers/extreme_chaos2001.pdf)).
2. **Não leia "não teve sucesso" como "fracassou".**
3. **Pergunte de onde veio a estimativa.** Uma meta imposta ou otimista produz "fracasso" sem nada ter dado errado na execução `[inferência]`.

## Limites

- Há projetos em que a data faz parte do valor (obrigação legal, evento, janela de mercado). Neles, atrasar pode ser fracasso de verdade `[inferência]`; o post não trata disso.
- "A estimativa falhou" não absolve o time: o atraso tem custo, e o custo entra na segunda pergunta `[inferência]`.

## Relacionados

[[wiki/concepts/estimativas-de-software]] · [[wiki/concepts/triade-escopo-tempo-custo-qualidade]] · [[wiki/concepts/output-vs-outcome]] · [[wiki/concepts/goodharts-law]] · [[wiki/concepts/dev-e-negocio]] · [[wiki/concepts/planning-fallacy]]

## Key Sources

- [[wiki/sources/what-is-failure-martin-fowler]] — origem da página: o CHAOS report mede fracasso de estimativa, não de projeto
