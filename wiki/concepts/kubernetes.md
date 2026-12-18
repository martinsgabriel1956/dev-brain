---
type: concept
title: "Kubernetes"
aliases: ["k8s", "orquestrador de contêineres"]
date_created: 2026-11-03
date_updated: 2026-12-18
source_count: 3
tags: [kubernetes, conteineres, orquestracao, infra]
skill: tech-mentor-infra
status: stub
---

# Kubernetes

Orquestrador de contêineres: gerencia onde e como os contêineres rodam, cria réplicas para escalar horizontalmente, balanceia carga e centraliza configuração. Componentes de aplicação e de plataforma (coleta de métricas, API Gateway) podem rodar e ser gerenciados no mesmo lugar. [[wiki/sources/utilizar-ou-nao-kubernetes-fluxo-de-decisao-cloud]]

A fonte o trata como a principal ferramenta do mercado, mas **não como obrigatória**: ver [[wiki/concepts/conteineres-gerenciados-sem-kubernetes]]. Ele tem [[wiki/concepts/conteinerizacao]] como pré-requisito de estudo.

## Quando talvez não compense

Segundo a fonte: projeto que não precisa de tanta escalabilidade, de criticidade baixa (tolera downtime) ou que precisa de custo inicial baixo. Os critérios são qualitativos, sem número de corte. Ver [[wiki/concepts/criterios-de-adocao-de-servico-cloud]].

## Portabilidade

A fonte diz que Kubernetes evita lock-in porque todos os grandes provedores o oferecem. Na mesma frase, ela fala em portabilidade "mais fácil", que é a leitura mais segura. Inferência: a API é comum, mas identidade, ingress, storage e add-ons continuam específicos do provedor. Ver [[wiki/concepts/vendor-lock-in-cloud]].

## API gateway no cluster

Segundo [[wiki/sources/o-que-faz-um-api-gateway-red-hat]], o [[wiki/concepts/api-gateway]] pode atuar como **Ingress controller** (intercepta o HTTP que entra no cluster e roteia por regras), usar a [[wiki/concepts/service-discovery]] por DNS do Kubernetes para achar os backends sem configuração manual, aplicar políticas de tráfego e de segurança, gerar observabilidade (logs, métricas, tracing distribuído) e se integrar a [[wiki/concepts/service-mesh]] como Istio e Linkerd. A fonte é da [[wiki/entities/red-hat]] e chama o OpenShift de "a forma mais eficiente" de orquestrar, o que é propaganda.

## Serverless no Kubernetes: Knative

Segundo [[wiki/sources/o-que-e-serverless-red-hat]], o Kubernetes não suporta workloads serverless nativamente: pods ficam ligados mesmo sem tráfego. O [[wiki/entities/knative]] acrescenta escala por requisição, [[wiki/concepts/scale-to-zero]] e eventos, e roda em qualquer cluster, inclusive on-premise.

## Key Sources

- [[wiki/sources/utilizar-ou-nao-kubernetes-fluxo-de-decisao-cloud]] — quando usar e quando não usar
- [[wiki/sources/kubernetes-core]] — Pods, Deployments, StatefulSets, probes e HPA
- [[wiki/sources/kubernetes-security]] — segurança em cinco camadas
- [[wiki/sources/k8s-autoscaling]] — autoscaling
- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — API gateway como Ingress controller, com service discovery por DNS e integração com Istio/Linkerd
- [[wiki/sources/o-que-e-serverless-red-hat]] — Kubernetes sem serverless nativo; Knative como camada serverless
