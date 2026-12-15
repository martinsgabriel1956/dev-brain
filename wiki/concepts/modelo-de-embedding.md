---
type: concept
title: "Modelo de Embedding"
aliases: ["embedding model", "modelos de embedding", "text embedding model"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_count: 1
tags: [embeddings, transformer, busca-semantica, rag, modelo]
skill: tech-mentor-ai
status: draft
---

# Modelo de Embedding

Modelo que recebe um conteúdo (frase, chunk, imagem) e devolve **um vetor de tamanho fixo** que representa seu significado. É ele que põe textos parecidos em coordenadas próximas; a métrica só mede essa proximidade e o [[wiki/concepts/vector-store]] só armazena e encontra.

## Não é a LLM do chat

Comparação de [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]:

| | LLM | Modelo de embedding |
|---|---|---|
| Objetivo de treino | prever o próximo token | aproximar textos de sentido parecido e afastar os diferentes |
| Saída | texto, token a token | um vetor de tamanho fixo |
| Tamanho típico | bilhões de parâmetros | 100–500 milhões |
| Endpoint | `/chat/completions` | `/embeddings` |

Os dois usam a [[wiki/concepts/transformer-architecture]]. Alguns modelos de embedding derivam de LLMs (`gemini-embedding-001` vem da família Gemini), mas são treinados à parte. O tamanho é tendência, não regra: o E5-mistral-7b tem bilhões de parâmetros `[skill: tech-mentor-ai]`.

O treino de "aproximar e afastar" é o aprendizado contrastivo, feito com pares de textos relacionados e não relacionados `[skill: tech-mentor-ai]`. As regiões do espaço emergem daí, sem ninguém programá-las.

## Embedding de frase × embedding de token

A [[wiki/concepts/embedding-vectors|tabela de embeddings de token]] é a primeira camada de um Transformer: um vetor fixo por token, igual em qualquer frase. O modelo de embedding lê o texto inteiro, passa pela [[wiki/concepts/self-attention]] e resume tudo em um vetor. Por isso "sentei no banco da praça" e "fui ao banco retirar dinheiro" ficam em regiões diferentes, mesmo com a palavra repetida.

## Dimensão

| Modelo | Dimensões |
|---|---|
| `nomic-embed-text` | 768 |
| `text-embedding-3-small` (OpenAI) | 1536 |
| `gemini-embedding-001` (Google) | 3072 por padrão, configurável de 128 a 3072 |

O comprimento do texto não muda o tamanho do vetor. A dimensão entra no schema do banco. Mais dimensões não garantem mais qualidade: ver [[wiki/concepts/reducao-de-dimensoes-de-embedding]].

## Limite de entrada

O texto que passa do limite do modelo precisa de [[wiki/concepts/chunking]]. O `gemini-embedding-001` aceita 2.048 tokens por entrada (https://ai.google.dev/gemini-api/docs/embeddings) `[external]`.

## Escolha

O modelo é difícil de trocar depois ([[wiki/concepts/migracao-de-modelo-de-embedding]]). Antes de indexar, vale testar com dados próprios e no idioma da base, e decidir entre API e self-hosted ([[wiki/concepts/custo-e-privacidade-de-embedding-via-api]]).

## Key Sources

- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — comparação com a LLM, dimensão fixa e as três responsabilidades (modelo, similaridade, banco)
