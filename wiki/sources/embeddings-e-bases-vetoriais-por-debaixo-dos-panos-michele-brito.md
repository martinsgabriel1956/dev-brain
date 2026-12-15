---
type: source
title: "Embeddings e bases vetoriais por debaixo dos panos (Michele Brito)"
aliases: ["embeddings por debaixo dos panos", "embeddings e base vetorial", "KNN, ANN e HNSW com Spring AI"]
date_created: 2026-12-15
date_updated: 2026-12-15
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito.md
source_url: ""
author: "[[wiki/entities/michele-brito]]"
date_published: ""
date_ingested: 2026-12-15
source_count: 0
tags: [embeddings, vector-store, busca-semantica, knn, ann, hnsw, chunking, similaridade-de-cosseno, rag, spring-ai, pgvector, java]
skill: tech-mentor-ai
status: draft
---

# Embeddings e bases vetoriais por debaixo dos panos (Michele Brito)

## TL;DR

[[wiki/entities/michele-brito]] abre a "caixa preta" que sustenta o RAG do vídeo anterior ([[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]]). São duas etapas. **Gerar e armazenar:** texto → [[wiki/concepts/chunking]] → [[wiki/concepts/modelo-de-embedding]] → vetor de tamanho fixo, gravado com o conteúdo original e metadados no [[wiki/concepts/vector-store]]. **Buscar:** a query passa pelo mesmo modelo e vira vetor; uma métrica ([[wiki/concepts/similaridade-de-cosseno|cosseno]], euclidiana) mede a proximidade e um algoritmo encontra os vizinhos ([[wiki/concepts/busca-de-vizinhos-mais-proximos|KNN exato ou ANN aproximado]], este com [[wiki/concepts/hnsw]]). Trocar o modelo de embedding obriga a refazer a base ([[wiki/concepts/migracao-de-modelo-de-embedding]]). A demo usa [[wiki/entities/spring-ai]], [[wiki/entities/pgvector]] no [[wiki/entities/neon-database]] e `gemini-embedding-001` em 1536 dimensões.

Três pontos do vídeo pedem ressalva: "mais dimensões, mais precisão", "vetor não volta a ser texto" e o uso de palavras isoladas para ilustrar contexto. Ver "Divergências e confiança".

## Key Claims

- **Busca tradicional × semântica.** Query "como recuperar a senha" numa base com "redefinir credenciais de acesso da conta": `LIKE '%senha%'` devolve zero, porque não há palavra em comum; a busca semântica encontra, porque compara significado. → [[wiki/concepts/busca-semantica]], [[wiki/concepts/busca-por-palavra-chave]]
- **Embedding é a representação numérica de um conteúdo em forma de vetor**; proximidade entre vetores representa similaridade. Pode vir de texto, áudio, imagem e vídeo. → [[wiki/concepts/embedding-vectors]], [[wiki/concepts/embedding-multimodal]]
- **Exemplo em 5 dimensões:** Java `[1.5, -0.4, 7.2, 19.6, 20.2]` e Spring Boot `[1.7, -0.3, 6.9, 19.1, 21.1]` são próximos posição a posição; a query "fruta" cai junto de maçã e morango. → [[wiki/concepts/embedding-vectors]]
- **As regiões do espaço emergem do treino**, "ninguém as programou explicitamente" (slide). → [[wiki/concepts/modelo-de-embedding]]
- **A dimensão é definida pelo modelo e faz parte do schema.** Frase curta ou parágrafo longo, o tamanho do vetor não muda. `nomic-embed-text` 768, `text-embedding-3-small` 1536, `gemini-embedding-001` 3072. Vetor de 768 não entra em coluna de 1536. → [[wiki/concepts/reducao-de-dimensoes-de-embedding]], [[wiki/concepts/vector-store]]
- **Não é a LLM do chat que gera o vetor.** Mesma base Transformer, objetivos diferentes: prever o próximo token × aproximar textos parecidos e afastar os diferentes; texto token a token × um vetor; bilhões × centenas de milhões de parâmetros; `/chat/completions` × `/embeddings`. → [[wiki/concepts/modelo-de-embedding]]
- **Três responsabilidades separadas:** o modelo produz os vetores já em coordenadas próximas, a similaridade mede, o banco vetorial armazena e encontra. → [[wiki/concepts/modelo-de-embedding]]
- **Chunking:** regra inicial de 300 a 800 tokens por chunk, com overlap de 10–20% (overlap só no slide). Pequeno demais perde contexto, grande demais mistura assuntos. Um documento de 50 páginas pode virar 300 vetores. → [[wiki/concepts/chunking]]
- **O banco guarda `content`, `embedding` e `metadata`.** "O embedding serve para encontrar. O conteúdo serve para responder." → [[wiki/concepts/vector-store]]
- **Mesmo modelo na ingestão e na consulta**, senão os espaços não correspondem. → [[wiki/concepts/migracao-de-modelo-de-embedding]]
- **KNN exato é força bruta:** compara com todos os vetores. 300 dimensões × 10 milhões de vetores = 3 bilhões de cálculos por consulta. Resultado garantido, difícil de escalar. → [[wiki/concepts/busca-de-vizinhos-mais-proximos]]
- **ANN troca um pouco de precisão por muita velocidade:** explora só a parcela relevante do espaço e responde em milissegundos. HNSW é um tipo de ANN, com grafo em camadas. → [[wiki/concepts/hnsw]]
- **Toda busca combina algoritmo + métrica:** cosseno é o ângulo entre os vetores, euclidiana é a distância entre as pontas. → [[wiki/concepts/similaridade-de-cosseno]]
- **No RAG:** ingestão (documentos → chunking → embedding → PGVector) e consulta (pergunta → vetor → `similaritySearch` → top-5 → LLM). "Embedding model representa, vector db recupera, LLM responde." → [[wiki/concepts/rag-tres-etapas]], [[wiki/concepts/indexacao-vetorial]]
- **Trocar o modelo custa caro:** espaço novo e incompatível mesmo com a mesma dimensão, re-embedar toda a base (100M docs ≈ 100M chamadas), reconstruir o HNSW, custo de API, tempo e plano de migração. → [[wiki/concepts/migracao-de-modelo-de-embedding]]
- **No Spring AI** a query passa pelo `EmbeddingModel` por baixo dos panos dentro de `similaritySearch`. → [[wiki/entities/spring-ai]]

## Demo

Configuração: índice HNSW, distância cosseno, 1536 dimensões, `gemini-embedding-001`, PostgreSQL com pgvector no Neon. Código do slide:

```java
List<Document> docs = vectorStore.similaritySearch(
    SearchRequest.builder()
        .query("Como criar uma API REST?")
        .topK(5)
        .similarityThreshold(0.7)
        .filterExpression("category == 'spring'")
        .build()
);
```

Quatro consultas, top 3, sobre um catálogo pequeno de passeios:

| Query | Resultados |
|---|---|
| "quero conhecer ruínas e história de Roma" | Catacumbas de Roma; Coliseu; Museus Capitolinos |
| "jantar romântico à noite com vista especial" | restaurante da Torre Eiffel; cruzeiro noturno no Sena; tour gastronômico em Trastevere |
| "programa para fazer com crianças" | Aquário de Londres; estúdios de Harry Potter; Disney |
| "quero conhecer vinícolas locais [...]" | vinícola em Frascati; vinícolas de Champagne; queijos e vinhos no Quarteirão Latino |

Serve como ilustração, não como medida: são quatro consultas, sem gabarito nem recall, e com um catálogo desse tamanho o KNN exato também responderia na hora. O terceiro lugar às vezes só se aproxima do pedido (tour gastronômico para "jantar romântico com vista"), porque top-K devolve os K mais próximos, não os K bons. Ver [[wiki/concepts/top-k-retrieval]].

## Entities

[[wiki/entities/michele-brito]] · [[wiki/entities/spring-ai]] · [[wiki/entities/pgvector]] · [[wiki/entities/neon-database]] · [[wiki/entities/gemini-embedding-2]] (sucessor do modelo usado) · [[wiki/entities/openai]], [[wiki/entities/google]], Nomic (só citados)

## Concepts

**Novos:** [[wiki/concepts/modelo-de-embedding]] · [[wiki/concepts/busca-de-vizinhos-mais-proximos]] · [[wiki/concepts/migracao-de-modelo-de-embedding]]

**Existentes:** [[wiki/concepts/embedding-vectors]] · [[wiki/concepts/busca-semantica]] · [[wiki/concepts/hnsw]] · [[wiki/concepts/vector-store]] · [[wiki/concepts/similaridade-de-cosseno]] · [[wiki/concepts/chunking]] · [[wiki/concepts/indexacao-vetorial]] · [[wiki/concepts/reducao-de-dimensoes-de-embedding]] · [[wiki/concepts/rag-tres-etapas]] · [[wiki/concepts/recuperacao-com-filtro-de-metadados]] · [[wiki/concepts/top-k-retrieval]] · [[wiki/concepts/custo-e-privacidade-de-embedding-via-api]]

## Divergências e confiança

- **Alta** para o núcleo (mesmo modelo nos dois lados, dimensão no schema, KNN × ANN, conteúdo guardado junto). Confere com a skill (`embeddings-semantic-search.md`, `vector-db-production.md`) e com a documentação do pgvector e do Spring AI.
- **"Mais dimensões, mais precisão" não vale como regra.** A documentação do Google publica o MTEB dos próprios embeddings Gemini por dimensão: 2048 → 68,16; 1536 → 68,17; 768 → 67,99; 128 → 63,31, e conclui que o desempenho "is not strictly tied to the size of the embedding dimension" (https://ai.google.dev/gemini-api/docs/embeddings) `[external]`. A página não diz a qual modelo Gemini a tabela se refere. Comparar 768 de um modelo com 3072 de outro, como no slide, mede o modelo, não a dimensão.
- **"Vetor não volta a ser texto" é verdade para o banco, não como garantia de segurança.** Não há função inversa e o banco não traduz o vetor, então guardar o `content` está certo. Mas o ataque Vec2Text recuperou exatamente 92% de textos de 32 tokens a partir do embedding (Morris et al., EMNLP 2023, https://arxiv.org/abs/2310.06816) `[external]`; o resultado piora com textos maiores. Embedding de dado sensível deve ser tratado como dado sensível. Ver [[wiki/concepts/custo-e-privacidade-de-embedding-via-api]].
- **"Banco" da praça × "banco" do dinheiro.** Os vetores só diferem quando o modelo vê a **frase**. Embeddings de palavra isolada, como parecem ser os do site de 200 dimensões mostrado no vídeo, têm um vetor só por palavra. Ver [[wiki/concepts/embedding-vectors]].
- **`gemini-embedding-001` em 1536, não 3072.** O slide de dimensões diz 3072 e o "contrato" e a demo usam 1536. Não é erro: o modelo aceita de 128 a 3072. O vídeo não explica a escolha. Motivo provável `[inferência]`: o índice HNSW do pgvector aceita no máximo 2.000 dimensões no tipo `vector` (https://github.com/pgvector/pgvector) `[external]`. "A dimensão é fixa" vale por configuração, não por modelo.
- **Normalização omitida.** Fora de 3072, o `gemini-embedding-001` exige normalização manual (mesma doc do Google) `[external]`. Com cosseno, como na demo, não muda o ranking; com produto interno ou euclidiana, muda.
- **`Document` do Spring AI não traz o embedding.** A fala diz que ele combina embedding, content e metadados; o slide diz "content + metadata", e é o que vale: a API 2.1 lista `id`, `text` ou `media`, `metadata` e `score` (https://docs.spring.io/spring-ai/docs/current/api/org/springframework/ai/document/Document.html) `[external]`. O embedding é coluna da tabela.
- **Cosseno × euclidiana nos vetores do slide** (cálculo próprio): prédio e carro estão longe pela euclidiana (96,5), mas têm cosseno 0,80. A conclusão "estão distantes" depende da métrica. Os números são didáticos.
- **Chunk de 300–800 tokens:** a skill sugere 256–512 e [[wiki/sources/rag-retrieval]] fala em 512–1024. As três concordam no overlap de 10–20%. São pontos de partida; medir no próprio dataset.
- **"100M docs ≈ 100M chamadas"** é o pior caso: ignora chamadas em lote e o chunking, que multiplica o número de vetores.
- **"1560 dimensões"** (fala e slide do espaço semântico) é provável deslize para 1536, valor usado no resto do vídeo.
- **Tamanho "100–500M" de parâmetros** é típico, não regra: existem modelos de embedding de bilhões de parâmetros, como o E5-mistral-7b `[skill: tech-mentor-ai]`.

## Open Questions

- Qual o recall do HNSW na base real em comparação com o KNN exato? O vídeo promete aprofundar KNN, ANN e métricas em vídeos próprios.
- Que limiar de similaridade usar? O 0,7 do slide não é justificado. Ver [[wiki/concepts/elegibilidade-de-chunks]].
- Os dois sites mostrados (espaço de 200 dimensões e visualizador de chunks) não são nomeados na fala.

## Raw quotes worth keeping

- "O embedding serve para encontrar. O conteúdo serve para responder." (slide)
- "As regiões emergem do treinamento do modelo, ninguém as programou explicitamente." (slide)
- "A métrica mede a proximidade, já o algoritmo de busca encontra os vizinhos." (slide)
