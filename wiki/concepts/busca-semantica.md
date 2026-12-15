---
type: concept
title: "Busca Semântica"
aliases: ["semantic search", "dense retrieval", "busca vetorial"]
date_created: 2026-09-29
date_updated: 2026-12-15
source_count: 5
tags: [rag, busca-semantica, embeddings, retrieval, dense-retrieval]
skill: tech-mentor-ai
status: draft
---

# Busca Semântica

Busca que se preocupa com **significado**, não com palavras exatas. Chunks são indexados como [[wiki/concepts/embedding-vectors|embeddings]]; a pergunta também vira embedding, e o sistema devolve os chunks mais próximos por [[wiki/concepts/similaridade-de-cosseno]], limitados pelo [[wiki/concepts/top-k-retrieval|top-K]].

## Propriedades

- Não busca igualdade, busca **similaridade**: a pergunta quase nunca é igual ao chunk.
- Funciona bem com perguntas longas e cheias de contexto.
- Falha com consultas de uma ou duas palavras (o vetor curto fica distante dos chunks), então "não achei nada significativo" ([[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]]).
- Por isso não basta sozinha: complementa-se com [[wiki/concepts/busca-por-palavra-chave]] na [[wiki/concepts/hybrid-search]].

## Ligações

- Depende de [[wiki/concepts/chunking]]: a qualidade do corte define o que pode ser encontrado.
- A "memória semântica" de assistentes (lembrar preferências entre sessões) depende do mesmo princípio de entender significado; ver [[wiki/concepts/memoria-de-longo-prazo-ia]].

## Citada Como Próximo Passo do Chatbot

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], busca semântica entra na lista de conceitos para um chatbot sobre o conteúdo da plataforma (vídeo ou blog).

## "Como recuperar a senha"

Exemplo de [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]]: a base tem "redefinir credenciais de acesso da conta". `LIKE '%senha%'` devolve zero, porque não há palavra em comum; a busca semântica encontra.

Fluxo: query → **mesmo [[wiki/concepts/modelo-de-embedding]] da ingestão** → vetor → métrica + algoritmo ([[wiki/concepts/busca-de-vizinhos-mais-proximos|KNN ou ANN]]) → top-K → `content` original. A busca sempre devolve os K mais próximos, mesmo que nenhum seja bom; para recusar, é preciso um limiar ([[wiki/concepts/elegibilidade-de-chunks]]).

## Key sources

- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]] — mecânica (pergunta → embedding → comparação) e limite com palavras-chave isoladas
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — recuperação semântica (não exata como SQL) via embedding da query + topK + filtro: [[wiki/concepts/recuperacao-com-filtro-de-metadados]]
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: busca semântica para chatbot sobre conteúdo próprio
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — `LIKE` × significado, fluxo completo da consulta e demo com quatro buscas

## Adição (2026-10-14)

Estende-se a imagens, vídeo e áudio com [[wiki/concepts/embedding-multimodal]] ([[wiki/entities/gemini-embedding-2]]); exemplo de e-commerce em [[wiki/concepts/busca-visual-por-similaridade]].

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — busca semântica sobre arquivos de várias mídias (ex.: "foto de camisa azul") com embedding multimodal
