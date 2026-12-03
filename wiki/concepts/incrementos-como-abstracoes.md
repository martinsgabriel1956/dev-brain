---
type: concept
title: "Incrementos como Abstrações"
aliases: ["incrementos devem ser abstrações", "abstractions, not features", "abstrações, não funcionalidades", "units of development should be abstractions", "projetar a abstração de uma vez"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 1
tags: [design, ousterhout, agil, tdd, desenvolvimento-incremental, abstracao, programacao-estrategica]
skill: tech-mentor-backend
status: draft
---

# Incrementos como Abstrações

Regra de [[wiki/entities/john-ousterhout]] no cap. 19 ([[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]]): desenvolver de forma incremental é bom, mas **os incrementos devem ser abstrações, não funcionalidades**. Pode-se adiar todo pensamento sobre uma abstração até que uma funcionalidade a exija. Quando exigir, ela é projetada de uma vez, de forma limpa e um tanto de uso geral, "ou pelo menos o suficiente para fornecer um conjunto razoavelmente abrangente de funções principais", e não montada em pedaços ao longo de várias funcionalidades.

## O que ela corrige

| Prática | O que vira o incremento | Risco segundo a 19 |
|---|---|---|
| Ágil focado em *features* (19.2) | uma funcionalidade | adiar o design para ter software funcionando logo; tático |
| "Mínimo de uso específico, refatore depois" (19.2) | o caso de hoje | é o [[wiki/concepts/yagni]] aplicado à interface; acumula complexidade |
| [[wiki/concepts/tdd]] (19.4) | um teste | "inserir de qualquer jeito" a próxima funcionalidade; não há momento óbvio para design |

Nos três casos a abstração nasce aos pedaços, e as peças não se encaixam. É a [[wiki/concepts/programacao-tatica-vs-estrategica|programação tática]] vista do lado do processo.

## Onde fica no livro

- Concorda com o incremental contra o cascata ([[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]): ninguém visualiza o sistema inteiro no início, então cada incremento adiciona abstrações e refatora as existentes.
- Projetar de uma vez combina com [[wiki/concepts/projetar-duas-vezes]] (comparar alternativas antes de escolher) e com o cap. 15 (comentário de interface antes do corpo).
- "Um tanto de uso geral" é o cap. 6 ([[wiki/concepts/modulo-de-proposito-geral]]).
- O oposto formal é o [[wiki/concepts/emergent-design]] do TDD, em que o design surge um teste de cada vez.

## Nuances

- Não é [[wiki/concepts/bduf]]. O adiamento continua permitido até a abstração ser necessária; o que muda é o tamanho do passo quando ela chega.
- O ciclo do TDD tem a etapa *refactor*, que é o momento de design que a 19.4 diz faltar. A regra de Ousterhout responde a outra coisa: refatorar aos pedaços não equivale a desenhar a abstração inteira. Leitura da wiki.
- `[skill: tech-mentor-backend]` O *shaping* do Shape Up (`references/software-craftsmanship.md`), em que seniors definem problema e solução em alto nível antes do ciclo, é um paralelo de processo: decide-se a forma antes de construir. A ligação é da wiki.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.2 e 19.4: a regra em primeira mão
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — resumo do cap. 19 com a citação em inglês
