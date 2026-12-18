---
type: concept
title: "Scale-to-Zero"
aliases: ["scale to zero", "escala até zero", "escalar para zero"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 1
tags: [serverless, autoscaling, custo, knative, cold-start, kubernetes]
skill: tech-mentor-infra
status: stub
---

# Scale-to-Zero

Capacidade de uma plataforma de desligar todas as instâncias de um serviço quando não há requisições e subir de novo quando chega a próxima. Sem tráfego, sem custo de computação ([[wiki/sources/o-que-e-serverless-red-hat]]).

## Onde aparece

- **FaaS** ([[wiki/concepts/aws-lambda]]): é o comportamento padrão; função parada não custa ([[wiki/concepts/serverless]]).
- **[[wiki/entities/knative]]:** traz isso para o [[wiki/concepts/kubernetes]], onde o normal é manter pods ligados o tempo todo.
- **Cloud Run e Azure Container Apps:** sim. **Fargate no ECS:** não, o mínimo é uma task [skill: tech-mentor-infra, `containers/serverless-containers.md`].

## O preço

A primeira requisição depois do zero espera a instância subir: é o **cold start** (Lambda com ZIP ~100 ms; Cloud Run ~1-3 s; Fargate ~10-30 s) [skill: tech-mentor-infra]. A mitigação usual é manter um mínimo de instâncias quentes (min instances = 1, Provisioned Concurrency), que é justamente abrir mão do zero. Para serviço crítico de latência, o zero costuma ficar só em dev e staging `[inferência]`.

## Relação

É o oposto do autoscaling com mínimo fixo (HPA do Kubernetes não desce a zero por padrão `[inferência]`). Ver [[wiki/concepts/escalabilidade-horizontal]].

## Key Sources

- [[wiki/sources/o-que-e-serverless-red-hat]] — scale-to-zero como benefício do Knative frente a pods sempre ligados
