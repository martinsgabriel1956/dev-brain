---
type: concept
title: "Cloud-Native"
aliases: ["cloud native", "aplicação cloud-native", "cloud-native apps", "desenvolvimento cloud-native", "nativo de nuvem"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 2
tags: [cloud-native, cloud, microsservicos, conteineres, devops, nuvem-hibrida, arquitetura]
skill: tech-mentor-infra
status: draft
---

# Cloud-Native

Jeito de construir e operar software para tirar proveito da nuvem: serviços pequenos, independentes e fracamente acoplados, empacotados em contêineres, entregues por automação e rodando igual em nuvem pública, privada ou híbrida ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]).

## Os blocos

| Bloco | Papel | Página |
|---|---|---|
| DevOps | cultura e automação: dev e ops com objetivo comum e feedback frequente | [[wiki/concepts/devops-culture]] |
| Microsserviços | cada serviço é uma capacidade de negócio, no próprio processo | [[wiki/concepts/microsservicos]] |
| APIs e mensageria | comunicação entre serviços | [[wiki/concepts/api]], [[wiki/concepts/mensageria]] |
| Contêineres | unidade de implantação e ambiente autocontido | [[wiki/concepts/conteinerizacao]] |
| Service mesh | gerencia a comunicação, quando há muitos serviços | [[wiki/concepts/service-mesh]] |
| CI/CD | entrega frequente e automatizada | [[wiki/concepts/ci-cd]] |
| Serverless | passo opcional: o provedor cuida de servidor e escala | [[wiki/concepts/serverless]] |

A CNCF acrescenta multi-tenancy, infraestrutura imutável e APIs declarativas, e diz que a lista não é fechada `[external]` ([definição v1.1](https://github.com/cncf/toc/blob/main/DEFINITION.md)). O [[wiki/sources/twelve-factor-app]] é o contrato de boas práticas que essa infraestrutura pressupõe (config em variável de ambiente, processo [[wiki/concepts/stateless]], descarte rápido).

## Não é só microsserviço

A Red Hat diz que não é preciso começar por microsserviços: um app legado com arquitetura de serviços pragmática, CI/CD, deploy automatizado e ambientes padronizados já ganha velocidade ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). Combina com [[wiki/concepts/monolith-first]] e com o [[wiki/concepts/monolito-modular]]: as práticas de entrega valem antes da quebra em serviços.

## Dois sentidos do termo

1. **Portável entre nuvens.** Sentido da Red Hat e da CNCF: mesma experiência em qualquer nuvem, com contêiner e [[wiki/concepts/kubernetes]] como base.
2. **Nativo de um provedor.** No debate de multi-cloud, "cloud-native" é usar os serviços gerenciados de um provedor (Aurora, BigQuery, Lambda) e aceitar o lock-in, em oposição a "cloud-agnostic". A recomendação pragmática é ser nativo no plano de dados e agnóstico no plano de controle (Terraform, Kubernetes, OpenTelemetry) [skill: tech-mentor-infra, `architecture/multi-cloud-landing-zones.md`].

Os dois sentidos chegam a conclusões opostas sobre [[wiki/concepts/vendor-lock-in-cloud]]. Ao ler um texto, vale checar qual está em uso.

## Custo

A página da Red Hat não fala em custo, mas a lista da wiki é longa: operar sistema distribuído ([[wiki/concepts/microsservicos]]), [[wiki/concepts/observabilidade]] como pré-requisito e risco de [[wiki/concepts/monolito-distribuido]]. Por isso o lado de plataforma ([[wiki/concepts/platform-engineering]]) costuma vir junto `[inferência]`.

## Serverless e Knative

[[wiki/sources/o-que-e-serverless-red-hat]] chama serverless de "modelo de desenvolvimento cloud-native" e resolve a tensão com a portabilidade pelo [[wiki/entities/knative]]: serverless que roda em qualquer Kubernetes.

## Key Sources

- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — definição, quatro blocos, legado sem microsserviços, serverless como passo seguinte
- [[wiki/sources/o-que-e-serverless-red-hat]] — serverless como modelo cloud-native; Knative para manter portabilidade
