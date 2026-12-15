---
type: entity
title: "pgvector"
aliases: ["PG Vector", "PGVector"]
date_created: 2026-10-06
date_updated: 2026-12-15
source_count: 3
tags: [postgresql, pgvector, vector-store, rag, extensao]
skill: tech-mentor-ai
status: stub
---

# pgvector

Extensão do [[wiki/concepts/postgresql]] que adiciona tipo vetorial e busca por similaridade, permitindo usar o Postgres como [[wiki/concepts/vector-store]]. No demo roda no [[wiki/entities/neon-database]]; o [[wiki/entities/spring-ai]] cria a tabela `vector_store` (`id`, `content`, `metadata`, `embedding`).

## Métrica, índice e limite de dimensões

Em [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]], a tabela usa `vector(1536)` com índice [[wiki/concepts/hnsw]] e distância cosseno. Do README (https://github.com/pgvector/pgvector) `[external]`:

- sem índice, a busca é **exata** ([[wiki/concepts/busca-de-vizinhos-mais-proximos|KNN]]); HNSW e IVFFlat são aproximados;
- o HNSW aceita até **2.000 dimensões** em `vector` e 4.000 em `halfvec`, então um embedding de 3072 precisa de `halfvec` ou de redução;
- a partir da 1.0, o *iterative index scan* vem ligado por padrão no HNSW.

## Key Sources

- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]]
- [[wiki/sources/rag-introducao-pipeline-completo]] — pgvector como opção viável que "aguenta bastante carga"
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — coluna de 1536 dimensões, HNSW e cosseno na demo
