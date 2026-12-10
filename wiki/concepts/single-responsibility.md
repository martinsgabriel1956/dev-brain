---
type: concept
title: "Single Responsibility Principle"
aliases: ["SRP", "princípio da responsabilidade única", "single responsibility"]
date_created: 2026-04-25
date_updated: 2026-12-10
source_count: 6
tags: [single-responsibility, solid, software-design, clean-code]
skill: tech-mentor-backend
status: stub
---

# Single Responsibility Principle (SRP)

Uma unidade de código (função, classe, módulo) deve ter **uma única razão para mudar**.

Robert C. Martin: "A class should have only one reason to change." — ou seja, apenas um stakeholder/ator deveria poder exigir mudança naquela unidade.

## Na prática

Uma função que busca, valida, transforma e envia dados tem quatro razões para mudar: mudança no banco, mudança na regra de negócio, mudança no formato de saída, mudança na API destino. Viola SRP.

```typescript
// viola SRP — 4 razões para mudar
function processarPedido(id: string) { /* busca + valida + transforma + envia */ }

// respeita SRP — cada função muda por uma razão
function buscarPedido(id: string) { /* muda quando o banco muda */ }
function validarPedido(pedido: Pedido) { /* muda quando a regra de negócio muda */ }
function transformarPedido(pedido: Pedido) { /* muda quando o formato muda */ }
function enviarPedido(payload: PedidoPayload) { /* muda quando a API muda */ }
```

## SRP não é "fazer apenas uma coisa"

Uma função pode orquestrar múltiplas operações e ainda ter responsabilidade única — se a razão de existir dela for apenas a orquestração. O critério é o ator que causa a mudança, não o número de linhas.

## Relações

- [[acoplamento]] — SRP é a diretriz que leva a baixo acoplamento entre responsabilidades
- [[coesao]] — SRP é a diretriz que leva a alta coesão dentro de uma unidade
- [[abstracao]] — separar responsabilidades cria as fronteiras naturais para abstrações

## SRP em Nível de Arquivo, para um Agente

[[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] aplica o mesmo critério ("uma razão para mudar") um nível acima da função — ao arquivo inteiro — sob a ótica de quem lê por tool call em vez de sequencialmente: um arquivo de 1000 linhas com um assunto só é uma leitura completa e aproveitável; o mesmo assunto picado em vários arquivos multiplica saltos (cada um uma chance de o agente perder o fio); e um arquivo de 1000 linhas com múltiplos assuntos desperdiça a maior parte da leitura em conteúdo irrelevante à tarefa. Ver [[wiki/concepts/codebase-legibilidade-ia]] para o teto prático de linhas por arquivo ligado ao limite de leitura por tool call.

## Na aula 11 de Otávio Lemos

O panorama do [[wiki/concepts/solid]] em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]] junta as duas leituras: abre com "uma única responsabilidade" e fecha com "responda a apenas uma das equipes", pela [[wiki/concepts/lei-de-conway]]. Esta página e [[wiki/concepts/single-responsibility-principle]] cobrem o mesmo princípio e são candidatas a fusão.

## A forma final: um ator (aula 12 de Otávio Lemos)

[[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]] confirma a seção "SRP não é fazer apenas uma coisa": "fazer uma coisa" é regra de função, e o SRP é "responsável por um, e somente um, ator". O exemplo é `Employee` com CFO, COO e CTO; ver [[wiki/concepts/single-responsibility-principle]] e [[wiki/concepts/duplicacao-acidental]].

## Key sources

- [[wiki/sources/acoplamento-abstracao-estado]]
- [[wiki/sources/design-pattern-adapter]] — classe que gera PDF via `new DomPdf()` direto tem duas razões para mudar (regra de negócio e API da lib externa); resolvido extraindo o [[wiki/concepts/adapter-pattern|Adapter]]
- [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] — SRP aplicado a nível de arquivo, sob a ótica de leitura por tool call em vez de leitura sequencial humana
- [[wiki/sources/principios-solid-ilustrados]] — analogia da máquina de lavar e dica de nomear a função com tudo que ela faz para achar o limite da responsabilidade
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-11-solid]]: aula 11: SRP no panorama do SOLID; duplicidade com single-responsibility-principle
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: SRP como um ator; confirma a distinção com 'fazer uma coisa'
