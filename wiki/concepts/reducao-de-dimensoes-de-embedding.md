---
type: concept
title: "Redução de Dimensões de Embedding"
aliases: ["projeção de embedding", "dimensões de embedding", "matryoshka embeddings"]
date_created: 2026-10-14
date_updated: 2026-12-15
source_count: 2
tags: [embeddings, dimensoes, custo, armazenamento]
skill: tech-mentor-ai
status: draft
---

# Redução de Dimensões de Embedding

Pedir ao modelo de embedding **menos dimensões** do que o máximo (ex.: metade ou um quarto de 3072). No [[wiki/entities/gemini-embedding-2]], segundo o vídeo, o modelo sempre calcula as 3072 e **projeta** para o tamanho pedido; o Google recomenda o máximo porque mais dimensões = mais informação, ao custo de mais armazenamento e busca mais pesada em [[wiki/concepts/vector-store]].

## Trade-off

Menos dimensões → menos memória/latência e menor recall. [skill: tech-mentor-ai] `embeddings-semantic-search.md` traz o padrão *Matryoshka Embeddings (MRL)* no `text-embedding-3-large` (3072 → 256 dims, ~12× menos storage, recall@10 de 0,92 → 0,81 no exemplo da skill); medir no próprio dataset. Não foi dito no vídeo que o Gemini use MRL. Ver [[wiki/concepts/embedding-vectors]].

## Mais dimensões, mais precisão?

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] afirma que sim: cada dimensão é um eixo a mais para separar significados. Como regra geral, não se sustenta. O Google publica o MTEB dos embeddings Gemini por dimensão (https://ai.google.dev/gemini-api/docs/embeddings) `[external]`; a página não diz a qual modelo a tabela se refere:

| Dimensões | 2048 | 1536 | 768 | 512 | 256 | 128 |
|---|---|---|---|---|---|---|
| MTEB | 68,16 | 68,17 | 67,99 | 67,55 | 66,19 | 63,31 |

O ganho satura: de 768 para 2048 são 0,17 ponto, com 2,7× mais armazenamento. A perda só aparece de verdade nas dimensões baixas. E comparar 768 de um modelo com 3072 de outro mede o modelo, não a dimensão.

**O banco também limita.** O [[wiki/concepts/hnsw]] do [[wiki/entities/pgvector]] aceita até 2.000 dimensões no tipo `vector`. É o motivo provável `[inferência]` de a demo usar o `gemini-embedding-001` em 1536, e não em 3072. Ao reduzir esse modelo, normalize o vetor, a menos que a métrica seja cosseno.

## Key sources

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — "mais dimensões, mais precisão" (ressalva acima); `gemini-embedding-001` em 1536 na demo
