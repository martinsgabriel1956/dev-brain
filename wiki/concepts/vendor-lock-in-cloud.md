---
type: concept
title: "Vendor Lock-in em Cloud"
aliases: ["vendor lock-in", "lock-in de nuvem", "aprisionamento a provedor"]
date_created: 2026-08-04
date_updated: 2026-12-18
source_count: 9
tags: ["vendor-lock-in", "aws", "cloud", "arquitetura", "infra", "custo"]
skill: tech-mentor-infra
status: stub
---

# Vendor Lock-in em Cloud

Risco de dependência crescente de serviços proprietários de um provedor de cloud (ex.: AWS): quanto mais serviços específicos de um único fornecedor uma aplicação usa — [[wiki/concepts/ecs]], [[wiki/concepts/elastic-beanstalk]], [[wiki/concepts/api-gateway]], [[wiki/concepts/step-functions]] —, mais caro e complexo fica migrar essa aplicação para outro provedor ou para infraestrutura própria depois.

## Gradiente de lock-in

Nem todo serviço gerenciado tem o mesmo grau de aprisionamento. Numa mesma fonte sobre o toolkit essencial da AWS, o gradiente citado (do mais portável ao mais preso) é aproximadamente:

- [[wiki/concepts/ec2]] — baixo lock-in; é essencialmente uma VM, portável para praticamente qualquer provedor.
- [[wiki/concepts/aws-lambda]], [[wiki/concepts/aws-fargate]] — modelo conceitual (FaaS, containers serverless) existe em outros provedores, mas a API e o tooling são específicos da AWS.
- [[wiki/concepts/ecs]], [[wiki/concepts/elastic-beanstalk]], [[wiki/concepts/api-gateway]] — lock-in médio-alto: orquestração e configuração deeply integradas ao ecossistema AWS.
- [[wiki/concepts/step-functions]] — citado como o caso mais extremo entre os serviços cobertos: a lógica do workflow em si (máquina de estados) vive dentro do serviço proprietário, não no código da aplicação.

## Por que existe apesar do risco

Serviços mais integrados ao ecossistema de um provedor tendem a ser mais simples de configurar e operar (menos peças para montar manualmente) — o trade-off de lock-in é trocado por velocidade e menor complexidade operacional. Times avaliam esse trade-off caso a caso: um serviço como Step Functions pode ser descartado justamente por lock-in excessivo em favor de uma alternativa mais portátil (ex.: fila + lógica de estado no próprio código).

## Variante: Lock-in de Ferramenta de IA a um Único Vendor de Modelo

[[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]] descreve uma forma de lock-in fora do domínio de cloud infra tradicional: uma ferramenta cliente (ex.: [[wiki/entities/claude-code]]) só aceita, nativamente, modelos de um único provider (Anthropic). O autor descreve o uso de um [[wiki/concepts/ai-gateway-llm-router|AI Gateway]] como forma de contornar esse lockin — a ferramenta continua funcionando normalmente, mas o modelo real por trás pode ser de qualquer outro provider. É a mesma lógica de dependência de fornecedor da tabela acima (trocar de "vendor" depois é mais caro/complexo quanto mais a ferramenta for feita para um único formato), só que aplicada à camada de modelo de IA, não a serviços de infraestrutura cloud.

## Relação com outros conceitos

- [[wiki/concepts/finops-para-ia]] — mesmo tipo de trade-off "conveniência vs. dependência de fornecedor" no domínio de custo de IA
- [[wiki/concepts/camada-de-aplicacao-vs-modelo]] — mesma lógica estrutural aplicada a modelos de IA em vez de serviços de cloud
- [[wiki/concepts/ai-gateway-llm-router]] — mecanismo concreto usado para contornar lock-in de modelo numa ferramenta de IA

## Análogo em MaaS

Contratar [[wiki/concepts/mainframe-as-a-service]] troca dependência de hardware próprio por dependência de provedor/contrato. A fonte não discute esse risco — inferência marcada como tal.

## Kubernetes e Contêiner como Atenuantes

Fonte sobre compute em nuvem: rodar em serviço proprietário prende ao provedor. O autor coloca [[wiki/concepts/kubernetes]] como a saída mais portátil, por ser padrão entre provedores, e [[wiki/concepts/conteinerizacao|contêineres]] como atenuante intermediário ("não vai ser um mistério" migrar). A afirmação de que Kubernetes "não tem" lock-in é exagero: ver [[wiki/concepts/kubernetes]].

## Variante: Lock-in de Ferramenta de Observabilidade

Sem padrão, cada backend de observabilidade (Prometheus, Zabbix, Datadog, Elastic) exige SDK e formato próprios, e trocar de ferramenta "muitas vezes até inviabiliza". Com [[wiki/concepts/opentelemetry]] e o [[wiki/concepts/opentelemetry-collector|Collector]], a troca vira configuração de exportador ([[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]).

## Agentes reduzem o lock-in?

Segundo [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]], um agente que compara e troca a cada uso derruba parte do [[wiki/concepts/custo-de-troca]]. Vale mais para serviço sem estado (OCR, PDF) do que para os casos desta página, em que o que prende é arquitetura e dado (inferência da wiki).

## Cloud-Native: Portabilidade ou Lock-in?

O termo [[wiki/concepts/cloud-native]] tem dois sentidos que dão respostas opostas aqui. Para Red Hat e CNCF, é rodar igual em nuvem pública, privada ou híbrida, o que reduz lock-in ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). No debate de multi-cloud, é usar os serviços gerenciados de um provedor e aceitar o lock-in onde a produtividade compensa [skill: tech-mentor-infra]. A mesma página da Red Hat recomenda [[wiki/concepts/serverless]], que costuma prender mais.

## Serverless Admite o Lock-in

A página da Red Hat sobre serverless lista vendor lock-in como desvantagem explícita: serviços muito integrados ao ecossistema do provedor dificultam migrar. A saída que ela vende é o [[wiki/entities/knative]] sobre Kubernetes, que troca dependência de provedor por custo de operar o cluster ([[wiki/sources/o-que-e-serverless-red-hat]]).

## Key Sources

- [[wiki/sources/mainframe-as-a-service-casas-bahia-sulamerica-kyndryl]] — MaaS troca dependência de hardware por dependência de provedor (inferência; não discutido)
- [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]]
- [[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]] — lock-in de ferramenta de IA a um único provider de modelo, contornado via AI Gateway
- [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] — open weight + agregador reduz dependência de um único fornecedor de modelo
- [[wiki/sources/utilizar-ou-nao-kubernetes-fluxo-de-decisao-cloud]] — lock-in de serviços proprietários vs. portabilidade de Kubernetes e contêineres
- [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]]: lock-in de observabilidade e a saída via OTLP + Collector
- [[wiki/sources/clientes-de-software-estao-virando-software-max-lorian]]: agentes e custo de troca
- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — cloud-native como portabilidade entre nuvens; tensão com serverless
- [[wiki/sources/o-que-e-serverless-red-hat]] — lock-in como desvantagem do serverless; Knative como saída
