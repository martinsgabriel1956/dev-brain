---
type: concept
title: "Métodos Siameses (Conjoined Methods)"
aliases: ["conjoined methods", "métodos siameses", "funções unidas", "conjoined functions"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [design, ousterhout, red-flag, modularizacao, acoplamento]
skill: tech-mentor-backend
status: stub
---

# Métodos Siameses

## TL;DR

Sinal de alerta do cap. 9 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout]]): "Deve ser possível entender cada método de forma independente." Se não dá para entender a implementação de um método sem entender a de outro, os dois foram separados quando deviam estar juntos. Vale também para quaisquer trechos fisicamente separados que só se entendem lado a lado. Fonte: [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]].

## Como aparece

- **Subtarefa extraída sem independência (9.7).** O pai chama o filho, e quem lê precisa ir e voltar entre os dois para entender como funcionam juntos. A extração só vale quando quem lê o filho não precisa saber do pai e quem lê o pai não precisa da implementação do filho.
- **Métodos de uma linha com chamador único (9.6).** Os métodos da `NetworkErrorLogger` eram tão dependentes da chamada que quem lê um alterna para o outro. A correção foi dissolvê-los.
- **Funções pequenas demais (9.8).** Encurtar abaixo de algumas dezenas de linhas tende a gerar "funções unidas", que precisam ser lidas juntas.

## Correção

Juntar de novo, ou procurar outro corte em que cada parte se entenda sozinha. Ver [[wiki/concepts/juntar-ou-separar]].

## Tradução

O original é *Conjoined Methods*. A tradução do usuário usa "Métodos Siameses" na 9.7 e "funções unidas" na 9.8; a N.T. da 9.7 justifica a metáfora pela dependência extrema entre as partes. A N.T. da 9.8 aproxima de "acoplamento" ([[wiki/concepts/acoplamento]]). A diferença: acoplamento mede o quanto uma mudança se propaga; métodos siameses é sobre não conseguir **ler** um sem o outro. Os dois costumam andar juntos, mas o sinal de Ousterhout é de compreensão. Leitura da wiki.

## Relação com outros conceitos

- [[wiki/concepts/red-flags-de-design]]: um dos 14 sinais do apêndice do livro, sem equivalente no catálogo de Fowler.
- [[wiki/concepts/modulo-profundo]]: métodos siameses costumam ser rasos.
- [[wiki/concepts/causas-de-complexidade-ousterhout]]: é uma dependência entre trechos que não aparece em nenhuma interface.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — quadro na 9.7, exemplos na 9.6 e 9.8
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — o sinal no resumo do cap. 9 e no apêndice
