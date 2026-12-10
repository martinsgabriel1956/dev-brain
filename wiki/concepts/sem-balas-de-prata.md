---
type: concept
title: "Sem Balas de Prata"
aliases: ["no silver bullets", "não existe solução universal", "pragmatismo técnico"]
date_created: 2026-04-22
date_updated: 2026-12-10
source_count: 6
tags: [carreira, habitos, arquitetura, pragmatismo, liderança]
skill: tech-mentor-leadership
status: stable
---

# Sem Balas de Prata

Não existe arquitetura, framework ou linguagem que resolve todos os problemas.

## Exemplos

- CRUD simples → arquitetura simples.
- Domínio complexo → Hexagonal Architecture.
- Microsserviços num contexto específico → qualquer um dos cem estilos diferentes.

## O Anti-padrão

Dev que tem opinião sobre tudo e quer fazer do jeito dele "porque é o melhor jeito". Time cansa rápido.

"Sempre fiz assim" e "isso é o melhor jeito" não são argumentos. Opinião é boa quando sustentada por argumentos concretos de contexto.

## Como Pensar

Antes de recomendar uma tecnologia ou padrão: qual o contexto? Qual o trade-off? Existe evidência de que é o melhor para **esse** problema específico?

## O efeito paralisante em entrevistas

O mesmo princípio tem uma face menos óbvia: acreditar que existe "a melhor tecnologia" trava candidatos *antes de começarem*, por acharem que não sabem o suficiente ([[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]]). Se a melhor alternativa só emerge de entender o caso de uso específico e compará-lo aos prós e contras de cada opção, então não há repertório a memorizar de antemão — o que desloca o esforço de preparação para os fundamentos de sistemas, transferíveis entre stacks. Ver [[wiki/concepts/entrevista-system-design]] e [[wiki/concepts/escolha-de-stack]].

## Relacionado

[[wiki/concepts/flexibilidade-tecnica]] — aceitar múltiplas soluções válidas, mesma ideia pelo ângulo da liderança.

## Sem melhor ferramenta (Pragmatic Programmer)

O prefácio de [[wiki/entities/the-pragmatic-programmer]] ([[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]]) aplica a ideia à escolha de ferramentas: fornecedores, gurus de metodologia e defensores de linguagem prometem milagres, mas não há resposta fácil nem melhor ferramenta, linguagem ou SO, só sistemas mais adequados a um conjunto de circunstâncias. A resposta pragmática é bagagem e experiência amplas para escolher caso a caso ([[wiki/concepts/programador-pragmatico]]).

## Key Sources

- [[wiki/sources/programador-pragmatico-prefacio-primeira-edicao]] — não há melhor ferramenta, linguagem ou SO
- [[wiki/sources/9-habitos-programador-junior]]
- [[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] — aplicação à entrevista de arquitetura: a crença na "tecnologia perfeita" paralisa candidatos antes de começarem; a melhor alternativa é derivada do caso de uso, não conhecida de antemão
- [[wiki/sources/arquitetura-distribuida-introducao-historico-desafios-bernardo-lobato]] — fecho do vídeo: arquitetura distribuída não é moda, mas não existe bala de prata; decidir com embasamento

- [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] — mito da padronização: "X é melhor" como regra universal; ver [[wiki/concepts/mito-da-padronizacao-de-arquitetura]] e [[wiki/concepts/escolher-os-problemas-que-voce-quer-ter]].

## Key sources (adição 2026-11-10)

- [[wiki/sources/polling-sse-websocket-comunicacao-em-tempo-real]] — WebSocket "não é bala de prata": desconexão, perda de mensagem, limite em serverless
