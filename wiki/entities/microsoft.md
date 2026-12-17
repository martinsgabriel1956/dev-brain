---
type: entity
title: "Microsoft"
aliases: []
date_created: 2026-07-16
date_updated: 2026-12-17
source_count: 19
tags: [empresa, custo-ia, token-economics, demissao, capital-de-tokens]
skill: tech-mentor-ai
status: stub
---

# Microsoft

Big tech citada em múltiplos ângulos da economia de IA: fez sua primeira grande onda de demissões em massa (nos dias que antecederam a fonte que registra esse dado), cancelou internamente licenças do Claude Code por uso excessivo, e mudou o sistema de cobrança do GitHub Copilot por conta da pressão de custo do consumo agêntico (ver [[wiki/concepts/era-agentica]]).

## Satya Nadella e "Capital de Tokens"

O CEO Satya Nadella cunhou a expressão **"capital de tokens"** como paralelo ao capital humano: assim como capital humano historicamente gera conhecimento dentro de uma empresa, o capital de tokens (infraestrutura + consumo de IA) passa a ser tratado como um ativo equivalente de geração de valor — ver [[wiki/concepts/capital-de-tokens]].

## Satya Nadella e o "Paradoxo da Informação Invertida"

Em outro artigo, Nadella descreveu o **"paradoxo da informação invertida"** (reverse information paradox): entre os pontos que lista como importantes para uma organização estão manter traces de como informação e problemas são encontrados, evals sistemáticas, "adapted weights" e "memory accumulates" — o lugar onde a organização constrói confiança entre capital humano e capital de tokens. Ver [[wiki/sources/rfcs-grill-me-e-o-risco-da-preguica-no-vibe-coding]].

## Participação na Criação do SOAP e no Ecossistema XML Corporativo

Décadas antes da economia de IA, a Microsoft teve participação forte na criação do [[wiki/concepts/soap]] em 1998 (junto com outros pesquisadores, protocolo depois padronizado pelo [[wiki/entities/w3c]]), e consolidou sua adoção corporativa com o Windows Communication Foundation (WCF), framework .NET para serviços SOAP. Ver [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]].

## Adoção em Massa do OpenID Connect

Citada, junto com Google e Apple, como uma das big techs que adotaram em massa o [[wiki/concepts/openid-connect|OpenID Connect]], tornando-o base de praticamente todo botão de login social e de aplicações single page modernas. Ver [[wiki/sources/openid-connect-oidc-autenticacao-alem-do-oauth]].

## "DLL-hell" como Exemplo Histórico de Reuso Maduro Difícil

[[wiki/sources/seedwork-martin-fowler]] (2003) cita o "DLL-hell" da Microsoft — bibliotecas compartilhadas do Windows que quebravam quando versões diferentes, atualizadas em cronogramas distintos, entravam em conflito — como prova de que mesmo reuso de código maduro (não só o [[wiki/concepts/seedwork|seedwork]] improvisado) é difícil de acertar na prática. Décadas antes da economia de IA descrita nas demais fontes desta entity, é o mesmo tipo de problema estrutural de versionamento que hoje aparece em discussões de [[wiki/concepts/schema-evolution|schema evolution]] e contratos de API.

## Azure

Azure citado (transcrição "Acer") entre os hyperscalers do imaginário de "ir para a nuvem" ([[wiki/concepts/cloud-como-modelo-de-consumo]]).

A documentação do Azure publica um fluxograma de escolha de compute, usado em [[wiki/concepts/arvore-de-decisao-de-computacao-em-nuvem]]. Ele vai de VM a App Service, Functions, AKS e Container Apps. `[external]` O Azure Spring Apps será [aposentado em 31/mar/2028](https://learn.microsoft.com/en-my/azure/spring-apps/basic-standard/retirement-announcement), e a migração recomendada é para Container Apps.

## Estudo sobre IA Generativa e Pensamento Crítico

[[wiki/sources/no-robots-in-the-gym-ia-tarefas-de-academia-ler-e-escrever]] cita um "pequeno estudo" da Microsoft: usuários relatam menos esforço cognitivo e menos confiança no próprio trabalho intelectual ao usar muita IA generativa. `[external]` Provavelmente Lee et al., CHI 2025 (survey com 319 trabalhadores do conhecimento; dado autorrelatado). Ver [[wiki/concepts/atrofia-cognitiva]].

## Key Sources

- [[wiki/sources/mainframe-as-a-service-casas-bahia-sulamerica-kyndryl]] — Azure entre os hyperscalers do imaginário de nuvem
- [[wiki/sources/custo-real-ia-tokens-produtividade-demissoes]]
- [[wiki/sources/seedwork-martin-fowler]] — "DLL-hell" como exemplo histórico de dificuldade de versionamento em reuso de bibliotecas compartilhadas
- [[wiki/sources/openid-connect-oidc-autenticacao-alem-do-oauth]] — adotante em massa do OpenID Connect
- [[wiki/sources/rfcs-grill-me-e-o-risco-da-preguica-no-vibe-coding]] — "paradoxo da informação invertida"
- [[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] — citada (sem detalhamento numérico) como uma das big techs estourando orçamento de engenharia de IA em 2026
- [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]] — participação na criação original do SOAP (1998) e no WCF
- [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]] — criadora da [[wiki/concepts/windows-api|WinAPI]] nos anos 80, marco de popularização de API fora de ambientes corporativos gigantes
- [[wiki/sources/big-techs-salarios-vagas-processo-de-aplicacao]] — FANG; rumor de ambiente tranquilo

## Key sources (adição 2026-10-14)
- [[wiki/sources/historia-do-front-end-akita-ep4]] — IE, IIS, ASP, ActiveX, Silverlight e a acusação de monopólio na [[wiki/concepts/guerra-dos-navegadores]]

## Key sources (adição 2026-10-26)

- [[wiki/sources/anthropic-code-review-por-agentes-sete-camadas]] — apresentador atribui à Microsoft um benchmark de revisores de código (71% nos 5 primeiros comentários em repositórios abertos, queda em fechados) ([[wiki/concepts/limites-empiricos-de-revisao-por-ia]]); não verificado.

## Key sources (adição 2026-10-30)

- [[wiki/sources/no-robots-in-the-gym-ia-tarefas-de-academia-ler-e-escrever]] — estudo IA generativa × pensamento crítico (autorrelato)

## Azure no FrontPUSH (hospedagem, aula 01)

Em [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]], Microsoft Azure entra com Amazon e Google entre as "clouds [...] de empresas gigantescas", "muito parecidos".

## Key sources (adição 2026-11-03)

- [[wiki/sources/utilizar-ou-nao-kubernetes-fluxo-de-decisao-cloud]] — fluxograma de compute do Azure como base da decisão
- [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]]: FrontPUSH, hospedagem aula 01: Azure entre as grandes clouds

## Microsoft como empregadora (rumor)

Em [[wiki/sources/big-techs-salarios-vagas-processo-de-aplicacao]], parte da FANG; "tranquilo de se trabalhar", rumor declarado como tal.

## Notação húngara (Ousterhout, cap. 14)

Na 14.5 de [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]], a notação húngara aparece como o caso extremo de informação de tipo no nome, "usada por muitos anos na Microsoft na programação em C" (`arru8NumberList`). O autor já usou e não recomenda mais: a IDE mostra o tipo. `[external]` Joel Spolsky separa a "Apps Hungarian", que codifica o tipo semântico, da "Systems Hungarian", que codifica o tipo da linguagem (https://www.joelonsoftware.com/2005/05/11/making-wrong-code-look-wrong/).

## Key sources (adição 2026-12-02)

- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — 14.5: notação húngara

## No Curso Java COMPLETO (Nelio Alves)

Microsoft Visual Studio como a [[wiki/concepts/ide]] do C# e da plataforma .NET ([[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]), e "Microsoft .NET Framework" como a máquina virtual do C# (a VM em si é a CLR: [[wiki/concepts/clr-e-garbage-collector]]) ([[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]).

## Key sources (adição 2026-12-07)

- [[wiki/sources/curso-java-completo-cap-02-04-ide-ambiente-integrado-de-desenvolvimento]]: Visual Studio
- [[wiki/sources/curso-java-completo-cap-02-05-compilacao-interpretacao-codigo-fonte-codigo-objeto-maquina-virtual]]: .NET Framework

## Office como Alvo do ArtCraft (2026-12-09)

Word, Excel e PowerPoint estão entre os programas que o [[wiki/entities/artcraft]] quer substituir. Em [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]], o Windows é o exemplo de software que não seria o mesmo se todos os seus desenvolvedores sumissem ([[wiki/concepts/software-alem-do-codigo]]).

## Key sources (adição 2026-12-09)

- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — Office como alvo do ArtCraft; Windows sem os devs

## Key sources (adição 2026-12-17)

- [[wiki/sources/what-is-failure-martin-fowler]] — Windows 95: muito atrasado e, ainda assim, enorme sucesso comercial ([[wiki/concepts/sucesso-de-projeto-de-software]])
