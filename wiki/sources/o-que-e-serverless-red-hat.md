---
type: source
title: "O que é serverless? (Red Hat)"
aliases: ["what is serverless", "serverless red hat", "o que é serverless red hat"]
date_created: 2026-12-18
date_updated: 2026-12-18
source_count: 0
tags: [serverless, faas, baas, knative, kubernetes, scale-to-zero, event-driven, stateless, vendor-lock-in, cloud-native, red-hat, openshift]
skill: tech-mentor-infra
status: stable
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/o-que-e-serverless-red-hat.md"
source_url: "https://www.redhat.com/en/topics/cloud-native-apps/what-is-serverless"
author: "Red Hat"
date_published: 2024-11-20
date_ingested: 2026-12-18
---

# O que é serverless? (Red Hat)

## TL;DR

Página de tópico da [[wiki/entities/red-hat]] (metadados: publicada em 20/11/2024; texto: atualizada em 01/07/2026), continuação de [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]. Define [[wiki/concepts/serverless]] como modelo em que o provedor cuida de servidor e escala, orientado a eventos e cobrado por uso, e separa **computação** serverless (o modelo) de **arquitetura** serverless (o design). Lista cinco tipos (FaaS, BaaS, banco, contêiner, edge), vantagens, três desvantagens (complexidade, restrições, lock-in) e casos de uso: apps assíncronos e [[wiki/concepts/stateless]] com picos raros e imprevisíveis. A metade final apresenta o [[wiki/entities/knative]] como forma de ter serverless no [[wiki/concepts/kubernetes]], com [[wiki/concepts/scale-to-zero]] e portabilidade, e vende o OpenShift Serverless. Boa como mapa; os contras estão incompletos e a descrição do Knative está desatualizada.

O raw é uma versão reescrita e mais curta, não tradução literal, por direitos autorais.

## Key Claims

- **Serverless = provedor cuida de provisionar, manter e escalar; execução por evento; cobrança por uso.** Função parada não custa nada. [alta] → [[wiki/concepts/serverless]]
- **"Serverless" não significa sem servidor**, e sim servidor abstraído de quem desenvolve. [alta]
- **Computação serverless ≠ arquitetura serverless:** a primeira é o modelo de execução, a segunda o design do app. [média: distinção útil, pouco usada fora da Red Hat]
- **Contraste com IaaS:** no IaaS paga-se capacidade sempre ligada e a escala é responsabilidade do usuário. [alta] → [[wiki/concepts/cloud-como-modelo-de-consumo]]
- **Cinco tipos:** FaaS, BaaS, banco de dados serverless, contêiner serverless, edge serverless. [alta como taxonomia]
- **"O código é empacotado em contêineres."** [baixa como regra, ver ressalvas]
- **Microsserviços serverless:** dá para misturar componentes serverless e microsserviços tradicionais no mesmo app. [alta] → [[wiki/concepts/microsservicos]]
- **Vantagens:** menos gestão de servidor, custo por execução, deploy mais rápido, escala automática, segurança "embutida". [média: a última é exagero, ver ressalvas]
- **Desvantagens:** fluxos assíncronos complexos, restrições impostas pelo provedor, vendor lock-in. [alta, mas incompleta] → [[wiki/concepts/event-driven-architecture]], [[wiki/concepts/vendor-lock-in-cloud]]
- **Melhor encaixe:** apps assíncronos e stateless que iniciam na hora, com picos raros e imprevisíveis (lote de imagens, reação a mudanças no banco, streams, chatbots, tarefas agendadas). [alta] → [[wiki/concepts/comunicacao-assincrona]], [[wiki/concepts/cdc]]
- **Contêiner de FaaS é stateless, efêmero, disparado por evento e totalmente gerenciado**; as funções são chamadas por API, via [[wiki/concepts/api-gateway]]. [alta]
- **BaaS dá menos controle que FaaS** sobre a lógica própria. [alta]
- **Kubernetes não suporta serverless nativamente; o Knative acrescenta isso**, com scale-to-zero e portabilidade entre provedores. [alta] → [[wiki/entities/knative]], [[wiki/concepts/scale-to-zero]]
- **Knative tem três componentes: Build, Serving, Eventing.** [desatualizado, ver ressalvas]

## Entities

[[wiki/entities/red-hat]] · [[wiki/entities/knative]] · [[wiki/entities/ibm]]

## Concepts

[[wiki/concepts/serverless]] · [[wiki/concepts/scale-to-zero]] · [[wiki/concepts/kubernetes]] · [[wiki/concepts/aws-lambda]] · [[wiki/concepts/stateless]] · [[wiki/concepts/event-driven-architecture]] · [[wiki/concepts/comunicacao-assincrona]] · [[wiki/concepts/vendor-lock-in-cloud]] · [[wiki/concepts/api-gateway]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/cloud-native]] · [[wiki/concepts/conteinerizacao]] · [[wiki/concepts/cdc]] · [[wiki/concepts/cloud-como-modelo-de-consumo]]

## Contradições e ressalvas

- **Knative Build não existe mais.** Foi descontinuado em 2019 em favor do Tekton Pipelines, e o repositório está arquivado `[external]` ([knative/build](https://github.com/knative/build)). Hoje a documentação do Knative se organiza em Serving, Eventing e Functions `[external]` ([knative.dev/docs](https://knative.dev/docs/)). A página, atualizada em 2026, ainda lista Build.
- **Nem todo serverless usa contêiner.** Lambda aceita pacote ZIP, além de imagem de contêiner [skill: tech-mentor-infra, `containers/serverless-containers.md`]. Por baixo há isolamento, mas o desenvolvedor não empacota contêiner nenhum. A frase vale para Knative e OpenShift Serverless, o produto que a página vende.
- **"Segurança embutida" é meia verdade.** O provedor aplica patch no sistema operacional, mas código, dependências, permissões e configuração da função continuam com o usuário (modelo de responsabilidade compartilhada) `[inferência]`.
- **Contras que faltam:** cold start, teto de execução (15 min no Lambda), custo que cresce sem limite sob carga e custo por tempo ocioso esperando I/O. Todos já estão em [[wiki/concepts/serverless]] e [[wiki/concepts/aws-lambda]], vindos de [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]] e da skill.
- **Custo:** "parada não custa nada" vale para a execução. Armazenamento, gateway, logs e transferência continuam cobrando `[inferência]`. E em carga constante e alta, servidor alocado tende a sair mais barato; a skill estima Fargate em 20-30% acima do EC2 equivalente.
- **Knative e lock-in.** A página resolve a tensão registrada em [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] (portabilidade × serverless) apontando para o Knative. Faz sentido, mas troca lock-in de provedor por custo de operar Kubernetes e Knative, que a skill descreve como mais complexo que o Cloud Run.
- **Lista de provedores imprecisa.** "Google Cloud" não nomeia produto (a oferta de função hoje se chama Cloud Run functions `[inferência, não verificado]`). O status atual do IBM Cloud Functions não foi verificado.

## Open Questions

- A partir de qual volume de tráfego constante o serverless deixa de compensar frente a servidor alocado? Nenhuma fonte da wiki dá número.
- Rodar Knative próprio compensa para quem não tem Kubernetes? A página assume que o cluster já existe.

## Raw Quotes

> "The term 'serverless' doesn't mean there are no servers."
