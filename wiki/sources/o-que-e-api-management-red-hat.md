---
type: source
title: "O que é API management? (Red Hat)"
aliases: ["what is api management", "api management red hat", "gerenciamento de apis red hat"]
date_created: 2026-12-17
date_updated: 2026-12-17
source_count: 0
tags: [api-management, api-gateway, developer-portal, analytics, monetizacao, microsservicos, governanca, red-hat, 3scale]
skill: tech-mentor-backend
status: stable
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/o-que-e-api-management-red-hat.md"
source_url: "https://www.redhat.com/en/topics/api/what-is-api-management"
author: "Red Hat"
date_published: 2019-01-08
date_ingested: 2026-12-17
---

# O que é API management? (Red Hat)

## TL;DR

Página de tópico da [[wiki/entities/red-hat]] (publicada em 08/01/2019, modificada em 28/08/2025), par de [[wiki/sources/o-que-faz-um-api-gateway-red-hat]]. Define [[wiki/concepts/api-management]] como distribuir, controlar e analisar APIs, e resume a ideia em **centralizar o controle**. O mínimo é controle de acesso, rate limit e políticas de uso. Uma plataforma completa soma [[wiki/concepts/api-gateway|gateway]], [[wiki/concepts/portal-do-desenvolvedor]], ciclo de vida, analytics e monetização. Para medir sucesso, propõe cinco [[wiki/concepts/objetivos-de-desempenho-de-api|objetivos de desempenho]]. Serve bem como mapa do assunto; é material de fornecedor, sem dado nem custo, e o produto que ela recomenda já tem fim anunciado.

O raw é uma versão reescrita e mais curta, não tradução literal, por direitos autorais.

## Key Claims

- **Gestão = distribuir, controlar, analisar.** Vale para quem cria APIs e para quem usa as dos outros. [alta: definição usual]
- **Mínimo: controle de acesso, rate limit e políticas de uso**, para APIs públicas e internas. [alta] → [[wiki/concepts/rate-limiting]]
- **Cinco componentes de uma plataforma:** gateway, portal do desenvolvedor, gestão do ciclo de vida, segurança e controle de acesso, analytics. Monetização aparece como capacidade à parte. [alta]
- **Ciclo de vida do projeto à aposentadoria:** especificação padrão, versionamento, controle de mudança, acompanhamento de uso. [alta] → [[wiki/concepts/api-versioning]], [[wiki/concepts/sunset-policy]]
- **Monetização por contrato de uso:** preço por métrica (número de chamadas) e faixas com qualidade de serviço diferente. [alta] → [[wiki/concepts/api-economy]]
- **Três desafios dos microsserviços:** quebrar o sistema, coordenar serviços que mudam, integrar a segurança. O management ajudaria nos dois últimos. [média] → [[wiki/concepts/microsservicos]]
- **API management oferece descoberta de serviços.** [baixa como escrito: mistura catálogo com service discovery, ver ressalvas]
- **API key para APIs menos críticas, OAuth para externas ou críticas.** [média, ver ressalvas] → [[wiki/concepts/api-key]], [[wiki/concepts/oauth2]]
- **Cinco objetivos de desempenho:** confiabilidade, flexibilidade, qualidade, velocidade, custo. [média: boa lista de perguntas, métricas incompletas]
- **Cinco perguntas antes do design:** acesso, métricas e alertas, picos, dono da disponibilidade, uso indesejado. [útil como checklist]

## Entities

[[wiki/entities/red-hat]]

## Concepts

[[wiki/concepts/api-management]] · [[wiki/concepts/portal-do-desenvolvedor]] · [[wiki/concepts/objetivos-de-desempenho-de-api]] · [[wiki/concepts/api-gateway]] · [[wiki/concepts/api-economy]] · [[wiki/concepts/api-key]] · [[wiki/concepts/oauth2]] · [[wiki/concepts/openid-connect]] · [[wiki/concepts/service-discovery]] · [[wiki/concepts/api-versioning]] · [[wiki/concepts/sunset-policy]] · [[wiki/concepts/rate-limiting]] · [[wiki/concepts/microsservicos]] · [[wiki/concepts/observabilidade]] · [[wiki/concepts/documentacao-api-swagger]] · [[wiki/concepts/api-rest]]

## Contradições e ressalvas

- **O 3scale está em fim de vida.** A página o apresenta como líder em gestão do ciclo de vida, mas a própria Red Hat anunciou que não haverá novas versões principais. A versão hospedada e o OpenShift API Management terminam em 30/06/2027; a autogerida sai de manutenção em 31/12/2027, com suporte estendido pago até 31/12/2030 `[external]` ([aviso](https://access.redhat.com/articles/7141474), atualizado em 13/11/2026). As opções que ela indica são o IBM API Connect, o Red Hat Connectivity Link e produtos de parceiros. Não adotar 3scale com base nesta página.
- **"API HTTP" × "API REST" é da AWS.** A frase sobre REST facilitar API keys, throttling por cliente, validação de requisição e endpoints privados repete, quase na mesma ordem, a lista da documentação do AWS API Gateway sobre quando escolher o tipo de produto "REST API" `[external]` ([docs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html)). Isso reforça muito a suspeita registrada em [[wiki/sources/o-que-faz-um-api-gateway-red-hat]]. São recursos do gateway, não propriedades do estilo REST ([[wiki/concepts/api-rest]]).
- **OAuth não é um "API key mais forte".** A OWASP lembra que nem OAuth nem API keys são autenticação de usuário: a chave serve para identificar o cliente da API `[external]` ([API2:2023](https://github.com/OWASP/API-Security/blob/master/editions/2023/en/0xa2-broken-authentication.md)). OAuth é delegação de acesso ([[wiki/concepts/oauth2]]); quem autentica a pessoa é o [[wiki/concepts/openid-connect]]. A escolha depende de haver um usuário envolvido, não só da criticidade.
- **Catálogo não é service discovery.** O portal ajuda **pessoas** a achar e entender APIs. [[wiki/concepts/service-discovery]] ajuda **software** a achar, em tempo de execução, o endereço de uma instância. A página trata as duas coisas como uma.
- **Cota não mede confiabilidade.** A página a coloca como métrica de *dependability* ao lado do tempo fora do ar. Cota é política; o que mede é disponibilidade, taxa de erro e cumprimento do [[wiki/concepts/slo]].
- **Viés de fornecedor.** Nada sobre custo, latência adicional, gateway como ponto único de falha ou quando **não** usar ([[wiki/concepts/api-gateway]] cobre os dois primeiros riscos).

## Open Questions

- A partir de quantas APIs ou consumidores uma plataforma de management compensa? A página não dá critério.
- Respondida em parte a pergunta da fonte anterior sobre onde termina o gateway: aqui ele é um dos componentes, ao lado de portal, ciclo de vida e analytics. Continua sem fonte sobre data plane × control plane.

## Raw Quotes

> "API management is largely about centralizing control of your API program"
