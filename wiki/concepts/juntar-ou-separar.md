---
type: concept
title: "Juntar ou Separar (Better Together or Better Apart)"
aliases: ["better together or better apart", "melhor juntos ou melhor separados", "combinar ou separar módulos", "dividir ou unir métodos", "profundidade vs. tamanho", "depth vs length"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 2
tags: [design, ousterhout, modularizacao, complexidade, clean-code, modulo-profundo]
skill: tech-mentor-backend
status: draft
---

# Juntar ou Separar

## TL;DR

Pergunta do cap. 9 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout]]): duas partes de funcionalidade ficam no mesmo lugar ou separadas? Vale para funções, métodos, classes e serviços. A resposta é sempre a estrutura que deixa o sistema inteiro menos complexo: "Escolha a estrutura que resulte no melhor ocultamento de informação, no menor número de dependências e nas interfaces mais profundas." Dividir não é grátis, e o tamanho sozinho raramente justifica dividir: "A profundidade é mais importante do que o tamanho". Fonte: [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]].

## O custo de dividir

Componentes menores parecem mais simples, mas a divisão traz:

1. **Quantidade:** mais peças para acompanhar e achar, e mais interfaces.
2. **Gerenciamento:** código novo para coordenar vários objetos onde antes havia um.
3. **Separação:** partes dependentes ficam longe; quem lê alterna entre elas, ou nem sabe da dependência e introduz *bugs*. Se as partes são de fato independentes, a separação ajuda.
4. **Duplicação:** o que existia uma vez passa a existir em cada parte.

## Indícios de que dois trechos devem ficar juntos

- Compartilham informação (a sintaxe de um formato, por exemplo).
- São usados juntos **nos dois sentidos**. O cache de blocos de disco sempre usa *hash table*, mas a *hash table* serve para muito mais; ficam separados.
- Cabem numa categoria comum de nível mais alto (busca de *substring* e conversão de caixa são manipulação de *strings*).
- Um não se entende sem o outro.

Leitura da wiki: é uma definição operacional de [[wiki/concepts/coesao]].

## As regras do capítulo

| Regra | Seção | Exemplo |
|---|---|---|
| Junte se a informação é compartilhada | 9.1 | Ler e analisar a requisição HTTP ([[wiki/concepts/decomposicao-temporal]]) |
| Junte se simplifica a interface | 9.2 | `FileInputStream` com *buffer* por padrão ([[wiki/concepts/classite]]) |
| Junte para eliminar duplicação | 9.3 | Extrair método; `goto` para uma limpeza única ([[wiki/concepts/dry]]) |
| Separe o geral do específico | 9.4 | Classe de texto geral, "excluir seleção" na UI ([[wiki/concepts/modulo-de-proposito-geral]]) |

Os exemplos vão nos dois sentidos: cursor e seleção ficaram melhores **separados**, com uma classe `Position` reaproveitável (9.5); uma classe `NetworkErrorLogger` de métodos de uma linha ficou melhor **dissolvida**, com o `log` direto no ponto do erro (9.6).

## Métodos (9.7 e 9.8)

"Cada método deve fazer uma coisa e fazê-la por completo." Com interface simples e corpo profundo, o tamanho provavelmente não importa; métodos de centenas de linhas são aceitáveis se a leitura é fácil.

Dois jeitos de dividir:

- **Extrair uma subtarefa** (o pai mantém a interface): bom quando quem lê o filho não precisa saber do pai e quem lê o pai não precisa da implementação do filho. O filho tende a ser de uso geral.
- **Partir em dois métodos públicos**: só quando o original fazia coisas pouco relacionadas e a maioria dos chamadores vai usar só um. Raramente funciona. O fracasso típico são vários métodos rasos que o chamador chama em sequência passando estado.

Se depois de dividir você alterna entre os dois para entender, a divisão foi ruim: [[wiki/concepts/metodos-siameses]].

Unir também simplifica: troca dois métodos rasos por um profundo, elimina duplicação e estruturas intermediárias, concentra conhecimento.

## Contra *Clean Code*

A 9.8 discorda de [[wiki/entities/uncle-bob]] por nome. Martin quer funções muito curtas (até 10 linhas é demais, blocos de `if` com uma linha). Ousterhout concorda que curto ajuda até algumas dezenas de linhas; abaixo disso, cada divisão é mais uma interface e as funções perdem independência. "Primeiro, torne as funções profundas e, em seguida, tente torná-las curtas o suficiente para serem lidas com facilidade."

O único dado da wiki sobre isso vem de [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]]: num estudo com agentes como leitores, quebrar métodos densos em *helpers* deu empate, porque a extração redistribui a complexidade. Ver também [[wiki/concepts/modulo-profundo]].

## No nível de serviço

A forma ruim de partir em métodos públicos tem um equivalente em arquitetura: **Chatty Services**, em que um serviço faz várias chamadas síncronas a outro para completar uma operação. A correção da skill é consolidar chamadas [skill: tech-mentor-backend, `references/architecture-evolutionary.md`]. Leitura da wiki, não do livro, que só cita serviços na introdução.

## Relação com outros conceitos

- [[wiki/concepts/modulo-profundo]]: o critério final do capítulo é a interface mais profunda.
- [[wiki/concepts/ocultamento-de-informacao]]: informação compartilhada é motivo para juntar; esconder bem é o objetivo.
- [[wiki/concepts/single-responsibility-principle]]: o SRP diz onde cortar; Ousterhout diz para não cortar abaixo do ponto em que a peça se entende sozinha.
- [[wiki/concepts/extract-method]]: a refatoração que a 9.3 recomenda e a 9.6 mostra dando errado.
- [[wiki/concepts/red-flags-de-design]]: Repetição, Mistura de Específico com Geral e Métodos Siameses são os quadros do capítulo.

## Key sources

- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — texto do cap. 9: custos de dividir, indícios, quatro regras, cursor e seleção, *logging*, métodos e *Clean Code*
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — resumo do cap. 9 e a citação original "Depth is more important than length"
