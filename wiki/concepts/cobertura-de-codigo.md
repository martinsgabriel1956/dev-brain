---
type: concept
title: "Cobertura de código (code coverage)"
aliases: ["code coverage", "cobertura de testes", "test coverage", "statements branches functions lines", "coverage report"]
date_created: 2026-12-03
date_updated: 2026-12-14
source_count: 2
tags: [testes, cobertura, code-coverage, istanbul, nyc, c8, metricas, qualidade]
skill: tech-mentor-testing
status: stub
---

# Cobertura de código

Medida de quanto do código de produção a suíte de testes executa. A ferramenta instrumenta o código, roda os testes e conta o que passou por onde. Em [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: "verificar quanto do teu código está coberto por teste".

## As quatro métricas

O relatório do [[wiki/entities/istanbul|Istanbul]] (e de seus sucessores nyc e c8) traz quatro porcentagens:

- **Statements:** instruções executadas.
- **Branches:** caminhos de decisão percorridos (cada lado de um `if`, `while`, `for`, `switch`, `?:`, `&&`/`||`).
- **Functions:** funções chamadas ao menos uma vez.
- **Lines:** linhas executadas.

O relatório HTML mostra, linha a linha, quantas vezes cada trecho rodou e pinta de vermelho/amarelo o que não foi coberto. No JavaScript Ninja, a cobertura do `sum` vai de 36% (só o teste "é uma função") a 100% conforme os testes voltam, um a um.

## O que a cobertura não diz

A aula e a skill concordam: cobertura alta não prova teste bom. Um teste sem asserção "não vai testar nada" e ainda assim cobre a linha. A skill (`references/test-strategy-risk-architecture.md`, §10) lista o que a cobertura não detecta: asserção ausente, combinação de condições não testada, entrada irrealista. Também não detecta caso de borda que nenhum teste tentou: o `sum` da aula tem 100% e ainda rejeita `sum(0, 5)` (ver [[wiki/sources/javascript-ninja-red-green-blue]]).

Uso correto, segundo a skill: piso mínimo (não deixar cair abaixo de um valor), detector de código *não* testado e de código morto. Não é meta. Para medir a qualidade das asserções, [[wiki/concepts/teste-de-mutacao]]. Em pipeline, cobertura e mutação aparecem juntas como gate em [[wiki/concepts/harness-de-qualidade]].

## A métrica depende da ferramenta

Mesmo código, mesmo teste (só "é uma função"), conferido em 2026-12-03 no Node 22: nyc deu 12,5% statements / 0% branches / 0% functions / 16,7% lines; c8 deu 22,2% / 100% / 0% / 22,2%. O c8 usa a cobertura nativa do V8, que só registra branch dentro de função executada; sem nenhuma chamada, não há branch "perdido". Porcentagens só se comparam dentro da mesma ferramenta e configuração.

## Ferramentas em JavaScript hoje

Istanbul (CLI `istanbul cover`) está descontinuado e aponta para o **nyc**. Alternativas: **c8** (V8), `node --test --experimental-test-coverage` (embutido, ver `node:test` na skill) e a cobertura dos runners Vitest e Jest `[external]`.

## Meta de 100%: "relatório para chefe ver"

André Casciotti rejeita perseguir 100% de cobertura: tem código que não dá para testar (`Program.cs`) e já se ignora; controllers podem ir junto. O critério é utilidade e retorno do teste. [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]

## Key sources

- [[wiki/sources/javascript-ninja-documentacao-do-mocha-e-code-coverage]]: JavaScript Ninja, semana 33, vídeo 06: Istanbul com `_mocha`, as quatro métricas, cobertura subindo teste a teste e o aviso de que cobertura não garante nada

## Key sources (adição 2026-12-14)

- [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]: contra meta de cobertura; ignorar controllers
