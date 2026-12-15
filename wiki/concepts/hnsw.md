---
type: concept
title: "HNSW (Hierarchical Navigable Small World)"
aliases: ["HNSW", "Hierarchical Navigable Small World", "índice HNSW"]
date_created: 2026-09-22
date_updated: 2026-12-15
source_count: 2
tags: [hnsw, ann, vector-store, indice, grafo, busca-semantica]
skill: tech-mentor-ai
status: draft
---

# HNSW (Hierarchical Navigable Small World)

Índice de [[wiki/concepts/busca-de-vizinhos-mais-proximos|busca aproximada (ANN)]] que organiza os vetores em um **grafo de várias camadas**. Evita comparar a consulta com a base inteira.

## Como funciona

Em [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]: a busca navega rápido pelas camadas gerais, encontra a região certa e refina nas camadas abaixo até chegar ao top-K.

O artigo original (Malkov e Yashunin, https://arxiv.org/abs/1603.09320) `[external]` detalha:

- cada vetor é um nó ligado a vizinhos próximos;
- a camada máxima de cada nó é sorteada, com probabilidade que cai exponencialmente, então as camadas de cima têm poucos nós e ligações longas;
- a busca começa no topo e desce, com custo que cresce de forma logarítmica;
- a estrutura lembra uma skip list, com grafos no lugar das listas.

Analogia `[inferência]`: rodovia, avenida, rua.

## Parâmetros

| Parâmetro | O que controla | Padrão no pgvector |
|---|---|---|
| `m` | máximo de ligações por nó em cada camada | 16 |
| `ef_construction` | candidatos avaliados ao construir o grafo | 64 |
| `ef_search` | candidatos avaliados na consulta | 40 |

Valores maiores melhoram o recall e custam memória, tempo de construção ou latência. `ef_search` pode mudar por consulta, sem reconstruir o índice. Padrões do README do pgvector (https://github.com/pgvector/pgvector) `[external]`.

```sql
CREATE INDEX ON documents
USING hnsw (embedding vector_cosine_ops);
```

A classe de operador fixa a métrica: um índice `vector_cosine_ops` não atende consulta por distância euclidiana.

## Limites práticos

- No [[wiki/entities/pgvector]], até 2.000 dimensões no tipo `vector` e 4.000 em `halfvec` `[external: README]`.
- Consome muita RAM: ~8 GB para 1 milhão de vetores de 1536 dimensões `[skill: tech-mentor-ai]`.
- Trocar o modelo de embedding obriga a reconstruir o índice: [[wiki/concepts/migracao-de-modelo-de-embedding]].
- Filtro de metadados combinado com índice aproximado pode devolver menos de K resultados; o pgvector 1.0 atenua isso com *iterative index scan*: [[wiki/concepts/recuperacao-com-filtro-de-metadados]].

## Key sources

- [[wiki/sources/rag-retrieval]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — HNSW como tipo de ANN, grafo hierárquico e refinamento por camadas; usado na demo com pgvector
