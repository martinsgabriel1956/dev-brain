---
type: concept
title: "Vector store"
aliases: ["embedding store", "banco vetorial", "base vetorial", "vector database"]
date_created: 2026-10-06
date_updated: 2026-12-15
source_count: 3
tags: [rag, vector-store, embeddings, banco-de-dados, similaridade]
skill: tech-mentor-ai
status: draft
---

# Vector store

Base que guarda **embeddings** junto ao conteúdo e metadados e responde a consultas por **similaridade** (vizinhos mais próximos), não por igualdade como SQL. Opções citadas: [[wiki/entities/pgvector]] (extensão do [[wiki/concepts/postgresql]]) e Pinecone.

## Estrutura de um registro

`id`, `content` (texto), `metadata`, `embedding`. É o desenho da tabela `vector_store` que o [[wiki/entities/spring-ai]] usa (o tipo `Document` dele não carrega o embedding). Ver também [[wiki/concepts/chunking]].

## Uso

- Escrita: [[wiki/concepts/indexacao-vetorial]].
- Leitura: [[wiki/concepts/recuperacao-com-filtro-de-metadados]] (query + topK + filtro). Ver [[wiki/concepts/top-k-retrieval]].

Comparação de bancos e tuning (HNSW, multi-tenancy): [[wiki/concepts/rag-arquitetura-avancada]].

## Encontrar × responder

"O embedding serve para encontrar. O conteúdo serve para responder" ([[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]). O banco acha o vetor mais próximo e devolve o `content` salvo ao lado; ele não traduz vetor em texto. Guardar o original também é o que permite refazer a base numa [[wiki/concepts/migracao-de-modelo-de-embedding]].

- **A dimensão faz parte do schema:** um vetor de 768 não entra em coluna `vector(1536)`.
- **O banco não cria a proximidade.** Quem aproxima é o [[wiki/concepts/modelo-de-embedding]]; o banco armazena e encontra, com [[wiki/concepts/busca-de-vizinhos-mais-proximos|KNN exato ou ANN]] ([[wiki/concepts/hnsw]]).

## Key Sources

- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — o que a base guarda (content, embedding, metadata), dimensão no schema, encontrar × responder

## Adição (2026-10-14)

Com embeddings multimodais um item pode ter mais de um vetor (imagem, metadados); mais dimensões, mais armazenamento: [[wiki/concepts/reducao-de-dimensoes-de-embedding]].

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — vários vetores por item (imagem + metadados) e custo de armazenar 3072 dimensões
