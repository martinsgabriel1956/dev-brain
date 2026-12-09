---
type: concept
title: "Modelo vs. Produto de IA"
aliases: ["modelo vs produto", "modelo de fundação vs assistente", "ChatGPT não é um modelo", "camada de produto sobre o modelo"]
date_created: 2026-11-30
date_updated: 2026-12-09
source_count: 3
tags: [ia-generativa, llm, produto, selecao-de-modelo]
skill: tech-mentor-ai
status: stub
---

# Modelo vs. Produto de IA

Um **modelo** (GPT-5.2, Gemini 3.1, Claude Opus, Llama 4, DeepSeek V3.2) é o conjunto de pesos que gera tokens. Um **produto** (ChatGPT, app do Gemini, Claude.ai, Perplexity, Grok no X, Midjourney) é o software em volta do modelo: busca na web, integrações, memória, ferramentas, interface, tom e política de uso. Comparações populares misturam as duas camadas. Muitas diferenças apresentadas como "do modelo" são da camada de produto ([[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]).

## Onde a confusão aparece

No vídeo que motivou esta página, os oito "modelos de IA" são, na verdade, de três tipos diferentes:
- **Produtos que embrulham modelos próprios:** ChatGPT, Gemini, Claude, Grok. O diferencial citado costuma ser de produto: integração com Gmail e Android, informação em tempo real via X, personalidade.
- **Modelo distribuído como base:** o Llama. O próprio vídeo nota que ele é "menos sobre um chatbot polido" e mais a base para outros produtos.
- **Produto que orquestra modelos:** o Perplexity, que é busca + recuperação + geração ([[wiki/concepts/rag-como-ferramenta-de-busca]]), com modelos de terceiros e próprios.

O Midjourney fica num quarto eixo: modalidade de saída (imagem), não texto.

## Por que importa

- **Acesso a dados atuais:** "Ter informação em tempo real" depende de o produto chamar uma ferramenta de busca, não do treinamento. O mesmo modelo, via API sem ferramentas, só conhece o que estava no treino.
- **Avaliar capacidade:** comparar produtos mede também o prompt de sistema, as ferramentas e os filtros. Para avaliar o modelo, use API, evals próprios ([[wiki/concepts/evals-llm]]) ou benchmarks, sabendo que benchmarks podem estar contaminados.
- **Escolher fornecedor para um sistema:** quem constrói um produto escolhe o **modelo** (custo, contexto, licença, latência; ver [[wiki/concepts/criterios-de-selecao-de-provedor-llm]]) e reconstrói a camada de produto por conta própria.

`[skill: tech-mentor-ai]` Em 2026 os modelos de fronteira ficaram a cerca de 3 pontos percentuais uns dos outros em SWE-Bench (78–81%), o que desloca a diferenciação percebida para a camada de produto e para a escolha por caso de uso.

## IA Como Feature de Produto (Diego Fernandes)

Visão complementar em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: o valor para quem constrói software está em embutir o modelo em features do produto, como o título de vídeo gerado a partir do slug, e não só em chatbots. A camada de produto é onde o dev agrega.

## Mesma Distinção Fora da IA

[[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] faz a mesma separação para software em geral: a funcionalidade (o "modelo") não é o produto, que inclui suporte, marca, processos e continuidade ([[wiki/concepts/software-alem-do-codigo]]).

## Key Sources

- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: oito "modelos" que misturam produto, modelo base e orquestrador de busca.
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: IA como feature embutida no produto, não só chatbot
- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — núcleo técnico × camada de produto, aplicado a software em geral
