---
type: concept
title: "Verificação de estado vs. verificação de comportamento"
aliases: ["state verification", "behavior verification", "verificação de estado", "verificação de comportamento", "mocks aren't stubs"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [testes, test-doubles, mock, stub, spy, tdd]
skill: tech-mentor-testing
status: stub
---

# Verificação de estado vs. verificação de comportamento

Distinção central de "Mocks Aren't Stubs", de [[wiki/entities/martin-fowler]]:

| | Estado | Comportamento |
|---|---|---|
| O que o teste confere | o resultado: estado do SUT e dos colaboradores depois do exercício | as chamadas que o SUT fez nos colaboradores |
| Quando se define | asserção no fim | expectativas antes do exercício |
| Dublês típicos | dummy, fake, stub (e spy, consultado depois) | mock |
| Exemplo | stub de `MailService` acumula mensagens; o teste confere que há uma | mock de `MailService` espera `send` exatamente uma vez |

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]], [[wiki/entities/otavio-lemos]] resume: o mock é o único dublê que verifica comportamento. A fronteira é borrada pelo spy: ele grava as chamadas, então o teste pode verificar interação depois do exercício, sem expectativa prévia. Na taxonomia de [[wiki/entities/gerard-meszaros]], spy e mock ficam do mesmo lado, o da saída indireta ([[wiki/concepts/test-doubles]]).

Verificar comportamento acopla o teste à implementação (quais métodos, quantas vezes); é o risco que [[wiki/concepts/unit-test-solitario-vs-sociavel]] e [[wiki/concepts/tdd]] discutem como escola mockista.

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste]]: exemplo do armazém e do `MailService`, mock como único dublê de comportamento
