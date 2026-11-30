---
type: source
title: "Os principais modelos de IA e o que diferencia cada um"
aliases: ["principais modelos de ia", "chatgpt gemini claude deepseek llama perplexity grok midjourney", "diferença entre as IAs"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/principais-modelos-de-ia-e-o-que-diferencia-cada-um.md
source_url: ""
author: "Canal de divulgação não identificado (vídeo patrocinado pela AVP)"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [ia-generativa, llm, chatgpt, gemini, claude, deepseek, llama, perplexity, grok, midjourney, multimodal, open-weight, selecao-de-modelo, divulgacao]
skill: tech-mentor-ai
status: stable
---

## TL;DR

Vídeo de divulgação para público leigo (~11 minutos) que percorre oito "modelos de IA" e diz em que cada um se diferencia:
- **ChatGPT:** evolução por gerações, do GPT-3.5 ao GPT-5.2.
- **Gemini:** integração com o ecossistema Google e Android, dados em tempo real.
- **Claude:** segurança, textos longos, documentos grandes.
- **DeepSeek:** raciocínio, programação, eficiência.
- **Llama:** modelo base aberto para quem constrói em cima.
- **Perplexity:** busca com citações.
- **Grok:** tempo real a partir do X, tom provocador.
- **Midjourney:** imagem com qualidade estética.

A tese é que cada IA "foi criada com objetivos completamente diferentes". É útil como mapa inicial, mas mistura **modelo** com **produto** ([[wiki/concepts/modelo-vs-produto-de-ia]]), chama Llama de "código aberto" (é [[wiki/concepts/open-weight-model|open-weight]] com licença própria) e apresenta como traço exclusivo de um modelo coisas que hoje são comuns a vários (multimodalidade, contexto longo, acesso à web). A abertura promete vídeos super-realistas, mas nenhum modelo de vídeo aparece. A menção ao GPT-5.2 como "agora" situa a gravação no fim de 2025 ou início de 2026. O vídeo tem um patrocínio de curso de investimentos (AVP) no meio.

## Key Claims

**Claim:** O ChatGPT evoluiu por gerações. O GPT-3/3.5 popularizou a IA, mas errava "com muita confiança" e ia mal em matemática. O GPT-4 deu um salto de raciocínio. O GPT-4 Turbo focou em velocidade, o GPT-4o trouxe multimodalidade (texto, imagem, voz), o GPT-5 melhorou o raciocínio em várias etapas, e o GPT-5.2 melhora a "memória contextual" e os domínios técnicos.
**Evidence:** Só a narrativa do vídeo, sem benchmarks.
**Confidence:** média-alta para a ordem geral das gerações. "Erros com muita confiança" é a [[wiki/concepts/alucinacao-llm|alucinação]], que diminuiu mas não sumiu nas gerações seguintes. `[skill: tech-mentor-ai]` Na referência de 2026, a geração atual da OpenAI já é a GPT-5.4, e a OpenAI também publicou modelos open-weight (gpt-oss), coisa que o vídeo ignora. Ver [[wiki/entities/openai]].

**Claim:** O Gemini se diferencia pela integração com o ecossistema Google (Gmail, Docs, Sheets, Search, Android) e pelo acesso a informação em tempo real via infraestrutura da Google. Também é multimodal.
**Evidence:** Exemplos de uso: analisar uma foto, assistente embutido no sistema operacional Android.
**Confidence:** alta para integração e distribuição, o diferencial real e defensável. A multimodalidade não é exclusividade, porque o vídeo atribui o mesmo ao GPT-4o. `[skill: tech-mentor-ai]` O Gemini também lidera em contexto longo (1M a 2M tokens) e multimodalidade de vídeo, o que o vídeo não menciona. Ver [[wiki/entities/google]] e [[wiki/concepts/aprendizado-multimodal]].

**Claim:** O Claude, da Anthropic, foca em segurança e alinhamento, escreve textos longos e organizados e lida com documentos muito longos, como artigos, contratos e livros.
**Evidence:** Descrição de posicionamento, sem dado.
**Confidence:** média. O foco em segurança e alinhamento é o posicionamento público da Anthropic. Já "a característica mais marcante" ser documento longo está desatualizado. `[skill: tech-mentor-ai]` Em 2026, o Claude tem 200K tokens (1M em beta), enquanto o Gemini oferece 1M a 2M e o Llama 4 Scout chega a 10M. O diferencial que a referência destaca no Claude é uso de ferramentas e fluxos agênticos (SWE-Bench ~81%), não o tamanho do contexto. Ver [[wiki/entities/anthropic]] e [[wiki/concepts/janela-de-contexto]].

**Claim:** O DeepSeek se destaca em raciocínio e programação, é competitivo em desafios de código e entrega alto desempenho sem exigir recursos computacionais massivos.
**Evidence:** "Desenvolvedores frequentemente testam DeepSeek contra outros modelos", sem números.
**Confidence:** média-alta. A eficiência é o ponto mais sólido: arquitetura [[wiki/concepts/mixture-of-experts|MoE]] e preço muito abaixo dos modelos fechados (`[skill: tech-mentor-ai]` V3.2 com "90% do GPT-5.4 a 1/50 do preço", pesos MIT). O vídeo não menciona que os pesos são abertos. Ver [[wiki/entities/deepseek]].

**Claim:** O Llama, da Meta, serve sobretudo de modelo base: desenvolvedores, universidades e startups fazem fine-tuning e constroem produtos em cima dele, e vários chatbots online "na verdade são construídos sobre variações do Llama". Por isso ele "acelerou a pesquisa em IA no mundo inteiro".
**Evidence:** Descrição do papel no ecossistema.
**Confidence:** alta para o papel de base de fine-tuning. Já "código aberto" é impreciso: o Llama distribui pesos sob a Llama Community License, que limita o uso acima de 700M usuários ativos mensais e exige a marca "Built with Llama" `[skill: tech-mentor-ai]`. É [[wiki/concepts/open-weight-model]], não open source no sentido da OSI. Ver [[wiki/entities/meta]].

**Claim:** O Perplexity é um "mecanismo de busca com IA": responde com citações e links verificáveis, navega na web e resume notícias e artigos.
**Evidence:** Contraste com "chatbots tradicionais, que simplesmente geram respostas".
**Confidence:** alta para o posicionamento. É o exemplo mais claro de produto que não é um modelo de fundação: orquestra busca, recuperação e geração ([[wiki/concepts/rag-como-ferramenta-de-busca]]). `[external, não verificado nesta sessão]` O Perplexity usa modelos de terceiros e modelos próprios (família Sonar). Citações reduzem, mas não eliminam, o risco de resposta que não bate com a fonte. Ver [[wiki/entities/perplexity]].

**Claim:** O Grok, da xAI, é integrado ao X, traz informação em tempo real das discussões da rede, resume tendências e tem personalidade "mais ousada ou provocadora", menos corporativa.
**Evidence:** O vídeo contrasta com "modelos que dependem apenas de dados e de treinamentos estatísticos".
**Confidence:** média-alta para tempo real via X e tom. O contraste final é uma simplificação: o que separa os modelos aí é o acesso a ferramentas de busca, não o modelo em si, e ChatGPT, Gemini e Claude também consultam a web. O "mais convencional" do original provavelmente é "mais conversacional" (ASR; ficou literal no raw). Ver [[wiki/entities/xai]].

**Claim:** O Midjourney é diferente de todos os outros porque gera imagem, não texto. Interpreta o prompt como conceitos visuais (iluminação, textura, composição), é preferido por designers e criadores pela qualidade estética e permite refinar e aumentar a resolução.
**Evidence:** "Muitos usuários acreditam" que suas imagens estão entre as mais cinematográficas disponíveis, uma afirmação de percepção.
**Confidence:** média: a estética é avaliação subjetiva e não há comparação com outros geradores. "Quanto mais detalhado o prompt, melhor o resultado" é heurística útil, mas não absoluta. Ver [[wiki/entities/midjourney]].

**Claim (implícita, do roteiro):** Escolher IA é escolher por objetivo (produtividade, raciocínio, busca, imagem), porque cada uma foi feita para um propósito.
**Evidence:** É a estrutura do vídeo inteiro.
**Confidence:** média-alta como intuição, e converge com a ideia de escolher modelo por caso de uso em [[wiki/concepts/criterios-de-selecao-de-provedor-llm]] e [[wiki/concepts/modelo-por-leverage-tarefa]]. `[skill: tech-mentor-ai]` A ressalva é que, em 2026, os modelos de fronteira ficaram a 3 pontos percentuais uns dos outros em SWE-Bench, e boa parte das diferenças do vídeo está no produto (integrações, busca, tom), não no modelo.

## Entities & Concepts Touched

- [[wiki/entities/openai]]: ChatGPT, gerações do GPT-3.5 ao GPT-5.2.
- [[wiki/entities/google]]: Gemini e o ecossistema Google/Android.
- [[wiki/entities/anthropic]]: Claude, segurança, textos e documentos longos.
- [[wiki/entities/deepseek]]: raciocínio, programação, eficiência.
- [[wiki/entities/meta]]: Llama como modelo base.
- [[wiki/entities/perplexity]] (novo): busca com citações.
- [[wiki/entities/xai]]: Grok, tempo real via X.
- [[wiki/entities/midjourney]]: geração de imagem.
- [[wiki/concepts/modelo-vs-produto-de-ia]] (novo)
- [[wiki/concepts/llm-large-language-model]]
- [[wiki/concepts/aprendizado-multimodal]]
- [[wiki/concepts/open-weight-model]]
- [[wiki/concepts/alucinacao-llm]]
- [[wiki/concepts/janela-de-contexto]]
- [[wiki/concepts/criterios-de-selecao-de-provedor-llm]]
- [[wiki/concepts/rag-como-ferramenta-de-busca]]
- [[wiki/concepts/modelo-por-leverage-tarefa]]

## Open Questions

- **Autoria e data:** o canal não se identifica na transcrição. O GPT-5.2 apresentado como "agora" sugere fim de 2025 ou início de 2026.
- **Vídeo prometido e não entregue:** a abertura promete "criação de imagens e vídeos super-realistas", mas nenhum modelo de vídeo (Sora, Veo, Kling) é coberto.
- **"Mais convencional" ou "mais conversacional"?** O trecho sobre o Grok parece erro de legenda; ficou literal no raw.
- **Modelos chineses e europeus ausentes:** Qwen, Mistral, GLM e Kimi, que a referência de 2026 põe perto da fronteira, não aparecem. O recorte é de marcas conhecidas do consumidor, não de capacidade.

## Raw Quotes

> "Cada modelo de IA foi criado com objetivos e propósitos completamente diferentes."

> "O Llama é menos sobre um chatbot polido para usuários comuns e mais sobre ser a tecnologia base por trás de muitas ferramentas de IA."

> "Diferente de chatbots tradicionais, que simplesmente geram respostas, o Perplexity enfatiza fornecer respostas com citações e fontes."
