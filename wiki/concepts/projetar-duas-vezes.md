---
type: concept
title: "Projetar Duas Vezes (Design It Twice)"
aliases: ["design it twice", "design duas vezes", "projete duas vezes"]
date_created: 2026-07-29
date_updated: 2026-12-03
source_count: 5
tags: [design, ousterhout, processo, decisao-tecnica]
skill: tech-mentor-backend
status: stable
---

# Projetar Duas Vezes (Design It Twice)

## TL;DR

Princípio de [[wiki/entities/john-ousterhout]] (*A Philosophy of Software Design*, cap. 11): para cada decisão de design importante, considerar várias alternativas radicalmente diferentes antes de escolher, mesmo quando só uma parece razoável ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]]). Esboçar os métodos principais de cada uma basta; depois, listar prós e contras. A melhor pode ser uma das alternativas ou uma combinação delas; quando nenhuma serve, os defeitos achados guiam um design novo.

## O procedimento

1. **Esboçar alternativas radicalmente diferentes.** Só os métodos mais importantes. Incluir uma segunda mesmo que pareça ruim: os pontos fracos dela, contrastados com os outros, ensinam.
2. **Listar prós e contras.** Para interfaces, o critério principal é a facilidade de uso para o código de cima. Depois: qual interface é mais simples, qual é de uso mais geral, qual permite implementação mais eficiente.
3. **Escolher, combinar ou recomeçar.** A melhor pode ser uma das alternativas ou uma combinação melhor que todas. Se nenhuma é atraente, use os problemas identificados para propor esquemas novos.

## O exemplo do livro: a classe de texto

A classe de texto do editor (a mesma dos caps. 6 a 9) tem três interfaces candidatas: por linhas, por caracteres individuais e por intervalos (*strings*) que cruzam linhas. A por linhas obriga o chamador a dividir e juntar linhas; a por caracteres obriga a escrever laços e provavelmente é bem mais lenta, com uma chamada por caractere. As duas compartilham um defeito, e o livro o chama de sinal de alerta: deixam manipulação de texto para o chamador, quando "se vai haver uma classe de texto, ela deve lidar com toda a manipulação de texto". Daí a API por intervalos, que corresponde às operações da UI ([[wiki/concepts/puxar-complexidade-para-baixo]]).

Atenção ao rótulo: nos caps. 7 e 8 desta tradução, "orientada a caracteres" é justamente a API por intervalos; no cap. 11, é a de um caractere por vez ([[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]], Contradições).

## Onde aplicar

Em vários níveis, com objetivos diferentes:

| Nível | O que comparar | Critério principal |
|---|---|---|
| Interface de um módulo | linhas, caracteres, intervalos | facilidade de uso para quem chama |
| Implementação | lista encadeada de linhas, blocos de tamanho fixo, *gap buffer* | simplicidade e desempenho |
| Sistema | recursos de uma interface de usuário, decomposição em módulos principais | (não especificado) |

No nível de sistema, o exercício é a seção "Alternativas consideradas" de um [[wiki/concepts/adr-architecture-decision-record]] [skill: tech-mentor-backend, `references/architecture/c4-adr.md`]; leitura da wiki.

## Quanto custa

Para uma classe, talvez uma ou duas horas, pouco perto dos dias ou semanas de implementação. Para módulos maiores, a exploração leva mais tempo, mas o benefício cresce junto. É estimativa do autor, sem dado.

## Por que isso é difícil para gente inteligente

O autor nota que pessoas muito inteligentes resistem ao hábito: cresceram descobrindo que a primeira ideia bastava para uma boa nota. Quando os problemas ficam difíceis o bastante, a primeira ideia não serve mais, e no design de grandes sistemas "ninguém é bom o suficiente para acertar na primeira tentativa". Quem insiste na primeira ideia rende abaixo do potencial e é frustrante de se trabalhar junto. Talvez acredite que tentar vários designs provaria que não é inteligente; para o autor, o problema é que os problemas são difíceis. É observação pessoal, sem dado.

## Efeito no designer

Além do design, melhora a habilidade de design: comparar abordagens ensina quais fatores tornam um design melhor, e com o tempo fica mais fácil descartar os ruins. É o mesmo argumento do ciclo de aprendizado de [[wiki/concepts/red-flags-de-design]].

## Relação com outros conceitos

- [[wiki/concepts/decidir-o-que-importa]] — comparar alternativas explicitamente ajuda a revelar o que realmente importa em uma decisão de design.
- [[wiki/concepts/programacao-tatica-vs-estrategica]] e [[wiki/concepts/tech-debt-como-ferramenta]] — projetar duas vezes é um dos investimentos proativos da programação estratégica (cap. 3).
- [[wiki/concepts/modulo-profundo]] e [[wiki/concepts/modulo-de-proposito-geral]] — os fatores de comparação (interface simples, uso geral) são os critérios dos caps. 4 e 6. Que comparar alternativas seja o caminho para interfaces mais profundas é leitura da wiki; o cap. 11 não usa a palavra.
- [[wiki/concepts/tradeoff-arquitetural]] — a lista de prós e contras é a forma local da análise de trade-off.

## Primeira menção: cap. 3

A 3.2 já pede o exercício antes do cap. 11, como exemplo de investimento proativo: "em vez de implementar a primeira ideia que vier à mente, tente algumas alternativas de design e escolha a mais limpa" ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]).

## Comentários de interface como esboço (cap. 15)

O processo da 15.2 de [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] (comentários de interface e assinaturas com corpo vazio, com "algumas iterações" antes de implementar) é um jeito barato de fazer o esboço que este princípio pede: "só os métodos mais importantes" de cada alternativa. A ligação é leitura da wiki; o cap. 15 não cita o 11.

## Várias opções revelam o que importa (cap. 21)

A 21.1 de [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] usa projetar duas vezes como meio de [[wiki/concepts/decidir-o-que-importa]]: com várias opções é mais fácil ver o que é mais importante. O exemplo é o nome de variável: listar palavras candidatas e ficar com as que carregam mais informação.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — texto do cap. 11, primeira mão; corrige "frequentemente leva a uma terceira alternativa"
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — resumo do cap. 11
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: 3.2, alternativas de design como investimento proativo
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.2: iterar sobre comentários de interface antes do código como forma de esboço
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.1: ter várias opções ajuda a decidir o que importa; o nome de variável como exemplo
