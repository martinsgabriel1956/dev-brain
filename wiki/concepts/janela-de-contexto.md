---
type: concept
title: "Janela de Contexto"
aliases: ["context window", "context length", "janela de tokens"]
date_created: 2026-05-18
date_updated: 2026-12-14
source_count: 14
tags: [llm, tokens, agentes-ia, llmops]
skill: tech-mentor-ai
status: draft
---

## Definição

Quantidade máxima de tokens que um modelo de linguagem consegue processar em uma única chamada — incluindo o histórico de conversa, instruções de sistema, resultados de ferramentas e a resposta gerada. Define o "alcance de memória ativa" do modelo.

---

## Relevância para Agentes

Em ferramentas como Claude Code, a janela de contexto acumula ao longo de uma sessão. Quando esgotada (ou após um período configurado — ex.: 3–5h), ocorre um **reset**: o contexto é zerado e o agente perde a "memória" da sessão.

Esse mecanismo de reset é o gatilho principal para o fenômeno [[token-anxiety]]: a janela finita cria urgência para maximizar o uso antes do próximo reset.

## Trade-offs

| Janela menor | Janela maior |
|---|---|
| Mais barato por chamada | Mais caro por chamada |
| Reset mais frequente | Sessões mais longas sem interrupção |
| Menos contexto retido | Risco de "perda de foco" do modelo em sessões longas |

## Evolução

Modelos mais recentes têm expandido consistentemente o tamanho da janela (de 4k → 8k → 100k → 200k+ tokens). Paradoxalmente, janelas maiores não eliminam a ansiedade — ver [[token-anxiety]] sobre o paradoxo dos modelos mais capazes.

---

## Economizando Janela com Multi-Agent

Duas estratégias reduzem a pressão sobre a janela de contexto do agente principal: [[wiki/concepts/subagentes]] (delega sub-tarefas a janelas de contexto separadas, só o resultado final retorna) e [[wiki/concepts/worktree-paralelismo]] (paraleliza a nível de file system, sem nem compartilhar contexto entre agentes). Restringir as `tools` disponíveis a um subagente também reduz o tamanho do seu system prompt.

## Idioma Afeta o Consumo da Janela

O custo em tokens de um texto não é neutro em relação ao idioma. Devido ao [[byte-pair-encoding]], escrever em português consome **62% mais tokens** do que o equivalente em inglês — ver [[token-tax-multilingual]].

Na prática: um `CLAUDE.md` de 500 linhas em português esgota 62% mais contexto por sessão do que em inglês. Em uso intenso com [[spec-driven-development]], esse multiplicador é um custo real.

---

## Heurística de Campo: ~200k Tokens Mesmo com Janelas de 1M

Mesmo com janelas de contexto de até 1M de tokens disponíveis, a recomendação prática registrada em [[wiki/sources/spec-driven-development-otimizando-contexto-agentes]] é manter o uso em torno de ~200k tokens — quanto maior a proporção da janela ocupada, maior a chance de alucinação. É a mesma lógica por trás de [[wiki/concepts/rpi-workflow]] e [[wiki/concepts/spec-driven-development]]: salvar research e planejamento em Markdown fora da janela, para que a implementação comece com contexto baixo mesmo em mudanças que tocam dezenas de arquivos.

## O Que Está Fora da Janela Não Existe

[[wiki/sources/engenharia-de-contexto-vs-prompt-engineering-gargalo-real-times-ia]] reforça, com um caso concreto, um ponto frequentemente subestimado: o modelo não "esquece" o que não está na janela — aquilo **nunca esteve lá**. Um projeto real acumula anos de regras de negócio e decisões de arquitetura que vivem, na melhor das hipóteses, na cabeça de duas ou três pessoas; se essas regras não foram transformadas em artefato dentro do repositório (ver [[wiki/concepts/context-engineering-harness]]), o prompt mais detalhado do mundo não as coloca na janela. A fonte ilustra com um serviço de cobrança recorrente gerado com um prompt caprichado (idempotência, formato de resposta, tratamento de erro especificados) que ignorou uma regra central — cobrança deve passar por fila de auditoria — documentada em um arquivo que a IA nunca leu. A analogia usada: instruções detalhadíssimas para uma pessoa vendada numa sala que ela nunca viu, seguidas da reclamação de que ela esbarrou no móvel.

## Granularidade de Subagentes e a Janela do Agente Principal

[[wiki/sources/subagentes-quando-vale-a-pena-custo-velocidade-tlc-spec-driven]] mostra um mecanismo direto de como o número de subagentes afeta a janela do agente principal: cada subagente retorna um output ao terminar, e é o **acúmulo desses outputs** — não o volume de trabalho de cada subagente individualmente — que polui a janela do principal. Num benchmark de campo (mesma spec de 17 tasks), rodar tudo sem subagentes terminou com a janela do principal em 74%; agrupar as tasks em poucos subagentes coesos (3, no sweet spot testado) terminou com a janela em apenas 26% — margem que importa porque qualquer correção pós-implementação num one-shot já em 74% tende a saturar a janela de 200k tokens e degradar qualidade. Ver [[wiki/concepts/subagentes]].

## Adição (2026-10-14)

Janela de 128k tokens não equivale a 128k palavras: a razão tokens/palavra varia por idioma e conteúdo (≈1,3–1,7 em português). [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]]

## Sintomas de Janela Cheia

[[wiki/sources/claude-code-tudo-que-precisa-saber-harness-comandos-contexto]] lista sinais práticos para abrir nova sessão: esquecer instrução inicial, repetir erro já corrigido, reler arquivos recém-lidos e responder genérico sem citar o código. É heurística de uso, sem medição.

## Meta de 30% e Contexto Novo por Fase

[[wiki/sources/fluxo-completo-feature-com-ia-design-doc-worktrees-valdemar-neto]] recomenda ficar em no máximo 30% de uma janela de 200.000 tokens e abrir contexto novo a cada fase. Na demonstração, os planos terminam em 31%, 34% e 37%, e a conversa de quebra em 44%. É heurística sem medição, mais conservadora que os ~40% de [[wiki/concepts/dumb-zone]].

## FrontPUSH: contexto ≠ parâmetros

[[wiki/sources/frontpush-ia-o-que-sao-as-llms]] define contexto como "toda a informação que a IA consegue 'enxergar' naquele momento" (pilar 2) e explica a perda em chats longos: o contexto "vai aumentando" e é "enxugado". A fala diz que um contexto grande "estoura a quantidade de parâmetros". O limite, porém, é a janela, medida em tokens; os parâmetros são os pesos fixos do modelo, e o próprio slide separa os dois pilares.

## Contexto Longo Como "Característica Marcante" do Claude: Desatualizado

Em [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]], lidar com documentos muito longos aparece como a característica mais marcante do Claude. `[skill: tech-mentor-ai]` Em 2026, o Claude tem 200K tokens (1M em beta), o Gemini 1M a 2M e o Llama 4 Scout 10M. O tamanho do contexto deixou de ser diferencial de um único fornecedor.

## Por que a janela existe: custo quadrático

Em [[wiki/sources/como-uma-llm-funciona-por-dentro]]: a atenção compara cada token com todos os outros, então o custo cresce com o quadrado do número de tokens (dobrar o contexto = 4× mais cálculo). Analogia da mesa de escritório: quando enche, o que estava no começo "cai no chão". Duas ressalvas: cortar mensagens antigas é coisa do aplicativo de chat, não do modelo (numa API, estourar a janela dá erro); e o "esquecer" lá pela centésima resposta também é [[wiki/concepts/degradacao-de-contexto]], que vem antes de a janela encher. O mesmo vídeo cita o [[wiki/entities/minimax]]-01 com 4M tokens via atenção linear.

## Key Sources

- [[wiki/sources/fluxo-completo-feature-com-ia-design-doc-worktrees-valdemar-neto]] — meta de 30% e percentuais observados na demonstração
- [[wiki/sources/claude-code-tudo-que-precisa-saber-harness-comandos-contexto]] — sintomas de janela cheia
- [[wiki/sources/token-anxiety-agentes-ia-comportamento-devs]]
- [[wiki/sources/custo-tokens-portugues-vs-ingles]]
- [[wiki/sources/multiplos-agentes-worktrees-subagentes-claude-code]]
- [[wiki/sources/spec-driven-development-otimizando-contexto-agentes]] — heurística de ~200k tokens mesmo com janelas de 1M disponíveis
- [[wiki/sources/engenharia-de-contexto-vs-prompt-engineering-gargalo-real-times-ia]] — caso concreto de regra de negócio fora da janela (fila de auditoria de cobrança) e a analogia da pessoa vendada
- [[wiki/sources/subagentes-quando-vale-a-pena-custo-velocidade-tlc-spec-driven]] — outputs de subagentes acumulados na janela do principal escalam com o número de subagentes, não com o volume de trabalho; benchmark mostrando janela final de 26% (3 subagentes) vs. 74% (sem subagentes)
- [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]] — argumento para top-K enxuto: desempenho cai com contexto muito grande e chunks irrelevantes poluem a resposta ([[wiki/concepts/top-k-retrieval]])
- [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]] — 128k tokens ≠ 128k palavras; razão varia por idioma
- [[wiki/sources/frontpush-ia-o-que-sao-as-llms]]: FrontPUSH, módulo de IA, parte 2: pilar 2; confusão contexto × parâmetros

## Key sources (adição 2026-10-07)

- [[wiki/sources/engenharia-de-contexto-write-select-compress-isolate-felipe-fagundes]] — tese: o problema é o que entra na janela, não o tamanho; janela maior não resolve
- [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]]: contexto longo deixou de ser diferencial de um fornecedor
- [[wiki/sources/como-uma-llm-funciona-por-dentro]]: custo quadrático da atenção; analogia da mesa; corte é do app, não do modelo
