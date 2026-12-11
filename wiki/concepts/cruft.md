---
type: concept
title: "Cruft"
aliases: ["cruft", "deficiência de qualidade interna"]
date_created: 2026-12-11
date_updated: 2026-12-11
source_count: 1
tags: [tech-debt, qualidade-interna, martin-fowler]
skill: tech-mentor-leadership
status: draft
---

# Cruft

## TL;DR

Termo que [[wiki/entities/martin-fowler]] usa para o *objeto* da dívida técnica: deficiências de qualidade interna que tornam um sistema mais difícil de modificar e estender do que precisaria ser ([[wiki/sources/technical-debt-martin-fowler]]). [[wiki/concepts/tech-debt]] é a metáfora para lidar com ele; cruft é a coisa em si.

## Juros e principal

- **Juros:** o tempo extra que cada mudança custa por causa do cruft (feature de 4 dias que leva 6).
- **Principal:** o esforço para remover o cruft (5 dias de limpeza).
- Limpar compensa quando os juros evitados em mudanças futuras superam o principal. Só que nenhum dos três números é medido de forma objetiva, só estimado.

## Onde ele se acumula e onde atacar

O cruft cresce onde se muda código sem cuidar da qualidade interna, então áreas de muita atividade acumulam mais e pagam mais juros: tolerância zero ali. Área ruim e estável não cobra juros enquanto ninguém mexe. Mesmo critério de [[wiki/concepts/hotspot-analysis]]; a amortização aos poucos ([[wiki/concepts/boy-scout-rule]], [[wiki/concepts/refatoracao]]) concentra a limpeza naturalmente nessas áreas.

## Relacionados

[[wiki/concepts/tech-debt]] · [[wiki/concepts/entropia-de-software]] · [[wiki/concepts/design-stamina-hypothesis]] · [[wiki/concepts/quadrante-de-fowler]]

## Key sources

- [[wiki/sources/technical-debt-martin-fowler]] — definição, exemplo 4/6/9 dias, juros por uso e não por tempo
