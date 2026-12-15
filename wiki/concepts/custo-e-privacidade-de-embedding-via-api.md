---
type: concept
title: "Custo e Privacidade de Embedding via API"
aliases: ["trade-off embedding proprietário", "enviar dados à API de embedding"]
date_created: 2026-10-14
date_updated: 2026-12-15
source_count: 2
tags: [embeddings, privacidade, custo, api, seguranca, lgpd]
skill: tech-mentor-ai
status: draft
---

# Custo e Privacidade de Embedding via API

Duas desvantagens de adotar um embedding proprietário como o [[wiki/entities/gemini-embedding-2]]:

1. **Custo por chamada** de API (vs. modelos open source separados, sem custo por chamada mas com mais pipeline para manter).
2. **Dados saem da empresa:** documentos precisam ser enviados à API do provedor. O apresentador suspeita que os termos autorizem uso para treino, mas **não os leu** (especulação; conferir os ToS). Para documentos sensíveis ele descarta o uso ("não dá para confiar nas big techs").

Relaciona-se a [[wiki/concepts/confidencialidade-de-dados-em-prompts-ia]] e [[wiki/concepts/lgpd]]. Em RAG, embeddings de documentos também vazam conteúdo ao provedor; alternativa: modelo de embedding self-hosted ([skill: tech-mentor-ai] cita BGE-M3, gratuito, em `embeddings-semantic-search.md`). Ver [[wiki/concepts/embedding-multimodal]].

## Vetor também é dado sensível

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] ensina que "vetor não volta a ser texto". Vale para o funcionamento do banco, não como proteção. O ataque Vec2Text recuperou exatamente 92% de textos de 32 tokens a partir do embedding (Morris et al., EMNLP 2023, https://arxiv.org/abs/2310.06816) `[external]`. O resultado piora com textos maiores, mas os autores recomendam dar ao embedding o mesmo cuidado do texto original. Na prática: controle de acesso, criptografia e exclusão valem também para a coluna de vetores.

**Custo de troca:** re-embedar 100M de documentos são até 100M de chamadas ([[wiki/concepts/migracao-de-modelo-de-embedding]]).

## Key sources

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]]
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — "vetor não volta a ser texto" (ressalva acima); custo de API ao trocar de modelo
