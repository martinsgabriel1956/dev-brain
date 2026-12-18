---
type: source
title: "O que faz um API gateway? (Red Hat)"
aliases: ["what does an api gateway do", "api gateway red hat", "api gateway e gerenciamento de apis"]
date_created: 2026-12-10
date_updated: 2026-12-17
source_count: 0
tags: [api-gateway, api-management, rate-limiting, circuit-breaker, kubernetes, ingress, service-mesh, serverless, red-hat, 3scale]
skill: tech-mentor-backend
status: stable
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/o-que-faz-um-api-gateway-red-hat.md"
source_url: "https://www.redhat.com/en/topics/api/what-does-an-api-gateway-do"
author: "Red Hat"
date_published: 2019-01-08
date_ingested: 2026-12-10
---

# O que faz um API gateway? (Red Hat)

## TL;DR

Página de tópico da [[wiki/entities/red-hat]] (publicada em 2019, com seções claramente acrescentadas depois). Define o [[wiki/concepts/api-gateway]] como um [[wiki/concepts/reverse-proxy]] que fica entre o cliente e os serviços de backend: aceita todas as chamadas de API, agrega os serviços necessários e devolve o resultado. A ideia central é que o gateway é **uma parte** de um sistema de [[wiki/concepts/api-management]], não o sistema inteiro. Ele desacopla a interface do cliente da implementação do backend. O texto lista os mecanismos de gerenciamento de tráfego ([[wiki/concepts/rate-limiting]], throttling com burst e cotas, controle de concorrência, [[wiki/concepts/circuit-breaker]], balanceamento dinâmico), descreve o gateway como Ingress controller no [[wiki/concepts/kubernetes]] integrado a [[wiki/concepts/service-mesh]], e fecha com o papel em DevOps/serverless e a propaganda de dois produtos (OpenShift API Management e 3scale).

## Key Claims

- **Gateway = reverse proxy + agregação.** Aceita todas as chamadas, agrega os serviços necessários e devolve o resultado apropriado. "Em termos mais simples", intercepta a chamada e roteia ao backend certo. → [[wiki/concepts/reverse-proxy]], [[wiki/concepts/api-composition]]
- **A maioria das APIs corporativas é implantada atrás de um gateway**, que cuida de tarefas transversais: autenticação, rate limiting e estatísticas. Afirmação do fornecedor, sem dado de apoio.
- **Cinco pressões que justificam o gateway em escala:** proteger contra abuso (auth + rate limit), entender o uso (analytics e monitoramento), cobrar por API monetizada (billing), [[wiki/concepts/microsservicos]] (uma requisição vira dezenas de chamadas) e serviços que nascem e morrem enquanto o cliente quer achar tudo no mesmo lugar. → [[wiki/concepts/api-economy]], [[wiki/concepts/observabilidade]]
- **Desacoplamento cliente/backend.** O gateway quebra uma requisição em várias, roteia, monta a resposta e registra tudo. É a mesma tarefa que a wiki chama de API Composition. → [[wiki/concepts/api-composition]]
- **O gateway é uma parte do sistema de gerenciamento de APIs.** Ele intercepta as requisições e as passa pelo sistema de gestão, que executa as funções. As funções variam por implementação: autenticação, roteamento, rate limiting, billing, monitoramento, analytics, políticas, alertas e segurança. → [[wiki/concepts/api-management]]
- **Baixa latência por offload.** Terminação SSL e cache saem dos backends e ficam no gateway, que também distribui as requisições. Resultado: menos carga e banda nos servidores. → [[wiki/concepts/tls]], [[wiki/concepts/load-balancer]]
- **Cinco mecanismos de gerenciamento de tráfego**, que o texto trata como coisas separadas:
  1. **Rate limiting**: teto de requisições por janela de tempo, por cliente ou por [[wiki/concepts/api-key]].
  2. **Throttling**: taxas máximas, tolerância a rajadas (*burst*) e cotas.
  3. **Controle de concorrência**: teto de conexões/requisições simultâneas no backend.
  4. **Circuit breaking**: monitora saúde e latência do backend e bloqueia ou desvia tráfego de serviço lento ou com falha, para evitar falha em cascata. → [[wiki/concepts/circuit-breaker]]
  5. **Balanceamento de carga dinâmico**: ajusta o roteamento em tempo real conforme a saúde dos servidores. → [[wiki/concepts/load-balancer]]
- **Consumo em camadas (*tiered consumption*)** como forma de controlar custo: planos com cotas diferentes. → [[wiki/concepts/api-economy]]
- **"APIs HTTP" vs. "APIs REST" em custo.** Segundo o texto, HTTP APIs seriam mais flexíveis e baratas de desenvolver, rodar e escalar; REST APIs exigiriam mais infraestrutura e teriam escala mais complexa "por causa de statelessness, cache e arquitetura distribuída". Ver contradição abaixo. → [[wiki/concepts/api-rest]]
- **No Kubernetes, o gateway faz seis papéis:** Ingress controller (intercepta o HTTP que entra no cluster), [[wiki/concepts/service-discovery]] via DNS do cluster (sem configuração manual, com failover), políticas de tráfego, segurança (authn/authz, controle de acesso, criptografia), observabilidade (log de requisições, métricas, tracing distribuído) e integração com service mesh (Istio, Linkerd) para ingress externo, segurança de borda e gerenciamento global de tráfego. → [[wiki/concepts/kubernetes]], [[wiki/concepts/service-mesh]]
- **DevOps e serverless dependem de APIs.** Microsserviços se comunicam por API; serverless provisiona infraestrutura por API; funções serverless podem ser implantadas e geridas através de um gateway. Quanto mais complexidade e uso de API, mais valor no gateway. → [[wiki/concepts/devops-culture]], [[wiki/concepts/aws-lambda]]
- **Produtos citados:** Red Hat OpenShift API Management (add-on gerenciado do OpenShift Dedicated) e Red Hat 3scale API Management (compartilhar, proteger, distribuir, controlar e monetizar APIs; on-premise, nuvem ou híbrido). → [[wiki/entities/red-hat]]

## Entities

[[wiki/entities/red-hat]]

## Concepts

[[wiki/concepts/api-gateway]] · [[wiki/concepts/api-management]] · [[wiki/concepts/reverse-proxy]] · [[wiki/concepts/api-composition]] · [[wiki/concepts/rate-limiting]] · [[wiki/concepts/circuit-breaker]] · [[wiki/concepts/load-balancer]] · [[wiki/concepts/tls]] · [[wiki/concepts/api-key]] · [[wiki/concepts/kubernetes]] · [[wiki/concepts/service-discovery]] · [[wiki/concepts/service-mesh]] · [[wiki/concepts/observabilidade]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/api-economy]] · [[wiki/concepts/devops-culture]] · [[wiki/concepts/api-rest]]

## Contradições e ressalvas

- **REST "escala pior por statelessness" está ao contrário.** Ausência de estado no servidor é justamente o que permite escalar horizontalmente: qualquer instância atende qualquer requisição. A wiki já registra as duas metades: REST tem comunicação sem estado como pilar ([[wiki/concepts/api-rest]]) e servidores precisam ser stateless para o balanceador distribuir livremente ([[wiki/concepts/load-balancer]]). O texto também trata "HTTP API" e "REST API" como categorias gerais, quando o par parece vir dos dois tipos de produto do AWS API Gateway (HTTP API e REST API), em que a diferença é de features e preço do serviço, não de estilo arquitetural ([[wiki/sources/15-servicos-essenciais-aws-para-dominar-qualquer-arquitetura]]; [skill: tech-mentor-backend] tabela "HTTP API vs REST API" em `api-gateway.md`). Confiança alta de que o trecho está confuso; média de que veio da AWS. **Atualização (2026-12-17):** agora alta. A página irmã [[wiki/sources/o-que-e-api-management-red-hat]] repete a lista de recursos da documentação da AWS para o produto "REST API".
- **Gateway que escala a infraestrutura sozinho.** A seção "infraestrutura de rede global" diz que o gateway escala recursos dinamicamente e faz pagar só pelo que se usa. Isso descreve um gateway gerenciado (serverless) ou o autoscaling da plataforma, não algo que um gateway faz por si. Confiança média.
- **Edge functions sem custo.** A Red Hat lista billing, analytics, alertas e políticas como funções do gateway sem falar de custo. [[wiki/sources/api-gateway-padrao-essencial-arquiteturas-distribuidas]] avisa que acumular funções de borda vira gargalo, e o texto também não menciona o gateway como single point of failure. Viés de fornecedor: o texto vende uma plataforma de API management.
- **Data.** O cabeçalho diz 8 jan 2019, mas as seções de Kubernetes/Istio e de custo têm cara de acréscimo posterior. A página não mostra data de atualização.

## Open Questions

- (Respondida em parte por [[wiki/sources/o-que-e-api-management-red-hat]]: o gateway é um componente, ao lado de portal, ciclo de vida e analytics.) Onde termina o API gateway e começa o API management? O texto põe o gateway como interceptador e o "sistema de gestão" como executor das funções. Em produtos como Kong ou 3scale, o gateway (data plane) aplica as políticas e o management (control plane, portal, analytics) as configura. A wiki ainda não tem fonte que trate data plane × control plane.
- Ingress controller × API gateway × Gateway API do Kubernetes: a wiki não tem página de Ingress. Fica como candidato a stub quando aparecer uma fonte de infra.
- Throttling × rate limiting: o texto separa os dois, mas não diz onde um acaba e o outro começa. [[wiki/concepts/rate-limiting]] trata os dois juntos.

## Raw Quotes

> "an API gateway is a piece of software that intercepts API calls from a user and routes them to the appropriate backend service."

> "An API gateway is a way to decouple the client interface from your backend implementation."

> "An API gateway is one part of an API management system."

*(Tradução completa em `raw/o-que-faz-um-api-gateway-red-hat.md`; para o texto exato em inglês, ver `source_url`.)*
