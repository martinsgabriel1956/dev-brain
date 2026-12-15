---
type: concept
title: "RAG em três etapas (recuperar, aumentar, gerar)"
aliases: ["retrieve augment generate", "pipeline RAG de três etapas", "RAG"]
date_created: 2026-10-06
date_updated: 2026-12-15
source_count: 3
tags: [rag, retrieval, prompt, llm, pipeline]
skill: tech-mentor-ai
status: draft
---

# RAG em três etapas

Decomposição didática do RAG (geração aumentada por recuperação) em **Retrieval → Augmentation → Generation**:

1. **Recuperação:** a entrada vira embedding e a [[wiki/concepts/busca-semantica|busca por similaridade]] traz os top-K trechos do [[wiki/concepts/vector-store]] ([[wiki/concepts/recuperacao-com-filtro-de-metadados]]).
2. **Aumento:** monta-se o [[wiki/concepts/prompt-aumentado-rag|prompt aumentado]]: entrada + contexto recuperado + regras.
3. **Geração:** o LLM responde com base nesse prompt; reduz, mas não elimina, a [[wiki/concepts/alucinacao-llm|alucinação]].

Antes das três etapas existe a fase offline de [[wiki/concepts/indexacao-vetorial]] (chunking, embedding, gravação). Esta página cobre o desenho básico; técnicas de produção (re-ranking, HyDE, híbrida) estão em [[wiki/concepts/rag-arquitetura-avancada]] e [[wiki/concepts/hybrid-search]].

## Origem

Padrão "recuperar, então gerar" de [[wiki/entities/danqi-chen]] (2017); termo RAG de [[wiki/entities/patrick-lewis]] (2020), segundo a fonte (datas **[external, não verificado]**).

## Prometido Como Continuação do Chatbot

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], responder com base no conteúdo da plataforma "envolve vários conceitos: trabalhar com banco de dados, vetores, busca semântica, embeddings". É o pipeline de RAG, deixado para um próximo vídeo.

## Quem faz o quê

Resumo de [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]: o [[wiki/concepts/modelo-de-embedding]] **representa**, o [[wiki/concepts/vector-store]] **recupera**, a LLM **responde**. A ingestão roda uma vez (documentos → chunking → embedding → banco); a consulta roda a cada pergunta. A diferença entre RAG e busca semântica pura está no fim: em vez de devolver os top-N ao cliente, o RAG os envia à LLM como contexto.

## Key Sources

- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — três etapas com implementação em Spring AI e uso dentro de um [[wiki/concepts/microagente]]
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: RAG como próximo passo do chatbot simples
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — onde embeddings e base vetorial entram no RAG; representa, recupera, responde
