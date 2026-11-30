---
type: concept
title: "RAG como Ferramenta de Busca"
aliases: ["RAG é um problema de busca", "retrieval como tool", "agentic RAG (visão prática)"]
date_created: 2026-09-29
date_updated: 2026-11-30
source_count: 3
tags: [rag, tool-use, retrieval, agentes]
skill: tech-mentor-ai
status: draft
---

# RAG como Ferramenta de Busca

Enquadramento em que RAG é, acima de tudo, um **problema de busca**. Depois que as LLMs passaram a chamar ferramentas de forma consistente ([[wiki/concepts/tool-call]], [[wiki/concepts/tool-use-agents]]), o retrieval virou uma **tool**: o agente a chama, ela consulta o banco e devolve chunks, e a LLM responde.

## Consequências

- Retrieval é **uma etapa** (o R); o agente gera depois.
- O agente pode **refazer a pergunta** e buscar de novo, mas as chamadas devem ter **limite** para evitar loop.
- A qualidade da resposta depende mais da qualidade da busca ([[wiki/concepts/hybrid-search]], [[wiki/concepts/top-k-retrieval]]) do que do modelo.
- Para o pipeline completo (ingestão, chunking, metadados), ver [[wiki/concepts/rag-arquitetura-avancada]] e [[wiki/sources/rag-introducao-pipeline-completo]].

## Perplexity Como Produto de Busca + Geração

O [[wiki/entities/perplexity]] é o exemplo de consumidor desse padrão: busca na web, recupera, gera a resposta e cita as fontes ([[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]).

## Key sources

- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]]
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: Perplexity como RAG de busca para o consumidor

## Adição (2026-10-14)

Um agente pode usar embedding multimodal como ferramenta de busca em arquivos de texto, imagem e vídeo: [[wiki/concepts/embedding-multimodal]].

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — RAG sobre arquivos locais de várias mídias via embedding multimodal
