---
type: concept
title: "Camada Diferente, Abstração Diferente"
aliases: ["different layer, different abstraction", "camadas diferentes, abstrações diferentes", "abstrações semelhantes em camadas adjacentes"]
date_created: 2026-11-27
date_updated: 2026-12-03
source_count: 5
tags: [design, ousterhout, camadas, abstracao, modulo-profundo, pass-through]
skill: tech-mentor-backend
status: draft
---

# Camada Diferente, Abstração Diferente

## TL;DR

Regra de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*, cap. 7): em um sistema bem projetado, cada camada fornece uma abstração diferente das vizinhas. Seguindo uma operação pelas chamadas, a abstração deve mudar a cada método. Camadas adjacentes com abstrações parecidas indicam decomposição ruim ([[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]).

## Exemplos de camadas bem separadas

| Sistema | Camada de cima | Meio | Camada de baixo |
|---|---|---|---|
| Sistema de arquivos | arquivo: bytes de tamanho variável, leitura e escrita de intervalos | cache em memória de blocos de tamanho fixo | drivers movendo blocos entre disco e memória |
| TCP | fluxo de bytes confiável | — | pacotes de tamanho limitado, melhor esforço |

## Como o problema aparece

- **[[wiki/concepts/metodo-de-repasse]]**: método que só chama outro de assinatura igual (`TextDocument.insertString` → `TextArea.insertString`).
- **[[wiki/concepts/decorator-pattern|Decorator]] em excesso**: mesma API embrulhada para pouca função nova; vira [[wiki/concepts/classite]].
- **Variável de passagem**: argumento que desce por métodos que não o usam. Saída: [[wiki/concepts/objeto-de-contexto]].
- **Interface igual à implementação**: classe de texto que guarda linhas e expõe `getLine`/`putLine`. Os chamadores passam a dividir e juntar linhas. Com `insert`/`delete` sobre posições arbitrárias, a diferença entre API e armazenamento é a função da classe ([[wiki/concepts/modulo-profundo]]).

## Quando a mesma assinatura é aceitável

Quando cada método agrega função. O *dispatcher* escolhe qual método executa (servidor Web roteando por URL). Várias implementações da mesma interface (drivers de disco) reduzem a [[wiki/concepts/carga-cognitiva]] e costumam ficar na mesma camada, sem chamar umas às outras.

## Por que importa

O cap. 7.6 liga a regra ao custo-benefício geral: todo elemento de design (classe, método, argumento) é algo a mais para aprender e só vale se eliminar mais complexidade do que traz. Uma camada com a mesma abstração da vizinha adiciona a infraestrutura sem o ganho.

## Relação com outros conceitos

- [[wiki/concepts/architecture-sinkhole]]: o mesmo sintoma na escala de camadas de aplicação (controller → service → repository só repassando). Ligação feita pela wiki, não pelo livro.
- [[wiki/concepts/abstracao]]: cada camada deve esconder algo da de cima; se a de cima vê a mesma coisa, não há abstração nova.
- [[wiki/concepts/modulo-de-proposito-geral]]: os drivers de disco aparecem nos dois capítulos, como especialização empurrada para baixo (cap. 6) e como implementações múltiplas aceitáveis (cap. 7).
- [[wiki/concepts/red-flags-de-design]]: o catálogo do livro só tem *Pass-Through Method* para este capítulo.

## A mesma classe de texto no cap. 8

A 7.4 diz que a API por linhas é rasa porque repete a implementação. A 8.1 ([[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]]) olha o mesmo caso por quem paga: com a API por linhas, a UI divide e junta linhas; com a API por caracteres, a classe absorve esse trabalho. Ver [[wiki/concepts/puxar-complexidade-para-baixo]].

## A classe de texto no cap. 11 (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] compara a interface por linhas com a por caracteres e a por intervalos, e aplica o exercício também à implementação (lista de linhas, blocos fixos, *gap buffer*). Interface e implementação são escolhidas separadamente e com critérios diferentes, o que reforça a 7.4: a API não precisa espelhar o armazenamento. Atenção ao rótulo: "orientada a caracteres" no cap. 11 é um caractere por vez, não a API da 7.4.

## Camadas iguais também custam desempenho (cap. 20)

A 20.4 de [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] cita o cap. 7: os três métodos do caminho de alocação do `Buffer` do RAMCloud tinham assinaturas idênticas e davam essencialmente a mesma abstração, um sinal de alerta. "As camadas extras tornam o código mais lento e mais complicado": cada chamada consome tempo e, numa delas, o resultado precisava ser testado por quem chamava, outro caso especial. Ver [[wiki/concepts/metodo-de-repasse]] e [[wiki/concepts/projetar-em-torno-do-caminho-critico]].

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]]: texto do cap. 7, com exemplos, Figuras 7.1 e 7.2 e conclusão
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: resumo do cap. 7 (camadas adjacentes semelhantes como red flag)
- [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] — 8.1: a classe de texto por caracteres como complexidade puxada para baixo
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — interface e implementação da classe de texto escolhidas separadamente; mudança de rótulo de "orientada a caracteres"
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — 20.4: três métodos de mesma assinatura no `Buffer`, sinal de alerta e custo de desempenho
