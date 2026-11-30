---
type: source
title: "Construindo um mini chatbot com a API da OpenAI e a Vercel AI SDK (Diego Fernandes)"
aliases: ["chatbot vercel ai sdk rocketseat", "useChat openai-edge next", "mini chatbot openai next shadcn", "design by copy and paste shadcn"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes.md
source_url: ""
author: "Diego Fernandes (Rocketseat)"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [vercel-ai-sdk, openai, chatbot, streaming, useChat, nextjs, edge-runtime, shadcn-ui, radix-ui, design-by-copy-and-paste, system-prompt, ia-em-produto, gpt-3-5-turbo, rocketseat, react]
skill: tech-mentor-ai
status: stable
---

## TL;DR

Tutorial de [[wiki/entities/diego-fernandes|Diego Fernandes]] ([[wiki/entities/rocketseat|Rocketseat]]), gravado poucas semanas depois do lançamento da [[wiki/entities/vercel-ai-sdk|Vercel AI SDK]] (meados de 2023).

**A tese:** para devs, o valor da IA está em melhorar a experiência do usuário do produto, não em escrever código. Chatbot seria "5%, 10%" do possível. O exemplo dele é o Jupiter, uploader de vídeos da Rocketseat, que gera títulos acentuados e corrigidos a partir do slug do arquivo.

**A interface:** projeto Next.js com [[wiki/concepts/design-by-copy-and-paste|shadcn/ui]] (componentes copiados para o projeto, não instalados como dependência), em cima do [[wiki/entities/radix-ui|Radix]].

**O back-end:** os pacotes `ai` e `openai-edge`, e uma rota `/api/chat` no runtime Edge que chama o GPT-3.5 Turbo com `stream: true` e devolve via `OpenAIStream` + `StreamingTextResponse`.

**O front-end:** o hook `useChat` (de `ai/react`) num client component, distinguindo usuário e IA por `message.role`.

**O que fica como próximos passos:** um system message para controlar o formato (Markdown) e RAG (banco, vetores, busca semântica, embeddings) para responder com base no conteúdo da plataforma.

**Ressalva de data:** a API mostrada é a de 2023. Hoje a SDK usa provedores `@ai-sdk/*`, `streamText` e o `useChat` em `@ai-sdk/react`.

## Key Claims

**Claim:** Para devs, o maior proveito da IA não está em escrever código (Copilot) nem em substituir o Stack Overflow, e sim em construir funcionalidades que melhorem a usabilidade do produto. Chatbot é o caso mais comum, mas cobre só "5%, 10%" do que dá para fazer.
**Evidence:** Exemplo do Jupiter, uploader de vídeos: a IA pega o slug do arquivo e devolve o título formatado, com acentos e erros de português corrigidos. Ele contrasta com fazer o mesmo sem IA: "um algoritmo mais complexo", com banco de palavras.
**Confidence:** média: é uma opinião, e de 2023, antes da onda de agentes de código, que pesa contra a parte "não na escrita de código". O exemplo do slug é bom para mostrar IA como feature pequena e de baixo risco embutida no fluxo do usuário. Ver [[wiki/concepts/modelo-vs-produto-de-ia]].

**Claim:** A Vercel AI SDK é um wrapper em torno das APIs de IA mais conhecidas (Hugging Face, OpenAI, "frameworks como o TensorFlow") e funciona com React, Vue, Svelte e Next.
**Evidence:** Descrição do autor ao apresentar a SDK.
**Confidence:** média-alta para o papel de wrapper multiprovedor e multiframework. "TensorFlow" provavelmente é impreciso: não há evidência de integração direta `[external, não verificado nesta sessão]`. `[skill: tech-mentor-ai]` Em 2026 a AI SDK é o "padrão de fato para chat/streaming em React/Next", com troca de provedor trivial. A orquestração complexa fica por conta de quem usa.

**Claim:** O shadcn/ui difere das bibliotecas de UI por seguir o **Design by Copy & Paste**: em vez de instalar um pacote, um CLI copia o código de cada componente para dentro do projeto (`components/ui`), junto com as dependências (Radix por baixo). Isso dá a produtividade de componentes prontos "sem abrir mão da personalização".
**Evidence:** No Jupiter ele trocou a cor da barra de progresso para roxo direto no componente copiado. A instalação é `init` (estilo Default ou New York, cor base slate, variáveis CSS, aliases, `components.json`) e depois `add` (button, card, avatar, input, scroll-area). Ele também cita o Command, feito sobre a cmdk de Paco Coursey, e o Datepicker, componentes que o Radix não tem.
**Confidence:** alta: é a proposta declarada do projeto. Ver [[wiki/concepts/design-by-copy-and-paste]] e [[wiki/concepts/component-library]].

**Claim:** A rota de chat roda no runtime **Edge**, "muito mais rápido que o Node", sobretudo no boot. O Edge não dá acesso às APIs do Node, só às do browser, e por isso existe o `openai-edge`, um porte do cliente da OpenAI para esse ambiente.
**Evidence:** Arquivo `route` em `/api/chat` com `runtime = 'edge'`.
**Confidence:** média: o cold start menor é real, mas a vantagem é de startup, não de execução. `[external, não verificado nesta sessão]` Depois a Vercel passou a recomendar o runtime Node para a maioria dos casos, e o pacote `openai-edge` caiu em desuso quando o SDK oficial da OpenAI passou a rodar em ambientes Web.

**Claim:** GPT-3.5 Turbo é o rápido e barato para tarefas rotineiras; GPT-4 é para respostas mais precisas ou prompts grandes, e é muito mais caro.
**Evidence:** Ele diz que usa GPT-3.5 Turbo "para a grande parte das ações rotineiras" e que "funciona super bem".
**Confidence:** alta para 2023, mas os modelos estão desatualizados. O princípio, escolher o modelo pelo custo e pela dificuldade da tarefa, continua valendo ([[wiki/concepts/modelo-por-leverage-tarefa]]).

**Claim:** `stream: true` faz a resposta chegar aos poucos, como no ChatGPT, e o usuário não fica esperando. A SDK esconde a parte chata: `OpenAIStream` + `StreamingTextResponse` no servidor e `useChat` no cliente.
**Evidence:** Demo funcionando, com a resposta aparecendo token a token.
**Confidence:** alta. `[skill: tech-mentor-ai]` O streaming não reduz a latência total, reduz a percebida. O [[wiki/concepts/time-to-first-token|TTFT]] é a métrica que mais importa para a UX de LLM. O transporte por baixo é stream HTTP, o mesmo padrão de [[wiki/concepts/server-sent-events]].

**Claim:** O `useChat` devolve as mensagens trocadas, o valor do input e os handlers de mudança e envio. Usa `/api/chat` por padrão, aceita outro endpoint e parâmetros extras, e precisa de um client component (`"use client"`) porque há interação. O `useCompletion` corresponde à API de Completion, marcada como legacy pela OpenAI.
**Evidence:** Componente `Chat` mapeando `messages` e escolhendo o avatar por `message.role` (usuário ou assistente).
**Confidence:** alta para o desenho. Os nomes dos handlers ditos no vídeo ("sendMessage", "render", "handleInput") são imprecisos. `[external, não verificado nesta sessão]` Na API de 2023 eram `handleInputChange` e `handleSubmit`. Nas versões recentes, o `useChat` saiu de `ai/react` para `@ai-sdk/react` e ganhou `sendMessage`.

**Claim:** Repassar a pergunta do usuário direto ao modelo é problemático. Se o usuário pede "me retorne em Markdown", a aplicação não sabe renderizar. O lugar para fixar o formato é o **system message**, um comportamento "não substituível" pelo usuário.
**Evidence:** Exemplo citado, não implementado.
**Confidence:** média: a direção é correta, porque formato e restrições vão no system prompt ([[wiki/concepts/system-prompt-arquitetura]]). "Não substituível" é otimista: prompt injection consegue sobrepor instruções de sistema, então formato e segurança também precisam de validação na saída `[skill: tech-mentor-ai]`.

**Claim:** Responder com base no conteúdo da plataforma exige um processo mais longo: banco de dados, vetores, busca semântica, embeddings. É a continuação prometida.
**Evidence:** Encerramento do vídeo.
**Confidence:** alta: é o pipeline de [[wiki/concepts/rag-tres-etapas|RAG]] ([[wiki/concepts/embedding-vectors]], [[wiki/concepts/busca-semantica]]).

## O que o tutorial não mostra

- **Proteção da rota:** `/api/chat` fica aberta, sem autenticação nem rate limit. Qualquer um pode gastar a chave da OpenAI.
- **Histórico e contexto:** o `useChat` reenvia o histórico inteiro a cada mensagem. Em conversa longa, o custo e a janela de contexto crescem sem controle.
- **Tratamento de erro:** "Aí já deu erro, beleza" aparece duas vezes na gravação, sem tratamento.

## Entities & Concepts Touched

- [[wiki/entities/diego-fernandes]]: autor; projeto Jupiter.
- [[wiki/entities/rocketseat]]: canal; uso interno de IA para títulos de aula.
- [[wiki/entities/vercel-ai-sdk]]: a SDK (API de 2023).
- [[wiki/entities/vercel]]: criadora da SDK.
- [[wiki/entities/openai]]: GPT-3.5 Turbo e GPT-4; API de Chat vs. Completion (legacy).
- [[wiki/entities/radix-ui]]: base do shadcn/ui.
- [[wiki/entities/react]]: client component e React Server Components.
- [[wiki/concepts/design-by-copy-and-paste]] (novo)
- [[wiki/concepts/component-library]]
- [[wiki/concepts/time-to-first-token]]
- [[wiki/concepts/server-sent-events]]
- [[wiki/concepts/system-prompt-arquitetura]]
- [[wiki/concepts/rag-tres-etapas]]
- [[wiki/concepts/embedding-vectors]]
- [[wiki/concepts/busca-semantica]]
- [[wiki/concepts/modelo-vs-produto-de-ia]]

## Open Questions

- **Trecho que credita a DX à "Rocketseat":** a transcrição diz "a experiência de desenvolvimento que a Rocketseat traz em tudo que eles produzem" e que "a Rocketseat não tem nenhum custo em cima". Pelo contexto, ele fala da Vercel: é ela que produz a SDK e não cobra nada sobre o uso da API da OpenAI. Ficou literal no raw, porque não é erro de grafia. Provavelmente é erro da legenda ou lapso de fala.
- **"Jupyter Notebook" ou Jupiter?** O projeto é chamado de "Jupiter" mais adiante. A primeira menção ("Jupyter Notebook") é provavelmente erro de legenda e ficou literal.
- **"PR":** o quadro de perguntas e respostas ("não tem nada a ver com pull request") ficou literal. Pode ser "P&R".
- **Continuação prometida:** o vídeo do chatbot com base de conhecimento (RAG) não está na wiki.

## Raw Quotes

> "Inteligência artificial no nosso âmbito, como desenvolvedores, a gente tem que pensar em como a gente pode usar isso para facilitar a vida do usuário."

> "O usuário, ele ganha a facilidade, né, a produtividade de ter os componentes prontos, sem abrir mão da personalização."
