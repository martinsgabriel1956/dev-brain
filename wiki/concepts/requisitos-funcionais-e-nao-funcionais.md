---
type: concept
title: "Requisitos Funcionais e Não Funcionais"
aliases: ["requisitos funcionais", "requisitos não funcionais", "RNF", "functional requirements", "non-functional requirements", "levantamento de requisitos"]
date_created: 2026-09-03
date_updated: 2026-12-14
source_count: 16
tags: [system-design, requisitos, arquitetura, entrevistas, escopo]
skill: tech-mentor-system-design
status: stub
---

# Requisitos Funcionais e Não Funcionais

Os dois eixos que precisam ser levantados **antes** de qualquer decisão de arquitetura — e a etapa que candidatos pulam com mais frequência em [[wiki/concepts/entrevista-system-design|entrevistas de system design]].

- **Requisitos funcionais** definem *como o negócio funciona*: quais features existem, quais regras as governam, quais limites se aplicam, o que está dentro e o que está fora do escopo.
- **Requisitos não funcionais (RNF)** definem *sob que condições o sistema precisa operar*: latência, disponibilidade, consistência, retenção de dados, volume de tráfego, constraints de custo e prazo.

## Por que a ordem importa

Requisitos funcionais vêm primeiro porque delimitam o que existe; RNFs vêm depois porque qualificam aquilo que já foi delimitado. Mas são os **RNFs que separam uma solução de brinquedo de uma solução de escala** — a mesma lista de features roda numa VPS barata para mil usuários e exige cache, replicação e particionamento para milhões ([[wiki/sources/anatomia-entrevista-system-design-bigtech]]).

## As perguntas mínimas

[[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] reduz o levantamento a três perguntas obrigatórias diante de um enunciado vago ("construa a arquitetura de um e-commerce"):

1. **Quem vai usar isso, e quantos usuários a gente espera?** → alimenta as [[wiki/concepts/estimativas-back-of-envelope|estimativas back-of-envelope]].
2. **Quais são as funcionalidades principais?** → separa core de auxiliar; o desenho foca nas core.
3. **Tem algum requisito não funcional crítico?** → é o que muda a arquitetura, não a lista de features.

Cada uma leva a uma decisão de arquitetura diferente. Não perguntá-las e sair desenhando componentes é o antipadrão nº 1 da sessão.

O framework de 4 etapas da skill de system design formaliza o mesmo passo como *Clarify Requirements* (~5 min): escopo (IN/OUT), escala (usuários, RPS, volume), RNFs (latência, disponibilidade, consistência) e constraints técnicas (stack existente, budget, prazo). `[skill: tech-mentor-system-design → references/system-design.md]`

## Relação com escopo aberto

Um enunciado de entrevista é, por construção, um [[wiki/concepts/problema-de-escopo-aberto]]: o entrevistador entrega vagueza de propósito. Levantar requisitos é o ato de operacionalizá-lo — transformar o problema aberto em um conjunto de problemas fechados que podem ser resolvidos e defendidos.

## Análise de Requisitos Como Habilidade de Carreira

[[wiki/entities/andre-casciotti]] a apresenta como habilidade básica que desenvolve comunicação, contexto, urgência e importância. Ver [[wiki/concepts/entender-contexto-da-demanda]].

## Requisitos arquiteturais como critério de adoção de padrão

[[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] decide a adoção da ACL pela criticidade de time to market, manutenibilidade, integrabilidade, adaptabilidade vs. performance, escalabilidade, elasticidade. Ver [[wiki/concepts/acl-requisitos-arquiteturais]].

## Requisitos como defesa contra over-engineering

[[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] trata o levantamento de requisitos como proteção contra o excesso: em essência, é entender o negócio. Em empresa consolidada, ele ajuda a saber o que é ou não necessário. Em negócio novo, a validação do produto pesa mais ([[wiki/concepts/abordagem-evolutiva]]).

## Briefing: o levantamento de requisitos do design

[[wiki/sources/wireframes-parte-2-briefing-objetivo-page-map-leitura-f-z]] chama o [[wiki/concepts/briefing]] de "clássico levantamento de requisitos", útil "tanto para o back-end, tanto para o front-end, como para protótipos de UI". As perguntas mudam (marca, diferencial, carro-chefe, objetivo da interface), mas a regra é a mesma desta página: perguntar antes de construir.

## Levantamento de requisitos de um dashboard

Na [[wiki/sources/frontpush-dashboards-introducao-para-que-serve-utilidades-tipos|aula de abertura do módulo de dashboards]], [[wiki/entities/nasser|Násser]] promete mostrar "o levantamento de requisito" do [[wiki/entities/dash-class|Dash Class]], uma plataforma de ensino em que o cliente queria medir o engajamento dos alunos além do financeiro.

## Em dashboards (FrontPUSH, aula 05)

Na [[wiki/sources/frontpush-dashboards-principios-parte-2|aula 05 do módulo de dashboards]]: funcional é "uma função que o seu sistema precisa desempenhar" (vendas por região, fluxo de caixa, manter usuários); não funcional, "seguro", "respeite a lei geral de proteção de dados", "rápido", "rode em espelhamento". [[wiki/entities/nasser|Násser]] chama os não funcionais de "arredores [...] por exemplo, perfumaria", o que subestima o peso deles na arquitetura. Do levantamento saem fluxos, [[wiki/concepts/atores-do-sistema|atores]] e banco de dados.

## Gamificação mal classificada

Na [[wiki/sources/frontpush-dashboards-levantamento-de-requisitos-dashclass|aula 06 do módulo de dashboards]], gamificação aparece como requisito não funcional ("quais são as características que ele quer que eu faça"). Medalhas, progresso e notificações são funções do sistema; a confusão vem de tratar não funcional como "o que o cliente pede além".

## Requisito sem teste não é requisito

Critério de [[wiki/entities/balta]] para specs de IA: "se ninguém consegue derivar um teste do seu requisito, ele não é considerado um requisito". Exemplo de não funcional: "o sistema tem que ser rápido" (ruim) × "listagem responde até 300 ms com 10.000 registros" (bom). Ele sugere numerar os funcionais (RF01, RF02) para saber depois onde deu erro. [[wiki/sources/spec-driven-development-o-que-e-balta]]

## Key Sources

- [[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] — as três perguntas mínimas; pular esta etapa é a "mentira nº 1" (achar que o enunciado já define o problema)
- [[wiki/sources/anatomia-entrevista-system-design-bigtech]] — funcionais antes de não funcionais; RNFs como o que separa solução de VPS de solução de bigtech
- [[wiki/sources/como-se-comportar-na-entrevista-de-system-design-tier-s]] — levantamento tratado como negociação em voz alta com o entrevistador ("quantos usuários simultâneos a gente está considerando?"), sem precisar saber os números de antemão; o candidato pode propor um número e pedir confirmação
- [[wiki/sources/3-erros-que-minam-confianca-como-dev-andre-casciotti]] — sem análise de requisitos o teste sai 'viciado'; ordem correta: requisito antes de teste
- [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] — análise de requisitos como base de conhecimento de negócio e de completar requisitos incompletos perguntando ([[wiki/concepts/desenrolar-demandas]])
- [[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] — "caçar problemas" num sistema de estudo (modelo real + implementações como autenticação, filtro/índice, permissão) como prática autodirigida de levantamento de requisitos; ver [[wiki/concepts/aprender-com-foco-no-problema]]; SQL como DML mínimo (select/insert/update/delete) recomendado antes de DDL
- [[wiki/sources/como-ser-promovido-dev-jogar-o-jogo-da-carreira-andre-casciotti]]
- [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] — Requisitos arquiteturais como critério de adoção de padrão
- [[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] — levantamento de requisitos como proteção contra over-engineering
- [[wiki/sources/wireframes-parte-2-briefing-objetivo-page-map-leitura-f-z]] — briefing como levantamento de requisitos para UI
- [[wiki/sources/frontpush-dashboards-introducao-para-que-serve-utilidades-tipos]]: FrontPUSH, dashboards aula 01: levantamento de requisitos prometido para o Dash Class
- [[wiki/sources/frontpush-dashboards-principios-parte-2]]: FrontPUSH, dashboards aula 05: funcionais × não funcionais; "perfumaria" contestado
- [[wiki/sources/frontpush-dashboards-levantamento-de-requisitos-dashclass]]: FrontPUSH, dashboards aula 06: gamificação chamada de não funcional

## Key sources (adição 2026-10-07)

- [[wiki/sources/desafio-sistema-notificacao-system-design-reprova-senior-ana]] — perguntas que revelam requisitos: multi-canal, opt-out, templates, prioridade, custo, picos.

- [[wiki/sources/como-acabar-com-inseguranca-ao-entregar-codigo-andre-casciotti]] — O requisito é um combinado formalizado ([[wiki/concepts/o-certo-e-um-combinado]])

## Key sources (adição 2026-12-14)

- [[wiki/sources/spec-driven-development-o-que-e-balta]]: requisito verificável com critério de aceite desde o nascimento
