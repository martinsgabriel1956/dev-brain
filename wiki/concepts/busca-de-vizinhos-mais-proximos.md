---
type: concept
title: "Busca de Vizinhos Mais Próximos (KNN × ANN)"
aliases: ["KNN", "ANN", "k-nearest neighbors", "approximate nearest neighbor", "K vizinhos mais próximos", "vizinho mais próximo aproximado"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [busca-semantica, knn, ann, hnsw, algoritmo, recall, vector-store]
skill: tech-mentor-ai
status: draft
---

# Busca de Vizinhos Mais Próximos (KNN × ANN)

Dado o vetor da consulta, encontrar os K vetores mais próximos da base. É o algoritmo por trás da [[wiki/concepts/busca-semantica]]. Toda busca combina duas escolhas independentes: a **métrica**, que mede a proximidade ([[wiki/concepts/similaridade-de-cosseno|cosseno]], euclidiana), e o **algoritmo**, que encontra os vizinhos.

## Exato × aproximado

| | KNN exato | ANN |
|---|---|---|
| Como | compara com todos os vetores e ordena | explora só uma parcela relevante do espaço |
| Resultado | correto e garantido | pode perder algum vizinho |
| Custo | cresce linearmente com a base | milissegundos com milhões de vetores |
| Uso | base pequena, gabarito de teste | produção em grande volume |

Conta de [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]: 300 dimensões × 10 milhões de vetores = **3 bilhões** de cálculos por consulta no KNN exato. É uma [[wiki/concepts/algoritmos-de-busca|busca linear]] em que cada comparação custa o número de dimensões: O(n · d).

## "Perder precisão" quer dizer recall

O ANN não erra a distância: ele pode não visitar um vizinho verdadeiro. A medida é o **recall@K**, a fração dos K vizinhos exatos que o índice devolveu. Mede-se rodando as mesmas consultas com e sem índice, prática que o README do pgvector recomenda (https://github.com/pgvector/pgvector) `[external]`.

Não confundir com relevância: até o KNN exato traz resultado ruim se o embedding ou o chunk forem ruins.

## Índices ANN

- **[[wiki/concepts/hnsw]]:** grafo em camadas. Melhor relação velocidade × recall, mais memória e construção mais lenta.
- **IVFFlat:** divide os vetores em listas e busca nas mais próximas. Constrói mais rápido e gasta menos memória, com desempenho de consulta pior `[external: README do pgvector]`.

## Quando não usar ANN

O [[wiki/entities/pgvector]] faz busca **exata por padrão**; o ANN só entra depois de criar um índice `[external: README do pgvector]`. Base pequena, ou filtro de metadados que deixa poucas linhas, costuma funcionar bem com a busca exata, sem o risco de perder vizinhos.

## Homônimo

Em machine learning, KNN também é um classificador, que decide a classe pelo voto dos K vizinhos. A busca é a mesma; aqui não há classificação.

## Key Sources

- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — KNN como força bruta, ANN como troca de precisão por velocidade, algoritmo + métrica
