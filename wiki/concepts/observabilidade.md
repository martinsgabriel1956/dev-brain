---
type: concept
title: "Observabilidade"
aliases: ["observabilidade", "observability", "três pilares", "metrics logs traces"]
date_created: 2026-04-22
date_updated: 2026-12-17
source_count: 24
tags: [observabilidade, metricas, logs, traces, prometheus, sre, infraestrutura]
skill: tech-mentor-system-design
status: stable
---

# Observabilidade

Capacidade de entender o estado interno de um sistema a partir de suas saídas externas. Sem ela, o problema é descoberto quando o usuário reclama.

## Os Três Pilares

```
Métricas → "O QUÊ está errado?" (error rate subiu 5%)
Traces   → "ONDE está errado?" (serviço de notificação lento)
Logs     → "POR QUÊ está errado?" (NullPointerException linha 234)
```

Pilares são complementares — nenhum substitui o outro.

## Regra de Alertas

Alerte em **sintomas** (usuário impactado), não em causas (utilização de recurso):

```
❌ CPU > 80%        → pode não impactar usuário
✅ Error rate > 1%  → usuário está sendo impactado agora
```

## RED Method — Métricas Essenciais

**R**ate · **E**rrors · **D**uration — cobre os alertas essenciais de qualquer serviço HTTP.

```typescript
import { Counter, Histogram, register } from "prom-client";

const httpRequests = new Counter({
  name: "http_requests_total",
  help: "Total HTTP requests",
  labelNames: ["method", "route", "status_code"]
});

const httpDuration = new Histogram({
  name: "http_request_duration_seconds",
  help: "HTTP request duration",
  labelNames: ["method", "route"],
  buckets: [0.01, 0.05, 0.1, 0.3, 0.5, 1, 2, 5]
});

app.use((req, res, next) => {
  const end = httpDuration.startTimer({ method: req.method, route: req.route?.path });
  res.on("finish", () => {
    httpRequests.inc({
      method: req.method,
      route: req.route?.path ?? "unknown",
      status_code: res.statusCode
    });
    end();
  });
  next();
});
```

```promql
# Error rate últimos 5 minutos
sum(rate(http_requests_total{status_code=~"5.."}[5m]))
/
sum(rate(http_requests_total[5m]))

# p99 de latência
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[5m]))
```

## Logs Estruturados

```typescript
// ❌ Texto livre — impossível filtrar programaticamente
console.log(`User ${userId} placed order ${orderId}`);

// ✅ Estruturado — cada campo pesquisável, trace ID correlaciona com Jaeger
console.log({
  message: "Order placed",
  userId,
  orderId,
  amountCents: amount,
  traceId: getTraceId(),
  spanId: getSpanId(),
  timestamp: new Date().toISOString()
});
```

Níveis: `ERROR` (impacta usuário) · `WARN` (inesperado mas recuperável) · `INFO` (evento de negócio) · `DEBUG` (nunca em produção)

## Alertas Essenciais (Prometheus)

```yaml
- alert: HighErrorRate
  expr: |
    sum(rate(http_requests_total{status_code=~"5.."}[5m]))
    / sum(rate(http_requests_total[5m])) > 0.01
  for: 2m
  annotations:
    runbook: "https://wiki.empresa.com/runbooks/high-error-rate"

- alert: HighLatency
  expr: histogram_quantile(0.99, rate(http_duration_bucket[5m])) > 2

- alert: ServiceDown
  expr: up{job="api"} == 0
  for: 1m

- alert: ErrorBudgetBurnRateHigh
  expr: (1 - job:slo_availability:ratio_rate1h) > 14.4 * (1 - 0.999)
```

## Prioridade de Implementação

1. **Logs estruturados com trace ID** — baixo custo, alto valor imediato
2. **Métricas RED por endpoint** — alertas úteis desde o primeiro serviço
3. **SLO + Error Budget** — alinha engenharia e produto
4. **Distributed tracing** — quando microsserviços forem > 3

## Stack Recomendada

```
Métricas: Prometheus + Grafana (self-hosted) ou Datadog (SaaS)
Logs:     Loki + Grafana ou Elasticsearch + Kibana
Traces:   Jaeger ou Grafana Tempo
Coleta:   OpenTelemetry (vendor-neutral)
```

## Erro comum de arquitetura: pular o Collector

Boa prática de produção com [[wiki/concepts/distributed-tracing|OpenTelemetry]]: a aplicação nunca deve enviar telemetria direto para Prometheus/Loki/Tempo — ela envia para o **OpenTelemetry Collector**, que centraliza formatação e roteamento e distribui para cada backend especializado. Mandar o dado direto da aplicação pro backend final (pulando o Collector) é apontado como o erro mais comum ao montar essa stack.

## De coleta a correlação automática

A prioridade de implementação acima (logs → métricas RED → SLO → tracing) é sobre **coletar** dados. Uma vez coletados e centralizados, um agente de IA com acesso via MCP aos backends (ex. Grafana MCP → Prometheus/Loki/Tempo) consegue correlacionar os três pilares automaticamente e produzir relatórios de causa raiz que antes exigiam investigação manual de dias ou semanas. Ver [[wiki/concepts/investigacao-de-incidentes-com-ia-e-mcp]]. O ouro continua nos dados — a IA acelera a correlação, não substitui a coleta.

## Tensão Não Resolvida: Onboarding "Direto" vs. Sempre Passar pelo Collector

A boa prática documentada acima (nunca enviar telemetria direto da aplicação para o backend final) entra em tensão com um fluxo de onboarding real observado no Grafana Cloud: o modo **"Direct"**, oferecido como caminho padrão para quem "está começando do zero" — aplicação envia direto para o endpoint do Grafana Cloud, sem Collector intermediário. A fonte que reporta isso não resolve a tensão explicitamente; hipótese não confirmada é que "Direct" seja aceitável para prototipagem/demo, com Collector recomendado só quando o volume de produção justifica. Registrado como open question em [[wiki/sources/monitoramento-aplicacoes-ia-grafana-cloud-opentelemetry]].

## Boa Prática Confirmada: Batch em Vez de Envio Imediato

Reforço de uma prática já implícita na priorização acima: acumular eventos de telemetria em memória e enviá-los em lote (batch) para o backend, em vez de emitir cada evento individualmente, reduz custo de rede e é citado como boa prática explícita numa aplicação de exemplo instrumentada com OpenTelemetry.

## Observabilidade como Resposta ao Sintoma "Tá Muito Lento"

Framing didático direto: quando alguém reporta lentidão, a pergunta não é "qual métrica subiu" mas "qual é o fluxo todo, qual é a jornada, qual é a traceability daquela chamada" — ou seja, o ponto de entrada natural é o [[wiki/concepts/distributed-tracing|trace]] de ponta a ponta, não uma métrica isolada. Essa observação também alimenta diretamente o [[wiki/concepts/planejamento-de-capacidade]]: sem dados de observabilidade, a estimativa de capacidade futura vira adivinhação.

## Observabilidade de Agentes de IA

A entrada de agentes de IA na pipeline adiciona uma pergunta específica aos três pilares clássicos: como fazer **tracing de um LLM** — a chamada de um agente para outro, e a latência entre cada salto de uma cadeia multiagente. O Open Telemetry está incorporando instrumentação orientada a IA para cobrir esse caso, na mesma lógica de Collector centralizando formatação e roteamento já documentada acima. Ver [[wiki/concepts/llm-evals-testing]] para a contraparte de avaliação pré-deploy (evals), que complementa — sem substituir — observabilidade em produção.

## Build vs. Buy em Escala: Caso Alexandria (Nubank)

[[wiki/entities/alexandria-nubank|Alexandria]], a plataforma de observabilidade construída internamente pelo [[wiki/entities/nubank]], é um caso concreto de quando abandonar uma solução de terceiros: com 600 TB de logs/dia, a conta da solução externa cresceu a ponto de — citação atribuída ao site do Nubank — "poderíamos contratar o Lionel Messi como engenheiro de software pagando o mesmo valor que pagávamos pela solução externa". A arquitetura resultante: ingestão em microbatch via [[wiki/concepts/kafka|Kafka]], processamento com filtros/agregações customizados, storage em S3 colunar com 95% de compressão, e query engine distribuída — 50% mais barata que a solução anterior, com controle total sobre os dados. Reforça, com um número de custo extremo e citável, a heurística já conhecida de engenharia de plataforma: em volume baixo/médio, comprar quase sempre vence construir; a inflexão para construir aparece quando o custo marginal do fornecedor deixa de escalar sublinearmente com o volume. Ver [[wiki/sources/nubank-arquitetura-escala-122-milhoes-clientes]].

## Relacionado

[[wiki/concepts/sli]] · [[wiki/concepts/slo]] · [[wiki/concepts/error-budget]] · [[wiki/concepts/blameless-post-mortem]] · [[wiki/concepts/circuit-breaker]] · [[wiki/concepts/service-mesh]] · [[wiki/concepts/investigacao-de-incidentes-com-ia-e-mcp]]

## Observabilidade como Resposta ao Debug Assíncrono

[[wiki/entities/bernardo-lobato]] nomeia o debug como o primeiro desafio da [[wiki/concepts/comunicacao-assincrona]]: sem passo a passo linear, é preciso depurar vários sistemas sem saber a ordem do problema. Ferramentas de rastreabilidade ([[wiki/concepts/distributed-tracing]]) endereçam isso; o autor adia o detalhe para o tema de observabilidade.

## Instrumentação vs. Telemetria (Fabrício Veronez)

Para uma introdução ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]): observabilidade é a visão completa da aplicação e do ambiente para antecipar problemas e reduzir o tempo médio de recuperação. **Instrumentação** é expor os dados (código, SDK, agente) e **telemetria** é coletá-los e enviá-los. O [[wiki/concepts/opentelemetry]] padroniza as duas etapas, e o [[wiki/concepts/opentelemetry-collector|Collector]] é o ponto que esta página já recomendava não pular.

## Key Sources

- [[wiki/sources/o-que-estudar-vale-a-pena-aprender-programar-com-ia]] — declaração de intenção editorial: métricas relevantes, configuração e confiabilidade de alertas, disaster recovery, observabilidade em sistemas distribuídos e logs estruturados anunciados como próximo tema de estudo/conteúdo — sem claim técnico novo, plano futuro
- [[wiki/sources/observabilidade]]
- [[wiki/sources/diferenciais-portfolio-backend-junior]]
- [[wiki/sources/5-principios-programador]]
- [[wiki/sources/roadmap-dev-senior-2026]] — pilar 4: ler o sistema como sistema vivo (logs, métricas)
- [[wiki/sources/10-conceitos-fundamentais-backend]] — observabilidade como "meta-conceito" nº 1: o que amarra cache, fila, banco e autenticação no mundo real; logs = o que aconteceu, métricas = está crescendo?, traces = onde o tempo foi gasto
- [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] — arquitetura do Collector como ponto único de roteamento; correlação automática de telemetria via agente de IA + MCP
- [[wiki/sources/impacto-ia-mercado-frontend]] — observabilidade como um dos itens que menos mudou com IA, citado como marcador de maturidade de plataforma que blinda orgs do impacto de mercado
- [[wiki/sources/vale-a-pena-estudar-microsservicos-mesmo-sem-usar]] — necessidade de rastrear erros/comportamento entre múltiplos serviços como o que ensina disciplina de log estruturado e métricas, disciplina transferível para monólitos
- [[wiki/sources/sre-capacidade-observabilidade-confiabilidade-custo]] — observabilidade como visão fim-a-fim do fluxo/traceability em resposta a "tá muito lento"; insumo direto do planejamento de capacidade
- [[wiki/sources/monitoramento-aplicacoes-ia-grafana-cloud-opentelemetry]] — onboarding prático do Grafana Cloud (plano gratuito permanente, data sources automáticos), boa prática de batch de telemetria, e tensão não resolvida entre modo "Direct" e a regra de sempre passar pelo Collector
- [[wiki/sources/8-pontos-arquitetura-de-software-na-era-da-ia]] — tracing de LLM e latência entre chamadas de agentes como extensão dos três pilares clássicos; Open Telemetry incorporando instrumentação orientada a IA
- [[wiki/sources/nubank-arquitetura-escala-122-milhoes-clientes]] — caso Alexandria: plataforma de logs construída internamente por custo de escala (600 TB/dia), arquitetura de 4 componentes (ingestão Kafka microbatch, processamento, storage S3 colunar 95% compressão, query engine distribuída), 50% mais barata que a solução terceirizada anterior
- [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]] — debug em fluxo assíncrono como motivação para rastreabilidade
- [[wiki/sources/arquitetura-distribuida-introducao-historico-desafios-bernardo-lobato]] — tracing/logs/métricas como desafio de [[wiki/concepts/arquitetura-distribuida]]; debug 'disciplina à parte'; série própria anunciada
- [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]]: sem APM, visibilidade improvisada com [[wiki/concepts/cpu-profiling]] nativo do Node.js; o autor diz que o difícil é ver, não corrigir
- [[wiki/sources/o-que-e-api-management-red-hat]] — analytics de API: tráfego, tempo de resposta, erro e endpoints mais usados; ver [[wiki/concepts/objetivos-de-desempenho-de-api]]

## Observabilidade com camada anticorrupção

[[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]]: um componente extra no caminho dificulta trace fim a fim e exige monitorar infra adicional (parcialmente impactada). Ver [[wiki/concepts/acl-requisitos-arquiteturais]].

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — logar entradas e contexto suficientes para reproduzir bugs: [[wiki/concepts/reprodutibilidade-de-bugs]] (inferência).
- [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] — Observabilidade com camada anticorrupção

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — observabilidade como *pré-requisito* do diagnóstico: OpenTelemetry/Jaeger/Zipkin, APM, Prometheus/Grafana e `EXPLAIN` para localizar o problema antes de qualquer migração; não usar todas as ferramentas ao mesmo tempo.
- [[wiki/sources/load-balancer-como-funciona-algoritmos-health-check-nginx-haproxy]] — recomendação de logs e alertas para avisar quando LB/aplicação detectar queda, complementando o health check
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: definição introdutória; instrumentação vs. telemetria

## Tracing como evidência num bullet de currículo (2026-12-04)

[[wiki/sources/metodo-star-galego]]: código, logs e AWS X-Ray (tracing distribuído da AWS `[external]`) são as ferramentas citadas para achar um gargalo de I/O num exemplo de currículo.

- [[wiki/sources/metodo-star-galego]]
- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — analytics, monitoramento, log de requisições, métricas e tracing distribuído centralizados no API gateway
