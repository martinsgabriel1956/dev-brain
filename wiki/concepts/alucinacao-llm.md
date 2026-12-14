---
type: concept
title: "Alucinação de LLM"
aliases: ["hallucination", "llm hallucination", "alucinacao", "llm mente"]
date_created: 2026-07-30
date_updated: 2026-12-14
source_count: 14
tags: [alucinacao, hallucination, ai-safety, rag, guardrails, llm-as-judge, faithfulness]
skill: tech-mentor-ai
status: draft
---

# Alucinação de LLM

Fenômeno amplamente documentado na academia em que um LLM gera com confiança fatos, referências, features, pacotes de código ou dados que não existem. Não é falha ocasional nem exagero anedótico: benchmarks mostram taxas de erro factual substanciais mesmo em modelos considerados estado da arte no momento do teste.

## Causa Raiz (Segundo Pesquisa da OpenAI)

Os procedimentos padrão de treinamento e avaliação de LLMs recompensam o palpite em vez do reconhecimento de incerteza — um modelo que "chuta" uma resposta tem, em média, expectativa de pontuação maior em benchmarks do que um modelo que responde "não sei". Duas consequências práticas descritas em [[wiki/sources/porque-nunca-confiar-em-llm-alucinacao]]:

- **A precisão nunca chegará a 100%**, independente do tamanho do modelo ou da capacidade de busca/raciocínio — algumas perguntas do mundo real são inerentemente impossíveis de responder com certeza.
- **Modelos pequenos podem reconhecer seus próprios limites mais facilmente do que modelos grandes** ("superinteligentes"), um paralelo direto com o comportamento de confiança excessiva observado em humanos.

Prompts que pedem explicitamente reconhecimento de incerteza ("me pergunta se não tiver certeza", "busca uma fonte antes de responder") reduzem a alucinação na prática — efeito consistente com essa causa raiz, já que dá ao modelo permissão explícita para não "chutar".

## Onde Alucinação Aparece na Prática

- **Fatos factuais** — datas, eventos, dados verificáveis apresentados com o mesmo tom de confiança de uma resposta correta.
- **Código** — pacotes/libs inventados (nomes que não existem) ou funcionalidades inexistentes atribuídas a pacotes reais. Um corpus citado de 576.000 gerações de código continha 205.000 pacotes totalmente alucinados.
- **Referências acadêmicas** — pedir para a LLM escrever um artigo científico tipicamente produz citações que não existem.

## Mitigações (Reduzem, Não Eliminam)

| Técnica | Efeito | Limite |
|---|---|---|
| [[wiki/concepts/tool-call]] (busca na web, execução de testes) | Ancora a resposta em dado externo verificável em tempo real | Depende do modelo de fato invocar a ferramenta e da fonte encontrada ser confiável |
| [[wiki/sources/rag-retrieval]] (RAG) | Injeta documentos reais no contexto, reduzindo a dependência do "modelo mental" interno da LLM | Não elimina alucinação — o modelo ainda pode ignorar ou distorcer o documento fornecido |
| LLM-as-judge medindo **faithfulness** (ver [[wiki/sources/evals-sistematicas]]) | Verifica, num segundo passo, se a resposta está ancorada no documento antes de entregá-la ao usuário | Adiciona latência/custo; o próprio juiz é uma LLM sujeita a viés |
| Prompt explícito pedindo reconhecimento de incerteza | Reduz "chute" ao dar permissão para o modelo admitir não saber | Não resolve a causa raiz do incentivo de treinamento, só mitiga no nível de prompt |

Nenhuma dessas técnicas, isolada ou combinada, zera a alucinação — sempre resta um grau residual de invenção, conforme o próprio paper da OpenAI conclui sobre o limite teórico de 100% de precisão.

## Elegibilidade de Chunks Como Gatilho de Recusa

[[wiki/sources/rag-introducao-pipeline-completo]] dá uma versão concreta, em nível de pipeline, da mitigação "reconhecer incerteza": no retrieval de um RAG, nem todo chunk retornado pela busca vetorial é confiável o suficiente para compor a resposta — ver [[wiki/concepts/elegibilidade-de-chunks]]. Se nenhum chunk recuperado atinge o threshold de confiança definido, a recomendação é a mesma já documentada aqui: admitir que não se tem a informação é preferível a responder com contexto descontextualizado.

## Consequência de Produto: Risco Jurídico

Uma LLM em produção que alucina para o usuário final gera passivo jurídico direto para a empresa — caso citado: Air Canada foi condenada a indenizar um cliente porque o chatbot da empresa deu uma informação falsa sobre política de reembolso. Esse risco cresce com [[wiki/concepts/tool-call|capacidades agênticas]] do chatbot (ex.: oferecer descontos automaticamente): um usuário mal-intencionado pode tentar induzir a LLM a alucinar uma resposta favorável a si mesmo.

## Pipeline de Produção Recomendado (Chatbot Corporativo)

1. Prompt engineering sobre a pergunta bruta do usuário (correção, detalhamento).
2. Retrieval de documentação interna via RAG.
3. Prompt final citando o trecho exato da documentação relevante, pedindo para a LLM explicar apenas aquele trecho.
4. Segunda verificação via LLM-as-judge medindo faithfulness (fidelidade da resposta ao documento).
5. Se reprovar, o processo recicla até a resposta ficar ancorada no documento antes de ir ao usuário.

Esse fluxo é a aplicação concreta do modelo de guardrails de entrada/saída já documentado em [[wiki/sources/ai-safety-guardrails]] (grounding check como output filter).

## Mitigação Heurística: Reiniciar a Sessão ao "Sentir" Degradação

[[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] documenta uma versão informal da mitigação `/clear` + nova sessão já registrada em [[wiki/concepts/degradacao-de-contexto]]: em vez de disparar por contagem de tokens ou threshold técnico, o autor reinicia a conversa ao perceber subjetivamente que as respostas pioraram — encerra com uma frase de fechamento, fecha o terminal e começa do zero. Para recuperar contexto de conversas anteriores sem manter a sessão longa viva, pede ao agente para buscar a discussão relevante em conversas passadas em vez de simplesmente confiar na memória da sessão atual. É a mesma lógica técnica já documentada, aplicada por sinal qualitativo em vez de métrica.

## Mitigação: Ancorar em Análise Estática

Alimentar o LLM com fatos determinísticos do código reduziu alucinações no DMV ("boa parte", sem métrica), mas não dispensou revisão — [[wiki/concepts/analise-estatica-como-ancora-de-llm]].

## Adição (2026-10-14)

Causa conceitual no nível mais básico: o LLM prevê a sequência de tokens mais provável e não consulta base de fatos, logo não há garantia de correção. [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]]

## FrontPUSH: alucinação por falta de contexto

[[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: sem contexto "minimamente correto", "ela vai começar a alucinar, vai começar a inventar"; pedido genérico → resposta genérica. A aula diz que o modelo "confirma em vários lugares" o que é confiável. Sem uma tool de busca, porém, não há verificação: só a frequência do fato nos dados de treino.

## "Erros com Muita Confiança" no GPT-3

O vídeo de divulgação [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]] descreve a limitação dos modelos GPT-3 como "cometiam erros com muita confiança" e diz que gerações seguintes cometem "menos erros óbvios". É a alucinação descrita para leigos. O vídeo sugere que ela diminui a cada geração, mas não diz que continua existindo.

## Tipo Garantido Não Elimina Alucinação

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: o modelo tipado "pode alucinar", escolhendo a opção errada, mas não sai do formato. A afirmação de que, por ser calibrado, "a chance de alucinar é muito menor" confunde detectar o erro com reduzi-lo ([[wiki/concepts/calibracao-de-probabilidade]]).

## Padrão, não fato

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]]: o modelo "não armazena fatos como se fosse um banco de dados", aprende padrões estatísticos; sabe que "Brasil" e "Copa" aparecem juntos, mas o ano é "uma aposta probabilística". Exemplos: biblioteca Python que não existe, dado estatístico errado. Conclusão: verificar quando a precisão importa. O vídeo põe o [[wiki/concepts/rlhf]] como remédio; outras páginas mostram que ele também ensina a soar confiante.

## Key Sources

- [[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] — reinício heurístico de sessão (sem threshold técnico) como mitigação prática de alucinação/degradação
- [[wiki/sources/porque-nunca-confiar-em-llm-alucinacao]] — origem desta página: estatísticas de taxa de erro factual, paper da OpenAI sobre causa raiz, caso Air Canada, alucinação de pacotes de código, pipeline de produção com RAG + LLM-as-judge
- [[wiki/sources/como-usar-ia-para-aprender-programacao-sem-atrofiar]] — "informações falsas" como o principal risco factual do estudo com IA; exige [[wiki/concepts/pensamento-critico]], sobretudo em conteúdo complexo
- [[wiki/sources/extrair-melhor-codigo-de-agentes-ia-planejamento-plan-mode-skills]] — alucinação de pacotes/métodos/componentes em código corporativo explicada pelo treino em código público; [[wiki/concepts/skills-agente|skills]] propostas como mitigação (injetar padrões e esquemas internos)
- [[wiki/sources/rag-introducao-pipeline-completo]] — conceito de "chunks elegíveis" com threshold de confiança: se nenhum chunk recuperado for elegível, o sistema deve recusar responder em vez de alucinar com contexto ruim
- [[wiki/sources/dmv-california-ia-descoberta-regras-negocio-mainframe-cobol]] — análise estática como contexto restrito reduz alucinação
- [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] — RAG apresentado como forma de reduzir respostas genéricas/alucinadas; regras só no prompt, sem validação da saída (ver Open questions da fonte)
- [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]] — causa básica: previsão probabilística de tokens, sem consulta a base de fatos
- [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: FrontPUSH, módulo de IA, parte 2: contexto mal definido como causa

## Key sources (adição 2026-10-08)

- [[wiki/sources/por-que-programadores-tem-os-melhores-prompts-ia-amplia-distancia-balta]] — Prompt vago leva o modelo a preencher lacunas com o padrão do treino ([[wiki/concepts/prompt-vago-vs-prompt-especifico-demais]]).

- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]] — modelo que expõe confiança calibrada ([[wiki/concepts/rlcd]]) mitiga; schema válido não garante acerto
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: "erros com muita confiança" como descrição leiga
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: alucinação continua; calibração ajuda a detectar, não a evitar
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: padrões estatísticos, não banco de fatos; exemplo Brasil/Copa
