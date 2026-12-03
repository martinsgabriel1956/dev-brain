---
type: concept
title: "Decidir O Que Importa"
aliases: ["decide what matters", "separar o que importa do que não importa", "decida o que importa", "minimize o que importa"]
date_created: 2026-07-29
date_updated: 2026-12-03
source_count: 4
tags: [design, ousterhout, abstracao, performance, taste-dev, alavancagem, valores-padrao]
skill: tech-mentor-backend
status: stable
---

# Decidir O Que Importa

## TL;DR

Tese do cap. 21 de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*), o último antes da conclusão: boa parte do design de software se resume a separar o que importa do que não importa, estruturar o sistema em torno do que importa (com destaque, repetição e centralidade), fazer o mínimo de coisas importar e esconder o resto. "Bom gosto" é a capacidade de fazer essa separação ([[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]]).

## O livro inteiro é isso

O autor relê os capítulos anteriores por essa régua: a interface de um módulo é o que importa para quem o usa, e a implementação esconde o resto ([[wiki/concepts/modulo-profundo]], [[wiki/concepts/ocultamento-de-informacao]]); o nome de uma variável usa as palavras que carregam mais informação ([[wiki/concepts/naming]]); se o desempenho importa, o módulo se organiza em torno do caminho crítico ([[wiki/concepts/projetar-em-torno-do-caminho-critico]], cap. 20).

## Como encontrar o que importa (21.1)

- **Restrição externa ou decisão própria.** Às vezes vem de fora (desempenho); quase sempre é o desenvolvedor quem decide, e mesmo com restrição externa é ele quem descobre o que é relevante para atendê-la.
- **Pontos de alavancagem.** Onde resolver um problema resolve vários, ou onde uma informação explica muitas outras: a interface de texto genérica da 6.2 contra o método `backspace`; uma invariante. Ver [[wiki/concepts/alavancagem-no-design]].
- **Várias opções.** Escolher fica mais fácil com alternativas na mesa: para nomear, liste palavras candidatas e fique com as que dizem mais. É [[wiki/concepts/projetar-duas-vezes]].
- **Hipótese.** Sem clareza (comum em iniciantes), assuma "o mais importante é isso", construa em cima e observe. Acertando ou errando, pergunte por quê e que pistas havia. É [[wiki/concepts/hipotese-e-validacao]] aplicada a design, e é como o bom gosto se treina.

## Minimize o que importa (21.2)

Faça o mínimo de coisas importar, e o que importa, em poucos lugares:

- poucos parâmetros para construir um objeto, ou [[wiki/concepts/sensible-defaults-paved-road|valores padrão]] que reflitam o caso comum;
- informação oculta num módulo não importa fora dele ([[wiki/concepts/ocultamento-de-informacao]]);
- exceção tratada inteira num nível baixo não importa para o resto ([[wiki/concepts/definir-erros-para-fora-da-existencia]]);
- parâmetro de configuração calculado pelo próprio sistema deixa de importar para o administrador ([[wiki/concepts/parametro-de-configuracao]], [[wiki/concepts/puxar-complexidade-para-baixo]]).

## Como enfatizar o que importa (21.3)

- **Destaque:** onde mais se vê: documentação de interface, nomes, parâmetros de métodos muito usados.
- **Repetição:** a ideia-chave reaparece. É a ideia que se repete, não o código ([[wiki/concepts/dry]] continua valendo).
- **Centralidade:** o mais importante fica no núcleo e dá forma ao resto, como a interface de *drivers* de um sistema operacional.

A recíproca vale: o que aparece muito ou molda a estrutura é o que o design trata como importante. O que não importa deve ficar escondido, raro e sem efeito na estrutura.

## Duas formas de errar (21.4)

1. **Tratar coisas demais como importantes.** O irrelevante polui o design e aumenta a [[wiki/concepts/carga-cognitiva]]: argumentos que quase ninguém usa; a E/S do Java (cap. 4) exigindo pedir buffer, quando quase todo mundo quer. Classes rasas costumam nascer daqui ([[wiki/concepts/modulo-profundo]]).
2. **Não reconhecer o que importa.** Informação essencial escondida ou funcionalidade ausente, que cada um recria; gera *unknown unknowns*, o pior dos sintomas do cap. 2 ([[wiki/concepts/sintomas-de-complexidade-ousterhout]]). O módulo de rede que descartava todo erro (10.9) é o exemplo.

Os dois erros puxam em sentidos opostos e o capítulo não dá régua além do bom gosto. A 10.9 dá uma: esconda só o que quem está de fora não precisa saber para agir.

## Fora do software e "bom gosto" (21.5)

Na redação técnica, abra com poucos conceitos-chave e organize o resto em torno deles ([[wiki/concepts/padrao-de-secoes-de-documentacao-tecnica]]). Na vida, dê a maior parte da energia às poucas coisas que mais valem. **Bom gosto** é discernir o importante do que não é, e é parte essencial de ser bom designer de software ([[wiki/concepts/taste-dev]]).

## O cap. 10 antecipa o tema

[[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] fecha a 10.9 com a mesma regra e a remissão explícita ao cap. 21: o que não importa deve ser escondido, "quanto mais delas, melhor"; o que importa deve ser exposto. O caso concreto é um módulo de rede que descartava todo erro, deixando as aplicações sem saber de mensagens perdidas ou servidores caídos.

## Cap. 11: critérios diferentes por nível (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] diz o que importa em cada nível: na interface, a facilidade de uso para quem chama; na implementação, simplicidade e desempenho. Comparar alternativas é como se descobre o resto. Ver [[wiki/concepts/projetar-duas-vezes]].

## Correções desta página (2026-12-03)

Com o texto do capítulo ([[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]]): a versão anterior chamava o cap. 21 de "fechamento" (vem ainda a conclusão), não cobria a 21.2, e ligava a hipótese a "projetar duas vezes", quando no texto projetar duas vezes é o parágrafo das várias opções.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — Cap. 21 (fechamento) e Cap. 20 (performance como caso concreto de "decidir o que importa" no caminho crítico)
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] — 10.9: o limite de mascarar exceções como aplicação da regra, com remissão ao cap. 21
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — o que importa muda entre interface e implementação
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — o capítulo inteiro: alavancagem, hipótese, minimizar, destaque/repetição/centralidade, os dois erros, bom gosto
