---
type: source
title: "Templates de currículo para a gringa (material da aula de Murillo Pezzuol)"
aliases: ["templates do Murilo", "CV template para gringa"]
date_created: 2026-12-10
date_updated: 2026-12-10
source_file: /home/nemomartins/Documentos/new/dev-study/raw/templates-curriculo-gringa-murillo-pezzuol.md
source_url: ""
author: "Murillo Pezzuol (exemplos 2 e 3); exemplo 1 de um amigo dele que trabalha na Meta, sem nome"
date_published: ""
date_ingested: 2026-12-10
source_count: 0
tags: [carreira, curriculo, vaga-internacional, template]
skill: tech-mentor-leadership
status: draft
---

# Templates de currículo para a gringa

## TL;DR

Três arquivos .docx do material de [[wiki/sources/curriculo-para-a-gringa-murillo-pezzuol-galego]], convertidos para Markdown sem tradução: o texto é de currículo em inglês, com os placeholders em português, como a aula explica ("tá em português, mas é só pra vocês não se perderem").

| Template | Layout | O que traz |
|---|---|---|
| 1. Amigo que trabalha na Meta | **Duas colunas, montado com tabelas**: lateral com nome, contato, Skills, Experience (palavras-chave), Awards, Projetos, Certifications; principal com Work experience (Facebook, Microsoft, mais três) em dois bullets cada, e Education | Só bullets; dados fictícios (Lorem ipsum, xx/xx) |
| 2. Esqueleto baseado no CV do Murillo | Uma coluna | Nome, e-mail e região, LinkedIn e GitHub; Summary of Qualification; Experience com "{cargo} - {empresa} - {ano}", descrição e **Tech Stack**; Education; Certification; Languages |
| 3. Currículo do [[wiki/entities/murillo-pezzuol]] | Uma coluna, ~2 páginas | Summary de uma frase longa; quatro empregos (Pulselive em Londres com promoção a sênior em 2023; MC3Lab; Kaspper; Hexacta), cada um com parágrafo de contexto, bullets por cliente e Tech Stack; Education com "similar with computer science"; OCAJP8; projetos (comunidade BrazUKas, canal no YouTube) |

## O que os templates mostram além da aula

- **Tech Stack por emprego** como linha fixa no fim de cada experiência. Põe a keyword ao lado do contexto, como pede [[wiki/concepts/otimizacao-ats-curriculo]].
- **Promoção dentro da mesma empresa** como dois sub-blocos sob um cabeçalho só (Senior desde out/2023; Software Engineer de nov/2020 a out/2023).
- **Bullet por cliente/projeto** ("Premier League:", "FC Barcelona:"), com número quando há: 10.4m requests por game week, 10k requests por game week, 50k usuários simultâneos, -50% no tempo de login, +30% de code coverage, 10 milhões de transações conciliadas por mês.
- **Tempo de cada emprego entre parênteses** ("6 mos", "1 yr 4 mos").
- **Sigla e nome por extenso juntos**: "Electronic Data Interchange (EDI) and Extract Transform Load (ETL)", a regra de buzzword da aula.

## Tensões

- O template 1 usa tabelas e duas colunas. O [[wiki/concepts/checklist-de-curriculo]] desaconselha tabelas para ATS, e a própria aula condena o layout vertical.
- O template 3 tem bullets sem número ("New project with many endpoints… to impact all users"). É o "impacting all users" que a aula critica como descrição genérica.
- O CV real tem bem mais que uma página por 7 anos de experiência; ainda cabe na regra dele (até duas páginas acima de 5 anos).

## Entidades e conceitos

[[wiki/entities/murillo-pezzuol]] · [[wiki/entities/meta]] · [[wiki/concepts/curriculo-para-vaga-internacional]] · [[wiki/concepts/estrutura-de-curriculo]] · [[wiki/concepts/profile-summary]] · [[wiki/concepts/metodo-xyz]].

## Notas de ingest

Conversão feita lendo o XML dos .docx (sem pandoc): texto, negrito, listas e links preservados; o layout de tabelas do template 1 foi transcrito como coluna lateral e coluna principal. Conferência de palavras: só diferem as palavras partidas em vários trechos de formatação no Word ("S oftware E ngineer"). E-mail e telefone do template 3 são placeholders ("meu-email@gmail.com", "+44 01234567891"); LinkedIn, GitHub e histórico profissional são reais.
