---
type: source
title: "Entendendo aplicações cloud-native (Red Hat)"
aliases: ["understanding cloud-native applications", "cloud-native apps red hat", "aplicações cloud-native red hat"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 0
tags: [cloud-native, devops, microsservicos, conteineres, api, service-mesh, ci-cd, serverless, nuvem-hibrida, legado, red-hat, openshift]
skill: tech-mentor-infra
status: stable
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/entendendo-aplicacoes-cloud-native-red-hat.md"
source_url: "https://www.redhat.com/en/topics/cloud-native-apps"
author: "Red Hat"
date_published: 2022-05-10
date_ingested: 2026-12-18
---

# Entendendo aplicações cloud-native (Red Hat)

## TL;DR

Página de tópico da [[wiki/entities/red-hat]] (publicada em 10/05/2022), terceira da série depois de [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] e [[wiki/sources/o-que-e-api-management-red-hat]]. Define [[wiki/concepts/cloud-native]] como apps feitos de serviços pequenos, independentes e fracamente acoplados, que rodam com a mesma experiência em nuvem pública, privada ou híbrida. Monta a receita em quatro blocos: [[wiki/concepts/devops-culture|DevOps]], [[wiki/concepts/microsservicos]], [[wiki/concepts/api]] e [[wiki/concepts/conteinerizacao|contêineres]], com [[wiki/concepts/service-mesh]] e [[wiki/concepts/mensageria]] na comunicação e [[wiki/concepts/ci-cd]] na entrega. O ponto mais útil: **não é preciso começar por microsserviços**; um app legado com arquitetura de serviços pragmática e DevOps já ganha velocidade. Fecha com [[wiki/concepts/serverless]] como passo seguinte e propaganda de OpenShift e Service Interconnect. É texto introdutório e de fornecedor: sem custo, sem quando não usar.

O raw é uma versão reescrita e mais curta, não tradução literal, por direitos autorais.

## Key Claims

- **Cloud-native = serviços pequenos, independentes e fracamente acoplados**, que entregam valor de negócio como incorporar feedback do usuário rápido. [alta: bate com a definição da CNCF, ver ressalvas] → [[wiki/concepts/cloud-native]], [[wiki/concepts/acoplamento]]
- **O "cloud" é portabilidade:** a mesma experiência de desenvolvimento e o mesmo gerenciamento automatizado em nuvem privada, pública e híbrida. [média: é a leitura da Red Hat, não a única] → [[wiki/concepts/vendor-lock-in-cloud]]
- **Os ganhos da nuvem (escala e disponibilidade) vêm de self-service, provisionamento sob demanda e automação do ciclo de vida.** Sem mudar o jeito de desenvolver, não aparecem. [alta] → [[wiki/concepts/cloud-como-modelo-de-consumo]]
- **Resultado esperado: apps responsivos, escaláveis e tolerantes a falha.** [média: afirmação, sem dado] → [[wiki/concepts/tolerancia-a-falha]]
- **Começa pelas pessoas:** dev e ops com propósito comum e feedback frequente, isto é, DevOps. [alta] → [[wiki/concepts/devops-culture]]
- **Contêiner é a unidade de implantação ideal** e o ambiente de execução autocontido; com DevOps, permite lançar serviços soltos em vez de uma grande release. [alta] → [[wiki/concepts/conteinerizacao]]
- **Cada microsserviço implementa uma capacidade de negócio, roda no próprio processo e fala por API ou mensageria**, com service mesh opcional gerenciando a comunicação. [alta: é a definição de Fowler & Lewis] → [[wiki/concepts/microsservicos]], [[wiki/concepts/service-mesh]], [[wiki/concepts/mensageria]]
- **Microsserviço não é pré-requisito.** Legado otimizado com arquitetura de serviços pragmática, CI/CD, deploy automatizado e ambientes padronizados também conta. [alta, e coerente com [[wiki/concepts/monolith-first]]] → [[wiki/concepts/ci-cd]]
- **Principal benefício: velocidade de desenvolvimento quando a computação está espalhada por vários ambientes** (exemplo: Amazon + Google + Oracle on-premise). [média]
- **Serverless:** o provedor abstrai servidor e escala, e o código chega mais rápido à produção. [alta como definição; incompleta como avaliação] → [[wiki/concepts/serverless]], [[wiki/concepts/aws-lambda]]
- **Legado pode continuar onde está, conectado aos apps novos**, via Red Hat Service Interconnect. [afirmação de produto] → [[wiki/entities/red-hat]]

## Entities

[[wiki/entities/red-hat]]

## Concepts

[[wiki/concepts/cloud-native]] · [[wiki/concepts/serverless]] · [[wiki/concepts/devops-culture]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/api]] · [[wiki/concepts/conteinerizacao]] · [[wiki/concepts/service-mesh]] · [[wiki/concepts/mensageria]] · [[wiki/concepts/ci-cd]] · [[wiki/concepts/acoplamento]] · [[wiki/concepts/tolerancia-a-falha]] · [[wiki/concepts/vendor-lock-in-cloud]] · [[wiki/concepts/monolith-first]] · [[wiki/concepts/aws-lambda]] · [[wiki/concepts/cloud-como-modelo-de-consumo]]

## Contradições e ressalvas

- **Dois sentidos de "cloud-native".** Aqui, e na CNCF, o termo quer dizer portável entre nuvens. A CNCF (definição v1.1, aprovada em 26/02/2024) fala em ambientes públicos, privados e híbridos e em "loosely coupled systems" `[external]` ([DEFINITION.md](https://github.com/cncf/toc/blob/main/DEFINITION.md)). Já no debate de multi-cloud, "cloud-native" costuma significar o oposto: usar os serviços gerenciados de **um** provedor e aceitar o lock-in, contra "cloud-agnostic" [skill: tech-mentor-infra, `architecture/multi-cloud-landing-zones.md`]. Ver [[wiki/concepts/cloud-native]].
- **Contêiner e serverless puxam para lados diferentes.** A página põe serverless como "passo adicional" da mesma estratégia, mas a promessa de portabilidade vem de contêiner e Kubernetes, enquanto o serverless de função (Lambda) é dos serviços que mais prendem ao provedor ([[wiki/concepts/vendor-lock-in-cloud]], [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]]). Knative e Cloud Run reduzem esse conflito por rodarem contêineres [skill: tech-mentor-infra, `containers/serverless-containers.md`].
- **Serverless sem os contras.** Nada sobre cold start, teto de execução, custo que cresce sem limite ou depuração. A wiki já tem esses pontos em [[wiki/concepts/aws-lambda]].
- **"Uma grande release" × microsserviços é falsa dicotomia.** Um [[wiki/concepts/monolito]] com CI/CD também lança em pequenos incrementos. A própria página reconhece isso no parágrafo sobre legado, o que enfraquece a frase anterior.
- **Viés de fornecedor.** Gartner no banner, OpenShift, Service Interconnect e um depoimento de CTO de parceiro. O "OpenShift Application Runtimes" citado no depoimento hoje se chama Red Hat Runtimes `[inferência, não verificado]`.

## Open Questions

- Qual a diferença prática entre "arquitetura de serviços pragmática" e [[wiki/concepts/monolito-modular]]? A página não define o termo.
- Continuação: [[wiki/sources/o-que-e-serverless-red-hat]] aprofunda o serverless e responde à tensão com a portabilidade pelo Knative.
- Onde termina o cloud-native e começa o [[wiki/concepts/platform-engineering]]? As duas falam de self-service e ambientes padronizados.

## Raw Quotes

> "You don't always have to start with microservices to speed up application delivery"
