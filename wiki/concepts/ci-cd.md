---
type: concept
title: "CI/CD"
aliases: ["CI/CD", "continuous integration", "continuous delivery", "continuous deployment", "pipeline de entrega", "deployment pipeline"]
date_created: 2026-04-22
date_updated: 2026-12-18
source_count: 19
tags: [devops, cicd, deploy, automação, qualidade, projetos-novos, dora, trunk-based-development]
skill: tech-mentor-infra
status: stable
---

# CI/CD

Disciplina de entrega de software onde código é integrado, testado e entregue de forma contínua e automatizada. Não é uma ferramenta — é um conjunto de práticas.

## Os Três Níveis

| Nível | O que automatiza | Deploy é... |
|---|---|---|
| **Continuous Integration (CI)** | Integração + testes a cada push | Manual |
| **Continuous Delivery (CD)** | Tudo até produção estar *pronta* | Decisão humana |
| **Continuous Deployment** | Tudo, incluindo o deploy em produção | Automático |

A maioria das empresas opera em Continuous Delivery — todo commit está pronto, mas um humano decide quando vai para produção.

## Continuous Integration: definição primária centrada em teste (Meszaros)

[[wiki/sources/continuous-integration-xunitpatterns]] (verbete de Glossário do xUnitPatterns.com) oferece uma segunda definição primária de CI, mais estreita que a de Fowler abaixo: integrar mudanças de código continuamente (a cada poucas horas a dias), tipicamente acoplado a um build automatizado por check-in que roda todos os testes. O critério de "build falho" é binário — **qualquer** teste falhando reprova o build inteiro — e a consequência é a regra de prioridade **stop-the-line**: consertar o build vira topo da fila, só mudanças voltadas à correção são aceitas até o build voltar a passar. É esse critério binário que sustenta o gate de CI contra [[wiki/concepts/production-bugs|Lost Test]] já recomendado em [[wiki/sources/production-bugs-xunitpatterns]].

## Continuous Delivery: definição primária (Martin Fowler)

[[wiki/sources/continuous-delivery-martin-fowler]] (bliki, 2013) define Continuous Delivery como a disciplina de construir software de forma que ele **possa** ser lançado em produção a qualquer momento — a capacidade, não o ato. O "teste decisivo": um patrocinador de negócio poderia pedir que a versão de desenvolvimento atual fosse implantada em produção a qualquer momento, e ninguém pestanejaria, muito menos entraria em pânico.

Fowler lista quatro indicadores concretos, desenvolvidos pelo grupo de trabalho de CD da própria [[wiki/entities/thoughtworks]]:

1. O software é deployável durante todo o seu ciclo de vida.
2. O time prioriza manter o software deployável em vez de trabalhar em novas features.
3. Qualquer pessoa consegue feedback rápido e automatizado sobre a prontidão de produção do sistema a qualquer momento que alguém faça uma mudança.
4. É possível fazer deploy "de um botão" de qualquer versão do software para qualquer ambiente, sob demanda.

**CD ≠ Continuous Deployment, precisamente**: Continuous Deployment significa que toda mudança passa pelo pipeline e é automaticamente colocada em produção; Continuous Delivery só significa que você **consegue** fazer deploys frequentes, mas pode escolher não fazer — geralmente porque o negócio prefere um ritmo mais lento. Continuous Deployment exige Continuous Delivery como pré-requisito; o inverso não é obrigatório. Essa é a mesma lógica de separar capacidade de ato que aparece em [[wiki/concepts/deploy-vs-release]], um nível abaixo (deploy sem expor a feature via flag).

Os dois requisitos para alcançar CD, segundo Fowler: uma [[wiki/concepts/devops-culture|cultura colaborativa]] entre todos os envolvidos na entrega (não só devs e ops) e automação extensiva via deployment pipeline (ver seção abaixo). Os três benefícios centrais que ele lista: **Reduced Deployment Risk** (mudanças menores, mais fácil corrigir), **Believable Progress** ("pronto" só é crível quando deployado, não quando os devs declaram) e **User Feedback** (colocar software na frente de usuários reais o quanto antes é a forma mais rápida de descobrir se ele é útil — este último exige Continuous Deployment de fato, ou ao menos deploy para um subconjunto de usuários).

## Deploy Manual vs. Automático — a diferença é o gatilho

Um deploy manual (SSH na máquina, `git pull`, `npm start`) e um deploy automático (pipeline disparada por merge na `main`) podem executar exatamente os mesmos comandos por baixo. A diferença não é **o que** é executado, é **o que dispara** a execução: decisão humana pontual vs. regra automática. Deploy automático reduz erro humano e torna difícil esquecer de deployar, além de permitir gates adicionais (ex.: só deploya se os testes passarem).

**Exemplo concreto do lado manual:** um deploy [[wiki/concepts/blue-green-deploy]] numa VPS única, disparado inteiramente por SSH com uma sequência de scripts bash (clonar, subir instância, trocar roteamento do reverse proxy) rodados um a um pelo operador — sem CI, sem gate, sem gatilho automático. → [[wiki/sources/deploy-blue-green-na-pratica-vps-nginx]]

Qual **estratégia** de tráfego o deploy (manual ou automático) usa — [[wiki/concepts/recreate-deployment]], [[wiki/concepts/rolling-update]], [[wiki/concepts/blue-green-deploy]], [[wiki/concepts/canary-release]] — é uma decisão ortogonal. Continuous Deployment, em particular, tende a usar Rolling como padrão de fato, mas nada o obriga.

## Serverless

Em ambientes serverless, a estratégia de tráfego geralmente é administrada pela cloud, não pelo time: o provedor troca o roteamento para a versão nova de forma equivalente a um [[wiki/concepts/recreate-deployment]] instantâneo ou a um [[wiki/concepts/blue-green-deploy]] invisível. Nada impede configurar Canary ou A/B manualmente sobre serverless, mas serviços simples tendem a ficar no comportamento padrão da plataforma — inclusive rollback costuma ser rápido nesse modelo.

## Princípio Central: Fail Fast

Testes mais rápidos ficam primeiro no pipeline. Se algo vai quebrar, que quebre em 2 minutos (lint) e não em 20 (integration tests).

```
Lint (30s) → Unit (2min) → Build (3min) → Integration (5min) → Security (2min)
```

Se lint falhar, nada mais executa — economiza tempo e recursos.

## Deployment Pipeline: origem do termo (Martin Fowler)

[[wiki/sources/deployment-pipeline-martin-fowler]] (bliki, 2013) cunha o termo "Deployment Pipeline" e formaliza o princípio de fail-fast acima: a resposta à tensão entre build rápido (feedback) e testes abrangentes (lentos) é quebrar o build em **estágios progressivos**, cada um trocando tempo extra por confiança crescente. O primeiro estágio normalmente compila e gera binários para os seguintes; estágios finais podem incluir verificações manuais e costumam terminar com o deploy em produção. [[wiki/entities/martin-fowler]] defende que [[teste-de-integracao-estreito-vs-amplo|testes de integração estreitos]] — por serem tão rápidos quanto unitários — devem rodar nos estágios iniciais do pipeline, dando feedback rápido; testes de integração amplos (system/E2E tests), sendo lentos, ficam melhor como gate de deploy do que de PR.

Fowler amplia o escopo do pipeline além de "rodar testes rápido": seu trabalho é detectar **qualquer** mudança que cause problemas em produção — performance, segurança e usabilidade, não só corretude funcional — e ele deve dar a todos os grupos envolvidos na entrega **visibilidade sobre o fluxo de mudanças** e uma **trilha de auditoria completa**, não só servir de gate técnico. A recomendação prática de Fowler para introduzir continuous delivery é modelar o processo de entrega *atual* como um deployment pipeline e então procurar gargalos, oportunidades de automação e pontos de colaboração — um diagnóstico antes de qualquer ferramenta nova.

## Por que CI/CD importa

Sem CI/CD:
- Changes grandes acumulam → risco alto por deploy
- "Funciona na minha máquina" → ambiente de deploy inconsistente
- Rollback = evento manual e estressante

Com CI/CD:
- Changes pequenas e frequentes → risco baixo por deploy
- Build reproduzível — mesmo processo sempre
- Rollback = 1 comando ou automático

## Deploy Imediato do Boilerplate (Antes de Qualquer Funcionalidade)

Para um projeto novo, o CD não deve esperar a primeira feature. Recomendação prática, parte do [[wiki/concepts/checklist-primeiro-dia-projeto]]: assim que o framework gerar o boilerplate/Hello World, fazer o deploy dele imediatamente, com CD automático a cada merge para `main` (ex.: GitHub Actions apontando para uma VPS).

Motivo: é comum construir algo que só roda localmente (sem Docker, sem infraestrutura real) e descobrir na hora do primeiro deploy real que nada funciona no provedor escolhido — gerando horas de debugging tardio. Fazendo o deploy no dia 1, cada problema de ambiente aparece isolado e barato de corrigir, em vez de se acumular.

Essa prática é uma instância concreta do padrão [[walking-skeleton]] (esqueleto ambulante): uma fatia mínima que atravessa toda a arquitetura, em produção, antes de qualquer feature — o caso do LMAX (ver [[over-engineering]]) generaliza a mesma ideia além do boilerplate, para arquiteturas inteiras.

## CI/CD e a Correlação DORA entre Velocidade e Qualidade

A pesquisa [[dora-metrics|DORA]] (livro *Accelerate*) mostra que Deployment Frequency alta e Lead Time for Changes baixo se correlacionam com Change Failure Rate e MTTR *melhores*, não piores — refutando a intuição do "triângulo de ferro" (rápido/barato/bom, escolha dois). CI/CD é a prática que torna essa correlação possível: pipelines rápidos e determinísticos são o que permite manter deploys pequenos e frequentes sem acumular risco. Ver [[over-engineering]] para a discussão de como o medo de quebrar em produção leva ao efeito oposto — portões de deploy excessivos que atrasam feedback e aumentam risco por deploy.

Um exemplo real anterior à formalização do livro *Accelerate* (2018): o Facebook, em 2017, migrou de ~700 cherry-picks manuais/dia para push quase-contínuo direto da master, escalando o time em 15x sem degradar produtividade por engenheiro nem aumentar incidentes críticos — a mesma correlação "mais frequência, mesma ou melhor qualidade" que a DORA formalizaria depois, observada empiricamente em escala massiva. → [[wiki/sources/rapid-release-at-massive-scale-facebook]]

## 6 Princípios de Pipeline Saudável

1. **Fail fast** — testes rápidos primeiro, lentos depois
2. **Pipeline < 10 min** — feedback em tempo útil para o dev
3. **Determinístico** — mesmo input, mesmo resultado (sem flaky tests)
4. **Artefato único** — build uma vez, deploy em múltiplos ambientes
5. **Secrets em vault** — nunca em código ou env vars hardcoded
6. **Rollback testado** — não apenas planejado

## Fluxo de Branch com Ambiente Intermediário: feature → dev/staging → main

Padrão didático comum: `feature branch → dev/staging → main`. A feature vai primeiro para uma branch de dev/staging, onde QA (ou o próprio dev) testa antes de seguir para main — só o merge para main dispara o CD de fato. É uma forma concreta de inserir o gate humano de Continuous Delivery sem abandonar a automação: o pipeline roda igual em ambos os merges, mas só o de main termina em deploy para produção. → [[wiki/sources/continuous-integration-delivery-deploy-vs-release]]

## "CI" como *Single Command Deploy* em Times Pequenos

[[wiki/sources/git-flow-farsa-solucao-maturidade-rebase-lucas-montano]] oferece uma leitura pragmática de CI para **times pequenos** que não têm capacidade de manter um servidor de CI dedicado: o essencial não é o GitHub/GitLab Actions, é que **a entrega seja um único comando** — *single command deploy*, rodado até da máquina do dev. O objetivo é ser **frictionless** e eliminar o estado "código pronto mas não em produção". É a mesma ideia do "deploy manual vs. automático" acima (o que muda é o gatilho, não os comandos), aplicada como piso mínimo antes de haver pipeline.

Essa fonte também **contrasta** com o fluxo `feature → dev/staging → main` documentado acima: ela argumenta contra manter uma branch `dev` de **vida longa**, defendendo só a `main` como fonte de verdade ([[wiki/concepts/trunk-based-development]]) — com *staging* sendo um **ambiente** idêntico ao de produção (só muda URL/capacidade), não uma branch. Não é contradição de mérito: são trade-offs distintos (evitar manter conflitos entre uma `dev` atrasada e uma `prod` com hotfix, vs. ter um gate humano explícito por branch).

## Gate contra testes desabilitados silenciosamente

[[wiki/sources/production-bugs-xunitpatterns]] recomenda um gate específico contra o test smell **[[wiki/concepts/production-bugs|Lost Test]]**: configurar o pipeline de CI para falhar o build se o número de testes marcados como "ignorados" (`[Ignore]`) ultrapassar um limiar, e comparar a contagem total de testes antes/depois de cada check-in para garantir que ela cresceu na proporção esperada. É um gate complementar aos "6 Princípios de Pipeline Saudável" acima — não detecta testes lentos ou flaky, mas testes que silenciosamente pararam de existir ou de rodar.

## Ver também

- [[wiki/concepts/trunk-based-development]] — o fluxo só-`main` com single command deploy
- [[wiki/concepts/pipeline-de-ci]] — estrutura detalhada dos stages
- [[wiki/concepts/github-actions]] — implementação com GitHub Actions
- [[wiki/concepts/argo-rollouts]] — progressive delivery no CD
- [[wiki/concepts/zero-downtime-deploy]] — objetivo final do pipeline
- [[wiki/concepts/feature-flags]] — desacopla deploy de release
- [[wiki/concepts/walking-skeleton]] — padrão que fundamenta o deploy imediato do boilerplate
- [[wiki/concepts/dora-metrics]] — como medir se o pipeline está de fato acelerando o time

## IA na Esteira: Gerar vs. Executar

[[wiki/sources/dev-na-era-da-ia-qualidade-esteira-e-novas-preocupacoes]] propõe manter a esteira determinística e barata, usando IA para construí-la; verificações de comportamento de produtos com LLM rodam periodicamente ou quando o prompt muda, não a cada commit. Ver [[wiki/concepts/ia-na-esteira-ci-cd]].

## Prompts no Ciclo de Entrega

[[wiki/sources/versionamento-de-prompts-reprodutibilidade-rollback-metadados-golden-dataset]] trata prompt como artefato com versão e rollback; o gate automático (regressão contra golden dataset) é o passo de CI correspondente ([[wiki/concepts/teste-de-regressao-de-prompt]]).

## Processo Como Parte do Software

Em [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]], CI/CD aparece não como técnica, mas como uma das peças que definem um software, ao lado de como funcionam as issues, regras de merge e priorização: "se eu mudo a cultura de processos de um software, bem possível isso vai mudar também o software" ([[wiki/concepts/software-alem-do-codigo]]).

## CI/CD Sem Microsserviços

Na receita [[wiki/concepts/cloud-native]] da Red Hat, CI/CD, deploy totalmente automatizado e ambientes padronizados são o que permite acelerar um legado **sem** quebrá-lo em microsserviços ([[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]]). A entrega contínua vem antes da arquitetura.

## Key Sources

- [[wiki/sources/deployment-pipeline-martin-fowler]] — fonte primária do termo "Deployment Pipeline": estágios progressivos por confiança, escopo além de testes (performance/segurança/usabilidade), colaboração e trilha de auditoria
- [[wiki/sources/continuous-delivery-martin-fowler]] — fonte primária do termo "Continuous Delivery": quatro indicadores, distinção precisa vs. Continuous Deployment, DevOps culture, três benefícios centrais
- [[wiki/sources/cicd-pipeline]]
- [[wiki/sources/5-ou-6-dicas-para-projetos-novos]]
- [[wiki/sources/production-bugs-xunitpatterns]] — gate de CI contra Lost Test: falhar build acima de um limiar de testes ignorados, comparar contagem de testes antes/depois do check-in
- [[wiki/sources/gitops-argocd]] — GitOps pull-based (ArgoCD/Flux) como modelo de deploy contínuo onde o cluster sincroniza do Git em vez de receber push do CI
- [[wiki/sources/continuous-integration-xunitpatterns]] — **fonte primária dedicada**: definição de CI centrada em teste (Meszaros), critério binário de build falho, regra de prioridade stop-the-line
- [[wiki/sources/integration-test-martin-fowler]]
- [[wiki/sources/tipos-de-deploy]]
- [[wiki/sources/como-evitar-over-engineering-david-farley]]
- [[wiki/sources/deploy-blue-green-na-pratica-vps-nginx]] — exemplo concreto de deploy 100% manual via SSH, sem pipeline
- [[wiki/sources/rapid-release-at-massive-scale-facebook]] — caso real (Meta/Facebook, 2017) de deploy quase-contínuo em escala massiva
- [[wiki/sources/continuous-integration-delivery-deploy-vs-release]] — aula didática reforçando os três níveis, com demo prática em GitHub Actions + VPS e fluxo de branch feature/dev-staging/main
- [[wiki/sources/git-flow-farsa-solucao-maturidade-rebase-lucas-montano]] — CI como single command deploy frictionless para times pequenos; contra a branch `dev` de vida longa
- [[wiki/sources/dev-na-era-da-ia-qualidade-esteira-e-novas-preocupacoes]] — IA na esteira: gerar vs. executar; evals agendados
- [[wiki/sources/versionamento-de-prompts-reprodutibilidade-rollback-metadados-golden-dataset]] — prompt versionado como artefato de entrega, com rollback
- [[wiki/sources/migrations-flyway-spring-boot-versionamento-de-banco]] — ambientes (teste, produção) construídos pelos mesmos scripts de migration, sem DDL manual
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — viscosidade de ambiente: pipeline lento leva a menos push; regra dos três pipelines (cafezinho, almoço, noite inteira)
- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — processo (CI/CD, issues, merge) como parte do que é o software
- [[wiki/sources/entendendo-aplicacoes-cloud-native-red-hat]] — CI/CD acelera legado sem exigir microsserviços
