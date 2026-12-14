---
type: source
title: "Como uma LLM funciona por dentro: tokens, embeddings, Transformer, treinamento e modelos open source"
aliases: ["como uma LLM funciona por dentro", "LLM por dentro", "álgebra linear em escala"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/como-uma-llm-funciona-por-dentro.md
source_url: ""
author: "Não identificado (narrador de canal no YouTube; sem nome na transcrição)"
date_published: ""
date_ingested: 2026-12-14
source_count: 0
tags: [llm, llm-fundamentals, tokenizacao, embeddings, transformer, self-attention, pre-treinamento, fine-tuning, rlhf, temperatura, alucinacao, janela-de-contexto, mixture-of-experts, open-weight, deepseek, minimax]
skill: tech-mentor-ai
status: draft
---

# Como uma LLM funciona por dentro: tokens, embeddings, Transformer, treinamento e modelos open source

## TL;DR

Vídeo de divulgação que percorre o pipeline inteiro de uma [[wiki/concepts/llm-large-language-model]] numa linha só: texto → [[wiki/concepts/tokenizacao]] (IDs inteiros) → [[wiki/concepts/embedding-vectors]] ("coordenadas de significado", com o clássico rei − homem + mulher ≈ rainha, ver [[wiki/concepts/aritmetica-de-vetores-semanticos]]) → dezenas de camadas do [[wiki/concepts/transformer-architecture]] ([[wiki/concepts/self-attention]] com query/key/value e softmax, várias cabeças, depois uma rede feed forward) → distribuição de probabilidade sobre o vocabulário → próxima palavra, uma por vez ([[wiki/concepts/autoregressive-language-model]]). Depois explica o treino em três fases: pré-treinamento (prever a próxima palavra, ajustando parâmetros por [[wiki/concepts/backpropagation]]), [[wiki/concepts/fine-tuning]] (pares instrução → resposta, para sair do "autocomplete gourmetizado") e [[wiki/concepts/rlhf]] (humanos ranqueiam, reward model dá nota, a LLM maximiza a nota). Fecha com limites (temperatura em [[wiki/concepts/hyperparameters-llm]], [[wiki/concepts/alucinacao-llm]], [[wiki/concepts/janela-de-contexto]] pelo custo quadrático da atenção), com o que diferencia um modelo do outro (dados, tamanho, alinhamento) e com modelos de pesos abertos chineses: [[wiki/entities/deepseek]] R1 ([[wiki/concepts/mixture-of-experts]], 671B totais / 37B ativos, MIT) e [[wiki/entities/minimax]]-01 (Lightning Attention, 4M tokens). Conclusão do autor: "nenhuma LLM entende o que tá dizendo".

## Key Claims

- **Parâmetro é um número decimal ajustado no treino**; LLM tem bilhões ou trilhões deles, e o conjunto define o comportamento. Analogia: botão de rádio. → [[wiki/concepts/llm-large-language-model]]
- **Tokenização:** o texto vira pedaços com ID inteiro; "programar" pode virar "program" + "ar"; o tokenizador aprende os padrões mais comuns do texto. → [[wiki/concepts/tokenizacao]]
- **O ID não carrega significado; o embedding carrega.** Cada token vira um vetor de centenas ou milhares de dimensões; vetores parecidos = significados próximos; relações viram direções (rei − homem + mulher ≈ rainha), aprendidas "sozinho, apenas lendo textos". → [[wiki/concepts/embedding-vectors]], [[wiki/concepts/aritmetica-de-vetores-semanticos]]
- **Transformer (Google, 2017, "Attention Is All You Need") substituiu as RNNs:** as RNNs liam uma palavra por vez, eram lentas e esqueciam o começo; o Transformer processa tudo em paralelo e cada palavra "olha" para todas as outras. → [[wiki/entities/attention-is-all-you-need-paper]], [[wiki/concepts/recurrent-neural-network]], [[wiki/concepts/transformer-architecture]]
- **Self-attention em três papéis:** query ("o que eu tô procurando"), key ("o que tem a oferecer"), value ("qual informação eu passo adiante"). Score = produto escalar query × key; softmax vira pesos que somam 1; saída = média ponderada dos values. Exemplo: em "o gato que mora na casa do vizinho dormiu no sofá", "dormiu" puxa muito de "gato" e pouco de "casa". → [[wiki/concepts/self-attention]]
- **Multi-head:** várias cabeças em paralelo, cada uma focando em um aspecto (gramatical, semântico); "oito ou mais". → [[wiki/concepts/self-attention]]
- **Feed forward depois da atenção:** rede densa de duas camadas com ativação no meio. Analogia: atenção é a reunião, feed forward é cada um voltar pra mesa e processar o que ouviu. Bloco repetido dezenas ou centenas de vezes; GPT-3 tem 96 camadas; camadas iniciais pegam gramática, as do meio conceitos abstratos, as finais ideias complexas. → [[wiki/concepts/transformer-architecture]]
- **Pré-treinamento = prever a próxima palavra em trilhões de tokens**, com backpropagation propagando o erro de volta por todas as camadas; custa "vários milhões de dólares". Analogia: aprender a cozinhar ajustando a receita prato a prato. → [[wiki/concepts/backpropagation]]
- **Modelo só pré-treinado completa texto, não segue instrução** ("qual a capital da França?" → "qual a capital da Alemanha?"). Fine-tuning com poucos milhares de pares instrução/resposta de alta qualidade ensina o formato; os parâmetros são os mesmos, só "alinhados". → [[wiki/concepts/fine-tuning]]
- **RLHF:** o modelo gera várias respostas, humanos ranqueiam (útil, precisa, segura), um reward model aprende a prever a preferência humana, e a LLM ajusta parâmetros para maximizar a nota. É o que separa "completar texto" de "assistente útil e seguro". → [[wiki/concepts/rlhf]]
- **Inferência:** a última camada produz uma distribuição de probabilidade sobre todo o vocabulário. Temperatura 0 = sempre o token mais provável (previsível, repetitivo); temperatura alta = escolhas mais criativas e imprevisíveis. → [[wiki/concepts/hyperparameters-llm]]
- **Geração autorregressiva:** cada palavra gerada volta para o input e o modelo roda de novo, até decidir que acabou. → [[wiki/concepts/autoregressive-language-model]]
- **Alucinação vem de o modelo guardar padrões, não fatos:** sabe que "Brasil" e "Copa" andam juntos, mas o ano é "uma aposta probabilística"; exemplos: biblioteca Python inexistente, dado estatístico errado. → [[wiki/concepts/alucinacao-llm]]
- **Janela de contexto existe porque a atenção é quadrática:** dobrar o contexto = 4× mais cálculo. Analogia da mesa de escritório: quando enche, o que estava no começo "cai no chão". → [[wiki/concepts/janela-de-contexto]]
- **O que diferencia modelos com a mesma base Transformer:** dados de treino (o que ele "sabe"), tamanho (capacidade × custo; celular × data center) e alinhamento (fine-tuning + RLHF definem a "personalidade"; por isso o Claude responde diferente do GPT). → [[wiki/entities/openai]], [[wiki/entities/anthropic]], [[wiki/entities/google]]
- **Fechados × abertos:** GPT, Claude e Gemini só via empresa ou terceiros (AWS, Azure); DeepSeek e MiniMax publicam pesos, dá para rodar local, sem pagar por token e sem mandar dados para ninguém. → [[wiki/concepts/open-weight-model]]
- **DeepSeek R1 (jan/"ano passado"):** MoE com 671B parâmetros totais e 37B ativos, treino bem mais barato que o dos americanos, licença MIT; V3.1 híbrido (raciocínio profundo × resposta direta); V3.2 disponível. → [[wiki/entities/deepseek]], [[wiki/concepts/mixture-of-experts]]
- **MiniMax-01:** Lightning Attention como alternativa à atenção tradicional, 456B parâmetros, contexto de 4M tokens; M2.5 (fev/"desse ano") "compete com Claude Opus 4.5 custando 20 vezes menos". → [[wiki/entities/minimax]]

## Entities

[[wiki/entities/attention-is-all-you-need-paper]] · [[wiki/entities/google]] · [[wiki/entities/openai]] · [[wiki/entities/anthropic]] · [[wiki/entities/deepseek]] · [[wiki/entities/minimax]] · AWS, Azure, Gemini (só citados)

## Concepts

[[wiki/concepts/llm-large-language-model]] · [[wiki/concepts/tokenizacao]] · [[wiki/concepts/embedding-vectors]] · [[wiki/concepts/aritmetica-de-vetores-semanticos]] · [[wiki/concepts/transformer-architecture]] · [[wiki/concepts/self-attention]] · [[wiki/concepts/recurrent-neural-network]] · [[wiki/concepts/backpropagation]] · [[wiki/concepts/fine-tuning]] · [[wiki/concepts/rlhf]] · [[wiki/concepts/hyperparameters-llm]] · [[wiki/concepts/autoregressive-language-model]] · [[wiki/concepts/alucinacao-llm]] · [[wiki/concepts/janela-de-contexto]] · [[wiki/concepts/mixture-of-experts]] · [[wiki/concepts/open-weight-model]]

## Divergências e confiança

- **Alta** para o núcleo (tokens → embeddings → atenção Q/K/V → softmax → média ponderada dos values → FFN → próxima palavra): bate com a skill (`references/ai/fundamentals.md`, "Scaled Dot-Product Attention") e com [[wiki/concepts/self-attention]]. **[skill: tech-mentor-ai]** O vídeo omite o fator de escala `1/√d_k` no score, o *positional encoding* (sem ele a atenção não sabe a ordem das palavras) e as conexões residuais + normalização (`Add & Norm`).
- **Tamanho do vocabulário desatualizado.** "Entre 30 e 100.000 1 tokens" (trecho truncado pelo ASR) e a skill fala em 50k–100k; o Llama 3 usa ~128k e o tokenizer `o200k` da OpenAI ~200k `[external, não verificado nesta sessão]`. A faixa vale como ordem de grandeza, não como teto.
- **O tokenizador não "sabe" que palavras são parentes.** O BPE junta os pares de caracteres mais frequentes; a relação entre "programa" e "programação" quem aprende são os embeddings, no treino. O vídeo mistura as duas coisas.
- **rei − homem + mulher ≈ rainha** vem dos embeddings estáticos do word2vec (Mikolov et al., 2013, https://arxiv.org/abs/1301.3781) `[external]`. Em LLM o embedding é contextual: o vetor de "banco" muda conforme a frase. A ilustração vale para a intuição, já registrada em [[wiki/concepts/aritmetica-de-vetores-semanticos]].
- **GPT-3 com 96 camadas:** confere com o paper (175B, 96 camadas, https://arxiv.org/abs/2005.14165) `[external]`; [[wiki/sources/gpt3-language-models-are-few-shot-learners]] já está na wiki.
- **"Camadas iniciais = gramática, finais = ideias complexas"** é a leitura comum de interpretabilidade (probing), não uma regra; o vídeo apresenta como fato.
- **Temperatura 0 = sempre a mesma resposta** é simplificação: decodificação gulosa, mas em APIs reais pode variar por não determinismo de GPU e batching `[external]`. A skill também diz "0 = determinístico".
- **"A conversa longa vai caindo da mesa"** é comportamento do **aplicativo** (o chat corta ou resume o histórico), não do modelo: numa API, estourar a janela dá erro. E "lá pela centésima resposta começa a repetir" se explica também por [[wiki/concepts/degradacao-de-contexto]], que acontece **antes** de a janela encher. Ver [[wiki/concepts/context-compaction]].
- **"Fine-tuning com poucos milhares de exemplos"**: plausível para o formato (LIMA usou ~1.000, https://arxiv.org/abs/2305.11206) `[external]`; os modelos comerciais usam bem mais.
- **"Open source" para DeepSeek e MiniMax:** são **pesos abertos** ([[wiki/concepts/open-weight-model]]). A licença do DeepSeek R1 é MIT, mas dados e código de treino completos não foram publicados. O próprio vídeo diz "os pesos são públicos".
- **Números do DeepSeek R1 e do MiniMax-01** conferem com os papers: R1 sobre a base V3 de 671B/37B ativos (https://arxiv.org/abs/2501.12948, https://arxiv.org/abs/2412.19437); MiniMax-01 com 456B totais, 45,9B ativos por token e até 4M tokens de contexto na inferência (https://arxiv.org/abs/2501.08313) `[external]`. O vídeo omite que o MiniMax-01 também é MoE.
- **"R1 superou GPT e Claude em matemática e programação competitiva":** o paper compara com o OpenAI o1 e fica em patamar parecido; "superou" depende do benchmark `[external]`.
- **MiniMax M2.5 "compete com Claude Opus 4.5 custando 20× menos"**: afirmação de marketing, **não verificada**. Não usar como fato.
- **"Custo de treino bem menor":** o número que circulou (~US$ 5,6M) cobre só a última rodada de treino do V3, sem pesquisa e experimentos anteriores `[external]`.
- **Datas:** "janeiro do ano passado" (R1, jan/2025) e "fevereiro desse ano" (M2.5) põem o vídeo em 2026, provavelmente fevereiro ou março `[inferência]`. date_published vazio.
- **"Nenhuma LLM entende o que tá dizendo"**: posição filosófica do autor, não um resultado técnico. A wiki já registra "IA é probabilidade" em [[wiki/concepts/llm-large-language-model]].

## Open Questions

- O que o narrador quis dizer com "entre 30 e 100.000 1 tokens"? Provavelmente "entre 30 mil e 100 mil", mas o ASR truncou.
- Lightning Attention é atenção linear: o que se perde em qualidade frente à atenção quadrática? O vídeo só mostra o ganho de contexto. A skill trata atenção linear em `references/ai/llm-architectures-2026.md`, que não foi lida neste ingest.
- O vídeo põe RLHF como a fase final; os modelos de raciocínio (R1 incluso) usam RL com recompensa verificável (RLVR/GRPO) em vez de, ou além de, reward model humano. Vale uma página própria?

## Raw quotes worth keeping

- "Tudo isso é álgebra linear aplicada em escala."
- "Eles transformam significado em geometria."
