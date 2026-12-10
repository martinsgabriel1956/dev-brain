---
type: concept
title: "Duplicação Acidental"
aliases: ["accidental duplication", "duplicação acidental", "falsa duplicação", "código igual por coincidência"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_count: 1
tags: [single-responsibility, dry, acoplamento, clean-architecture, uncle-bob]
skill: tech-mentor-backend
status: stub
---

# Duplicação Acidental

## TL;DR

Dois trechos de código são iguais hoje, mas atendem a [[wiki/concepts/atores-do-sistema|atores]] diferentes e vão mudar por razões diferentes. Unificá-los em nome do [[wiki/concepts/dry]] acopla os atores, e uma mudança pedida por um quebra o outro. É o primeiro sintoma de violação do [[wiki/concepts/single-responsibility-principle|SRP]] no cap. 7 de *Clean Architecture* ([[wiki/entities/uncle-bob]]).

## O caso `regularHours`

`calculatePay` (contabilidade, CFO) e `reportHours` (RH, COO) calculam as horas normais da mesma forma. Os desenvolvedores, "com cuidado para não duplicar o código", extraem `regularHours`. O CFO pede para mudar o cálculo, o desenvolvedor não vê que `reportHours` também usa a função, e os relatórios do RH saem errados ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]).

## Como evitar

Separar o código de que atores diferentes dependem. Na solução do livro, `PayCalculator` e `HourReporter` ficam em classes que não se conhecem, e cada uma tem seu cálculo de horas. Se ficarem iguais, é coincidência, não duplicação de conhecimento.

## Relação com DRY

O DRY trata de conhecimento duplicado: a mesma regra escrita em dois lugares. A duplicação acidental é o caso contrário, regras diferentes que por ora têm o mesmo texto. A pergunta que separa os dois casos: se um mudar, o outro tem que mudar junto? Se não, não junte (leitura da wiki).

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12, o caso `regularHours` (o sintoma aparece sem nome na aula)
