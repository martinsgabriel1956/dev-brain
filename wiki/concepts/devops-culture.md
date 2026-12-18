---
type: concept
title: "DevOps Culture"
aliases: ["devops", "cultura devops"]
date_created: 2026-08-23
date_updated: 2026-12-18
source_count: 4
tags: [devops, cicd, cultura, colaboração]
skill: tech-mentor-infra
status: stub
---

# DevOps Culture

Termo usado por [[wiki/entities/martin-fowler]] em [[wiki/sources/continuous-delivery-martin-fowler]] para descrever um dos dois requisitos de [[wiki/concepts/ci-cd|Continuous Delivery]]: uma relação de trabalho próxima e colaborativa entre **todos** os envolvidos na entrega de software.

## Rejeição explícita da leitura estreita

Fowler faz questão de esclarecer, via nota de rodapé, que apesar do nome, "devops" não deveria se limitar a developers e operations — deve se estender a testers, times de banco de dados e qualquer outro grupo necessário para colocar software em produção. A colaboração é o meio; o fim é viabilizar [[wiki/concepts/ci-cd|Continuous Delivery]] de fato, não só ter uma automação de pipeline sem as pessoas alinhadas em torno dela.

## Relação com Deployment Pipeline

O segundo requisito citado junto (automação extensiva via [[wiki/concepts/pipeline-de-ci|deployment pipeline]]) é necessário mas não suficiente sozinho — sem a cultura colaborativa, a automação técnica não sustenta a capacidade de deploy a qualquer momento que define Continuous Delivery.

**Atualização 2026-10-26:** Terraform citado como ferramenta fundamental para quem atua como engenheiro DevOps ([[wiki/entities/terraform]]).

## DevOps como Primeiro Bloco do Cloud-Native

Para a Red Hat, o [[wiki/concepts/cloud-native]] "começa pelas pessoas": dev e ops com propósito comum e feedback frequente. Define DevOps como abordagem de cultura, automação e design de plataforma para entregar mais valor e responder mais rápido. O "design de plataforma" na definição aproxima DevOps de [[wiki/concepts/platform-engineering]] ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]).

## Key Sources

- [[wiki/sources/continuous-delivery-martin-fowler]]
- [[wiki/sources/introducao-ao-terraform-iac-devops]] — Introdução ao Terraform: ferramenta-chave de DevOps
- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — DevOps usa microsserviços que se comunicam por API; o gateway ganha valor com a complexidade
- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — DevOps como ponto de partida do cloud-native: cultura, automação e design de plataforma
