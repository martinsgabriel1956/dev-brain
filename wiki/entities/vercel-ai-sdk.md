---
type: entity
title: "Vercel AI SDK"
aliases: ["AI SDK", "ASDK"]
date_created: 2026-07-03
date_updated: 2026-11-30
source_count: 2
tags: [ai-sdk, vercel, typescript, llm, ferramenta]
skill: tech-mentor-ai
status: stub
---

## O Que É

SDK TypeScript da Vercel para chamar LLMs de múltiplos provedores (Anthropic, OpenAI, Google etc.) com uma API unificada. Retorna, junto com o texto gerado, o objeto `usage` com a contagem de tokens de entrada e saída — útil para comparar custo e comportamento de tokenização entre provedores.

---

## A API de 2023: `ai` + `openai-edge` + `useChat`

Em [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]], gravado semanas após o lançamento, a SDK aparece na primeira versão: os pacotes `ai` e `openai-edge`, uma rota Next.js no runtime Edge que chama a OpenAI com `stream: true` e devolve `OpenAIStream` + `StreamingTextResponse`, e no cliente o hook `useChat` (de `ai/react`), que cuida de mensagens, input, envio e streaming. `useCompletion` existia para a API de Completion, já legacy. `[skill: tech-mentor-ai]` Hoje o desenho é o mesmo, mas a API mudou: provedores `@ai-sdk/*`, `streamText`/`generateText` com tools e `stopWhen`, e `useChat` em `@ai-sdk/react`. A referência a chama de "padrão de fato para chat/streaming em React/Next".

## Key Sources

- [[wiki/sources/tokens-llm-fundamentos-typescript]]
- [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]]: primeira versão: openai-edge, OpenAIStream, useChat
