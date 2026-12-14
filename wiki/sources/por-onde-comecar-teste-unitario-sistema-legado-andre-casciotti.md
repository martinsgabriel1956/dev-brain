---
type: source
title: "Por onde começar teste unitário em sistema legado (André Casciotti)"
aliases: ["lista de prioridades de teste unitário", "testar legado do zero", "comece pelas classes de negócio"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti.md
source_url: ""
author: "André Casciotti (canal / curso Dev que Resolve)"
date_published: ""
date_ingested: 2026-12-14
source_count: 0
tags: [testes, teste-unitario, sistema-legado, priorizacao-de-testes, mock, injecao-de-dependencia, cobertura-de-codigo, dotnet, modelo-de-dominio-anemico]
skill: tech-mentor-testing
status: draft
---

# Por onde começar teste unitário em sistema legado (André Casciotti)

## TL;DR

[[wiki/entities/andre-casciotti]] apresenta sua **lista de prioridades de teste unitário** para quem quer começar a testar um legado sem nenhum teste ([[wiki/concepts/prioridade-de-teste-unitario-em-legado]]): (1) **classes de regra de negócio**, (2) **classes de fluxo de negócio**, (3) **infraestrutura** (repositórios, clientes de API, filas, utilitários, middlewares), (4) **o resto** (controllers, configuração, DTO/view model, views e JS fora de SPA). Daqui para baixo da prioridade 2, tudo é "opcional". O **maior erro** é começar pelas classes de fluxo: é lá que o código e as mudanças se concentram (porque o domínio é anêmico, [[wiki/concepts/modelo-de-dominio-anemico]]), mas testá-las exige mocks, e mock exige entender injeção de dependência. O critério é duplo: **frequência de mudança** (regra e fluxo mudam muito; infra e controller, pouco) e **progressão da habilidade de testar** (método de uma linha ensina caminhos feliz/infeliz, combinatória de condições, datas, exceções). Exemplos em C#/.NET.

## Key Claims

- **O maior erro é começar pelas classes de fluxo de negócio.** Classe de fluxo (ex.: command handler de cancelamento de reserva) agrega outras classes, chama métodos em sequência, põe `if` e loop e compõe um resultado. Evidência: demo de código; argumento do autor, baseado em "muitos anos" de tentar e falhar. → [[wiki/concepts/prioridade-de-teste-unitario-em-legado]]
- **A lógica mora no fluxo porque o domínio é magro.** O que se encontra em produção são "classes de negócio magras", só get/set, que funcionam como DTO; as regras ficam em métodos privados das classes de fluxo. Por isso o dev mexe mais no fluxo e quer testá-lo primeiro. → [[wiki/concepts/modelo-de-dominio-anemico]]
- **Testar fluxo exige mais habilidade com teste**, não só com a linguagem: quanto maior o método, mais difícil o teste, e sem habilidade "você vai escrever um monte de teste que não testa nada". → [[wiki/concepts/hard-to-test-code]]
- **Prioridade 1, regra de negócio:** classes de `business`/`domain`; tendem a ser simples, e método de uma linha é "o melhor para começar". Exemplo: `Promocao.EhValida` (validade ≥ hoje AND desconto > 0) com três testes (válida; vencida via `AddDays(-1)`; desconto zerado). → [[wiki/concepts/testes-como-aprendizado]]
- **Um método de uma linha já ensina muito:** caminho feliz e infeliz de um booleano; com duas condições num AND, "uma para válida e três para não válidas", com OR outra combinação (análise combinatória dos resultados); datas fixas (`DateTime.Today`) e se vale injetar um gerador de data; como testar exceção (try/catch ou recurso do framework); quantas mensagens de erro verificar. → [[wiki/concepts/caminho-feliz]]
- **Distinguir regra de negócio de regra de fluxo:** `valorReembolso > 0` pode ser regra de negócio; "o repositório retornou nulo" é regra de fluxo (o registro existe ou não). Coleção vazia "depende do contexto". Testar regras simples ensina modelagem, não só teste. → [[wiki/concepts/modelo-de-dominio-anemico]]
- **Prioridade 2, fluxo de negócio:** a segunda coisa mais importante, porque mesmo em sistemas bem modelados se altera regra e fluxo. "O mínimo para sobreviver dentro de um sistema legado" é testar essas duas camadas. → [[wiki/concepts/prioridade-de-teste-unitario-em-legado]]
- **No fluxo aparece o mock, e o difícil é a dependência, não o mock.** Teste de fluxo fica "grandão": request, mocks, `Setup`/`Returns` (stub), às vezes `Verify`. "Muita gente acha que tem que checar todos os mocks": não precisa sempre. A maioria dos devs "fala que entende injeção de dependência, mas de verdade não sabe por que a gente faz". → [[wiki/concepts/test-doubles]], [[wiki/concepts/dependency-injection]]
- **Prioridade 3, infraestrutura:** repositórios, clientes de API, hubs de eventos (MSMQ, RabbitMQ, SQS), utilitários/helpers, métodos de extensão e [[wiki/concepts/middleware]]. Exige conhecer o componente de terceiros (mockar `IMongoCollection`, `GetSingleAsync`, `HttpContext`) e muda pouco: "você cria uma vez e... não mexe nunca mais". → [[wiki/concepts/repository-pattern]]
- **Query no repositório:** se a query muda toda hora, talvez tenha regra de negócio dentro dela; se só quer validar a geração, extraia a montagem para uma classe que retorna string e teste essa classe, em vez de ir ao banco. → [[wiki/concepts/repository-pattern]], [[wiki/concepts/testes-integracao-banco-real]]
- **Iniciante quer começar pelo teste mega avançado** (mockar fila, Redis, MongoDB); com habilidade, esses testes "custam muito barato" depois. → [[wiki/concepts/testes-como-aprendizado]]
- **Prioridade 4, o resto:** [[wiki/concepts/controller]] é "chato de testar" (`IActionResult`, `OkObjectResult`, desserializar o conteúdo); se a controller tem fluxo, mova-o para a classe de fluxo. Configuração, DTO e view model com método, views e JS sem SPA (jQuery, funções soltas) ficam por último; front-end com SPA segue a mesma divisão (regra em tela, fluxo, infra com `fetch`).
- **Cobertura de 100% "é relatório para chefe ver"**: tem código que não dá para testar (`Program.cs`); se já se ignora esse arquivo, ignore os controllers também. Pense na utilidade, não na meta. → [[wiki/concepts/cobertura-de-codigo]]

## Entities

[[wiki/entities/andre-casciotti]] · ferramentas citadas: [[wiki/entities/nunit]], [[wiki/entities/junit]], xUnit, MSTest, PHPUnit, Jest, Jasmine · infraestrutura citada: [[wiki/concepts/mongodb]], SQL Server, RabbitMQ, SQS, Redis, Entity Framework, Dapper

## Concepts

[[wiki/concepts/prioridade-de-teste-unitario-em-legado]] · [[wiki/concepts/modelo-de-dominio-anemico]] · [[wiki/concepts/test-doubles]] · [[wiki/concepts/dependency-injection]] · [[wiki/concepts/caminho-feliz]] · [[wiki/concepts/testes-como-aprendizado]] · [[wiki/concepts/hard-to-test-code]] · [[wiki/concepts/acoplamento-que-impede-teste-unitario]] · [[wiki/concepts/repository-pattern]] · [[wiki/concepts/testes-integracao-banco-real]] · [[wiki/concepts/middleware]] · [[wiki/concepts/controller]] · [[wiki/concepts/cobertura-de-codigo]]

## Divergências e confiança

- **Alta** para "classe de fluxo é mais difícil de testar que regra pura": coerente com [[wiki/concepts/acoplamento-que-impede-teste-unitario]] e [[wiki/concepts/hard-to-test-code]] (o fluxo é onde estão as dependências).
- **Média** para a ordem como estratégia geral. O critério do autor é **aprender a testar + frequência de mudança**. **[skill: tech-mentor-testing]** A referência de legado (`test-strategy-risk-architecture.md`) prioriza por **risco**: *characterization tests* (golden master) antes de mudar, teste para cada bug novo, caminhos críticos (pagamento, auth) e *hotspots* via `git log`. As duas abordagens convergem em "código que muda muito primeiro" e divergem no ponto de partida: o vídeo não fala de characterization tests, que são justamente a técnica para quem precisa mexer num fluxo legado amanhã sem conseguir refatorá-lo antes. Leitura conciliadora: a lista do André é um plano de **aprendizado**; a da skill, um plano de **proteção** de um código que você já vai alterar.
- **Tensão com [[wiki/concepts/testes-integracao-banco-real]]:** a wiki defende testar repositório contra banco real (não mockar o banco); o André põe repositório como opcional e sugere extrair a geração da query. Não é contradição direta: ele fala de teste **unitário** e de prioridade, não de abandonar o teste de integração.
- **Tensão interna:** "regra de negócio é o que mais costuma ter alteração" e "você mexe muito nas classes de fluxo" convivem porque, no domínio anêmico, a regra mora no fluxo. O próprio autor diz que corrigir a modelagem "é tema para outro vídeo".
- **[inferência]** O conselho "ignore os controllers na cobertura" assume controller fina; com regra dentro, ignorar esconde código não testado. O autor cobre isso ao mandar mover o fluxo para fora da controller.

## Open Questions

- Como testar um fluxo legado que você **precisa** alterar agora, antes de ter habilidade (characterization tests? extrair a regra primeiro?). O vídeo não responde.
- Qual a resposta do autor para datas fixas: `DateTime.Today` no teste ou abstração de relógio injetada? Ele só levanta a pergunta.
- "Analisar a cardinalidade do teste" e "análise de requisitos" são remetidos ao curso Dev que Resolve; sem página própria na wiki (ver [[wiki/concepts/analise-de-requisitos-aplicada-a-bugs]]).

## Raw quotes worth keeping

- "O maior erro que todo mundo comete é querer começar pelas classes de fluxo de negócio."
- "O que falta para você é entender o conceito da dependência, não o conceito de mock."
- "Isso aí é relatório para chefe ver."
