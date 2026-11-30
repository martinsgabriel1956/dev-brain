---
type: source
title: "OpenTelemetry: o padrão de instrumentação e telemetria (Fabrício Veronez)"
aliases: ["opentelemetry fabricio veronez", "o que é opentelemetry", "otel introdução docker compose", "instrumentação vs telemetria"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez.md
source_url: ""
author: "Fabrício Veronez"
date_published: ""
date_ingested: 2026-11-30
source_count: 0
tags: [observabilidade, opentelemetry, otlp, otel-collector, instrumentacao, telemetria, metricas, logs, tracing, prometheus, loki, jaeger, grafana, docker-compose, python, cncf, vendor-lock-in, devops]
skill: tech-mentor-infra
status: stable
---

## TL;DR

Vídeo introdutório de [[wiki/entities/fabricio-veronez|Fabrício Veronez]] sobre o [[wiki/concepts/opentelemetry|OpenTelemetry]].

**Os três conceitos de base:**
- [[wiki/concepts/observabilidade|Observabilidade]]: visão completa da aplicação e do ambiente, apoiada em três pilares (métricas, logs, traces).
- **Instrumentação:** adicionar código ou SDK para coletar e expor esses dados.
- **Telemetria:** coletar e enviar os dados a uma ferramenta.

**O problema e a resposta:** cada backend (Prometheus, Zabbix, Datadog, Elastic) tem SDK e formato próprios, então instrumentar fica caro e trocar de ferramenta, às vezes, inviável. O OpenTelemetry padroniza as três pontas:
- um SDK por linguagem para os três sinais;
- um protocolo, o OTLP;
- um intermediário, o [[wiki/concepts/opentelemetry-collector|Collector]], que transforma e exporta para cada backend.

**A demo:** três réplicas de um app Python (A → B → C) com erro e latência simulados, mandando OTLP ao Collector, que distribui para [[wiki/entities/prometheus|Prometheus]] (métricas), Loki (logs) e Jaeger (traces), tudo visto no Grafana via Docker Compose.

**O que fica de fora:** sampling, correlação entre sinais por trace ID e configuração do Collector, que ele adia para outro vídeo e para o curso. O vídeo tem duas inserções de propaganda da Formação DevOps Pro.

## Key Claims

**Claim:** Observabilidade é ter visão completa do que acontece com a aplicação e o ambiente (acessos, CPU, memória, eventos, comunicação entre microsserviços), para antecipar problemas, reduzir o tempo médio de recuperação e não descobrir o incidente pelo cliente.
**Evidence:** Definição do autor, com três pilares: métricas (dados numéricos e quantitativos), logs (registros de eventos) e traces (o fluxo da requisição entre serviços).
**Confidence:** alta como introdução, convergente com [[wiki/concepts/observabilidade]]. A definição está mais perto de monitoramento abrangente do que da noção de observabilidade como capacidade de responder perguntas não previstas. É uma simplificação comum, não um erro.

**Claim:** Instrumentação e telemetria são etapas distintas. Instrumentar é adicionar código, SDK ou agente para coletar e expor os dados. Telemetria é o processo seguinte, de coletar esses dados e enviá-los a uma ferramenta. A melhor forma de instrumentar é via código e SDK.
**Evidence:** Ele admite "ferramentas de agentes" que dispensam código, mas diz que sempre haverá alguma implementação.
**Confidence:** média-alta para a distinção, que é didaticamente útil. "A melhor forma é via código" é discutível. `[skill: tech-mentor-infra]` A auto-instrumentação zero-code (por exemplo `opentelemetry-instrument` em Python, o agente Java, `auto-instrumentations-node` e o OTel Operator no Kubernetes) cobre HTTP, bancos e filas sem tocar no código. A prática recomendada é combinar auto-instrumentação para bibliotecas com instrumentação manual para a lógica de negócio crítica ([[wiki/concepts/auto-instrumentation]], [[wiki/sources/otel-sdk]]).

**Claim:** Sem um padrão, cada ferramenta (Prometheus, Zabbix, Datadog, Elastic Stack) exige SDK e formato próprios, muitas vezes um por pilar. A curva de aprendizado é alta, e trocar de ferramenta pode não compensar.
**Evidence:** Diagrama de antes: aplicação com SDK de métricas, SDK de logs e SDK de tracing, cada um enviando para um destino com formato diferente.
**Confidence:** alta. É o argumento central de lock-in de observabilidade. Ver [[wiki/concepts/vendor-lock-in-cloud]].

**Claim:** O OpenTelemetry é um conjunto de especificações (o protocolo OTLP e as semantic conventions), SDKs por linguagem e ferramentas (o Collector) que padroniza a instrumentação, o envio e a transformação dos três sinais. A aplicação envia por OTLP ao Collector, que transforma e exporta para o formato de cada backend. Como as principais ferramentas já aceitam OTLP, trocar de backend fica fácil.
**Evidence:** Diagrama de depois: SDK único → OTLP → Collector → Prometheus/Loki/Jaeger (ou Dynatrace, Datadog).
**Confidence:** alta: bate com a referência ("instrumenta uma vez e exporta para qualquer backend"; "troca Datadog por Grafana sem reinstrumentar") `[skill: tech-mentor-infra]`. A ressalva é que as semantic conventions não são "principalmente de trace": cobrem também métricas, logs e atributos de recurso.

**Claim:** O OpenTelemetry é open source, faz parte da CNCF junto com Kubernetes e Prometheus, é "um dos projetos mais utilizados" da fundação e tem SDK para as principais linguagens (Python, C#, Java, PHP).
**Evidence:** Afirmação do autor, sem dados de adoção.
**Confidence:** alta para open source, CNCF e cobertura de linguagens. `[skill: tech-mentor-infra]` A referência chama o projeto de "CNCF graduated". `[external, não verificado nesta sessão]` O estágio de maturidade na CNCF não foi conferido.

**Claim:** A demo funciona de ponta a ponta. Três apps Python (A → B → C), cada um anexando o próprio nome ao payload, com erro e latência simulados e parâmetros diferentes; providers do SDK para log, métricas e trace, cada um com endpoint OTLP apontando para o Collector; e `docker compose up -d` subindo Collector, Prometheus, Loki, Jaeger e Grafana (portas 8000–8002 dos apps, 9090 do Prometheus, 3000 do Grafana).
**Evidence:** Ele mostra no Grafana Explore a métrica de request total por app no Prometheus, os traces no Jaeger com durações diferentes e o span com erro no C, e os logs no Loki filtrados por `service_name`, incluindo o log "erro simulado durante o processamento".
**Confidence:** alta: é demonstração ao vivo. O próprio vídeo mostra uma limitação: a configuração do Collector (receivers, processors, exporters) não é explicada, só mencionada. `[external, não verificado nesta sessão]` No SDK Python, o sinal de logs ainda fica num módulo marcado como experimental (`_logs`), detalhe que o vídeo não menciona.

**Claim:** A aplicação nunca precisa saber para onde os dados vão: "do Collector em diante, se vai para um Prometheus, se vai pro Grafana Loki, se vai pro Dynatrace, (...) o Collector vai fazer esse export, e eu vou ter ali isso transparente pra minha aplicação."
**Evidence:** Conclusão do vídeo.
**Confidence:** alta, e converge com a regra "não pule o Collector" em [[wiki/concepts/observabilidade]] e [[wiki/concepts/opentelemetry-collector]].

## O que o vídeo não cobre (`[skill: tech-mentor-infra]`)

- **Sampling:** o maior desafio do OTel em produção, porque guardar 100% dos traces não é viável. Tail sampling no Collector mantém erros e requisições lentas e descarta parte das normais ([[wiki/sources/otel-collector-sampling]]).
- **Correlação entre sinais:** pôr `trace_id` e `span_id` nos logs para saltar do log ao trace no Grafana ([[wiki/concepts/logging-estruturado]], [[wiki/concepts/distributed-tracing]]).
- **Propagação de contexto:** o cabeçalho W3C `traceparent` é o que liga os spans de A, B e C num único trace. A demo depende disso sem nomear.
- **Implantação do Collector:** agente (DaemonSet) ou gateway (Deployment). O autor só cita que dá para rodar no Kubernetes ou em VM.

## Entities & Concepts Touched

- [[wiki/entities/fabricio-veronez]]: autor; Formação DevOps Pro (150+ horas; módulo de OTel com 10+ horas).
- [[wiki/entities/opentelemetry]]: o projeto CNCF.
- [[wiki/entities/prometheus]]: backend de métricas da demo.
- [[wiki/entities/grafana-labs]]: Grafana para visualizar e Loki para logs.
- [[wiki/concepts/opentelemetry]]: o padrão (especificação, OTLP, SDKs, Collector).
- [[wiki/concepts/opentelemetry-collector]] (novo)
- [[wiki/concepts/observabilidade]]
- [[wiki/concepts/distributed-tracing]]
- [[wiki/concepts/auto-instrumentation]]
- [[wiki/concepts/logging-estruturado]]
- [[wiki/concepts/vendor-lock-in-cloud]]
- [[wiki/concepts/microsservicos]]

## Open Questions

- **Data do vídeo:** sem data na transcrição.
- **Configuração do Collector:** o autor promete um vídeo dedicado, que ainda não está na wiki.
- **Datadog na conclusão:** a lista de destinos termina com um trecho ininteligível ("se datgorta"), mantido literal no raw. Provavelmente é Datadog.
- **"#RUME":** a hashtag pedida nos comentários ficou literal. O termo pretendido não ficou claro.

## Raw Quotes

> "O OpenTelemetry, ele nada mais é do que um conjunto de padrões, de SDKs e de ferramentas que têm [o] objetivo [de] criar uma forma única de instrumentar e fazer a telemetria dos seus dados de observabilidade."

> "Do Collector em diante (...) o Collector vai fazer esse export, e eu vou ter ali isso transparente pra minha aplicação. Trocar de ferramenta fica muito mais fácil."
