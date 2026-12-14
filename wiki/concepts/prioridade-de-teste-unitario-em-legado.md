---
type: concept
title: "Prioridade de teste unitário em sistema legado"
aliases: ["lista de prioridades de teste unitário", "por onde começar a testar legado", "classe de fluxo vs classe de negócio"]
date_created: 2026-12-14
date_updated: 2026-12-14
source_count: 1
tags: [testes, teste-unitario, sistema-legado, priorizacao-de-testes]
skill: tech-mentor-testing
status: draft
---

# Prioridade de teste unitário em sistema legado

Ordem para começar a escrever teste unitário num sistema sem nenhum teste, segundo [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]:

| # | Camada | Por que nessa posição |
|---|---|---|
| 1 | **Classes de regra de negócio** (`business`, `domain`) | Mudam muito e são simples: método de uma linha é o melhor lugar para aprender a testar |
| 2 | **Classes de fluxo de negócio** (handlers, services) | Mudam muito, mas exigem mocks e entender [[wiki/concepts/dependency-injection]] |
| 3 | **Infraestrutura** (repositórios, clientes de API, filas, utilitários, [[wiki/concepts/middleware]]) | Mudam pouco depois de estáveis e exigem conhecer o componente de terceiros |
| 4 | **O resto** ([[wiki/concepts/controller]], configuração, DTO/view model, views e JS fora de SPA) | Chatos de testar e de baixo retorno |

As camadas 1 e 2 são "o mínimo para sobreviver dentro de um sistema legado"; da 3 em diante, tudo é opcional.

## Classe de fluxo vs. classe de negócio

- **Classe de fluxo:** agrega outras classes, chama métodos em sequência, usa o resultado de um para decidir (`if`, loop) e compõe um resultado de negócio. Ex.: cancelar reserva = buscar no repositório, checar nulo, decidir reembolso, cancelar, consultar cliente, mandar e-mail.
- **Classe de negócio:** guarda a regra. Ex.: `Promocao.EhValida` = validade ≥ hoje AND desconto > 0.
- **Regra de fluxo vs. regra de negócio:** "o repositório retornou nulo" é fluxo (o registro existe?); `valorReembolso > 0` pode ser regra de negócio, mesmo sendo um `if` simples.

## O erro comum: começar pelo fluxo

Num domínio anêmico ([[wiki/concepts/modelo-de-dominio-anemico]]) as regras moram em métodos privados das classes de fluxo, então é lá que o código e as alterações se concentram, e é lá que o dev quer testar primeiro. Só que testar fluxo pede mais habilidade de teste ([[wiki/concepts/hard-to-test-code]], [[wiki/concepts/acoplamento-que-impede-teste-unitario]]) e mocks ([[wiki/concepts/test-doubles]]). Sem essa base, o resultado é "um monte de teste que não testa nada" ou desistir.

## Por que a regra simples ensina

Mesmo um método de uma linha cobre conceitos que o iniciante ainda não tem ([[wiki/concepts/testes-como-aprendizado]]):

- caminho feliz e infeliz de cada booleano ([[wiki/concepts/caminho-feliz]]);
- combinação de condições: AND com duas condições dá um caso válido e três inválidos; OR muda a combinação;
- datas: usar `DateTime.Today` no teste ou injetar uma abstração de relógio;
- exceções e mensagens de validação: try/catch ou recurso do framework, quantas mensagens verificar.

A metáfora do autor é uma escada: quem pula do chão para o quinto degrau "vai bater a cara na escada".

## Contraponto: priorizar por risco

**[skill: tech-mentor-testing]** As estratégias de legado da skill partem de **risco**, não de aprendizado: *characterization tests* (golden master, Michael Feathers) antes de mudar qualquer coisa, teste para cada bug novo, caminhos críticos primeiro e *hotspots* (o código que mais muda e mais quebra, via `git log`). A lista acima não fala de characterization tests. As duas convergem em "código que muda muito primeiro". Na prática: a lista do André serve para **ganhar habilidade** de teste; o caminho por risco serve para **proteger** um fluxo que você precisa alterar agora.

## Key sources

- [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]: origem da lista de prioridades, com exemplos em C#/.NET.
