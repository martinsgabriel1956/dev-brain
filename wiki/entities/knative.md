---
type: entity
title: "Knative"
aliases: ["knative serving", "knative eventing", "knative functions"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 1
tags: [knative, serverless, kubernetes, open-source, scale-to-zero, cloudevents, cloud-native]
skill: tech-mentor-infra
status: stub
---

# Knative

Projeto open source que acrescenta serverless ao [[wiki/concepts/kubernetes]]: o código vai como imagem de contêiner, e a plataforma liga e desliga instâncias conforme a demanda, inclusive até zero ([[wiki/sources/o-que-e-serverless-red-hat]]). É a base do Red Hat OpenShift Serverless e do Google Cloud Run [skill: tech-mentor-infra, `containers/serverless-containers.md`].

## Componentes

| Componente | Papel | Status |
|---|---|---|
| Serving | implanta e escala contêineres por requisição, com [[wiki/concepts/scale-to-zero]] e revisões imutáveis com divisão de tráfego | ativo |
| Eventing | liga fontes de evento (apps, nuvem, SaaS, Kafka) a serviços, com CloudEvents | ativo |
| Functions | modelo de função por cima de Serving | ativo, segundo a documentação `[external]` ([knative.dev/docs](https://knative.dev/docs/)) |
| Build | converter código em contêiner | **descontinuado em 2019**, trocado pelo Tekton `[external]` ([knative/build](https://github.com/knative/build)) |

A página da Red Hat ainda lista Build entre os três componentes principais.

## Por que importa

- **Serverless sem lock-in de provedor:** roda em qualquer Kubernetes, inclusive on-premise. É a resposta à tensão entre [[wiki/concepts/serverless]] e a portabilidade do [[wiki/concepts/cloud-native]].
- **Aceita mais que funções:** de monolitos a microsserviços de longa duração.
- **Custo:** mais complexo de operar que um serviço gerenciado como o Cloud Run, em troca de controle total [skill: tech-mentor-infra].

## Key Sources

- [[wiki/sources/o-que-e-serverless-red-hat]] — Knative como serverless no Kubernetes; Build, Serving, Eventing; scale-to-zero e portabilidade
