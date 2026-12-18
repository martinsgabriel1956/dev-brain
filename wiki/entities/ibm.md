---
type: entity
title: "IBM"
aliases: ["IBM", "International Business Machines"]
date_created: 2026-08-13
date_updated: 2026-12-18
source_count: 9
tags: [ibm, hardware, storage, fita-magnetica, lto, organização]
skill: tech-mentor-data
status: stub
---

## Quem É

International Business Machines — uma das empresas mais antigas de tecnologia, historicamente central em hardware corporativo, mainframes e mídias de armazenamento.

## No wiki

Citada como usuária de referência de [[wiki/concepts/fita-magnetica]] (LTO) para backup de longo prazo — exemplo de que a fita, tecnologia "ultrapassada", segue viva em data centers por custo/GB, durabilidade (30+ anos) e por ficar offline (segura contra invasão).

Também citada como pioneira das primeiras [[wiki/concepts/contrato-de-api|APIs]] no sentido histórico do termo: o [[wiki/concepts/mainframe|IBM System/360]] (anos 60-70) forneceu interfaces de programação locais que permitiam múltiplas linguagens e aplicações rodarem na mesma máquina, sem qualquer noção de rede — o ponto de partida da linha do tempo que leva até a API como a conhecemos hoje.

Também parceira (com [[wiki/entities/broadcom|Broadcom]] e 21 CS) da pesquisa global de skills e mainframe citada em [[wiki/sources/mercado-cobol-mainframe-pesquisas-retorno-ti]] — 750 empresas, 200 universidades e 200 estudantes entrevistados, base do dado de 91% dos empregadores contratando para posições novas em mainframe.

## Origem de PR/SM e LPAR

O PR/SM e as [[wiki/concepts/lpar|LPARs]] (particionamento do mainframe) são tecnologia da linha IBM Z — ver [[wiki/concepts/virtualizacao]]. Atribuição inferida do contexto, não afirmada pela fonte.

## Discovery do DMV da Califórnia

Participou da fase de discovery do DXP e estimou ~5 anos para análise manual; ferramentas [[wiki/entities/ibm-arc]] e [[wiki/entities/watsonx]].

## Na História do Computador

[[wiki/sources/historia-do-computador-da-antikythera-ao-computador-quantico]]: construiu a Harvard Mark I com Harvard (proposta de Howard Aiken em 1937, pronta em 1944), lançou o IBM 1401 (~1959) e o RAMAC 305 (1956, primeiro disco rígido). A fonte chama Hollerith de fundador da IBM; `[external]` a empresa dele entrou na CTR (1911), que virou IBM em 1924.

## THINK! como mantra do Programador Pragmático

O prefácio de [[wiki/entities/the-pragmatic-programmer]] ([[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]]) toma o antigo lema corporativo da IBM, *THINK!*, como mantra da Dica 2, "Pense! Sobre o Seu Trabalho" ([[wiki/concepts/programador-pragmatico]]).

## IBM Cloud Functions

[[wiki/sources/o-que-e-serverless-red-hat]] cita o IBM Cloud Functions entre as ofertas de FaaS dos grandes provedores. O status atual do produto não foi verificado. A Red Hat pertence à IBM desde 2019 `[external]`.

## Key Sources

- [[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]] — lema THINK! como mantra da Dica 2
- [[wiki/sources/mainframe-as-a-service-casas-bahia-sulamerica-kyndryl]] — LPAR/PR/SM e virtualização no mainframe (inferido)
- [[wiki/sources/tipos-de-armazenamento-de-dados]] — IBM entre grandes usuárias de fita magnética
- [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]] — IBM System/360 como pioneira em interface de programação local de mainframe, origem histórica do termo "API"
- [[wiki/sources/mercado-cobol-mainframe-pesquisas-retorno-ti]] — parceira da pesquisa global de skills e mainframe (com Broadcom e 21 CS)
- [[wiki/sources/isomorfismo-institucional-gaiola-de-ferro-ia-e-mimetismo]] — IBM 9221/ES/9000 como o mainframe do projeto de 1991 relatado, "na contramão do downsizing"
- [[wiki/sources/dmv-california-ia-descoberta-regras-negocio-mainframe-cobol]] — discovery do DMV: ARC + watsonx

## Key sources (adição 2026-10-30)

- [[wiki/sources/historia-do-computador-da-antikythera-ao-computador-quantico]] — Harvard Mark I, IBM 1401, RAMAC; Hollerith como antecessor
- [[wiki/sources/o-que-e-serverless-red-hat]] — IBM Cloud Functions citado como oferta de FaaS
