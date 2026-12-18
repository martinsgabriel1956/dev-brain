---
type: concept
title: "Human-in-the-Loop (HITL)"
aliases: ["HITL", "human in the loop", "aprovação humana agente"]
date_created: 2026-06-02
date_updated: 2026-12-17
source_count: 16
tags: [hitl, human-in-the-loop, agente, spec-driven, aprovacao, controle, checkpoint, erros-compostos]
skill: tech-mentor-ai
status: stable
---

# Human-in-the-Loop (HITL)

## TL;DR

Padrão onde o humano intervém e aprova decisões em pontos específicos do fluxo de um agente. Garante que decisões de negócio e tecnologia não sejam tomadas autonomamente pela IA em problemas complexos.

## Por que é Necessário

Agentes operam bem em escopo delimitado com critérios claros. Problemas complexos envolvem decisões com implicações de negócio, arquitetura ou experiência do usuário que a IA não tem autoridade para tomar autonomamente. O HITL preserva o controle humano sem eliminar a autonomia de execução.

## HITL no Spec Driven Development

No [[wiki/concepts/spec-driven-development|Spec Driven Development]], o HITL ocorre em três etapas obrigatórias:

| Etapa | Decisão humana |
|-------|----------------|
| **PRD** | "É isso que eu quero construir?" |
| **Tech Spec** | "É assim que eu quero construir?" |
| **Tarefas** | "Esta lista e ordem fazem sentido?" |

Após aprovação em cada etapa, a execução da etapa seguinte pode ser autônoma.

## Granularidade do HITL

| Nível | Exemplo | Overhead |
|-------|---------|----------|
| **Por tool call** | Aprovar cada `Edit` individualmente | Alto |
| **Por plan** | Plan Mode — revisar plano antes de executar | Médio |
| **Por etapa SDD** | Aprovar PRD → Tech Spec → Tarefas | Baixo |
| **Por deploy** | Revisar PR após execução completa | Mínimo |

O [[wiki/concepts/plan-mode|Plan Mode]] é uma forma leve de HITL: o humano revisa a intenção antes da execução sem aprovar cada ferramenta individualmente.

## HITL como "Nível 3" do Dev Loop

[[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] posiciona o humano-no-loop como o terceiro de três níveis do dev loop (loop React → spec driven → humano decide o próximo passo entre specs — abre PR, triagem de bug, consulta métricas). [[wiki/concepts/loop-engineering|Loop engineering]] é proposto como uma quarta camada que automatiza justamente essa decisão que hoje cabe ao humano nesse nível — mas a fonte é explícita que o loop não decide sozinho *qual* o próximo roadmap: essa continua sendo uma decisão humana mesmo em loops avançados ("loop criador").

## Checkpoints como HITL contra Erros Compostos

[[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] enquadra checkpoints (pontos onde um humano ou sistema automatizado verifica antes do agente continuar) como uma das quatro formas de mitigar erros compostos ao longo de um processo de múltiplas etapas — ver [[wiki/concepts/harness]]. O ponto central é o mesmo já registrado nesta página para o Spec Driven Development: **o agente não decide sozinho quando escalar**; o harness/HITL define isso explicitamente, reduzindo a propagação de um erro cometido cedo para as etapas seguintes.

## Escape Hatch por Limiar de Confiança

[[wiki/sources/oracle-demite-milhares-anatomia-agente-dba-autonomo]] descreve uma implementação concreta de HITL em agentes orientados a evento (ex.: agente de DBA, agente de halt de release): o modelo estima a própria confiança na decisão que está prestes a tomar, e se essa confiança cai abaixo de um limiar definido (ex.: 70%, valor ilustrativo, não uma métrica validada), o agente pausa e escala para um humano em vez de agir. Chamado no vídeo de **escape hatch** — o mesmo princípio de "o agente não decide sozinho quando escalar" já registrado acima para Spec Driven Development e checkpoints, aplicado especificamente a agentes autônomos disparados por trigger (não por chat).

## HITL Forçado pela Taxa de Falso Positivo, Não Só por Design

[[wiki/sources/pipeline-agentes-ia-pentest-idor-critica-nao-substitui]] descreve uma variante do padrão HITL onde a intervenção humana não é uma salvaguarda opcional, mas um gargalo imposto pelo próprio comportamento do agente: um pipeline de pentest exaustivo encontra vulnerabilidades reais, mas também produz um volume alto de falsos positivos, e cada um precisa de um humano para investigar e descartar. Diferente dos exemplos acima (checkpoint por design, escape hatch por limiar de confiança), aqui o HITL é uma consequência direta do trade-off entre cobertura exaustiva e precisão — ver [[wiki/concepts/economia-da-descoberta-automatizada-de-vulnerabilidades]].

## O Humano "Sobe um Andar": de Ler Diff para Definir Política

[[wiki/sources/7-coisas-desenvolvedores-2026-max-lorian]] descreve uma variante de HITL que não é checkpoint dentro de uma execução, mas deslocamento de *onde* o humano atua no sistema como um todo: com agentes escrevendo e revisando PRs entre si (ver [[wiki/concepts/code-review#IA Aprovando PR de IA (GitHub Copilot)|code review de IA por IA]]), o humano deixa de intervir em cada execução e passa a definir as regras que decidem quando um agente pode agir sozinho — quais mudanças um agente pode aprovar, quais diretórios exigem revisão humana, que falha bloqueia o pipeline. Mesma lógica do "escape hatch por limiar de confiança" já registrado nesta página, mas descrita de um ângulo organizacional: "movemos o humano um andar acima e deixamos duas máquinas no andar de baixo discutindo sobre TypeScript."

## Checklist Verbalizado no Prompt Como Substituto do Checkpoint Humano

[[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] descreve uma variante de granularidade "por deploy" (ver tabela acima) onde o próprio checkpoint deixa de ser humano: em vez de o humano ler o diff antes do commit, o autor pede ao agente que audite a si mesmo contra uma lista explícita de critérios (best practices, comentários, consistência, segurança, dados sensíveis) antes de cada commit. Diferente do "Humano 'Sobe um Andar'" já registrado acima — ali o humano ainda define política que outro agente aplica — aqui não há segundo agente nem humano verificando o resultado do checklist; o mesmo agente que gerou o código também audita a própria geração.

## Revisão Técnica + de Negócio em Discovery de Legado

No [[wiki/entities/california-dmv]], a saída de ARC + watsonx passa por revisores técnicos (COBOL) e de negócio (legislação/processos), e a revisão realimenta o ciclo — ver [[wiki/concepts/descoberta-de-regras-de-negocio-legado]].

## Portões de revisão no SDD

No [[wiki/concepts/spec-driven-development]] do Balta, a validação humana entre fases ("revision gates") é um dos quatro princípios: depois da clarificação, sobre o relatório de análise e depois da implementação. O erro comum é aprovar sem ler. Motivo: código gerado rápido acumula decisões implícitas da IA que ninguém revisou. [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Na compra feita por agente

[[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]] descreve uma compra sem humano até o relatório final. Na prática, o fluxo da Shopify para agentes ainda pede que o comprador confirme o total ou pague na página da loja `[external]` ([docs](https://shopify.dev/docs/agents)). Ver [[wiki/concepts/pagamento-por-agente]].

## Key Sources

- [[wiki/sources/agentes-core]] — Um agente é um LLM em loop: decide, age via tools, observa resultado, itera. A diferença para um pipeline é a capacidade de roteamento dinâmico — o LLM escolhe o próximo passo. Complexidade...
- [[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] — checklist de verificação verbalizado no prompt e delegado ao próprio agente gerador, substituindo o checkpoint humano por etapa/deploy
- [[wiki/sources/formacao-ia-devs-aula-04-agentes-planejamento]]
- [[wiki/sources/7-coisas-desenvolvedores-2026-max-lorian]] — humano se move de checkpoint por execução para definidor de política de quando o agente pode agir sozinho
- [[wiki/sources/pipeline-agentes-ia-pentest-idor-critica-nao-substitui]] — HITL como gargalo de triagem de falso positivo, não checkpoint opcional
- [[wiki/sources/formacao-ia-devs-aula-05-qa]]
- [[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] — HITL como nível 3 do dev loop; loop engineering automatiza a execução entre specs mas não a decisão de intenção/roadmap
- [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] — checkpoints como uma das quatro formas de mitigar erros compostos num processo agêntico de múltiplas etapas
- [[wiki/sources/oracle-demite-milhares-anatomia-agente-dba-autonomo]] — escape hatch por limiar de confiança auto-reportada, em agente de DBA disparado por trigger
- [[wiki/sources/dmv-california-ia-descoberta-regras-negocio-mainframe-cobol]] — revisores técnicos e de negócio validam regras geradas por LLM
- [[wiki/sources/frontpush-ia-o-que-acontece-no-backstage-da-ia]]: FrontPUSH, módulo de IA, parte 3: "você permite que eu faça isso? Sim" no debug com Claude Code/Codex; o agente pergunta quando falta permissão ou parâmetro

## Key sources (adição 2026-10-08)

- [[wiki/sources/por-que-programadores-tem-os-melhores-prompts-ia-amplia-distancia-balta]] — Sem revisão humana a IA se perde por dias e segue confiante ([[wiki/concepts/ia-perdida-e-confiante]], [[wiki/concepts/erro-na-velocidade-da-ia]]).

- [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]] — confiança calibrada ([[wiki/concepts/rlcd]]) como gatilho para escalar a um humano

## Key sources (adição 2026-10-26)

- [[wiki/sources/anthropic-code-review-por-agentes-sete-camadas]] — humano dimensionado por risco (0/1/2) e teto de 3–4 rodadas antes de escalar a uma pessoa ([[wiki/concepts/classificador-de-risco-de-revisao-humana]], [[wiki/concepts/ruido-e-loop-de-nitpick-em-revisao-por-agente]]).

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: portões de revisão humana entre as fases do SDD
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: compra autônoma × confirmação humana
