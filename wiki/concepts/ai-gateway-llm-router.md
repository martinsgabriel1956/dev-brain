---
type: concept
title: "AI Gateway / LLM Router (Proxy Multi-Provider)"
aliases: ["ai gateway", "llm gateway", "proxy multi-provider", "litellm", "portkey"]
date_created: 2026-08-05
date_updated: 2026-12-14
source_count: 6
tags: [tech-mentor-ai, ai-gateway, llm-router, proxy-pattern, fallback, multi-provider]
skill: tech-mentor-ai
status: stub
---

# AI Gateway / LLM Router (Proxy Multi-Provider)

Camada de proxy (self-hosted ou gerenciada) que fica entre a aplicação/ferramenta cliente e os providers reais de LLM (Anthropic, OpenAI, Google, OpenRouter, providers chineses etc.), expondo uma única URL/API compatível — normalmente o formato da API da Anthropic ou da OpenAI — para que o cliente funcione como *drop-in replacement*: só troca a `base_url` e a chave de API, sem mudar código nem fazer login real na conta original. Exemplos conhecidos de mercado: LiteLLM, Portkey (ver `references/ai/ai-gateway.md`, skill tech-mentor-ai). [skill: tech-mentor-ai]

## Por que existe

Sem gateway, uma aplicação fica hardcoded a um provider: se ele cai, a app cai; não há roteamento por custo, nem visibilidade centralizada de logs/gasto, nem retry inteligente em rate limit. O gateway resolve isso concentrando logging, rate limiting, cache e fallback numa única camada — ver diagrama em `references/ai/ai-gateway.md`.

## Caso concreto: [[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]]

A fonte descreve um gateway self-hosted (deploy de um clique via [[wiki/entities/hostinger]]) usado para dois fins distintos que costumam ser confundidos:

1. **Mapeamento de modelo** — a ferramenta cliente ([[wiki/entities/claude-code]]) "acha" que está chamando um modelo Anthropic, mas o gateway redireciona para outro modelo real (ex.: GLM 5.2 via [[wiki/entities/openrouter]]) sem o cliente perceber.
2. **[[wiki/concepts/rotacao-de-contas-free-tier]]** — cadastro de múltiplas contas do mesmo provider e rotação automática entre elas quando uma esgota a cota. Este é o padrão distinto: não escolhe o *melhor* modelo para a tarefa (isso é [[wiki/concepts/roteamento-automatico-de-modelo]]), escolhe a *próxima credencial disponível* do mesmo tipo.

Ambos os usos compartilham o mesmo mecanismo de infraestrutura — fallback com ordem de tentativa ("try in order") — mas servem objetivos diferentes: um contorna o lockin de modelo de uma ferramenta, o outro contorna limite de free tier por conta.

## Fallback: silencioso vs. observável

A fonte distingue implicitamente dois comportamentos de fallback:
- **Fallback silencioso** — a troca de modelo/conta acontece sem indicação visível ao usuário, preservando o mesmo histórico de conversa entre as trocas (o que dá a sensação de uma janela de contexto "infinita" ao longo de uma sessão longa).
- **Fallback com dashboard de custo** — apesar de silencioso na interface do cliente, o gateway mantém um painel próprio de uso (tokens de input/output, leitura de cache, custo estimado por chamada), permitindo auditoria posterior mesmo quando o roteamento em si é invisível durante o uso.

## Relação com outros conceitos

- [[wiki/concepts/roteamento-automatico-de-modelo]] — routing por *qualidade/custo de modelo*; este conceito aqui é sobre routing por *disponibilidade de credencial*, um eixo ortogonal.
- [[wiki/concepts/proxy-pattern]] — o gateway é uma aplicação concreta do padrão proxy à camada de chamadas de LLM.
- [[wiki/concepts/rate-limiting]] — a rotação de contas é, na prática, uma forma de contornar rate limiting por conta individual.
- [[wiki/concepts/vendor-lock-in-cloud]] — o autor da fonte descreve o gateway como forma de "quebrar o lockin" de uma ferramenta que só aceita, nativamente, modelos de um único vendor.

## Controle de Custos: o Triângulo Performance × Custo × Qualidade

Escalar uma aplicação com IA exige balancear um trade-off entre três eixos — não existe uma meta única a maximizar:

- **Performance** — menor latência de resposta
- **Custo** — menor gasto por chamada/token
- **Qualidade** — resultado satisfatório para o caso de uso

O modelo mais barato nem sempre serve para toda parte de um sistema. Uma pipeline pode usar **dois ou três modelos diferentes** em chamadas separadas dentro de um único processo, e isso acaba sendo mais rápido e mais barato do que depender de um único modelo mais lento e caro para tudo — cada modelo é otimizado para um ponto diferente do triângulo.

**Caso concreto medido (não só teórico):** [[wiki/sources/agent-waves-custo-modelos-fortes-fracos-kimi]] testa esse trade-off dentro de um único pipeline multiagente — modelo forte (Kimi K3) restrito ao papel de coordenador/planejamento, modelo mais barato (Kimi K2.7 Code) nos workers de implementação, via [[wiki/concepts/subagentes|Agent Waves]]. A economia projetada numa simulação (~34%) só se confirmou parcialmente num teste real (~5%) na mesma tarefa — atribuído ao overhead de tokens de input que a própria paralelização gera (cada subagente reinjeta contexto do zero), que precisa cair no preço do modelo barato para compensar.

## Alavancas Concretas de Custo

- Distinguir **input tokens** vs. **output tokens** e limites por modelo
- [[wiki/concepts/prompt-caching|Prompt caching]] de tokens/contexto como redutor direto de custo — ver detalhamento por provider em [[wiki/sources/prompt-caching-kv-cache-engenharia-de-contexto-ronald-hulk]]
- Estimativas de custo por usuário, por chamada, por fluxo multiagente completo
- Logging e monitoramento contínuo de gasto
- Truncamento inteligente de prompt e sumarização para economizar tokens
- Testes A/B de custo × qualidade antes de trocar de modelo em produção

## Provider Routing Gerenciado (OpenRouter)

[[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] mostra o lado de fallback dentro de um gateway gerenciado: o roteamento automático é valioso, mas sem restringir ([[wiki/concepts/pool-de-provedores-llm]]) pode cair em provedor de menor [[wiki/concepts/quantizacao-de-llm|quantização]] ou sem [[wiki/concepts/zero-data-retention|ZDR]].

## Não confundir com MCP gateway

O AI gateway fica entre a aplicação e os provedores de LLM (modelo, custo, fallback); o [[wiki/concepts/mcp-gateway]] fica entre o agente e as ferramentas (servers, tools, credenciais). [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]

## Key Sources

- [[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]]
- [[wiki/sources/8-pontos-arquitetura-de-software-na-era-da-ia]] — triângulo performance/custo/qualidade, uso de múltiplos modelos por pipeline, e alavancas concretas de controle de custo (tokens, cache, truncamento, sumarização, teste A/B)
- [[wiki/sources/agent-waves-custo-modelos-fortes-fracos-kimi]] — caso medido de modelo forte/coordenador + modelo barato/worker num único pipeline multiagente
- [[wiki/sources/prompt-caching-kv-cache-engenharia-de-contexto-ronald-hulk]] — prompt caching como alavanca de custo detalhada por provider (Anthropic, OpenAI, OpenRouter)
- [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] — roteamento gerenciado com fallback: pool de provedores e riscos da chamada crua

## Key sources (adição 2026-12-14)

- [[wiki/sources/mcp-o-que-e-como-funciona-e-mcp-gateway]]: distinção entre AI gateway e MCP gateway
