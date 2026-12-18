---
type: concept
title: "Serverless"
aliases: ["sem servidor", "arquitetura serverless", "computação serverless", "faas", "function as a service", "baas", "backend as a service", "microsserviços serverless"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 3
tags: [serverless, cloud, faas, baas, lambda, fargate, knative, cloud-native, custo, event-driven]
skill: tech-mentor-infra
status: draft
---

# Serverless

Modelo de computação em nuvem em que o desenvolvedor não provisiona servidores nem cuida da escala: o provedor faz isso, a execução é disparada por evento e a cobrança é por uso ([[wiki/sources/o-que-e-serverless-red-hat]], [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). Servidor continua existindo; só deixa de ser problema do time.

A Red Hat separa **computação serverless** (o modelo de execução) de **arquitetura serverless** (o design do app, que só sobe quando precisa). Dá para ter um app todo serverless ou misturar com microsserviços tradicionais, os "microsserviços serverless" ([[wiki/sources/o-que-e-serverless-red-hat]]).

## Diferença para IaaS

| | IaaS | Serverless |
|---|---|---|
| Paga | capacidade comprada antes, sempre ligada | tempo de execução |
| Escala | responsabilidade do usuário | do provedor |
| App parado | infraestrutura ativa e cobrando | execução não cobra |

Fonte: [[wiki/sources/o-que-e-serverless-red-hat]]. Ver [[wiki/concepts/cloud-como-modelo-de-consumo]].

## Tipos

| Tipo | O que é | Exemplo |
|---|---|---|
| FaaS | função disparada por evento, em contêiner stateless e efêmero | [[wiki/concepts/aws-lambda]], Azure Functions |
| BaaS | backend pronto (auth, banco, mensageria, storage) por API; menos controle sobre a lógica | |
| Banco serverless | escala sozinho, sem gerenciar infraestrutura | Aurora Serverless, DynamoDB |
| Contêiner serverless | imagem rodando sem gerenciar máquina nem cluster | Fargate, Cloud Run, [[wiki/entities/knative]] |
| Edge serverless | código perto do usuário, latência menor | |

Taxonomia de [[wiki/sources/o-que-e-serverless-red-hat]]; exemplos de banco e contêiner de [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]] e da skill. A skill lembra que contêiner serverless roda imagem Docker padrão, enquanto função depende de runtime específico [skill: tech-mentor-infra, `containers/serverless-containers.md`].

## Trade-offs

| A favor | Contra |
|---|---|
| Sem servidor para manter, escala automática | Fluxos de várias funções assíncronas ficam complexos ([[wiki/concepts/event-driven-architecture]]) |
| Paga pelo uso, não por tempo alocado | Escala "infinita" vira custo "infinito" sem limite configurado ([[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]]) |
| Deploy e rollback rápidos, tráfego trocado pela plataforma ([[wiki/concepts/ci-cd]]) | Cold start (Lambda com ZIP ~100 ms; com imagem ~1-3 s; Fargate ~10-30 s) [skill: tech-mentor-infra] |
| Patch de SO por conta do provedor | Código, dependências e permissões continuam do usuário `[inferência]` |
| | Restrições do provedor; teto de execução (15 min no Lambda) |
| | Paga o tempo ocioso esperando I/O, na função |
| | [[wiki/concepts/vendor-lock-in-cloud]] |

A Red Hat lista só três contras: complexidade, restrições e lock-in ([[wiki/sources/o-que-e-serverless-red-hat]]). Cold start e custo sem teto vêm das outras fontes.

## Quando encaixa

Apps assíncronos e [[wiki/concepts/stateless]] que sobem na hora, com picos raros e imprevisíveis: lote de imagens que chega de uma vez, reação a mudanças no banco (parente do [[wiki/concepts/cdc]]), streams, chatbots, tarefas agendadas, APIs de backend ([[wiki/sources/o-que-e-serverless-red-hat]]). Com carga constante e alta, servidor alocado tende a sair mais barato `[inferência]`.

## Relação com cloud-native e lock-in

A Red Hat trata serverless como passo adicional de uma estratégia [[wiki/concepts/cloud-native]] ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). Há tensão: cloud-native, no sentido dela, promete portabilidade, e o serverless de função é dos modelos que mais prendem ao provedor. A saída que ela própria aponta é o [[wiki/entities/knative]], serverless sobre qualquer [[wiki/concepts/kubernetes]], com [[wiki/concepts/scale-to-zero]] ([[wiki/sources/o-que-e-serverless-red-hat]]). O preço é operar Kubernetes e Knative.

## Key Sources

- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — definição: provedor abstrai servidor e escala; passo seguinte do cloud-native
- [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]] — Lambda × Fargate; custo por uso e custo sem teto
- [[wiki/sources/o-que-e-serverless-red-hat]] — computação × arquitetura serverless, cinco tipos, prós e contras, casos de uso, FaaS × BaaS, Knative
