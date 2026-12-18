---
type: entity
title: "Red Hat"
aliases: ["redhat", "Red Hat OpenShift", "3scale", "Red Hat 3scale API Management", "OpenShift API Management", "Red Hat Service Interconnect", "OpenShift Application Runtimes"]
date_created: 2026-12-10
date_updated: 2026-12-18
source_count: 4
tags: [red-hat, open-source, openshift, kubernetes, api-management, 3scale, cloud-native]
skill: tech-mentor-backend
status: stub
---

# Red Hat

Empresa de software open source. Na wiki aparece como autora da página de tópico sobre [[wiki/concepts/api-gateway]] ([[wiki/sources/o-que-faz-um-api-gateway-red-hat]]), em que vende duas soluções de [[wiki/concepts/api-management]]:

- **Red Hat OpenShift API Management**: serviço hospedado e gerenciado, add-on do OpenShift Dedicated.
- **Red Hat 3scale API Management**: plataforma para compartilhar, proteger, distribuir, controlar e monetizar APIs, on-premise, na nuvem ou híbrida.

**Red Hat OpenShift** é a plataforma de aplicações baseada em [[wiki/concepts/kubernetes]] da empresa. A fonte o chama de "a forma mais eficiente" de conteinerizar e orquestrar aplicações, o que é afirmação de fornecedor.

## 3scale e OpenShift API Management em fim de vida

[[wiki/sources/o-que-e-api-management-red-hat]] ainda chama o 3scale de líder em gestão do ciclo de vida de APIs, mas a Red Hat anunciou o encerramento `[external]` ([aviso](https://access.redhat.com/articles/7141474), atualizado em 13/11/2026):

- 3scale hospedado e OpenShift API Management: fim em 30/06/2027, sem extensão.
- 3scale autogerido: manutenção até 31/12/2027, suporte estendido pago até 31/12/2030. Sem novas versões principais.
- Alternativas indicadas por ela: IBM API Connect, **Red Hat Connectivity Link** (nativo de Kubernetes: balanceamento global, multicluster, AI gateway, gestão de endpoints) e produtos de parceiros.

## Cloud-Native, OpenShift e Service Interconnect

Em [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]], a Red Hat define [[wiki/concepts/cloud-native]] e vende três peças: **OpenShift** para desenvolvimento cloud-native, **Red Hat Service Interconnect** (links seguros entre apps e serviços em qualquer ambiente, para o legado ficar onde está e conversar com o novo) e **OpenShift Application Runtimes**, citado no depoimento de um CTO parceiro. A página também anuncia a Red Hat como líder no Magic Quadrant de 2025 do [[wiki/entities/gartner]] para plataformas de aplicações cloud-native.

## OpenShift Serverless

Em [[wiki/sources/o-que-e-serverless-red-hat]], a Red Hat vende o **OpenShift Serverless**, baseado no [[wiki/entities/knative]]: funções e serviços com escala automática no OpenShift, integrados ao OpenShift Service Mesh e ao monitoramento do cluster, com a promessa de uma só plataforma para microsserviços, legado e serverless.

## Key Sources

- [[wiki/sources/o-que-faz-um-api-gateway-red-hat]] — autora; OpenShift, OpenShift API Management e 3scale
- [[wiki/sources/o-que-e-api-management-red-hat]] — autora; OpenShift Service Mesh, Application Foundations e 3scale
- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — autora; OpenShift, Service Interconnect e Application Runtimes
- [[wiki/sources/o-que-e-serverless-red-hat]] — autora; OpenShift Serverless baseado em Knative
