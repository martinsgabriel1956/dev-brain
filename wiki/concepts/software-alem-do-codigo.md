---
type: concept
title: "Software Além do Código"
aliases: ["o que é um software", "software é mais que código", "produto além do técnico", "não clonaram a Adobe"]
date_created: 2026-12-09
date_updated: 2026-12-09
source_count: 1
tags: [produto, software, suporte, marca, processos, venda-enterprise, carreira]
skill: tech-mentor-leadership
status: draft
---

# Software Além do Código

Um software não é só código-fonte, binário ou funcionalidade. É o sistema em volta. Copiar a funcionalidade (por [[wiki/concepts/engenharia-reversa]], por [[wiki/concepts/vibe-coding]] ou à mão) não copia o produto ([[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]]).

## O que compõe um software

A lista da fonte, montada a partir da pergunta "o programa é o binário? o código-fonte? o Git?":

| Peça | Por que faz parte |
|---|---|
| Código-fonte e controle de versão | O que a área técnica costuma achar que é tudo |
| Documentação | Como o software é entendido e usado |
| Binário / executável | Pode existir ou não |
| Desenvolvedores | Se todo mundo que fazia o Windows ou o Linux sumisse, seria o mesmo software? Ver [[wiki/concepts/teoria-do-programa-naur]] |
| Processos | [[wiki/concepts/ci-cd]], como funcionam as issues, regras de merge, como levantar requisito, priorização. Mudar a cultura de processos muda o software |
| Infraestrutura | Onde roda, onde os devs trabalham, como o software chega ao cliente (hoje web; antes CD e e-mail) |
| Suporte e atendimento | Sem suporte, para quem o usuário pergunta? No software maduro, isso é estruturado |
| Marca | "Linux", "Windows", "Adobe" lembram alguma coisa. Tudo igual com outro nome muda o produto ([[wiki/concepts/branding]]) |

## Quanto maior o produto, mais pesa o resto

O dev tende a se autovalorizar e a julgar pelo código: "a funcionalidade é a mesma, então é igual, vou bater". Quanto maior o produto e a empresa, mais relevantes ficam as outras peças. A fonte não diz que o técnico é irrelevante ("é o principal diferencial que hoje a gente oferece"), só que o resto pesa tanto quanto.

Duas consequências práticas:

- **Produto melhor que não vende:** ou o técnico pesa menos do que você acha, ou você não sabe comunicar, ou o concorrente tem algo que você não tem. Ver [[wiki/concepts/output-vs-outcome]].
- **Vazamento de código não mata a empresa:** várias tiveram a base inteira vazada e seguiram, no máximo com uma crise. Se o código fosse o produto, o vazamento seria fatal.

O lado da venda (SLA, gerente de contas, continuidade por 5 a 10 anos) está em [[wiki/concepts/venda-corporativa-b2b]].

## Open source e a camada de produto

Pessoas comuns usam apps pagos mesmo havendo alternativa aberta, porque falta a ela algo "principalmente a nível de produto". `[skill: tech-mentor-leadership]` O framework build × buy × open source diz o mesmo pelo lado do custo: open source é "grátis em licença, mas não em operação" (setup, operação, upgrades). Ver [[wiki/concepts/contribuir-open-source]].

## Onde o argumento é mais fraco

Inferência minha: em infraestrutura e ferramentas de dev, o open source muitas vezes é o padrão (Linux em servidores, Git), porque o comprador é técnico e o suporte vem de comunidade ou de empresas que vendem suporte em cima do código aberto. O argumento vale mais para software de usuário final e venda corporativa.

## Relacionado

- [[wiki/concepts/modelo-vs-produto-de-ia]] — a mesma separação entre núcleo técnico e camada de produto, aplicada a LLMs
- [[wiki/concepts/sustentacao-de-software-como-receita-recorrente]] — suporte e manutenção como o que se vende depois da entrega
- [[wiki/entities/artcraft]] e [[wiki/entities/adobe]] — o caso da fonte

## Key Sources

- [[wiki/sources/nao-clonaram-a-adobe-artcraft-software-alem-do-codigo]] — a lista e a tese "não clonaram a Adobe"
