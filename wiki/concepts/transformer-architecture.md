---
type: concept
title: "Transformer Architecture"
aliases: ["transformers", "arquitetura transformer"]
date_created: 2026-09-18
date_updated: 2026-12-14
source_count: 7
tags: [transformers, llm-fundamentals, self-attention, embeddings, attention-is-all-you-need]
skill: tech-mentor-ai
status: stable
---

## Definição

Arquitetura de rede neural introduzida no paper [[wiki/entities/attention-is-all-you-need-paper]] (2017), base de praticamente todas as LLMs generativas modernas (GPT, Claude, Gemini). Substituiu arquiteturas recorrentes (RNN/LSTM) ao processar a sequência inteira em paralelo, usando [[self-attention]] para capturar relações entre tokens independentemente da distância entre eles.

## Pipeline de Alto Nível

```
Input tokens → Token Embeddings + Positional Encoding
             → N × [Multi-Head Attention → Add & Norm → FFN → Add & Norm]
             → Output logits
```

1. **Tokenização**: input vira [[tokenizacao|tokens]], cada um mapeado a um ID no vocabulário do modelo.
2. **Embeddings**: cada ID é traduzido em um [[embedding-vectors|embedding vector]] — representação numérica do significado geral do token.
3. **Positional Encoding**: um vetor extra é somado ao embedding para injetar informação de ordem, já que a atenção por si só é invariante à posição.
4. **Self-Attention** (N camadas, cada uma com múltiplas "heads"): cada token gera vetores Q/K/V e calcula sua relação de importância com todos os outros tokens da sequência — ver [[self-attention]].
5. **FFN (Feed-Forward Network)**: aplicado independentemente a cada token após a atenção; responsável por boa parte da "memória" factual do modelo.
6. **Output**: logits sobre o vocabulário inteiro, usados para prever o próximo token.

## Por que Substituiu Arquiteturas Anteriores

Antes do Transformer, modelos já usavam embedding vectors para representar significado de tokens, mas tinham dificuldade em capturar **contexto** — a relação entre um token e os demais na mesma sequência. O mecanismo de self-attention resolveu isso computando, para cada par de tokens, um score de relevância mútua, processado em paralelo (não sequencialmente como em RNNs). Isso é o que permitiu o salto de qualidade em modelos generativos a partir de 2017-2018.

## Custo Computacional

Self-attention é O(n²) no comprimento da sequência — para n tokens, a matriz de atenção é n×n. Isso é o gargalo físico por trás do limite de [[context-window|context window]] e motivou arquiteturas alternativas como [[wiki/concepts/mamba-ssm]] (O(n)) e otimizações como [[wiki/concepts/flash-attention]] (mesmo resultado matemático, muito mais eficiente em memória).

## Conexões

- [[self-attention]] — o componente central da arquitetura; mecanismo de cálculo de contexto
- [[embedding-vectors]] — a representação de significado sobre a qual a atenção opera
- [[positional-encoding]] — como a ordem dos tokens é injetada, já que atenção pura é invariante à posição
- [[tokenizacao]] — etapa anterior que transforma texto em tokens/IDs
- [[wiki/entities/attention-is-all-you-need-paper]] — paper de origem (2017)
- [[mixture-of-experts]] — variação que substitui o FFN denso por experts esparsos
- [[wiki/concepts/flash-attention]] — otimização de implementação do cálculo de atenção
- [[wiki/concepts/mamba-ssm]] — arquitetura alternativa O(n) para sequências longas

## Alternativa recorrente com memória crescente

[[wiki/sources/google-nao-esta-perdendo-corrida-ia-memory-caching-gemini-live]] apresenta [[wiki/concepts/memory-caching-rnn]]: RNNs com checkpoints de estado fecham parte do gap de recall vs Transformer sem custo O(L²) — mas o Transformer segue líder em recall *in-context*. Contraste com [[wiki/concepts/recurrent-neural-network]].

## Adição (2026-10-14)

Visão introdutória: o Transformer analisa todos os tokens **simultaneamente** (não em sequência), pesa relevância por atenção e prevê o próximo token; é uma arquitetura de rede neural, ou seja, ainda [[wiki/concepts/deep-learning]]; o treino paralelo em GPUs viabilizou modelos enormes. Exemplos: "ele/ela" (animal/rua) e "banco". [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]]

## Bloco atenção + feed forward, repetido

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]]: depois da atenção, cada token passa por uma rede feed forward densa (duas camadas, ativação no meio). Analogia: a atenção é a reunião em que todos trocam informação; o feed forward é cada um voltar pra mesa e processar o que ouviu. O bloco se repete dezenas ou centenas de vezes (GPT-3: 96 camadas). Leitura do autor: primeiras camadas pegam gramática, as do meio conceitos abstratos, as finais ideias complexas (é a leitura usual de interpretabilidade, não uma regra). **[skill: tech-mentor-ai]** O vídeo omite o *positional encoding* e o `Add & Norm` (residual + normalização) entre as etapas.

## Key Sources

- [[wiki/sources/como-llms-funcionam]] — visão geral da arquitetura, complexidade O(n²), FlashAttention, MoE, Mamba/SSM como alternativas
- [[wiki/sources/self-attention-mecanismo-transformers]] — deep dive no mecanismo de self-attention especificamente (tokens → embeddings → Q/K → attention score)
- [[wiki/sources/google-nao-esta-perdendo-corrida-ia-memory-caching-gemini-live]] — RNN com Memory Caching como alternativa ao custo quadrático
- [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]] — visão didática: processamento simultâneo, atenção, previsão do próximo token, situado entre deep learning e LLM
- [[wiki/sources/frontpush-ia-o-que-voce-deve-saber-de-ia]]: FrontPUSH, módulo de IA, parte 1: 5º degrau da escada de evolução, adiado para a parte 2
- [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: FrontPUSH, módulo de IA, parte 2: "o Transformer analisa as relações entre todos os tokens", passo do fluxo do slide
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: atenção = reunião, feed forward = voltar pra mesa; 96 camadas do GPT-3; omite positional encoding
