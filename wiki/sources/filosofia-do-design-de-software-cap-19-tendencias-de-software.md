---
type: source
title: "A Filosofia do Design de Software — Cap. 19: Tendências de Software"
aliases: ["philosophy of software design cap 19", "ousterhout capítulo 19", "software trends", "tendências de software", "ousterhout sobre tdd", "ousterhout sobre getters e setters", "ousterhout sobre herança"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-19-tendencias-de-software.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-03
source_count: 0
tags: [design, ousterhout, traducao, poo, heranca, composicao, agil, testes-unitarios, tdd, design-patterns, getters-setters, refatoracao, programacao-tatica, tech-mentor-testing]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 19 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. O capítulo passa seis tendências pela régua do livro (a tendência ajuda contra a complexidade?). **19.1 POO e herança:** herança de interface é alavanca (uma interface, muitas implementações, interface mais profunda); herança de implementação reduz a amplificação de mudanças, mas cria dependências entre pai e filhas pelas variáveis de instância; prefira composição com classes auxiliares e, se não der, deixe o estado do pai sob controle do pai. **19.2 Ágil:** incremental e iterativo, como o livro defende, mas tende ao tático; os incrementos devem ser **abstrações, não funcionalidades**. **19.3 Testes unitários:** facilitam a refatoração e por isso melhoram o design (o compilador de byte-code do Tcl teve um único bug após o alpha). **19.4 TDD:** "programação tática pura e simples"; a exceção é a correção de bug, onde escrever o teste antes é a melhor prova. **19.5 Padrões de projeto:** bons quando cabem; o risco é aplicar demais. **19.6 Getters e setters:** métodos rasos que expõem implementação; melhor não expor. **19.7:** desconfie de paradigmas novos e pergunte se reduzem a complexidade. Ver [[wiki/concepts/incrementos-como-abstracoes]] e [[wiki/concepts/getters-e-setters]].

## Key Claims

**Claim:** O capítulo usa as tendências das últimas décadas para ilustrar os princípios do livro, avaliando cada uma pela pergunta: ela oferece vantagem contra a complexidade?
**Evidence:** Introdução do capítulo. É a mesma régua da 19.7.
**Confidence:** alta.

**Claim:** Métodos e variáveis privadas ajudam a garantir ocultamento de informação: nenhum código de fora pode depender deles.
**Evidence:** 19.1, primeiro parágrafo. O cap. 5 já tinha ressalvado que `private` não basta quando getters e setters expõem a variável ([[wiki/concepts/ocultamento-de-informacao]], [[wiki/concepts/encapsulamento]]); a 19.6 fecha esse ponto.
**Confidence:** alta.

**Claim:** Herança de interface (o pai define assinaturas, cada subclasse implementa) é alavanca contra a complexidade: o conhecimento de usar a interface em um problema (E/S em arquivo) serve para outro (E/S em soquete). Quanto mais implementações uma interface tem, mais profunda ela é, porque precisa capturar o essencial e se afastar dos detalhes que diferem; "essa noção está no cerne da abstração".
**Evidence:** 19.1, segundo e terceiro parágrafos. Liga [[wiki/concepts/modulo-profundo]] a [[wiki/concepts/polimorfismo]] e [[wiki/concepts/abstracao]]. `[external]` É o "tudo é arquivo" do Unix, o mesmo `read`/`write` para disco, pipe e soquete.
**Confidence:** alta.

**Claim:** Herança de implementação (o pai define também implementações padrão) evita duplicar o mesmo método em várias subclasses e reduz a amplificação de mudanças (cap. 2).
**Evidence:** 19.1, quarto parágrafo. Ver [[wiki/concepts/causas-de-complexidade-ousterhout]].
**Confidence:** alta.

**Claim:** Mas a herança de implementação cria dependências entre o pai e cada subclasse. Variáveis de instância acessadas pelo pai e pelas filhas vazam informação pela hierarquia: quem muda o pai precisa olhar as subclasses, quem sobrescreve um método precisa olhar o pai; no pior caso, mexer em qualquer classe exige conhecer a hierarquia inteira. Hierarquias que usam muito herança de implementação tendem a ter alta complexidade.
**Evidence:** 19.1, quinto parágrafo. `[external]` É o "problema da classe base frágil" (Mikhajlov e Sekerinski, ECOOP 1998). Ver [[wiki/concepts/heranca-vs-composicao]] e [[wiki/concepts/ocultamento-de-informacao]].
**Confidence:** alta quanto ao mecanismo; "tendem a ter alta complexidade" sem dado.

**Claim:** Use herança de implementação com cautela. Antes, veja se composição dá o mesmo benefício: pequenas classes auxiliares com a funcionalidade compartilhada, das quais as classes originais dependem. Se não houver alternativa, separe o estado do pai do estado das filhas: certas variáveis ficam inteiramente sob métodos do pai, e as filhas só as leem ou passam por outros métodos do pai. Isso é ocultamento de informação dentro da hierarquia.
**Evidence:** 19.1, sexto e sétimo parágrafos. `[external]` Coincide com "favoreça composição de objetos sobre herança de classes" do *Design Patterns* (GoF, 1994, cap. 1). `[skill: tech-mentor-backend]` `references/design-patterns.md` dá o mesmo remédio para *Parallel Inheritance Hierarchies* e apresenta o Decorator como "alternativa a herança".
**Confidence:** alta.

**Claim:** Os mecanismos da POO ajudam, mas não garantem bom design: classes rasas, de interface complexa ou com estado interno acessível de fora continuam gerando alta complexidade.
**Evidence:** 19.1, último parágrafo. Ver [[wiki/concepts/programacao-orientada-a-objetos]].
**Confidence:** alta.

**Claim:** O desenvolvimento ágil (fim dos anos 1990, formalizado numa reunião em 2001) é sobretudo processo, não design, mas o incremental e iterativo dele bate com o livro: não dá para visualizar um sistema complexo no início, então o bom design vem de incrementos que adicionam abstrações e refatoram as existentes com base na experiência.
**Evidence:** 19.2, primeiro e segundo parágrafos, retomando o cap. 1. `[external]` A reunião é a de Snowbird, Utah, em fevereiro de 2001, que produziu o Manifesto Ágil. Ver [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]].
**Confidence:** alta.

**Claim:** O risco do ágil é a programação tática: foca em funcionalidades e não em abstrações, e incentiva adiar decisões de design para ter software funcionando logo. Exemplo: "não implemente mecanismos de uso geral de cara; faça um mínimo de uso específico e refatore depois, quando souber que precisa". Isso vai contra a abordagem de investimento e pode acumular complexidade rápido.
**Evidence:** 19.2, terceiro parágrafo. O argumento citado é o [[wiki/concepts/yagni]] do XP, sem o nome. Ver [[wiki/concepts/programacao-tatica-vs-estrategica]].
**Confidence:** alta quanto ao texto; "rápido acúmulo" sem dado.

**Claim:** Os incrementos de desenvolvimento devem ser abstrações, não funcionalidades. Pode-se adiar todo pensamento sobre uma abstração até uma funcionalidade exigi-la; quando exigir, invista tempo para projetá-la de forma limpa e um tanto de uso geral (cap. 6).
**Evidence:** 19.2, último parágrafo. Ver [[wiki/concepts/incrementos-como-abstracoes]] (nova) e [[wiki/concepts/modulo-de-proposito-geral]].
**Confidence:** alta.

**Claim:** Antes, testes eram de um time de QA separado; com o ágil, os programadores passaram a testar o próprio código. Testes unitários são pequenos, focados num trecho de um método, rodam isolados de um ambiente de produção e costumam rodar com ferramenta de cobertura "para garantir que cada linha de código na aplicação seja testada". Testes de sistema (ou de integração) rodam a aplicação inteira em condições parecidas com produção e são mais escritos por QA.
**Evidence:** 19.3, primeiro e segundo parágrafos. Ver [[wiki/concepts/piramide-de-testes]] e [[wiki/concepts/testar-proprio-codigo]]. A ideia de cobertura de toda linha e o QA dono dos testes de sistema estão em Contradições.
**Confidence:** alta quanto ao texto; o retrato de quem escreve cada tipo é datado.

**Claim:** Testes, em especial unitários, têm papel de design porque facilitam a refatoração. Sem suíte, grandes mudanças estruturais são perigosas, os bugs só aparecem em produção, os desenvolvedores evitam refatorar e minimizam cada mudança, e a complexidade se acumula. Com boa suíte, refatoram com confiança e o design melhora.
**Evidence:** 19.3, terceiro parágrafo. É o mecanismo que faz [[wiki/concepts/refatoracao]] e o "manter-se estratégico" do cap. 16 viáveis. `[skill: tech-mentor-backend]` A "regra prática para refactoring seguro" de `references/design-patterns.md` começa por "escreva testes antes (ou confirme que existem)".
**Confidence:** alta quanto ao mecanismo.

**Claim:** Testes unitários dão mais cobertura de código que testes de sistema, então têm mais chance de revelar bugs.
**Evidence:** 19.3, quarto parágrafo. Afirmação sem dado; ver Contradições.
**Confidence:** média.

**Claim:** No Tcl, trocar o interpretador por um compilador de byte-code afetou quase todo o motor central; a suíte de testes unitários existente achou tantos bugs que só um apareceu depois do lançamento alpha.
**Evidence:** 19.3, último parágrafo. Relato do autor. `[external]` O compilador de byte-code saiu no Tcl 8.0, em 1997 (de memória, sem fetch).
**Confidence:** alta como relato; é um caso só.

**Claim:** No TDD, o desenvolvedor escreve os testes unitários antes do código, todos falham, e ele faz um passar de cada vez; quando todos passam, a classe está pronta.
**Evidence:** 19.4, primeiro parágrafo. Ver [[wiki/concepts/tdd]].
**Confidence:** alta quanto à descrição.

**Claim:** Ousterhout defende testes unitários, mas não TDD: ele foca em fazer funcionalidades específicas funcionarem, não em achar o melhor design. "Isso é programação tática pura e simples." É incremental demais: a todo momento é tentador inserir a próxima funcionalidade de qualquer jeito para o próximo teste passar, e não há um momento óbvio para pensar no design.
**Evidence:** 19.4, segundo parágrafo. A N.T. traduz *hack in* como "inserir de qualquer jeito" (a "gambiarra"). Ver [[wiki/concepts/programacao-tatica-vs-estrategica]] e [[wiki/concepts/emergent-design]]; o "não há momento para design" contra a etapa *refactor* está em Contradições.
**Confidence:** alta quanto à posição; opinião sem dado.

**Claim:** Ao descobrir a necessidade de uma abstração, não a crie em pedaços ao longo do tempo; projete-a de uma vez (ou o bastante para um conjunto razoavelmente abrangente de funções principais). Isso tende a dar um design limpo, de peças que se encaixam.
**Evidence:** 19.4, terceiro parágrafo, retomando a 19.2. Ver [[wiki/concepts/incrementos-como-abstracoes]] e [[wiki/concepts/projetar-duas-vezes]].
**Confidence:** alta.

**Claim:** Na correção de bug faz sentido escrever o teste antes: um teste que falha por causa do bug, depois a correção, depois o teste passando. Se o teste vier depois da correção, pode ser que ele nem acione o bug, e então não diz se a falha foi consertada.
**Evidence:** 19.4, último parágrafo. É o mesmo procedimento de [[wiki/concepts/provar-que-corrigiu]] e de *test-driven bug fixing* do xUnitPatterns, com um argumento a mais: a ordem prova que o teste é capaz de falhar. Ver [[wiki/concepts/test-first-development]].
**Confidence:** alta.

**Claim:** Padrões de projeto (iterador, observador...) foram popularizados pelo livro da GoF e substituem parte do processo de design: em vez de criar um mecanismo do zero, aplica-se um padrão consolidado. Na maior parte das vezes isso é bom, porque resolvem problemas comuns com soluções limpas e consensuais; quando um padrão cabe, é difícil inventar algo melhor.
**Evidence:** 19.5, primeiro e segundo parágrafos. Ver [[wiki/concepts/design-patterns]] e [[wiki/entities/gang-of-four]].
**Confidence:** alta.

**Claim:** O maior risco dos padrões é a aplicação excessiva: não force um problema num padrão quando uma abordagem própria é mais limpa. Padrão não melhora o sistema automaticamente, só quando cabe; "a noção de que os padrões de projeto são bons não significa necessariamente que quanto mais padrões, melhor".
**Evidence:** 19.5, último parágrafo. Ver [[wiki/concepts/over-engineering]] e [[wiki/concepts/abstraction-bloat]].
**Confidence:** alta.

**Claim:** Getters e setters (`getFoo`/`setFoo`) são populares em Java. O argumento a favor: permitem acrescentar depois, sem mudar a interface, lógica na leitura ou escrita (atualizar valores relacionados, notificar *listeners*, impor restrições).
**Evidence:** 19.6, primeiro e segundo parágrafos. Ver [[wiki/concepts/getters-e-setters]] (nova).
**Confidence:** alta.

**Claim:** Se for expor variáveis de instância, getters e setters fazem sentido, mas o melhor é não expor. Variável exposta é implementação visível, viola o ocultamento de informação e aumenta a interface. Getters e setters são métodos rasos (em geral uma linha): poluem a interface sem dar funcionalidade. Evite-os, e qualquer exposição de dados da implementação, o máximo possível.
**Evidence:** 19.6, terceiro parágrafo. Ver [[wiki/concepts/modulo-profundo]], [[wiki/concepts/ocultamento-de-informacao]] e [[wiki/concepts/encapsulamento]].
**Confidence:** alta quanto ao argumento.

**Claim:** Estabelecer um padrão leva os desenvolvedores a supor que ele é bom e a usá-lo ao máximo; foi o que aconteceu com getters e setters em Java.
**Evidence:** 19.6, último parágrafo. Mesma lógica da 19.5. Ver [[wiki/concepts/dogmatismo-em-metodologias]].
**Confidence:** média; explicação causal sem dado.

**Claim:** Diante de um novo paradigma, pergunte se ele de fato ajuda a minimizar a complexidade em sistemas grandes. Muitas propostas parecem boas na superfície e pioram a complexidade quando analisadas a fundo.
**Evidence:** 19.7, parágrafo único.
**Confidence:** alta quanto à recomendação.

## Contradições e nuances com a wiki

- **TDD "sem momento para design" × a etapa *refactor*.** O ciclo de [[wiki/concepts/tdd]] é red-green-**refactor**, e o terceiro passo existe justamente para melhorar o design depois que o teste passa. A 19.4 descreve o TDD só com os dois primeiros passos ("quando todos os testes passam, a classe está concluída"). Leitura da wiki: a crítica vale contra o TDD praticado sem refatoração, que é comum, e contra a escala do passo (um teste, uma funcionalidade); a resposta de [[wiki/entities/kent-beck]] seria que o design é feito continuamente no *refactor*. O que Ousterhout acrescenta é que refatorar aos pedaços não substitui projetar a abstração inteira de uma vez (19.4, terceiro parágrafo), e esse ponto o ciclo não responde.
- **Atribuição em [[wiki/concepts/tdd]].** A seção "TDD Guia Design de Código, Não Arquitetura" põe "the units of development should be abstractions, not features... design it all at once" ao lado do "TDD is dead" de [[wiki/entities/dhh]]. Pelo texto do cap. 19, a frase é de Ousterhout (19.2 e 19.4), não de DHH. Registrado na página.
- **Cobertura de toda linha.** A 19.3 descreve a ferramenta de cobertura como meio de garantir "que cada linha de código na aplicação seja testada", em tom de prática normal. A wiki já tem "100% de cobertura não é o objetivo" em [[wiki/concepts/tdd]] e [[wiki/concepts/teste-de-mutacao]] (cobertura mede execução, não verificação). Ousterhout descreve a prática, não a recomenda nem a discute.
- **Unitário × sistema.** "Unitários dão mais cobertura, logo acham mais bugs" ignora a classe de bugs que só aparece na integração, que é a defesa do [[wiki/concepts/teste-de-integracao-estreito-vs-amplo|teste de integração]] e do *testing trophy* em [[wiki/concepts/piramide-de-testes]]. E "testes de sistema são mais escritos por QA" é retrato de 2018 ou antes; hoje desenvolvedores escrevem testes de integração com banco real ([[wiki/concepts/testes-integracao-banco-real]]).
- **19.2 × YAGNI.** O conselho criticado na 19.2 ("mínimo de uso específico, refatore depois") é o [[wiki/concepts/yagni]]. A tensão já estava registrada lá pelo cap. 6; a conciliação continua a mesma: YAGNI sobre funcionalidade convive com interface um tanto geral; YAGNI sobre o formato da interface não.
- **Getters e setters × propriedades.** O argumento a favor ("pôr lógica depois sem mudar a interface") perde força em linguagens com propriedades (C#, Kotlin, Python `@property`, JavaScript `get`/`set`): dá para começar com campo público e trocar por acessor sem mudar quem lê. `[external]` Java 16+ tem `record` para portadores de dados imutáveis. Ver [[wiki/concepts/getter-e-setter-javascript]]. O ponto central de Ousterhout (não expor estado) independe da sintaxe. Leitura da wiki.
- **Getters como interface.** O início de [[wiki/concepts/encapsulamento]] trata getters e setters como a forma de a classe definir sua interface; a 19.6 diz o contrário. Já registrado lá pelo cap. 5; a 19.6 é a versão explícita.
- **Ágil × agilidade.** A 19.2 trata o ágil como focado em funcionalidades. [[wiki/concepts/manifesto-agil-como-adjetivo]] (Dave Thomas) e o manifesto em si não falam de funcionalidades contra abstrações; o foco em *features* vem das práticas (histórias de usuário, backlog). Leitura da wiki.
- **Resumo do livro completo confere.** O claim de cap. 19 em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] bate com o texto. Fala em dependências "bidirecionais"; a 19.1 não usa a palavra, mas descreve as duas direções (quem muda o pai olha as filhas, quem sobrescreve olha o pai).
- **Sem dados.** "Tendem a ter alta complexidade", "rápido acúmulo de complexidade", "mais probabilidade de revelar bugs" e "mais provável que produza um design limpo" são opinião; o único dado é o relato do Tcl.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/entities/gang-of-four]]
- [[wiki/entities/kent-beck]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]]
- [[wiki/concepts/incrementos-como-abstracoes]] (nova)
- [[wiki/concepts/getters-e-setters]] (nova)
- [[wiki/concepts/heranca-vs-composicao]]
- [[wiki/concepts/programacao-orientada-a-objetos]]
- [[wiki/concepts/ocultamento-de-informacao]]
- [[wiki/concepts/causas-de-complexidade-ousterhout]]
- [[wiki/concepts/encapsulamento]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]
- [[wiki/concepts/programacao-tatica-vs-estrategica]]
- [[wiki/concepts/yagni]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/piramide-de-testes]]
- [[wiki/concepts/tdd]]
- [[wiki/concepts/test-first-development]]
- [[wiki/concepts/provar-que-corrigiu]]
- [[wiki/concepts/emergent-design]]
- [[wiki/concepts/design-patterns]]
- [[wiki/concepts/getter-e-setter-javascript]]

## Open Questions

- Se os incrementos devem ser abstrações, como se estima e se entrega valor ao cliente num incremento que é só uma abstração? A 19.2 não liga a régua dela ao processo ágil que ela mesma descreve.
- Quanto da crítica ao TDD sobrevive a um TDD com a etapa *refactor* levada a sério e com testes no nível da classe ([[wiki/concepts/classe-como-unidade-de-teste]])?
- A recomendação de separar o estado do pai do das filhas (19.1) é, na prática, tornar as variáveis do pai privadas e dar às filhas só métodos protegidos? O livro não dá exemplo de código.
- "Evite getters e setters": em código de fronteira (DTOs, serialização, ORMs que exigem acessores), qual é a alternativa? O livro não trata o caso.

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]: o cap. 20 mostra que design limpo e desempenho são compatíveis: operações caras, medir antes e depois e [[wiki/concepts/projetar-em-torno-do-caminho-critico|projetar em torno do caminho crítico]], com o `Buffer` do RAMCloud. As classes rasas criticadas na 19.1 e na 19.6 também custam desempenho (20.1).

## Raw Quotes

> "Isso é programação tática pura e simples, com todas as suas desvantagens."

> "os incrementos de desenvolvimento devem ser abstrações, não funcionalidades."

> "a noção de que os padrões de projeto são bons não significa necessariamente que quanto mais padrões, melhor."
