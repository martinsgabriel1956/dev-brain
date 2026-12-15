---
type: concept
title: "Chunking"
aliases: ["chunk", "divisão de documentos", "fatiamento de documentos"]
date_created: 2026-08-26
date_updated: 2026-12-15
source_count: 6
tags: [rag, chunking, embeddings, retrieval]
skill: tech-mentor-ai
status: stub
---

# Chunking

Processo de dividir um documento (markdown, PDF, planilha, transcrição etc.) em pedaços menores antes de gerar embeddings, para que uma busca vetorial não precise — nem consiga — trazer o documento inteiro como contexto. É o passo do pipeline de ingestão de [[wiki/concepts/rag-arquitetura-avancada|RAG]] que mais determina a qualidade do retrieval: chunk mal cortado gera busca ruim independente da qualidade do modelo de embedding ou do LLM usado depois.

## O problema central

Chunking não é uma unidade de busca 100% eficaz — cortar por tamanho fixo pode separar um pedaço do seu contexto original. Exemplo citado em [[wiki/sources/rag-introducao-pipeline-completo]]: a palavra "preço" aparece em vários lugares de uma base de conhecimento; um chunk isolado contendo só essa palavra pode ser recuperado para a pergunta errada, trazendo o preço de um produto que não é o perguntado.

## Cada chunk carrega

- **ID** — identificador único.
- **Texto cru** — o conteúdo do pedaço, salvo junto ao vetor (dado duplicado por design: vetor para busca, texto para uso no prompt).
- **Metadados** — origem, produto, tipo de documento, status de publicação — usados para filtrar antes/durante a busca vetorial.
- **Embedding** — a representação vetorial do texto, gerada por um modelo de embedding.

## Regra inicial de tamanho

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]: 300 a 800 tokens por chunk, com overlap de 10–20%. Pequeno demais perde contexto, grande demais mistura assuntos; respeite unidades semânticas. Um documento de 50 páginas pode virar 300 chunks, cada um com seu vetor.

As fontes divergem no tamanho: [[wiki/sources/rag-retrieval]] fala em 512–1024 e a skill em 256–512 `[skill: tech-mentor-ai]`. Todas concordam no overlap. Trate como ponto de partida e meça o recall na própria base.

## Key Sources

- [[wiki/sources/rag-introducao-pipeline-completo]] — descrição do chunking como o fundamento do pipeline de ingestão, com exemplo de descontextualização por corte ruim
- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]] — o autor reforça que o documento não vai inteiro ao banco (eficiência, precisão e janela de contexto limitada); chunk vira contexto/evidência e é transformado em embedding
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — chunking como primeiro passo da [[wiki/concepts/indexacao-vetorial]], antes do embedding e da gravação no [[wiki/concepts/vector-store]]
- [[wiki/sources/rag-retrieval]] — tamanho de 512–1024 tokens com 10–20% de overlap
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — 300–800 tokens, overlap de 10–20%, um vetor por chunk

## Adição (2026-10-14)

Chunking também é imposto pelo limite do modelo, não só pela qualidade: um vetor por pedaço de vídeo/PDF/imagem ([[wiki/entities/gemini-embedding-2]]).

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — limites por chamada do Gemini Embedding 2 exigem quebrar vídeo (>120 s) e PDF (>6 páginas)
