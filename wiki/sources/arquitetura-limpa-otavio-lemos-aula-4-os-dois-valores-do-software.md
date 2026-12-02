---
type: source
title: "Os Dois Valores do Software (curso de Otávio Lemos, aula 4)"
aliases: ["Aula 4 - Os dois valores do software", "comportamento e estrutura", "a tale of two values", "lutar pela arquitetura"]
date_created: 2026-12-01
date_updated: 2026-12-02
source_count: 0
tags: [clean-architecture, arquitetura-de-software, comportamento, estrutura, custo-de-mudanca, stakeholders, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-4-os-dois-valores-do-software.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-01
---

# Os Dois Valores do Software (curso de Otávio Lemos, aula 4)

## TL;DR

Quinta aula (cerca de 7 minutos) do curso de Arquitetura Limpa de [[wiki/entities/otavio-lemos]], seguindo o capítulo 2 de *Clean Architecture* ([[wiki/entities/uncle-bob]], "A Tale of Two Values"). Todo software entrega [[wiki/concepts/dois-valores-do-software|dois valores]]: **comportamento** (as funcionalidades que os stakeholders pedem) e **estrutura** (a arquitetura, que mantém o software "soft", maleável). O custo de uma mudança deveria ser proporcional ao seu **escopo**, não ao seu **formato**; quando a estrutura é ruim, cada pedido do mesmo tamanho vira uma peça de quebra-cabeça mais difícil de encaixar. O exercício dos extremos mostra que a estrutura vale mais: um sistema que funciona mas não muda perde valor, um que não funciona mas muda fácil pode ganhar a funcionalidade. Executivos não enxergam isso, e convencê-los é parte do trabalho: o desenvolvedor também é stakeholder e precisa lutar pela arquitetura.

## Key Claims

**Claim:** O software tem dois valores: comportamento (funcionalidade) e estrutura (arquitetura). Muitos programadores acham que o trabalho deles é só implementar requisitos e corrigir bugs; "isso é um grande engano".
**Evidence:** Fala da aula. `[external]` O cap. 2 abre com "behavior and structure" como os dois valores que todo sistema entrega aos stakeholders ([O'Reilly, cap. 2](https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/ch2.xhtml); [notas de Rob Richardson](https://rob-richardson.gitbook.io/software-engineering/clean-architecture/part-1/2-a-tale-of-two-values)).
**Confidence:** alta.

**Claim:** Software se chama assim porque é "soft", maleável. Se a estrutura for ruim, "ele não vai ser software, ele vai ser hardware".
**Evidence:** Fala da aula, mesmo argumento do livro.
**Confidence:** alta como argumento; a etimologia é a retórica do livro, não história do termo.

**Claim:** O custo de uma alteração deveria ser proporcional ao escopo dela, não ao formato. O que faz o custo crescer com o tempo é o descompasso entre escopo e formato: para o stakeholder, os pedidos têm sempre o mesmo tamanho; para o desenvolvedor de um sistema mal estruturado, são peças de quebra-cabeça cada vez mais difíceis de encaixar.
**Evidence:** Fala da aula. O resumo do livro na busca registra a metáfora da forma (encaixar "pregos quadrados em buracos redondos"), não a frase exata sobre escopo e formato.
**Confidence:** alta para o argumento; média para a correspondência literal.

**Claim:** Exercício dos extremos: um sistema com 100% do comportamento e estrutura zero (impossível de mudar) contra um com comportamento zero e estrutura totalmente maleável. O segundo vale mais, porque pode receber a funcionalidade certa; o primeiro perde valor quando os requisitos mudam. Logo, o maior valor é a estrutura.
**Evidence:** "Ah, mas não tem sistema impossível de mudar. Mas tem sistema que é praticamente impossível mudar", e para esse a solução é "quase jogar fora mesmo".
**Confidence:** média: é um argumento por extremos, que não diz como pesar os dois valores no meio do caminho.

**Claim:** Executivos e gerentes enxergam o comportamento, não a estrutura. Convencê-los de que a arquitetura importa é parte do que o desenvolvedor foi contratado para fazer; "sempre vai ser uma luta", e o desenvolvedor, como stakeholder, não pode ser vencido.
**Evidence:** Fala da aula, que segue a seção "Fight for the Architecture" do cap. 2 (título confirmado pela busca, texto não).
**Confidence:** média: posição normativa. A wiki tem o lado complementar: argumentar em termos de negócio ([[wiki/concepts/dev-e-negocio]]).

## Precisões e tensões com a wiki

1. **A matriz de Eisenhower ficou de fora.** O cap. 2 de Martin usa a [[wiki/concepts/matriz-de-eisenhower]]: o comportamento é urgente mas nem sempre importante; a arquitetura é importante mas raramente urgente. A aula pula essa seção, que é justamente o argumento para negociar prioridade com a gestão.
2. **Escopo × formato e os sintomas da aula 1.** O descompasso entre escopo e formato é a rigidez de [[wiki/concepts/sintomas-de-design-podre]] vista do lado do stakeholder: o pedido é pequeno, a cascata é grande.
3. **"Lutar" vs. traduzir.** A aula fala em lutar contra a gestão. [[wiki/concepts/dev-e-negocio]] e [[wiki/concepts/visao-de-negocio-do-desenvolvedor]] propõem falar a língua do negócio (custo, prazo, risco), o que o estudo de caso da aula 3 já faz com números ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]]).

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 2

## Concepts

- [[wiki/concepts/dois-valores-do-software]]: comportamento e estrutura (criado neste ingest)
- [[wiki/concepts/arquitetura-de-software]]: estrutura como o valor maior
- [[wiki/concepts/clean-architecture]]: o livro que fundamenta o curso
- [[wiki/concepts/sintomas-de-design-podre]]: rigidez como descompasso entre escopo e formato
- [[wiki/concepts/matriz-de-eisenhower]]: usada no capítulo, omitida na aula
- [[wiki/concepts/dev-e-negocio]]: convencer a gestão em termos de negócio

## Open Questions

- A frase de Martin sobre escopo e formato ("proportional only to the scope of the change, and not to the shape") não foi confirmada literalmente.
- Trechos ambíguos (ver o log): "que só tem um planeta", "ele vai ser dia... alterado" (talvez "difícil de ser alterado"), "Da para executivos e dos gerentes", "as features, certo?" (talvez faltou "mudam").

## Raw quotes

- "se a estrutura do sistema for ruim, ele não vai ser software, ele vai ser hardware"
- "o custo dessa alteração tem que ser proporcional somente ao [escopo] dessa funcionalidade, e não o formato dessa funcionalidade"
- "é como se tivesse uma cadeia de peças de quebra-cabeça cada vez mais complexas de encaixar"
- "nós, como desenvolvedores, temos que lutar pela arquitetura"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]] — aula seguinte do curso: breve história da computação
