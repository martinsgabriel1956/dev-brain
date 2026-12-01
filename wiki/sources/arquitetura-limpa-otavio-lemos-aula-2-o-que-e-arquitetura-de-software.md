---
type: source
title: "O que é Arquitetura de Software? (curso de Otávio Lemos, aula 2)"
aliases: ["Aula 2 - O que é Arquitetura de Software?", "arquitetura e design são a mesma coisa", "arquitetura vs design otávio lemos"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [clean-architecture, arquitetura-de-software, design-de-software, estilo-arquitetural, cliente-servidor, microsservicos, uncle-bob, curso]
skill: tech-mentor-backend
status: draft
source_file: "/home/gabriel-martins/Documentos/dev-brain/raw/arquitetura-limpa-otavio-lemos-aula-2-o-que-e-arquitetura-de-software.md"
source_url: ""
author: "Otávio Lemos"
date_published: ""
date_ingested: 2026-12-01
---

# O que é Arquitetura de Software? (curso de Otávio Lemos, aula 2)

## TL;DR

Terceira aula (cerca de 4 minutos) do curso de Arquitetura Limpa de [[wiki/entities/otavio-lemos]]. O termo "arquitetura de software" aparece em três níveis: (1) estilos ou padrões arquiteturais, a visão de "zoom out" (duas camadas, [[wiki/concepts/arquitetura-cliente-servidor|cliente-servidor]], [[wiki/concepts/microsservicos]]), que o autor prefere *não* chamar de arquitetura; (2) o propósito para o qual o sistema é desenvolvido; (3) pacotes, classes e como se relacionam, o que costuma se chamar de design ou projeto. A conclusão é a do capítulo 1 de *Clean Architecture* ([[wiki/entities/uncle-bob]]): **arquitetura e design são uma e a mesma coisa**. Como na planta de uma casa, que mostra os cômodos e também cada tomada e cada lâmpada, os detalhes de baixo nível e as estruturas de alto nível formam um tecido contínuo de decisões.

## Key Claims

**Claim:** "Arquitetura de software" é usado em vários contextos. No mais alto nível, designa estilos ou padrões arquiteturais: os componentes maiores e como se separam (duas camadas, cliente-servidor com separação física entre os tiers, microsserviços). O autor prefere chamar isso de "estilos ou padrões arquiteturais", não de arquitetura em si.
**Evidence:** "É como se fosse um zoom out mesmo do sistema, no qual você só vê as coisas de mais alto nível."
**Confidence:** alta como posição do autor; a escolha de nome é dele, não de Martin.

**Claim:** Num segundo nível, arquitetura seria o propósito para o qual o sistema é desenvolvido; no último, os pacotes, classes e modelos e como se relacionam, ou seja, o design.
**Evidence:** Fala da aula. Inferência: o "propósito" talvez antecipe a *screaming architecture* do livro de Martin (a arquitetura deve deixar claro para que serve o sistema).
**Confidence:** média: o segundo nível é só citado, sem desenvolvimento.

**Claim:** Não há diferença entre arquitetura e design: o uso comum chama de arquitetura o alto nível "divorciado" dos detalhes e de design o baixo nível, mas os dois são a mesma coisa.
**Evidence:** Fala da aula, atribuída a Martin (*Clean Architecture*, cap. 1). `[external]` O capítulo abre com a confusão entre os termos e conclui "There is no difference between them"; o uso comum descrito no livro é "architecture [...] divorced from the lower-level details, whereas design [...] at a lower level" ([O'Reilly, cap. 1](https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/ch1.xhtml); [notas de Rob Richardson](https://rob-richardson.gitbook.io/software-engineering/clean-architecture/part-1/1-design-and-architecture)).
**Confidence:** alta: posição explícita do livro.

**Claim:** A analogia da casa: a planta de um arquiteto mostra onde vai cada cômodo, mas também onde vai cada tomada e cada lâmpada. Os detalhes de baixo nível fazem parte do projeto arquitetural, e no software alto e baixo nível formam "um tecido contínuo que define a forma do sistema", "um contínuo de decisões" do mais alto ao mais baixo nível.
**Evidence:** Fala da aula. A analogia e a imagem do tecido contínuo seguem o mesmo capítulo; a busca confirmou a conclusão do capítulo, não as palavras exatas da analogia.
**Confidence:** média para a correspondência literal com o livro; alta para o argumento.

## Precisões e tensões com a wiki

1. **Estilo arquitetural fora de "arquitetura".** O autor separa estilos (cliente-servidor, microsserviços) da arquitetura em si. A wiki em geral usa "arquitetura" justamente para essas escolhas de alto nível ([[wiki/concepts/arquitetura-de-software]], [[wiki/concepts/microsservicos]]). Não é contradição de fato, é escolha de vocabulário; ela importa ao ler as próximas aulas.
2. **Contra a separação em dimensões.** [[wiki/concepts/dimensoes-de-decisao-arquitetural]] (Kiper Academy) separa decisões estruturais de decisões de design de código, e [[wiki/concepts/high-level-design]] / [[wiki/concepts/low-level-design]] separam HLD e LLD em entrevistas. Martin não nega os níveis; nega que haja uma linha entre eles. As duas visões convivem: níveis como lente, contínuo como realidade.
3. **"Não há confusão entre design e arquitetura".** A legenda diz "confusão"; pelo contexto e pelo livro, o objetivo é mostrar que não há *diferença*. Mantido literal no raw.

## Entities

- [[wiki/entities/otavio-lemos]]: autor e professor do curso
- [[wiki/entities/uncle-bob]]: autor de *Clean Architecture*, cap. 1

## Concepts

- [[wiki/concepts/arquitetura-de-software]]: definição pelo contínuo de decisões
- [[wiki/concepts/clean-architecture]]: o livro que fundamenta o curso
- [[wiki/concepts/arquitetura-cliente-servidor]]: exemplo de estilo arquitetural
- [[wiki/concepts/microsservicos]]: exemplo de estilo arquitetural
- [[wiki/concepts/dimensoes-de-decisao-arquitetural]]: visão que separa estrutura e design de código
- [[wiki/concepts/high-level-design]] e [[wiki/concepts/low-level-design]]: a divisão HLD/LLD que Martin dissolve

## Open Questions

- A analogia da casa (tomadas, lâmpadas) e "tecido contínuo" não foram conferidas palavra por palavra no cap. 1.
- Trechos ambíguos (ver o log): "architecture, architecture geral, como se fala de architecture" (provavelmente "two-tier architecture"), "de preços das coisas dessa maneira encaixe", "Muito dele é muito simples" (talvez "o argumento dele").
- A próxima aula trata do objetivo da arquitetura (no livro, minimizar os recursos humanos necessários para construir e manter o sistema).

## Raw quotes

- "É como se fosse um zoom out mesmo do sistema"
- "não há diferença entre projeto ou design de software e arquitetura de software. É tudo a mesma coisa."
- "Eles formam um tecido contínuo que define a forma do sistema."
- "na verdade há um contínuo de decisões que vai do mais alto nível por mais baixo nível"

## Key Sources

- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-3-objetivo-da-arquitetura-limpa]] — aula seguinte do curso: o objetivo da arquitetura
