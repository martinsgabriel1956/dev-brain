---
type: concept
title: "Similaridade de Cosseno"
aliases: ["cosine similarity", "distância de cosseno"]
date_created: 2026-09-29
date_updated: 2026-12-15
source_count: 3
tags: [embeddings, busca-semantica, similaridade, algebra-linear]
skill: tech-mentor-ai
status: stub
---

# Similaridade de Cosseno

Métrica que compara dois vetores pelo ângulo entre eles (quanto mais alinhados, mais similares). Na [[wiki/concepts/busca-semantica]], compara o embedding da pergunta com os embeddings dos chunks; os mais próximos formam o [[wiki/concepts/top-k-retrieval|top-K]].

A fonte ([[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]]) só a nomeia como "a conta, no geral", e nota que o tema pede noção de álgebra linear. Sem detalhes de fórmula na fonte.

Ver [[wiki/concepts/embedding-vectors]] para o que os vetores representam.

## Cosseno × euclidiana

Em [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]], cosseno é o **ângulo** entre os vetores e euclidiana é a **distância entre as pontas**. A métrica mede; quem encontra os vizinhos é o algoritmo ([[wiki/concepts/busca-de-vizinhos-mais-proximos]]).

```
cos(a, b) = (a · b) / (|a| · |b|)     distância de cosseno = 1 − cos(a, b)
```

As duas podem discordar. Nos vetores didáticos do slide, prédio e carro estão longe pela euclidiana (96,5), mas o cosseno é 0,80, porque apontam para direções parecidas com tamanhos diferentes (cálculo próprio).

Com vetores normalizados (comprimento 1), cosseno, produto interno e euclidiana dão o mesmo ranking. Nesse caso a documentação do Spring AI sugere euclidiana ou produto interno por desempenho (https://docs.spring.io/spring-ai/reference/api/vectordbs/pgvector.html) `[external]`. Atenção: o `gemini-embedding-001` fora de 3072 dimensões não vem normalizado (https://ai.google.dev/gemini-api/docs/embeddings) `[external]`.

## Key sources

- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — cosseno como ângulo, euclidiana como distância entre as pontas; cosseno na demo

## Adição (2026-10-14)

O vídeo afirma que o cosseno é a métrica normalmente usada; vale para vetores multimodais ([[wiki/concepts/embedding-multimodal]]) e para vetores de CNN ([[wiki/concepts/busca-visual-por-similaridade]]).

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — cosseno (ou euclidiana) como métrica usual entre vetores de mídias distintas e em busca visual com CNN
