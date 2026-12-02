---
type: source
title: "Dublês de Teste (curso de Otávio Lemos, aula 8, extra)"
aliases: ["Aula 8 - Dublês de Teste (extra)", "mocks aren't stubs em português", "dummy fake stub spy mock"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [testes, test-doubles, mock, stub, spy, fake, dummy, verificacao-de-estado, verificacao-de-comportamento, curso, clean-architecture]
skill: tech-mentor-testing
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-8-dubles-de-teste.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-02
---

# Dublês de Teste (curso de Otávio Lemos, aula 8, extra)

## TL;DR

Aula extra do curso de [[wiki/entities/otavio-lemos]], fora do livro de Martin: uma leitura guiada de "Mocks Aren't Stubs", de [[wiki/entities/martin-fowler]]. [[wiki/concepts/test-doubles|Dublês de teste]] são implementações falsas usadas no teste de unidade, como dublês de cinema no lugar dos atores. O exemplo do armazém de whisky (Talisker) aparece duas vezes: primeiro com verificação de estado, depois com um mock que configura expectativas (`hasInventory` e `remove` chamados uma vez com os argumentos certos). A aula repassa os cinco tipos de [[wiki/entities/gerard-meszaros]] (*xUnit Test Patterns*): dummy, fake, stub, spy e mock. Tese: o mock é o único que verifica comportamento; os outros verificam estado ([[wiki/concepts/verificacao-de-estado-vs-comportamento]]).

## Key Claims

**Claim:** Dublês de teste são "implementações falsas, fake, que a gente utiliza para fazer teste de unidade". A taxonomia é de Gerard Meszaros, no *xUnit Test Patterns*, que a aula descreve como um "calhamaço" bom para consulta e difícil de ler inteiro.
**Evidence:** Fala da aula.
**Confidence:** alta.

**Claim:** No exemplo de Fowler, o armazém é mockado porque pode depender de banco de dados ou de configuração complexa que não interessa ao teste do pedido (`Order`). O teste com mock tem fases: dados (pedido de 50 Talisker), expectativas (`hasInventory` uma vez, retornando `true`; depois `remove`), exercício (`fill` com o mock) e verificação. Um segundo teste pede 51 garrafas, `hasInventory` devolve `false`, e o pedido não é preenchido.
**Evidence:** Fala da aula, sobre o código de [[wiki/sources/test-double-martin-fowler|Fowler]] (identificadores reconstruídos de legenda garbled).
**Confidence:** alta para a estrutura; média para nomes exatos ditos em voz alta.

**Claim:** Os cinco tipos: **dummy** é passado e nunca usado, só preenche a lista de parâmetros; **fake** tem implementação real com atalhos inadequados à produção (banco em memória); **stub** dá respostas enlatadas e nada além do programado; **spy** é um stub que grava como foi chamado (serviço de e-mail que conta mensagens); **mock** é pré-programado com expectativas sobre as chamadas.
**Evidence:** Fala da aula, que lê as definições do artigo.
**Confidence:** alta; batem com [[wiki/concepts/test-doubles]].

**Claim:** O mock é o único dublê que verifica comportamento; "O resto dos tipos de [dublê] são simples e verificam mais estados, e não comportamento."
**Evidence:** Exemplo do `MailService`: o stub só acumula mensagens numa lista, e o teste confere que uma foi enviada ("aqui só tem verificação de estado"). Com mock, seria preciso declarar a expectativa de `send` ser chamado uma vez e mockar também o `Warehouse`.
**Confidence:** alta como leitura de Fowler. O spy embaralha a linha: grava chamadas e permite verificar interação depois, sem expectativa prévia (ver tensões).

## Precisões e tensões com a wiki

1. **Spy verifica comportamento?** A aula agrupa o spy com os que verificam estado. Em [[wiki/concepts/test-doubles]] (via Meszaros), spy e mock ficam juntos do lado da **saída indireta**: ambos observam chamadas; a diferença é quando a verificação acontece (depois, no spy; expectativa prévia, no mock).
2. **Fowler vai além da taxonomia.** O artigo opõe as escolas clássica e mockista de TDD; a aula fica só na distinção de verificação. A wiki cobre o risco do "mock mentiroso" em [[wiki/concepts/test-doubles]] e em [[wiki/concepts/unit-test-solitario-vs-sociavel]].
3. **Ligação com o curso.** Dublês funcionam porque o código depende de interfaces (`MailService`, `Warehouse`); é o mesmo mecanismo de inversão de dependência da aula 9 ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]]).

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/martin-fowler]]: "Mocks Aren't Stubs"
- [[wiki/entities/gerard-meszaros]]: *xUnit Test Patterns*, taxonomia dos dublês

## Concepts

- [[wiki/concepts/test-doubles]]: os cinco tipos
- [[wiki/concepts/verificacao-de-estado-vs-comportamento]]: estado (stub) × comportamento (mock) (criado neste ingest)
- [[wiki/concepts/unit-test-solitario-vs-sociavel]]: escolas de isolamento
- [[wiki/concepts/tdd]]

## Open Questions

- Legenda muito garbled (87 correções, muitas de confiança média). "com suplemento de Mockito Java" ficou literal; o exemplo de Fowler usa jMock ([[wiki/entities/jmock]]).

## Raw quotes

- "Os dublês de teste são implementações falsas, fake, que a gente utiliza para fazer teste de unidade."
- "às vezes esse armazém depende de banco de dados, depende de configurações complexas que você não quer se preocupar"
- "O resto dos tipos de [dublê] são simples e verificam mais estados, e não comportamento."

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-9-programacao-orientada-a-objetos]] — aula seguinte do curso: programação orientada a objetos
