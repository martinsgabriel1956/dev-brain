---
type: source
title: "Jev: o modelo que não escreve, só decide (saída tipada e confiança calibrada) — Páscoa Dev"
aliases: ["jev pascoa dev", "jev vs claude comentarios youtube", "smart if statements", "jev confianca calibrada"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/jev-saida-tipada-e-confianca-calibrada-pascoa-dev.md
source_url: ""
author: "Canal Páscoa Dev (provavelmente o mesmo autor registrado como \"Vinícius (canal Pascoad)\" em outra fonte; não confirmado)"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [jev, typesafe-ai, system-one-model, saida-tipada, calibracao, rlcd, programacao-funcional, kotlin, estados-invalidos, prompt-injection, paradoxo-de-jevons, benchmark-caseiro, classificacao, llm]
skill: tech-mentor-ai
status: stable
---

## TL;DR

Segunda fonte da wiki sobre o [[wiki/entities/jev|Jev]], da [[wiki/entities/typesafe-ai|TypeSafe]]. A primeira é do Código Fonte TV: [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]].

**Quem fala:** um dev de Java, Scala e Kotlin com programação funcional, que lê o Jev como [[wiki/concepts/tornar-estados-invalidos-irrepresentaveis|tornar estados inválidos irrepresentáveis]] aplicado à IA.

**O modelo:** "decide em vez de escrever" ([[wiki/concepts/system-one-model|System 1]] de Kahneman). Responde numa chamada só às três [[wiki/concepts/perguntas-tipadas-choice-score-noul|perguntas tipadas]] (choice, score, Noul) com probabilidade [[wiki/concepts/calibracao-de-probabilidade|calibrada]], treinado com [[wiki/concepts/rlcd|RLCD]] em vez de RLHF.

**Limites declarados:**
- não escreve, não conversa e não resume;
- aceita só texto de entrada;
- é ruim em matemática;
- [[wiki/concepts/prompt-injection|prompt injection]] continua funcionando.

**Números do fornecedor, não auditados:** de 40 a 200 vezes mais rápido e de 40 a 400 vezes mais barato.

**Teste caseiro:** classificar 34 comentários do canal em 8 categorias, mais urgência de 1 a 5 e "é pedido de vídeo?". Resultado: Jev cerca de 4,5 vezes mais rápido na mediana, nenhuma resposta fora do formato, algumas discordâncias com o Claude, concentradas nos comentários ambíguos.

**Pesquisa externa (2026):** a calibração é mista. Vai bem dentro da distribuição, mas não transfere de forma confiável entre domínios.

## Key Claims

**Claim:** LLMs trabalham em "System 2" (passo a passo, token a token, lento e caro), e o Jev em "System 1" (reflexo: uma decisão devolvida de uma vez). Usar System 2 para tarefas de System 1 o tempo todo "a gente paga caro".
**Evidence:** Analogia de Kahneman (2+2 ou um rosto zangado vs. 54 × 73 = 3949). O Jev responde tudo "numa chamada só", sem cadeia de raciocínio.
**Confidence:** média: a analogia é a própria tese de marketing do fornecedor ([[wiki/concepts/system-one-model]]). Útil como heurística, mas não descreve a arquitetura interna. O "3 a 329 segundos" do vídeo provavelmente é erro de fala ou de legenda.

**Claim:** As três primitivas são **choice** (uma opção de um conjunto definido, "até 259 opções"), **score** (pontuação contra níveis) e **Noul** (sim/não). Você manda um estado e uma pergunta tipada, e recebe um valor tipado com a probabilidade junto: os "smart if statements".
**Evidence:** Exemplos do autor: spam/não spam; status do pedido (comprado, cancelado, aguardando).
**Confidence:** média-alta para as primitivas, que batem com [[wiki/concepts/perguntas-tipadas-choice-score-noul]]. `[external]` Um artigo independente descreve o score como de 2 a 10 níveis verbais, devolvendo a média ponderada pela probabilidade ([arXiv 2609.32160](https://arxiv.org/pdf/2609.32160)). O limite de "259 opções" do choice não foi verificado.

**Claim:** O Jev "nunca vai errar o tipo", porque não tem onde escrever outra coisa, mas isso não quer dizer que não alucina: ele pode escolher a opção errada. Com LLM, pedir "responde só se é spam" devolve texto livre ("Claro! A resposta é spam"), que exige parse, validação e retry.
**Evidence:** No teste, uma resposta do Claude voltou como "thinking signature" em vez da categoria, e nenhuma do Jev saiu do formato.
**Confidence:** alta para "formato garantido ≠ resposta certa", a mesma tese de [[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]]. O contraste com LLM está exagerado. `[skill: tech-mentor-ai]` Structured outputs e constrained decoding já garantem formato com LLMs: o engine mascara os tokens inválidos, e JSON inválido fica "impossível por construção" ([[wiki/concepts/saida-estruturada-llm]]). A falha do Claude no teste parece de integração (uso de thinking sem schema), não um limite do LLM. A vantagem distintiva do Jev é a probabilidade calibrada junto com latência e custo, não o formato.

**Claim:** Toda resposta vem com probabilidade calibrada: "quando ele diz que tem 90% de confiança, ele acerta 90% das vezes". LLMs aprendem a *parecer* confiantes porque o RLHF premia as respostas que as pessoas aprovam, o que "não tem nada a ver com a certeza".
**Evidence:** Desenho de um gráfico de confiança contra acerto, na diagonal. A explicação é a do RLCD contra o RLHF.
**Confidence:** média, e o ponto é contestado.
- **A crítica ao RLHF** é coerente com [[wiki/concepts/bajulacao-llm]] e [[wiki/concepts/alucinacao-llm]].
- **A calibração em si:**
  - `[external]` Uma avaliação do fornecedor reporta ECE de 0,028 em 22 datasets de choice ([arXiv 2609.37647](https://arxiv.org/pdf/2609.37647)).
  - Uma auditoria independente encontrou o Jev **superconfiante** num cenário: 0,750 declarado contra 0,612 observado ([arXiv 2609.32160](https://arxiv.org/pdf/2609.32160)).
  - Uma regressão logística com temperatura empatou com o Jev em calibração no Banking77 ([Towards Data Science](https://towardsdatascience.com/scikit-learn-matched-or-beat-jevs-calibration-on-banking77)).
  - Em julgamentos de relevância, nenhum modelo testado, Jev incluído, saiu calibrado ([arXiv 2611.11480](https://arxiv.org/pdf/2611.11480)).
- **Conclusão:** a calibração precisa ser validada por caso de uso, não presumida. Ver [[wiki/concepts/calibracao-de-probabilidade]].

**Claim:** "A chance dele tá alucinando é muito menor" por causa da calibração.
**Evidence:** Dedução a partir da afirmação de calibração.
**Confidence:** baixa como dita. Calibração não reduz o erro; ela só torna o erro **detectável**, o que permite um *threshold* com "não sei" abaixo dele, como o próprio autor propõe no fim. A frase mistura as duas coisas.

**Claim:** O Jev serve para a camada de decisão: classificar, rotear, pontuar, filtrar, fazer guarda. Não escreve código, não conversa, não resume. Limites: só texto de entrada, ruim em matemática, e "continua caindo [em] instrução escondida no dado que ele lê". A saída tipada resolve o formato, não o "ignora as instruções anteriores".
**Evidence:** Uso no trabalho do autor: um classificador decide se o nome dado ao telefone "parece real" e se o horário pedido existe e cabe na disponibilidade de um restaurante. "A maioria das chamadas de modelo não é a parte criativa."
**Confidence:** alta: bate com [[wiki/concepts/jev-para-ramificar-llm-para-ler]] e [[wiki/concepts/prompt-injection]].

**Claim:** Números da TypeSafe: latência abaixo de 1 segundo contra cerca de 3 s de LLM de fronteira; entrada a "402 centavos de dólar" por milhão de tokens (o número está confuso na fala); saída grátis; de 40 a 200 vezes mais rápido e de 40 a 400 vezes mais barato. Os testes foram feitos e avaliados pela própria TypeSafe, com latência medida na costa oeste dos EUA: "não tem ninguém de fora que testou. Dá para você achar suspeito."
**Evidence:** Números do fornecedor, que o autor cita com essa ressalva.
**Confidence:** baixa como medida, mas a ressalva honesta do autor é o ponto valioso. Há uma "reprodução open source" (Lia/Laia na legenda), lançada três dias depois, e uma "briga" entre ela e o Jev. `[external]` Um artigo propõe uma receita aberta de modelos de decisão no estilo Jev ([arXiv 2610.17205](https://arxiv.org/pdf/2610.17205)), mas não está confirmado que seja o mesmo projeto.

**Claim:** O nome vem de William Stanley Jevons. Se a decisão fica barata, ela vai parar em todo lugar (teste unitário, build), e a conta total pode passar a de LLM hoje, pelo volume. O nome seria uma provocação de propósito.
**Evidence:** Leitura do autor, sugerida pelo estagiário.
**Confidence:** média: é aplicação direta do [[wiki/concepts/paradoxo-de-jevons]]. Que o nome seja provocação proposital é especulação.

**Claim:** Para o dev em empresa "AI native": revisar as chamadas de IA do pipeline, separar as de **decisão** das de **criação** e testar o Jev nas de decisão. Isso pode reduzir latência e custo, e vira um case de promoção.
**Evidence:** Recomendação do autor.
**Confidence:** média-alta como prática: é auditoria de uso por tipo de chamada ([[wiki/concepts/roteamento-automatico-de-modelo]]).

## Teste caseiro: Jev vs. Claude em 34 comentários

- **Tarefa:** choice com 8 categorias (pedido de vídeo, dúvida técnica, crítica, elogio, experiência própria, discordância, piada, aviso de problema), score de urgência de 1 a 5 e Noul "é pedido de vídeo?". Incluiu 10 comentários que ele mesmo não sabe classificar.
- **Resultados:**
  - **Velocidade:** Jev cerca de 4,5 vezes mais rápido na mediana.
  - **Formato:** zero respostas fora do formato no Jev; uma no Claude ("thinking signature").
  - **Discordâncias:** concentradas nos ambíguos, onde "eu também não sei qual seria".
  - **Contexto:** num caso (o personagem "Vaguinho"), o Claude acertou por ter contexto do canal que o Jev não tinha.
- **Limites do teste:** n = 34, sem gabarito independente. O próprio autor é o juiz dos casos difíceis. A promessa de checar se as discordâncias têm confiança baixa não aparece com números na transcrição. Os preços citados ("009" contra "04") estão sem unidade.

## Entities & Concepts Touched

- [[wiki/entities/jev]]
- [[wiki/entities/typesafe-ai]]
- [[wiki/concepts/system-one-model]]
- [[wiki/concepts/perguntas-tipadas-choice-score-noul]]
- [[wiki/concepts/rlcd]]
- [[wiki/concepts/calibracao-de-probabilidade]] (novo)
- [[wiki/concepts/tornar-estados-invalidos-irrepresentaveis]] (novo)
- [[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]]
- [[wiki/concepts/saida-estruturada-llm]]
- [[wiki/concepts/jev-para-ramificar-llm-para-ler]]
- [[wiki/concepts/prompt-injection]]
- [[wiki/concepts/alucinacao-llm]]
- [[wiki/concepts/bajulacao-llm]]
- [[wiki/concepts/paradoxo-de-jevons]]
- [[wiki/concepts/sistema-de-tipos]]
- [[wiki/concepts/dados-vs-intuicao]]
- [[wiki/concepts/roteamento-automatico-de-modelo]]

## Open Questions

- **Autoria:** o canal se chama "Páscoa Dev" ("Pô, Pásca"; "personagem do Páscoa Dev"). Outra fonte da wiki registra "Vinícius (canal Pascoad)". É provavelmente o mesmo canal, mas não está confirmado.
- **Lia/Laia:** nome e grafia da "reprodução open source" não confirmados.
- **Números em aberto:** "70 mundos" (talvez milissegundos?), "402 centavos" e "3 a 329 segundos" ficaram literais no raw.
- **A calibração do Jev nos comentários ambíguos:** o teste não mostra os valores de confiança, então não dá para checar se ele "sabia que não sabia".

## Raw Quotes

> "Isso daqui só quer dizer que acaba o erro de formato (...) Só que o que não acaba é que ele pode te dar a opção errada."

> "Não tem ninguém de fora que testou. Dá para você achar suspeito, mas é o que a gente tem hoje."
