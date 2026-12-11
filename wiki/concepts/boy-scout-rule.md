---
type: concept
title: "Boy Scout Rule"
aliases: ["regra do escoteiro", "leave the campground cleaner", "deixe o código mais limpo do que encontrou"]
date_created: 2026-07-09
date_updated: 2026-12-11
source_count: 8
tags: [craftsmanship, tech-debt, refactoring, clean-code, principios]
skill: tech-mentor-leadership
status: stable
---

## Definição

Princípio emprestado dos escoteiros americanos — *"deixe o acampamento mais limpo do que você o encontrou"*. Popularizado na comunidade de programação por [[wiki/entities/uncle-bob]]: a prática de deixar o código um pouco mais limpo a cada mudança feita numa base de código existente, mesmo que a limpeza não faça parte do escopo pedido.

## Por Que Funciona

A qualidade do código degrada naturalmente com o tempo — cada mudança tende a acumular pequenas imprecisões (nomes ruins, duplicação, acoplamento). Essa degradação é [[wiki/concepts/tech-debt-como-ferramenta|dívida técnica]] inadvertida.

A Boy Scout Rule ataca essa dívida de forma incremental e contínua, em vez de esperar por um "projeto de refactoring" dedicado — que segundo a literatura de gestão técnica raramente é aprovado ou termina bem.

## Exemplo

Tarefa: alterar um valor dentro de uma função. O escopo pedido é só isso. Mas o dev percebe que os nomes das variáveis da função não são claros.

- **Sem a regra:** faz só o que foi pedido, ignora o resto.
- **Com a regra:** faz o que foi pedido *e* renomeia as variáveis, já que está ali mesmo.

Não se limita a nomes — qualquer melhoria pequena e segura (extrair uma função, remover um comentário morto, corrigir uma indentação) conta.

## Limites do Princípio

- Não é licença para expandir o escopo do PR indefinidamente — a melhoria deve ser pequena e não deve arriscar quebrar o comportamento existente.
- Difere de refactoring dedicado: a Boy Scout Rule é sempre acoplada a uma mudança que já estava sendo feita por outro motivo, não é uma tarefa própria. [[wiki/sources/o-que-e-refatoracao-quando-usar]] chama esse mesmo tipo de aproveitamento de "refatoração oportunista" — a diferença é de escala: a Boy Scout Rule cobre micro-limpezas (nomes, comentário morto), enquanto a refatoração oportunista pode envolver restruturar um método inteiro antes de estender uma feature parecida.
- Complementar, não substituto, de estratégias maiores de pagamento de dívida técnica como [[wiki/concepts/strangler-fig-pattern]] ou debt sprints.

## Relação com Outros Princípios

- [[wiki/concepts/tech-debt-como-ferramenta]] — a Boy Scout Rule é uma das estratégias de pagamento contínuo citadas no Quadrante de Fowler (dívida inadvertida-prudente sendo corrigida aos poucos).
- [[wiki/concepts/code-review]] — revisores podem usar a regra como critério: "o PR deixou o código pior, igual ou melhor do que estava?"
- [[wiki/concepts/tdd]] — no ciclo Red-Green-Refactor, a etapa final de *refactor* (limpar nomes, remover duplicação, dividir métodos depois de já ter passado no teste) é, em essência, a Boy Scout Rule aplicada dentro do próprio ciclo de escrita de código, não só em revisão posterior.

## O Custo de Não Aplicar a Regra: Caso Knight Capital

[[wiki/sources/tech-debt-guia-completo-gestao-metricas]] cita [[wiki/entities/knight-capital]] como o exemplo extremo do risco oposto: código morto que deveria ter sido deletado (a própria regra — "viu código morto, delete") permaneceu no sistema e foi reativado por engano num deploy em 2012, causando perda estimada em centenas de milhões de dólares em cerca de 45 minutos. Reforça que a regra não é só estética de código — pequenas limpezas não feitas se compõem, para o lado ruim, do mesmo jeito que se compõem para o lado bom quando aplicadas.

## Relação com Fatores Não Técnicos de Código Ruim

[[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] não cita a Boy Scout Rule nominalmente, mas o mesmo espírito aparece na conclusão da fonte: a diferença entre dívida técnica aceitável e negligência não é "ter tomado o atalho" — é **registrar** o atalho e ter disciplina de voltar para pagá-lo, o mesmo princípio de pagamento contínuo que sustenta esta regra. Ver [[wiki/concepts/fatores-nao-tecnicos-qualidade-de-codigo]].

## Investimento reativo (Ousterhout)

A 3.2 de *A Philosophy of Software Design* descreve a mesma disciplina sem usar o nome: quem programa de forma estratégica faz "pequenas melhorias contínuas no design do sistema" e, ao descobrir um problema de design, não o ignora nem aplica só um remendo ([[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]], [[wiki/concepts/programacao-tatica-vs-estrategica]]). A diferença de escopo: a regra fala de qualquer limpeza no trecho tocado; Ousterhout fala de corrigir erros de **design**, o que pode ir além do trecho.

## "Se não melhora, piora" (Ousterhout, cap. 16)

A 16.1 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] vai além da regra: "sempre que modificar qualquer código, tente encontrar uma maneira de melhorar o design do sistema pelo menos um pouco", e "se você não está melhorando o design, provavelmente o está piorando". A regra admite deixar o código como estava; Ousterhout diz que isso, na prática, não existe. A skill lista a regra ao lado de *Debt Sprint* e contra o "refactoring project de 6 meses com feature freeze" ([skill: tech-mentor-backend, `references/software-craftsmanship.md`]); o exemplo de três meses da 16.1 vai na mesma direção (alternativa de dias agora, o resto agendado).

## Amortizar o principal aos poucos (Fowler)

Em [[wiki/sources/technical-debt-martin-fowler]], Fowler recomenda pagar o principal da dívida gradualmente: gastar uns dois dias a mais na primeira feature para limpar parte do [[wiki/concepts/cruft]], baixando os juros das próximas. A vantagem que ele aponta é a mesma da regra: limpando o que se toca, o esforço vai sozinho para as áreas que mais mudam, que são as que mais precisam.

## Key Sources

- [[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] — mesmo princípio de disciplina de pagamento contínuo, sem citar a regra nominalmente
- [[wiki/sources/5-principios-que-mudaram-como-programador]]
- [[wiki/sources/o-que-e-refatoracao-quando-usar]] — distingue Boy Scout Rule (micro-limpeza acoplada a qualquer mudança) de [[wiki/concepts/refatoracao|refatoração oportunista]] (reestruturação maior, mas ainda aproveitando trabalho que já seria feito)
- [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] — caso Knight Capital como custo extremo de não seguir a regra; Red-Green-Refactor como o ciclo TDD onde a etapa de refactor já é a própria Boy Scout Rule
- [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] — defende enforçar a regra no code review ("nenhum PR deixa o código pior") com hotfix como única exceção; prazo apertado não é justificativa para gambiarra
- [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]]: 3.2, investimento reativo como a mesma disciplina sem o nome
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.1: "se não está melhorando o design, provavelmente o está piorando"
- [[wiki/sources/technical-debt-martin-fowler]] — amortização gradual do principal concentra a limpeza onde o código mais muda
