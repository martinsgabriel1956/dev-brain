---
type: concept
title: "Programação Tática vs. Estratégica"
aliases: ["programação tática", "programação estratégica", "tactical programming", "strategic programming", "tactical vs strategic programming", "mentalidade de investimento"]
date_created: 2026-11-25
date_updated: 2026-12-03
source_count: 11
tags: [design, ousterhout, tech-debt, programacao-tatica, programacao-estrategica, cultura-de-engenharia]
skill: tech-mentor-backend
status: draft
---

# Programação Tática vs. Estratégica

## TL;DR

São as duas mentalidades com que, segundo [[wiki/entities/john-ousterhout]], se aborda uma tarefa de programação ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]). A **tática** quer que a tarefa funcione o mais rápido possível e aceita, a cada vez, uma pequena complexidade ou gambiarra. A **estratégica** trata código que funciona como requisito mínimo: o objetivo é "um excelente design, que por acaso também funciona", porque a maior parte do código futuro vai estender o que existe. A estratégica custa de 10 a 20% a mais no começo e, pela opinião do autor, se paga em 6 a 18 meses.

## Tática

- Imediatista: planejar o futuro não é prioridade.
- Cada concessão parece razoável isoladamente, e é assim que a [[wiki/concepts/complexidade-incremental]] se acumula.
- Se reforça sozinha: quando os atalhos começam a doer, a próxima funcionalidade parece mais urgente que refatorar, e os remendos pedem mais remendos.
- O extremo é o [[wiki/concepts/tornado-tatico]].

## Estratégica

Exige **mentalidade de investimento**, em doses pequenas e contínuas (não um projeto inicial gigante, que seria cascata: [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]).

| Tipo | Exemplos do livro | Na wiki |
|---|---|---|
| Proativo | tentar alternativas de design para cada classe nova; imaginar como o sistema vai mudar; escrever boa documentação | [[wiki/concepts/projetar-duas-vezes]], [[wiki/concepts/comentarios-como-ferramenta-de-design]] |
| Reativo | ao descobrir um erro de design, consertá-lo em vez de ignorar ou remendar | [[wiki/concepts/refatoracao]], [[wiki/concepts/boy-scout-rule]] |

## Quanto investir

- **10 a 20%** do tempo total de desenvolvimento. Em alguns meses o ganho de velocidade cobre os investimentos novos, e eles "se tornam gratuitos".
- **Cruzamento das curvas** (Figura 3.1): entre 6 e 18 meses, porque depois de alguns meses os desenvolvedores esquecem o que tinham em mente e o código complexo passa a custar caro.
- As duas cifras são opinião do autor, que diz não ter dados. A figura é qualitativa.

## Onde a ideia aparece de novo no livro

- **Cap. 16:** ao modificar código existente, ser estratégico é deixar o sistema com a estrutura que teria se tivesse sido projetado com aquela mudança em mente ([[wiki/concepts/refatoracao]]).
- **Cap. 19:** agile focado em funcionalidades, e TDD em especial, pode deslizar para a tática ([[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]]).

## Relação com outros conceitos

- [[wiki/concepts/tech-debt-como-ferramenta]]: a programação tática é como Ousterhout explica a dívida técnica. Ele é mais restritivo que o quadrante de Fowler: diz que a maior parte da dívida nunca é quitada e não abre exceção para a dívida prudente e deliberada.
- [[wiki/concepts/folga-de-capacidade-slack]]: a folga de ~20% chega a uma proporção parecida por outro caminho (capacidade reservada no time, não investimento embutido em cada tarefa).
- [[wiki/concepts/mvp]] e [[wiki/concepts/lean-startup]]: tensão. O MVP corta escopo; a tática corta cuidado. Um MVP estratégico é possível (leitura da wiki).

## Uso geral como investimento (cap. 6)

[[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] compara a abordagem de uso geral com a mentalidade de investimento do cap. 3: um pouco mais de tempo agora para economizar depois (6.1). O autor acrescenta que, no caso da classe de texto, a versão geral nem custa mais: dá menos trabalho e tem menos código. Ver [[wiki/concepts/modulo-de-proposito-geral]].

## Cap. 11: o custo do investimento proativo (2026-12-01)

[[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] dá o preço de um dos investimentos proativos da tabela acima: uma ou duas horas para comparar alternativas de uma classe, pouco perto dos dias ou semanas de implementação. O aparte sobre pessoas inteligentes que implementam a primeira ideia descreve o hábito tático por outro ângulo. Ver [[wiki/concepts/projetar-duas-vezes]].

## Comentários como investimento (cap. 12)

A 12.2 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) aplica a mentalidade de investimento à documentação: se ela puder perder prioridade, nunca será escrita, porque sempre haverá algo que parece mais urgente. O custo estimado é de no máximo ~10% do tempo de desenvolvimento (digitar comentários no mesmo tempo que digitar código), e os comentários de alto nível escritos durante o design "se pagam imediatamente". É estimativa do autor, sem dado.

## Nomes como investimento (cap. 14)

A 14.7 de [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] põe a escolha de nomes na mentalidade de investimento: um pouco de tempo agora deixa o código mais fácil depois e reduz bugs. A habilidade também é investimento: no começo é lento e frustrante, com prática quase não custa. A 14.1 mostra o outro lado: `block`, o primeiro nome que servia, custou seis meses de caça a um bug.

## Comentar primeiro como hábito estratégico (cap. 15)

[[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] fecha o argumento dos comentários pelo lado do hábito. Na 15.1, adiar a documentação segue a lógica tática: sempre há um bug ou uma funcionalidade que parece mais importante, e o resultado é mais código não documentado. Na 15.4, para quem programa de forma estratégica ("seu objetivo principal é ter um excelente design em vez de apenas escrever um código que funcione"), comentar é divertido, porque é como se acham os melhores designs. A N.T. da 15.3 traduz *hacking code* como "escrevendo código no improviso"; é o modo tático. Custo estimado na 15.5: ~5% do tempo, contra ~10% na conta da 12.2, com outra premissa.

## Manter-se estratégico ao modificar código (cap. 16)

A 16.1 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] aplica a distinção à manutenção: "qual a menor alteração possível que resolve?" é a pergunta tática, e cada alteração mínima deixa casos especiais e dependências. A versão estratégica: ao terminar, o sistema tem a estrutura que teria se tivesse sido projetado com a mudança em mente. O autor admite exceções de prazo (três meses contra duas horas) e de impacto em outras equipes, mas pede a pergunta "é o melhor que posso fazer, dadas as restrições?" e uma fração do esforço da organização reservada para limpeza.

## Consistência como investimento (cap. 17)

A 17.4 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] fecha: consistência é "outro exemplo da mentalidade de investimento". O custo é definir convenções, escrever verificadores, procurar precedentes e educar nas revisões; o retorno é código mais óbvio e menos bugs. A 17.2 traz uma restrição que a 16.1 não tinha: "ideia melhor" não justifica trocar uma convenção; só informação nova e disposição para atualizar todos os usos antigos ([[wiki/concepts/consistencia-no-design-de-software]]).

## Ágil e TDD como tática (cap. 19)

[[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] usa a distinção para avaliar processos. O ágil tende ao tático porque foca em funcionalidades e adia o design (19.2); o TDD é "programação tática pura e simples", porque a cada passo é tentador inserir a próxima funcionalidade de qualquer jeito para o teste passar (19.4). A saída estratégica: quando uma abstração for necessária, projetá-la de uma vez ([[wiki/concepts/incrementos-como-abstracoes]]). A 19.3 mostra o outro lado: testes unitários sustentam o investimento, porque sem eles ninguém refatora.

## O balanço final (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] fecha o livro com a mentalidade de investimento. O custo: trabalho extra no início e, para quem ainda aprende, ritmo mais lento; quem só quer o código funcionando já acha design "penoso e enfadonho" (a tática vista de dentro). O retorno: módulos reutilizados, documentação útil meses depois, e a própria habilidade, que faz o bom design não levar "muito mais tempo" que o *quick-and-dirty*. Não contradiz os 10 a 20% do cap. 3: a diferença encolhe com a experiência. Nenhum dos dois números tem dado. `[skill: tech-mentor-backend]` O quadrante de dívida técnica (Fowler) chama a tática de dívida deliberada e imprudente; Ousterhout não a gerencia como dívida, pede pagar à vista.

## Key Sources

- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: texto do cap. 3, primeira mão
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]: resumo do cap. 3 e as retomadas nos caps. 16 e 19
- [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] — 6.1: uso geral comparado à mentalidade de investimento
- [[wiki/sources/filosofia-do-design-de-software-cap-11-projete-duas-vezes]] — custo de projetar duas vezes (uma ou duas horas por classe) como investimento proativo
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — 12.2: comentários como investimento, custo de ~10%
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — 14.1 e 14.7: nomes como investimento; o custo do nome "razoavelmente próximo"
- [[wiki/sources/filosofia-do-design-de-software-cap-15-escreva-os-comentarios-primeiro]] — 15.1 e 15.4: adiar comentários como hábito tático; comentar como prazer de quem programa estrategicamente
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.1: "menor alteração possível" como pergunta tática; exceções de prazo
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.4: consistência como investimento; 17.2: não trocar convenção por "ideia melhor"
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.2 e 19.4: ágil e TDD como programação tática
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: custo inicial, retorno e habilidade que encolhe a diferença; balanço final do livro
