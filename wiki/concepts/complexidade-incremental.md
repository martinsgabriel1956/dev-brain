---
type: concept
title: "Complexidade Incremental"
aliases: ["complexity is incremental", "a complexidade é incremental", "tolerância zero à complexidade", "zero tolerance"]
date_created: 2026-11-25
date_updated: 2026-12-03
source_count: 7
tags: [complexidade, design, ousterhout, tech-debt, entropia]
skill: tech-mentor-backend
status: draft
---

# Complexidade Incremental

## TL;DR

A complexidade não nasce de um erro catastrófico. Ela se acumula em centenas ou milhares de pequenas dependências e obscuridades ([[wiki/concepts/causas-de-complexidade-ousterhout]]), até que qualquer mudança esbarre em várias delas. Por isso a resposta de [[wiki/entities/john-ousterhout]] é "tolerância zero": não aceitar nem a pequena complexidade da mudança atual ([[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]], seção 2.4).

## Por que é difícil de controlar

1. **Na entrada:** é fácil se convencer de que um pouco de complexidade na mudança atual "não é nada demais". Se todos pensam assim a cada mudança, ela se acumula rápido.
2. **Na saída:** depois de acumulada, remover uma dependência ou obscuridade isolada não muda quase nada. Não existe a correção única que resolve.

A assimetria é o argumento: o custo de cada concessão é invisível na hora e o custo de desfazer o acúmulo é alto. Só a disciplina na entrada funciona.

## Relação com outros conceitos

- [[wiki/concepts/programacao-tatica-vs-estrategica]] e [[wiki/concepts/tech-debt-como-ferramenta]]: o cap. 3 transforma a "tolerância zero" em mentalidade (programação estratégica, 10–20% do tempo em design). A programação tática é exatamente o hábito de aceitar cada pequena concessão.
- [[wiki/concepts/entropia-de-software]]: mesmo fenômeno visto de outro jeito. A entropia é descrita como tendência natural, quase física, de degradação. Para Ousterhout o acúmulo é a soma de **escolhas** individuais, e por isso evitável. As duas leituras levam à manutenção contínua (refatorar sempre, corrigir o design assim que o problema aparece), mas a de Ousterhout põe a responsabilidade em quem faz cada mudança (contraste da wiki).
- [[wiki/concepts/reducao-de-complexidade]]: a 2.4 explica por que o cap. 1 diz que a complexidade sempre cresce. Design simples não zera o crescimento, só o desacelera.

## A mesma dinâmica no cap. 3

A 3.1 mostra o mecanismo em ação: cada tarefa tática acrescenta algumas complexidades, os remendos pedem mais remendos, e quando a bagunça fica grande corrigir um ou dois problemas "não parece fazer muita diferença". A 3.5 dá a versão de comportamento: adiar a limpeza "até o aperto acabar" vira adiamento permanente, porque depois de uma crise vem outra ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]).

## Nomes, um por um (cap. 14)

[[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] abre com o mesmo argumento aplicado a nomes: um nome medíocre isolado quase não muda a complexidade, mas um sistema tem milhares de variáveis, e bons nomes em todas mudam o conjunto. Ver [[wiki/concepts/naming]].

## Comentários adiados, um por um (cap. 15)

A 15.1 de [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] descreve a mesma dinâmica para a documentação: cada adiamento parece razoável ("o código estará ainda mais estável em mais algumas semanas"), mas a dívida cresce até virar uma tarefa enorme que nunca tem hora. Escrever os comentários junto do código evita o acúmulo.

## Alterações mínimas, uma por uma (cap. 16)

A 16.1 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] descreve a mesma dinâmica na manutenção: cada "menor alteração possível" introduz casos especiais, dependências ou outras formas de complexidade, o design fica "um pouco pior" e "os problemas se acumulam a cada passo na evolução do sistema". A introdução do capítulo explica por que isso pesa: o design de um sistema maduro vem mais dessas mudanças do que da concepção inicial.

## Desempenho, um corte por vez (cap. 20)

A 20.1 de [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] descreve a mesma dinâmica para desempenho: ignorar desempenho espalha ineficiências pequenas, e o sistema fica 5–10× mais lento numa "morte por mil cortes" que não se conserta com uma correção só. O capítulo também lembra que a complexidade é incremental ao avaliar otimizações: uma complexidade pequena e escondida pode valer, mas elas se somam. Ver [[wiki/concepts/operacoes-caras]].

## Pagar à vista, não gerir a dívida (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] admite que as sugestões do livro custam trabalho extra no começo. `[skill: tech-mentor-backend]` O quadrante de dívida técnica trata o atalho como dívida a pagar depois (*Debt Sprint*, Strangler Fig); a tolerância zero desta página paga à vista, a cada mudança. As duas leituras concordam em rejeitar o grande projeto de refatoração com *feature freeze*.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]]: seções 2.4 e 2.5
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: seções 3.1 e 3.5, o acúmulo visto pela mentalidade tática
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — introdução: a escolha de nomes como caso de complexidade incremental
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.1: adiar comentários como acúmulo incremental
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.1: cada alteração mínima acrescenta um pouco de complexidade
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]] — 20.1: "morte por mil cortes" e otimizações pequenas que se somam
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: custo inicial admitido; tolerância zero contra o modelo de dívida gerida
