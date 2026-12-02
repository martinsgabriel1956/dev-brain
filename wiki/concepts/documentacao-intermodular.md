---
type: concept
title: "Documentação Intermodular (Ousterhout)"
aliases: ["cross-module documentation", "comentário entre módulos", "decisões de design intermodulares", "designNotes", "cross-module comment"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 1
tags: [comentarios, documentacao, design, ousterhout, modularizacao]
skill: tech-mentor-backend
status: stub
---

# Documentação Intermodular

## TL;DR

Quarta categoria de comentário em *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout]], cap. 13): a que descreve uma decisão de design que afeta vários módulos, como um protocolo de rede que muda o remetente e o destinatário. Essas decisões são "complexas e sutis" e causam muitos bugs. O problema não é o que escrever, é **onde**: num lugar que os desenvolvedores achem naturalmente. Fonte: [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] (13.1 e 13.7).

## Duas saídas

1. **Um ponto central óbvio.** Quando todo mundo que mexe no tema passa por um lugar, a documentação vai lá. No RAMCloud, criar um valor de `Status` exige mudar vários arquivos (mensagens, símbolos, exceções em C++ e nos *bindings* Java). O fim da declaração do `enum Status` tem uma lista numerada dos sete lugares a atualizar, no ponto onde o novo valor será escrito.
2. **Um arquivo `designNotes`.** Quando não há ponto central (o exemplo é a neutralização de servidores zumbis no RAMCloud, código espalhado por vários módulos), o autor tem testado um arquivo único com uma seção por tema. Cada trecho de código ligado ao tema leva um comentário curto: `// Veja "Zombies" no designNotes.`

## Trade-offs

| Opção | Ganho | Custo |
|---|---|---|
| Duplicar a explicação em cada módulo | Fica perto do código | Desajeitado e difícil de manter atualizado |
| Pôr num só dos módulos | Uma cópia | Ninguém sabe onde procurar |
| `designNotes` + referências | Uma cópia, fácil de achar | Longe do código; mais difícil de manter atualizada |

A última linha é avaliação do próprio autor. O que pesa a favor: o comentário de referência no código diz onde está a explicação.

## Relação com outros conceitos

- [[wiki/concepts/ocultamento-de-informacao]]: uma decisão que precisa de documentação intermodular é, por definição, conhecimento que não ficou escondido num módulo só. O ideal do autor é que "toda decisão de design importante seria encapsulada dentro de uma única classe"; a documentação intermodular é o que sobra quando isso não dá.
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]: a categoria mais rara das quatro (13.1), ao lado de interface, membro de estrutura e implementação.
- [[wiki/concepts/adr-architecture-decision-record]]: outro jeito de registrar decisões fora de um módulo. O ADR registra a decisão datada e o contexto; o `designNotes` descreve como o sistema trata um tema hoje. Comparação da wiki, não do livro.
- [[wiki/concepts/living-documentation]]: o defeito do `designNotes` (afastar-se do código) é o que a documentação viva tenta evitar.
- [[wiki/concepts/refatoracao]]: o resumo do livro completo cita o `designNotes` entre as regras de manutenção do cap. 16; o texto está na 13.7.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.1 (categoria "entre módulos") e 13.7 (`enum Status`, `designNotes`, zumbis)
