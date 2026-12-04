---
type: source
title: "Método STAR (módulo Currículo e Cover Letter, autoria inferida: Augusto Galego)"
aliases: ["método STAR Galego", "aula do método STAR", "situação tarefa ação resultado"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_file: /home/nemomartins/Documentos/new/dev-study/raw/metodo-star-galego.md
source_url: ""
author: "Augusto Galego (autoria inferida: pasta de transcrições 'galego' e referência à aula do XYZ; o nome não é dito)"
date_published: ""
date_ingested: 2026-12-04
source_count: 0
tags: [carreira, curriculo, entrevista, bullet-points, linkedin]
skill: tech-mentor-leadership
status: draft
---

# Método STAR

## TL;DR

Aula curta (~4:37) do módulo Currículo e Cover Letter de [[wiki/entities/augusto-galego]] (autoria inferida), a que a [[wiki/sources/curriculo-google-metodo-xyz-galego|aula do XYZ]] remete. O [[wiki/concepts/metodo-star-bullet-points|STAR]] é **Situação, Tarefa, Ação, Resultado**: o cenário que motivou o trabalho, sua responsabilidade ou objetivo, o que de fato foi feito, e as consequências ("números, aprendizado"). Serve para o currículo, o [[wiki/entities/linkedin]] e respostas de entrevista como "descreva um trabalho desafiador" ([[wiki/concepts/storytelling-em-entrevista]]). Ele de novo prefere o [[wiki/concepts/metodo-xyz|XYZ]] no currículo: "um currículo todo cheio de método STAR o tempo todo fica muito verboso"; dá para escolher um, usar os dois, mesclar ou intercalar. O exemplo é inventado: aplicação Java levando 15 minutos para 10 mil registros; análise de código, logs e AWS X-Ray aponta [[wiki/concepts/gargalo]] de I/O; refatoração para [[wiki/concepts/non-blocking-io|I/O assíncrono]] e [[wiki/concepts/database-index|índices]]; 15 min → 2 min. Fecha dizendo que a receita "só funciona porque ele demonstra valor real": o que importa é mostrar, "de maneira concisa, analítica e com números", o que você fez.

## Key Claims

| Claim | Evidência (na aula) | Confiança |
|---|---|---|
| STAR = Situação (cenário, onde, quando, o que foi observado), Tarefa (responsabilidade ou objetivo), Ação (o que foi feito), Resultado (consequências, números, aprendizado) | Definição | Alta: é a definição corrente `[external]` |
| STAR e XYZ servem ao mesmo fim (demonstrar valor agregado) no currículo, no LinkedIn e na entrevista | Afirmação | Alta como uso; STAR nasceu para entrevista comportamental `[external]` |
| No currículo, STAR em todo bullet fica verboso; XYZ é "um pouco mais conciso" | Preferência do autor, repetida da aula do XYZ | Média: gosto pessoal, mas coerente com a regra de uma página |
| Resultado pode ser não numérico ("aprendizados") | "Às vezes tem coisas que não tem métricas" | Alta: contrapeso útil à obsessão por métrica |
| O método "só funciona porque ele demonstra valor real"; o mesmo conteúdo sem a receita também funciona | Opinião | Alta: o formato organiza, não substitui o conteúdo |
| 15 min → 2 min é melhoria de "não sei, 80%?" | Cálculo de cabeça na aula | Baixa: a redução é de ~87% (13/15) |

## Exemplo (inventado pelo autor)

- **S:** aplicação em Java, processamento de dados lento: 15 minutos para 10 mil registros.
- **T:** otimizar o desempenho para reduzir o tempo de processamento, deixar a aplicação mais rápida e reduzir custos.
- **A:** análise do código, dos logs e do X-Ray da Amazon ([[wiki/concepts/observabilidade]]); gargalo em operações de I/O; refatoração para I/O assíncrono onde possível e índices nas tabelas.
- **R:** 15 min → 2 min, mais redução de uso de CPU e/ou custos.

## Entidades

[[wiki/entities/augusto-galego]] (autoria inferida), [[wiki/entities/linkedin]], [[wiki/entities/aws]]. Java e AWS X-Ray são citados.

## Conceitos

[[wiki/concepts/metodo-star-bullet-points]] · [[wiki/concepts/metodo-xyz]] · [[wiki/concepts/storytelling-em-entrevista]] · [[wiki/concepts/gargalo]] · [[wiki/concepts/non-blocking-io]] · [[wiki/concepts/database-index]] · [[wiki/concepts/observabilidade]] · [[wiki/concepts/soft-skills]] · [[wiki/concepts/documentar-conquistas]].

## Open Questions

- **Porcentagem errada no exemplo.** 15 → 2 minutos é ~87%, não 80%. Num bullet real, o número errado é justamente o que o entrevistador confere.
- **Duas causas, um resultado.** I/O assíncrono e índices entram juntos; o exemplo não separa quanto cada um rendeu. Na entrevista, a pergunta seguinte provável é "qual mudou mais?".
- **Aula de histórias para entrevista.** Prometida "lá mais pro final", ainda não ingerida.
- **Viés comercial:** aula de um curso pago do autor.

## Raw Quotes

- "Um currículo todo cheio de método STAR o tempo todo fica muito verboso."
- "Ele só funciona porque ele demonstra valor real."
- "De maneira concisa, analítica e com números"

## Notas de ingest

Legenda SRT em português, limpa com **text-cleaner** sem tradução. Autoria inferida pela pasta `galego` e pela continuidade com a aula do XYZ (onde o autor se nomeia). Esta aula confirma o "[STAR]" inferido na transcrição de [[wiki/sources/introducao-curriculo-e-cover-letter-galego]].
