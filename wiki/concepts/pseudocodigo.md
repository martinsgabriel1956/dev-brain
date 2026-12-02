---
type: concept
title: "Pseudocódigo"
aliases: ["pseudocode", "fluxograma"]
date_created: 2026-10-09
date_updated: 2026-12-02
source_count: 3
tags: [pseudocodigo, fluxograma, algoritmo, fundamentos, cs-fundamentals]
skill: cs-fundamentals
status: draft
---

# Pseudocódigo

Descrição passo a passo de um [[wiki/concepts/algoritmo]] em linguagem próxima da natural, **sem sintaxe rígida**. Junto com fluxogramas, é como desenvolvedores estruturam o raciocínio antes de escolher Python, JavaScript ou C.

## Exemplo (saque em caixa eletrônico)

1. Ler cartão e senha.
2. Senha confere? Não → encerra e emite alerta.
3. Perguntar o valor.
4. Saldo ≥ valor? Sim → dispensar cédulas e atualizar saldo; não → informar saldo insuficiente.

Contém os dois ingredientes de algoritmos não triviais: **desvios condicionais** e (em versões com tentativas de senha) **repetições** — ver [[wiki/concepts/fluxo-de-controle]] e o refinamento em [[wiki/concepts/fluxo-logico]].

## Relações

- Terminologia (funções, condicionais, booleanos, loops) em [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]].
- Próximo passo: [[wiki/concepts/traducao-logica-para-codigo]]. Casos de borda: [[wiki/concepts/edge-case]].

## Fluxograma e descrição narrativa antes de codificar

[[wiki/entities/matheus-leandro-ferreira]] recomenda planejar antes de codificar em três formatos: pseudocódigo, fluxograma (com a simbologia padrão de início/fim, atividade, decisão, seta e documento, que ele usa no Whimsical) e **descrição narrativa** ("espécie de EAP") das etapas do negócio. A demo é o processo de compras da construção civil: 9 etapas narradas viram um fluxograma com duas decisões (pedido aprovado? cotação aprovada?) e um laço de nova cotação. O fluxograma também serve como documentação para o time. Diz ele que, depois de 22 anos, monta o fluxograma de cabeça, mas só porque desenhou muito antes.

## Key sources

- [[wiki/sources/o-que-e-um-algoritmo-propriedades-pseudocodigo-sistemas-de-recomendacao]] — pseudocódigo/fluxograma como etapa antes da linguagem; exemplo do caixa eletrônico
- [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] — pseudocódigo da busca binária no catálogo telefônico
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: fluxograma no Whimsical, descrição narrativa, demo de compras na construção civil
