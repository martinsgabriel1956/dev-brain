---
type: concept
title: "Agregação de Exceções (Exception Aggregation)"
aliases: ["exception aggregation", "agregar exceções", "agregação de exceções", "tratador único de exceções", "promoção de erros"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [design, ousterhout, excecoes, error-handling, resiliencia, proposito-geral]
skill: tech-mentor-backend
status: stub
---

# Agregação de Exceções

## TL;DR

Terceira das quatro técnicas do cap. 10 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout]]): em vez de um tratador para cada exceção, um tratador só, num lugar que capture muitas. Funciona melhor quando a exceção sobe vários níveis antes de ser tratada. Fonte: [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]], 10.7.

## O servidor Web

Cada método de URL chama `getParameter`, que lança `NoSuchParameter` quando falta o parâmetro. Alunos puseram um `try/catch` em volta de cada chamada, todos gerando a mesma resposta de erro (Figura 10.1). A versão agregada deixa a exceção subir até o despachante, que a captura uma vez (Figura 10.2).

O arranjo divide o conhecimento como o [[wiki/concepts/ocultamento-de-informacao]] pede:

- quem lança (`getParameter`) sabe extrair parâmetros e escreve a mensagem legível ("parâmetro 'quantidade' não presente na URL"), sem saber nada de HTTP;
- o tratador de topo sabe montar a resposta de erro HTTP e só copia a mensagem, sem saber nada dos erros.

Outros erros que também viram resposta de erro (sintaxe inválida, falta de permissão) entram lançando subclasses da mesma superclasse, sem mudar o tratador. É o *error handler* global de [[wiki/concepts/error-handling-estruturado]].

## O padrão para sistemas de requisições

Uma exceção que aborta a requisição atual, limpa o estado e segue para a próxima, capturada perto do topo do laço de requisições, com subclasses por condição. Ela deve ser claramente distinta das exceções fatais para o sistema inteiro. Leitura da wiki: essa fronteira é a de [[wiki/concepts/excecao-vs-erro]]. O *Error Boundary* do React é a mesma ideia na árvore de componentes ([[wiki/concepts/error-boundary]]).

## Promoção de erros: o RAMCloud

O RAMCloud não restaura um objeto corrompido isoladamente: derruba o servidor que o guarda e usa a recuperação de *crash*, que tinha de existir de qualquer forma. Ganhos: menos mecanismos de recuperação, menos código, e a recuperação de *crash* roda mais vezes, então seus *bugs* aparecem. Custo: a recuperação fica consideravelmente mais cara, aceitável porque corrupção é rara. Derrubar o servidor a cada pacote perdido não faria sentido. Leitura da wiki: é o raciocínio de [[wiki/concepts/let-it-crash]], que reinicia em estado limpo em vez de consertar o estado.

O livro resume a agregação como trocar vários mecanismos específicos por um de uso geral ([[wiki/concepts/modulo-de-proposito-geral]]).

## Relação com outros conceitos

- [[wiki/concepts/mascaramento-de-excecoes]]: oposto quanto à propagação (mascarar trata embaixo), igual no objetivo (um tratador cobrindo muitos casos).
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]: a técnica preferida; agregar vem quando a exceção precisa existir.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]: 10.7, Figuras 10.1 e 10.2, em primeira mão
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: resumo do cap. 10 (servidor HTTP e RAMCloud)
