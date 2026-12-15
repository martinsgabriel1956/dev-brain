---
type: entity
title: "Spring AI"
aliases: ["Spring AI project"]
date_created: 2026-10-06
date_updated: 2026-12-15
source_count: 2
tags: [java, spring, spring-ai, rag, llm, framework]
skill: tech-mentor-ai
status: stub
---

# Spring AI

Projeto do ecossistema [[wiki/entities/spring-boot]] para integrar IA em aplicações Java. Peças usadas no demo de [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]]:

- **`VectorStore`**: abstração sobre bases vetoriais ([[wiki/entities/pgvector]]); `add` grava e a busca por similaridade recebe query, topK e filtro ([[wiki/concepts/vector-store]]).
- **`Document`**: id, conteúdo e metadados (o embedding fica na tabela; ver correção abaixo).
- **Modelos de embedding**: chamados automaticamente ao gravar/consultar (starter do Google/Gemini no exemplo).
- **`ChatClient`**: fluxo `prompt → user → call → content` sobre vários LLMs.

Versões no exemplo: Spring Boot 4, Java 25. Detalhes de API só pela narração **[external, não verificado: https://docs.spring.io/spring-ai/reference/]**.

## Busca semântica por dentro

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] mostra que `similaritySearch` primeiro passa a query pelo `EmbeddingModel` e só depois consulta o banco:

```java
vectorStore.similaritySearch(
    SearchRequest.builder()
        .query("Como criar uma API REST?")
        .topK(5)
        .similarityThreshold(0.7)
        .filterExpression("category == 'spring'")
        .build());
```

Configuração do pgvector (prefixo `spring.ai.vectorstore.pgvector`): `index-type` (padrão HNSW; `NONE` = busca exata), `distance-type` (padrão `COSINE_DISTANCE`), `dimensions` (se omitida, vem do modelo; mudar exige recriar a tabela) e `initialize-schema` (padrão `false`). Sem valores próprios, `SearchRequest` usa topK 4 e aceita qualquer similaridade. Documentação: https://docs.spring.io/spring-ai/reference/api/vectordbs/pgvector.html e https://docs.spring.io/spring-ai/reference/api/vectordbs.html `[external]`.

**Correção:** `Document` tem `id`, texto ou mídia, metadados e `score`. O embedding não faz parte dele; é gerado ao gravar e fica na coluna da tabela (https://docs.spring.io/spring-ai/docs/current/api/org/springframework/ai/document/Document.html) `[external]`.

## Key Sources

- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — `similaritySearch` por dentro, configuração do PGVector e demo com quatro consultas
