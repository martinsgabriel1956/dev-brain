---
type: source
title: "A Filosofia do Design de Software — Cap. 11: Projete Duas Vezes"
aliases: ["philosophy of software design cap 11", "ousterhout capítulo 11", "design it twice capítulo", "projete duas vezes", "projetar duas vezes capítulo"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-11-projete-duas-vezes.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-01
source_count: 0
tags: [design, ousterhout, traducao, complexidade, api-design, processo, decisao-tecnica, modulo-profundo]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 11 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. É o capítulo mais curto até aqui, sem seções numeradas, e tem uma regra só: para cada decisão de design importante, considere várias opções antes de escolher ([[wiki/concepts/projetar-duas-vezes]]). As alternativas devem ser radicalmente diferentes, e vale esboçar uma segunda mesmo quando você tem certeza de que só existe uma razoável. O exemplo é de novo a classe de texto do editor: interfaces por linhas, por caracteres individuais e por intervalos (*strings*). Para interfaces, o critério principal é a facilidade de uso para o código de cima; depois vêm simplicidade, generalidade e eficiência. Comparar as duas primeiras revela um sinal de alerta: ambas deixam manipulação de texto para o chamador, e isso leva à API por intervalos. O princípio vale para interface, implementação (lista de linhas, blocos fixos, *gap buffer*) e decomposição de sistemas. Custa uma ou duas horas para uma classe. O autor fecha com um aparte sobre pessoas inteligentes que nunca precisaram de uma segunda ideia e passam a render abaixo do potencial. O [[wiki/sources/filosofia-do-design-de-software-livro-completo]] já resumia o capítulo; o texto confere e corrige um exagero da wiki ("frequentemente" leva a uma terceira alternativa). Continua o cap. 10 ([[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]) e segue no cap. 12 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]).

## Key Claims

**Claim:** Projetar software é difícil, então é improvável que a primeira ideia sobre como estruturar um módulo ou sistema produza o melhor design. O resultado é muito melhor quando se consideram múltiplas opções para cada decisão de design importante.
**Evidence:** Primeiro parágrafo. Ver [[wiki/concepts/projetar-duas-vezes]].
**Confidence:** alta.

**Claim:** No exemplo da classe que gerencia o texto de um arquivo num editor com GUI, o primeiro passo é a interface, e há pelo menos três candidatas: orientada a linhas (inserir, modificar e excluir linhas inteiras), orientada a caracteres individuais (inserir e excluir um caractere) e orientada a *strings*, sobre intervalos arbitrários que podem cruzar linhas. Não é preciso definir cada recurso: basta esboçar os métodos mais importantes.
**Evidence:** Segundo parágrafo. É a mesma classe dos caps. 6 a 9 ([[wiki/concepts/modulo-de-proposito-geral]], [[wiki/concepts/camada-diferente-abstracao-diferente]], [[wiki/concepts/puxar-complexidade-para-baixo]]). Ver Contradições sobre o nome "orientada a caracteres".
**Confidence:** alta.

**Claim:** As alternativas devem ser radicalmente diferentes, porque assim se aprende mais. Mesmo com certeza de que só existe uma abordagem razoável, vale considerar uma segunda, por pior que pareça: pensar nos pontos fracos dela e contrastá-los com os outros designs é instrutivo.
**Evidence:** Terceiro parágrafo.
**Confidence:** alta.

**Claim:** Depois de esboçar, liste prós e contras de cada alternativa. Para uma interface, a consideração mais importante é a facilidade de uso para o software de nível superior. A interface por linhas obriga o chamador a dividir e juntar linhas em operações parciais e de várias linhas (recortar e colar a seleção); a por caracteres obriga a escrever laços para qualquer operação de mais de um caractere.
**Evidence:** Quarto parágrafo. Os mesmos custos aparecem na 8.1 (linhas) e na 6.5 (um caractere por vez); ver [[wiki/concepts/puxar-complexidade-para-baixo]] e [[wiki/concepts/modulo-de-proposito-geral]].
**Confidence:** alta.

**Claim:** Outros fatores a pesar: qual alternativa tem interface mais simples (no exemplo, todas são relativamente simples), qual é de uso mais geral, e qual permite implementação mais eficiente. A por caracteres provavelmente é bem mais lenta, porque exige uma chamada ao módulo de texto por caractere.
**Evidence:** Lista de três itens após o quarto parágrafo. Leitura da wiki: os três fatores são os temas dos caps. 4 (interface simples, [[wiki/concepts/modulo-profundo]]), 6 (uso geral, [[wiki/concepts/modulo-de-proposito-geral]]) e 20 (desempenho); o capítulo funciona como o procedimento que aplica os critérios anteriores.
**Confidence:** alta.

**Claim:** Comparadas as alternativas, a melhor pode ser uma delas, ou uma combinação de recursos de várias num design novo, melhor que todas as originais.
**Evidence:** Quinto parágrafo. O texto diz "pode"; não diz que isso acontece com frequência (ver Contradições).
**Confidence:** alta.

**Claim:** Quando nenhuma alternativa é atraente, proponha esquemas novos guiados pelos problemas encontrados. Se só as interfaces por linhas e por caracteres tivessem sido consideradas, ambas seriam desajeitadas porque exigem manipulação de texto extra no chamador. Isso é um sinal de alerta: se vai haver uma classe de texto, ela deve lidar com toda a manipulação de texto. A interface precisa corresponder às operações do software de nível superior, que nem sempre são caracteres ou linhas únicas, e o raciocínio leva a uma API orientada a intervalos (*range-oriented*), que elimina os problemas anteriores.
**Evidence:** Sexto parágrafo. O capítulo não traz quadro de *red flag*; é um "sinal de alerta" no texto, como o da 6.5 ([[wiki/concepts/red-flags-de-design]]). A N.T. comenta a tradução de *red flag*. A regra "a classe de texto deve lidar com toda a manipulação de texto" é a de [[wiki/concepts/puxar-complexidade-para-baixo]].
**Confidence:** alta.

**Claim:** O princípio vale em vários níveis. Num módulo, primeiro para a interface e depois para a implementação; para a classe de texto, as candidatas são lista encadeada de linhas, blocos de caracteres de tamanho fixo ou *gap buffer*. Os objetivos mudam: na implementação, o que mais importa é simplicidade e desempenho. Também vale em níveis mais altos: escolher recursos de uma interface de usuário ou decompor um sistema em módulos principais.
**Evidence:** Sétimo parágrafo. A N.T. mantém *gap buffer* em inglês. Leitura da wiki: o *gap buffer* é a estrutura do GNU Emacs (texto num vetor com uma lacuna na posição do cursor, onde inserções e exclusões locais custam pouco) [external: GNU Emacs Lisp Reference Manual, "The Buffer Gap", https://www.gnu.org/software/emacs/manual/html_node/elisp/Buffer-Gap.html; confiança alta, sem fetch]. O VS Code usa outra família, a *piece table* (*piece tree*) [external: https://code.visualstudio.com/blogs/2018/03/23/text-buffer-reimplementation; confiança alta, sem fetch]. Na decomposição de sistemas, o mesmo exercício é a seção "Alternativas consideradas" de um ADR, que a skill manda "SEMPRE" incluir [skill: tech-mentor-backend, `references/architecture/c4-adr.md`]; ver [[wiki/concepts/adr-architecture-decision-record]].
**Confidence:** alta.

**Claim:** Projetar duas vezes não toma muito tempo. Para uma classe, talvez uma ou duas horas, pouco perto dos dias ou semanas de implementação, e o design melhor mais que compensa. Para módulos maiores, a exploração inicial leva mais tempo, mas a implementação também, e o benefício cresce junto.
**Evidence:** Oitavo parágrafo. É estimativa do autor, sem dado. Liga-se aos 10–20% de investimento da programação estratégica ([[wiki/concepts/programacao-tatica-vs-estrategica]]).
**Confidence:** alta quanto ao texto; média quanto ao número.

**Claim:** Pessoas muito inteligentes às vezes resistem ao princípio: cresceram descobrindo que a primeira ideia bastava para uma boa nota e criaram maus hábitos. Com a carreira, os problemas ficam difíceis o bastante para que a primeira ideia não sirva mais, e o design de grandes sistemas está nessa categoria: "ninguém é bom o suficiente para acertar na primeira tentativa".
**Evidence:** Nono parágrafo. Observação pessoal do autor, sem dado.
**Confidence:** alta quanto ao texto; a explicação é anedótica.

**Claim:** Quem insiste em implementar a primeira ideia rende abaixo do potencial e é frustrante de se trabalhar junto. Talvez acredite que "pessoas inteligentes acertam de primeira" e que tentar vários designs provaria o contrário. Não é o caso: os problemas é que são difíceis, e é mais divertido trabalhar num problema difícil do que num fácil.
**Evidence:** Décimo parágrafo. Especulação do autor sobre motivação ("talvez", "subconscientemente").
**Confidence:** alta quanto ao texto.

**Claim:** Projetar duas vezes melhora o design e também a habilidade de design: conceber e comparar abordagens ensina quais fatores tornam um design melhor ou pior, e com o tempo fica mais fácil descartar os ruins e focar nos excelentes.
**Evidence:** Último parágrafo. Mesmo argumento de aprendizado do ciclo de red flags do cap. 1 ([[wiki/concepts/red-flags-de-design]]: "quanto mais alternativas testadas antes de corrigir, mais se aprende").
**Confidence:** alta.

## Contradições e nuances com a wiki

- **Correção: "frequentemente" uma terceira alternativa.** [[wiki/concepts/projetar-duas-vezes]] dizia que a comparação "frequentemente leva a uma terceira alternativa". O texto diz que a melhor escolha "pode ser uma das alternativas" ou uma combinação, e só propõe esquemas novos quando nenhuma é atraente. Corrigido na página.
- **"Orientada a caracteres" muda de sentido entre capítulos.** Nos caps. 7 e 8 desta tradução, "orientada a caracteres" é a API que insere *strings* arbitrárias e apaga intervalos ([[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]], 7.4; [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]], 8.1). No cap. 11, "orientada a caracteres" é a de um caractere por vez, e a API por intervalos se chama "orientada a *strings*" (segundo parágrafo) ou "orientada a intervalos" (sexto). A recomendada é a mesma em todos os capítulos; só o rótulo muda. A wiki usa "por intervalos" para a recomendada.
- **Três ou duas alternativas no exemplo.** O segundo parágrafo já lista a interface por *strings* entre as três candidatas; o sexto parte de uma comparação só entre linhas e caracteres e chega aos intervalos pelo sinal de alerta. Não é contradição: o sexto é um cenário hipotético ("se você... considerasse apenas") para mostrar como os defeitos guiam o design novo.
- **Sinal de alerta sem quadro.** "Isso é um sinal de alerta (*red flag*)" não corresponde a nenhum item do catálogo de [[wiki/concepts/red-flags-de-design]]. O mais próximo é o raciocínio da 8.3 sobre complexidade empurrada para o chamador; leitura da wiki.
- **Modulo-profundo.** [[wiki/concepts/projetar-duas-vezes]] dizia que comparar alternativas é "o mecanismo prático mais citado no livro para chegar a interfaces mais profundas". O cap. 11 não diz isso nem usa a palavra "profundo"; a frase foi rebaixada a leitura da wiki.
- **Sem dados.** As duas afirmações quantitativas (uma ou duas horas, "dias ou semanas" de implementação) e o diagnóstico sobre pessoas inteligentes são opinião do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]]
- [[wiki/concepts/projetar-duas-vezes]]
- [[wiki/concepts/modulo-de-proposito-geral]]
- [[wiki/concepts/puxar-complexidade-para-baixo]]
- [[wiki/concepts/camada-diferente-abstracao-diferente]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/decidir-o-que-importa]]
- [[wiki/concepts/adr-architecture-decision-record]]
- [[wiki/concepts/tradeoff-arquitetural]]

## Open Questions

- O critério para "decisão de design importante" não é dado. Uma ou duas horas por classe é barato, mas aplicado a toda classe nova é uma fração grande do tempo. Onde fica o corte? A skill dá um para ADRs (decisão cara de reverter, que afeta vários times, com 2+ alternativas viáveis); o livro não dá.
- O capítulo compara alternativas no papel. Para implementação (lista de linhas vs. *gap buffer*), o desempenho só se conhece medindo. O livro espera protótipos, ou o esboço basta? O cap. 20 (desempenho) pode responder.
- Com agentes de IA, gerar duas ou três implementações completas ficou barato. Isso muda o princípio (comparar código pronto em vez de esboços) ou o valor está justamente em pensar antes de gerar?

## Raw Quotes

> "ninguém é bom o suficiente para acertar na primeira tentativa."

> "Não é que você não seja inteligente; é que os problemas são realmente difíceis!"

> "se vai haver uma classe de texto, ela deve lidar com toda a manipulação de texto."
