---
type: concept
title: "Migração de Modelo de Embedding"
aliases: ["trocar o modelo de embedding", "re-embedding", "reindexação vetorial", "contrato da base vetorial"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [embeddings, vector-store, migracao, hnsw, custo, operacao]
skill: tech-mentor-ai
status: draft
---

# Migração de Modelo de Embedding

Trocar o [[wiki/concepts/modelo-de-embedding]] de uma base vetorial em uso obriga a refazer todos os vetores. Cada modelo tem seu próprio espaço, e vetores de modelos diferentes não são comparáveis, **mesmo com a mesma dimensão**.

## O contrato da base

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] trata quatro valores como um contrato fixado na criação:

```
embedding_model = gemini-embedding-001
dimension       = 1536
distance        = cosine
index           = HNSW
```

Ingestão e consulta precisam respeitar o mesmo contrato. Dimensão errada falha na gravação. **Modelo errado com a mesma dimensão não dá erro nenhum**: a busca responde, só que com vizinhos sem sentido `[inferência]`. Por isso vale gravar o nome do modelo junto dos vetores.

## O que a troca exige

1. Re-embedar toda a base a partir do `content` original. É mais um motivo para guardá-lo no [[wiki/concepts/vector-store]].
2. Reconstruir o índice [[wiki/concepts/hnsw]], criado sobre os vetores antigos.
3. Pagar a API e o tempo de processamento, e ter um plano de migração.

O vídeo estima 100M de documentos ≈ 100M de chamadas. É o pior caso, porque APIs aceitam lotes; por outro lado, cada documento pode virar vários chunks.

Caso real: o Google declara incompatíveis os espaços do `gemini-embedding-001` e do [[wiki/entities/gemini-embedding-2]] e manda re-embedar tudo na migração (https://ai.google.dev/gemini-api/docs/embeddings) `[external]`.

## Sem downtime

`[skill: tech-mentor-ai]` (`vector-db-production.md`) Padrão blue-green:

1. Criar uma coleção ou coluna nova, com o modelo novo.
2. Gravar nas duas (dual write) enquanto a base antiga é reprocessada em segundo plano.
3. Comparar a qualidade nas duas com as mesmas consultas.
4. Trocar o alias, ou a leitura, de uma vez.
5. Apagar a antiga depois.

A consulta muda de modelo no mesmo momento em que muda de coleção. A ideia é a mesma da [[wiki/concepts/schema-migration]] em fases.

## Key Sources

- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — contrato da base vetorial e os quatro custos da troca
