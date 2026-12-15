---
type: concept
title: "Embedding Vectors"
aliases: ["embeddings de token", "word embeddings", "token embeddings", "matriz de embeddings"]
date_created: 2026-09-18
date_updated: 2026-12-15
source_count: 8
tags: [embeddings, llm-fundamentals, tokenizacao, transformers, self-attention]
skill: tech-mentor-ai
status: stable
---

## Definição

Representação numérica (um vetor de N números) do significado de um [[tokenizacao|token]]. Diferente do ID de vocabulário do token (que só indica sua posição numa lista, sem carregar significado), o embedding vector é o resultado de um treinamento que posiciona cada token num espaço multidimensional onde proximidade espacial reflete proximidade semântica.

> Nota: esta página cobre especificamente **token/word embeddings** dentro da arquitetura Transformer (fase de input). Para embeddings de **busca semântica/RAG** (ex. `text-embedding-3-small`, cosine similarity, vector stores), ver a seção "Embeddings e Busca Semântica" em `tech-mentor-ai/references/ai/fundamentals.md` — aplicação de produto distinta, mesmo princípio matemático de base.

## Como a Matriz de Embeddings é Formada

1. Cada token do vocabulário recebe um vetor **aleatório** no início do treinamento. O tamanho do vetor é decidido previamente (ex.: GPT-2 usa 768 posições) e é fixo para todo o vocabulário daquele modelo.
2. Durante o treinamento, o modelo é exposto a volumes massivos de texto e ajusta esses vetores para capturar padrões linguísticos: quais palavras aparecem juntas, quais são semanticamente opostas, etc. — um mapa multidimensional, não redutível a 2 eixos.
3. Ao final do treino, a matriz de embeddings fica fixa: uma tabela de lookup ID → vetor, usada em toda inferência subsequente daquele modelo.

## Limitação Central: Significado Geral, Não Contextual

Um embedding vector representa a média de **todos** os usos do token no corpus de treino — não o significado específico numa frase. Exemplo: o embedding de "banco" carrega sinais tanto para "instituição financeira" quanto para "assento", porque o modelo viu ambos os usos durante o treino. Resolver qual significado se aplica a uma frase específica é o trabalho do [[self-attention|mecanismo de self-attention]], não do embedding isoladamente.

## Demonstrações Visuais do Espaço de Embeddings

- **Hugging Face** — guia intuitivo de embeddings mostra palavras plotadas por proximidade semântica (ex. "golden" no lado oposto de "owl"; "ocean" perto de "cobra"). Ver [[wiki/entities/hugging-face]].
- **TensorFlow Embedding Projector** ([[wiki/entities/google]]) — ferramenta de busca por vizinhos no espaço multidimensional: "Apple" → "Macintosh", "Microsoft", "IBM"; "tree" → "forest", "leaf", "plant", "flowers".

## Conexões

- [[tokenizacao]] — etapa anterior: texto → tokens → IDs; embeddings traduzem o ID em significado
- [[self-attention]] — usa embeddings como input para calcular contexto (Q/K/V derivados deles)
- [[positional-encoding]] — vetor somado ao embedding para injetar informação de ordem
- [[transformer-architecture]] — arquitetura onde embeddings são a primeira camada de processamento

## Adição (2026-10-14)

Nota: o vídeo trata a conversão texto→IDs numéricos de tokens, mas não aprofunda embeddings; ver [[wiki/concepts/tokenizacao]] para o passo anterior. [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]]

## Citado Como Pré-Requisito de Chatbot Sobre Conteúdo Próprio

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], embeddings e vetores aparecem na lista do que falta para o chatbot responder com base no conteúdo da plataforma.

## "Coordenadas de significado"

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]], o ID inteiro do token não carrega sentido ("o número 4520 não diz nada"); o embedding, sim: um vetor de centenas ou milhares de dimensões em que vetores próximos são significados próximos. Fórmula do autor: embeddings "transformam significado em geometria". O vídeo usa a ilustração estática (rei, rainha, JavaScript/Python em outro grupo); dentro da LLM o embedding de entrada passa pelas camadas de atenção e vira contextual.

## Da palavra à frase: números próximos, posição a posição

[[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] usa vetores de 5 dimensões para mostrar a proximidade a olho nu: Java `[1.5, -0.4, 7.2, 19.6, 20.2]` e Spring Boot `[1.7, -0.3, 6.9, 19.1, 21.1]`; a consulta "fruta" cai junto de maçã e morango. O vídeo trata do embedding de **texto inteiro**, feito por um [[wiki/concepts/modelo-de-embedding]], não do embedding de token desta página. A diferença explica o exemplo do "banco" da praça e do dinheiro: os vetores só se separam quando o modelo vê a frase.

## Key Sources

- [[wiki/sources/self-attention-mecanismo-transformers]] — explicação didática de como a matriz de embeddings é treinada e por que sozinha não resolve ambiguidade contextual; cita demonstrações do Hugging Face e do TensorFlow Embedding Projector
- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]] — no uso em RAG, chunk e pergunta viram embeddings e são comparados por [[wiki/concepts/similaridade-de-cosseno]] ([[wiki/concepts/busca-semantica]])
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — uso de embeddings de documento/consulta (modelos OpenAI/Gemini) para busca por similaridade num [[wiki/concepts/vector-store]]; distinto do embedding de token desta página
- [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]] — contexto: tokens → IDs; embeddings não aprofundados
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: embeddings como próximo passo do chatbot
- [[wiki/sources/embeddings-e-bases-vetoriais-por-debaixo-dos-panos-michele-brito]] — vetores de 5 dimensões, espaço semântico e "banco" em duas frases; embedding de texto inteiro

## Adição (2026-10-14)

Embeddings não são só de texto: ver [[wiki/concepts/embedding-multimodal]] (mesmo espaço para várias mídias), [[wiki/concepts/aritmetica-de-vetores-semanticos]] (significado nas direções, não nas dimensões isoladas) e [[wiki/concepts/reducao-de-dimensoes-de-embedding]].

- [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] — versão multimodal do embedding (texto, imagem, vídeo, áudio) em 3072 dimensões; intuição rei − homem + mulher
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: "coordenadas de significado"; "transformam significado em geometria"
