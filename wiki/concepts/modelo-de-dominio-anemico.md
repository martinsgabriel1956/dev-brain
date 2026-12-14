---
type: concept
title: "Modelo de Domínio Anêmico"
aliases: ["anemic domain model", "domínio anêmico", "entidade anêmica", "classe anêmica", "anemic model"]
date_created: 2026-08-13
date_updated: 2026-12-14
source_count: 5
tags: [oop, ddd, encapsulamento, invariante, regra-de-negocio, anti-pattern, backend]
skill: tech-mentor-backend
status: stub
---

# Modelo de Domínio Anêmico

Anti-padrão em que uma classe de domínio carrega **dados sem comportamento**: só atributos com
getters e setters de atribuição pura, enquanto as regras de negócio ficam **fora** dela — em
"services", controllers ou espalhadas pelo sistema. O objeto vira um saco de dados (na prática,
uma [[wiki/concepts/objeto-vs-estrutura-de-dados|estrutura de dados]] disfarçada de objeto), e
qualquer parte do código pode colocá-lo num estado inválido sem passar por validação.

## Anêmico vs. rico

[[wiki/sources/encapsulamento-proteger-estado-invalido]] contrasta os dois na prática com uma
classe `Product`:

- **Anêmico** — atributos `public` (ou `private` com setters que só atribuem). Aceita
  `name = ""`, `price = -500`, `stock = -20` sem reclamar. As regras, se existirem, vivem fora
  do objeto e podem ser esquecidas.
- **Rico (não anêmico)** — atributos `private`; a mutação só acontece por métodos de comando
  (`changePrice`, `decreaseStock`…) que validam as **invariantes** antes de aplicar a mudança.
  O objeto **nunca** entra em estado inválido.

A chave: substituir setters de atribuição por **métodos que carregam comportamento e regra de
negócio**. Um `setPrice(x)` que só faz `this.price = x` não protege nada; um `changePrice(x)`
que rejeita `x <= 0` protege a invariante.

## Relação com outros conceitos

- [[wiki/concepts/encapsulamento]] — o modelo rico é o que o encapsulamento de verdade produz;
  `private` é a ferramenta, a invariante protegida é o fim
- [[wiki/concepts/objeto-vs-estrutura-de-dados]] — o modelo anêmico é tratar um objeto como se
  fosse estrutura de dados; entidade anêmica é o sintoma clássico dessa confusão
- [[wiki/concepts/ddd]] — no DDD, o agregado é responsável por proteger suas próprias
  invariantes; o modelo anêmico é o oposto disso
- [[wiki/concepts/modelagem-orientada-a-objetos]] — modelar o domínio é pôr as regras dentro dos
  objetos que as possuem, não fora deles

## O mesmo problema visto por Ousterhout

No cap. 5 de *A Philosophy of Software Design*, getters e setters públicos expõem a variável tanto quanto se ela fosse pública ([[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]], 5.1). O argumento dele não é a invariante, e sim a dependência: quem usa o getter passa a depender da representação interna, e mudá-la muda todos os chamadores. Uma classe anêmica tem os dois defeitos. Ver [[wiki/concepts/ocultamento-de-informacao]].

## Efeito no teste: a regra mora na classe de fluxo

André Casciotti descreve o domínio anêmico como o padrão do legado ("classes de negócio magras que não fazem porcaria nenhuma", só get/set, na prática DTOs) e mostra o efeito no teste: como as regras ficam em métodos privados das classes de fluxo, é lá que se mexe e é lá que o dev quer testar primeiro, justamente onde o teste é mais difícil (mocks, dependências). Ver [[wiki/concepts/prioridade-de-teste-unitario-em-legado]]. [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]

## Key sources

- [[wiki/sources/encapsulamento-proteger-estado-invalido]] — a classe "não anêmica" como fim do
- [[wiki/sources/o-que-diferencia-pleno-de-junior-decisoes-legibilidade-modelagem]] — `Produto` só com campos e setters como exemplo de modelo que aceita estado inválido
  encapsulamento: toda mutação passa pelas regras de negócio do próprio objeto
- [[wiki/sources/vertical-slice-organizar-codigo-por-funcionalidade-bernardo-lobato]] — crítica a modelo de domínio centralizado que infla com todas as features; ver [[wiki/concepts/dominio-centralizado-vs-modelo-por-slice]]
- [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]]: getters e setters como exposição da representação (dependência, não só invariante)

## Key sources (adição 2026-12-14)

- [[wiki/sources/por-onde-comecar-teste-unitario-sistema-legado-andre-casciotti]]: domínio anêmico empurra as regras para a classe de fluxo e o teste para o lugar mais difícil
