---
type: entity
title: "Wedge (Shopify)"
aliases: ["wedge", "shopify wedge"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 1
tags: [shopify, ruby-on-rails, fitness-functions, acoplamento, monolito-modular, ferramenta-interna]
skill: tech-mentor-backend
status: stub
---

# Wedge (Shopify)

Ferramenta interna da [[wiki/entities/shopify]] (2017-2019) que mede quanto cada componente do monolito Rails está isolado dos outros. Ver [[wiki/sources/desconstruindo-o-monolito-shopify]].

## Como funciona

1. Durante o CI, uma ferramenta se pendura nos *tracepoints* do Ruby e grava o grafo de chamadas completo da suíte de testes.
2. Caller e callee são classificados por componente; só as chamadas que cruzam fronteira seguem adiante.
3. Junta-se análise estática: associações ActiveRecord e herança.
4. O Wedge julga cada item: **associação entre componentes sempre viola**; **chamada só é permitida ao que é explicitamente público**; herança teria regra parecida (não implementada em 2019).
5. Sai um score geral e a lista de violações por componente. Planejado: tendência do score no tempo e diffs explicando cada mudança.

## Por que importa

É uma [[wiki/concepts/fitness-functions|fitness function]] de [[wiki/concepts/acoplamento]] usada como medidor de progresso, não como gate que quebra o build. Medir em runtime foi a saída porque o Rails carrega todo o código globalmente e não há `import` explícito para inspecionar.

`[external, não verificado nesta ingestão]` Em 2020 a Shopify abriu o Packwerk, ferramenta estática de fronteiras, que parece ter assumido esse papel.

## Key sources

- [[wiki/sources/desconstruindo-o-monolito-shopify]]
