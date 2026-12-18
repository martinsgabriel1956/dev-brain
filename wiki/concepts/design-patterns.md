---
type: concept
title: "Design Patterns"
aliases: ["padrões de projeto", "GoF", "Gang of Four patterns"]
date_created: 2026-05-16
date_updated: 2026-12-17
source_count: 15
tags: [design, arquitetura, padroes, programacao]
skill: tech-mentor-leadership
status: stable
---

# Design Patterns

Catálogo de soluções reutilizáveis para problemas recorrentes em design de software, popularizado pelo livro *Design Patterns: Elements of Reusable Object-Oriented Software* (1994) — os autores são conhecidos como Gang of Four (GoF): Gamma, Helm, Johnson, Vlissides.

## Origem

Inspirados no livro *A Linguagem de Padrões* de [[wiki/entities/christopher-alexander]] — arquiteto de construções físicas que compilou mais de 250 padrões de organização urbana. A ideia: padrões emergem da observação de centenas de construções e criam uma linguagem comum para descrever seus elementos.

**Antes de 1994**, bons softwares já eram produzidos sem formalização de patterns. O livro do GoF ganhou tração porque coincidiu com o crescimento do mercado Java — pattern-matching com orientação a objetos parecia uma novidade.

## Quando estudar

**Não no início.** [[wiki/entities/fabio-akita]] é direto: para iniciantes, Design Patterns ajuda muito pouco para quase nada. Os patterns são melhor compreendidos quando você já os viu emergir na prática — quando você reconhece o que está fazendo e só precisa de um nome.

A sequência correta:
1. Escrever muito código ([[wiki/concepts/aprendizado-por-exposicao]])
2. Ler muito código de outros
3. Observar repetições surgindo espontaneamente ([[wiki/concepts/pattern-recognition]])
4. *Então* estudar patterns formalmente — para nomear o que você já conhecia

Estudar patterns primeiro e tentar aplicar resulta em uso incorreto de todas as ferramentas.

## Exemplos de patterns clássicos

- **Visitor** — percorrer estruturas de objetos sem modificá-las
- **Observer** — notificação de mudança de estado
- **Builder** — construção incremental de objetos complexos
- **Chain of Responsibility** — passar request por uma cadeia de handlers
- **Repository** — abstrair o acesso a dados (popularizado no Rails via [[wiki/entities/martin-fowler]])
- **Active Record** — registro que conhece sua própria persistência ([[wiki/entities/martin-fowler]], PoEAA, 2003)

## Frameworks como implementações de patterns

Frameworks *são* manifestações de patterns em forma de código reutilizável:
- Frameworks de UI (UIKit, WPF) → Observer, MVC, Command
- Frameworks web (Rails, Laravel) → Active Record, Repository, Front Controller
- Frameworks de sistemas distribuídos (Elixir/OTP) → Supervisor, GenServer

Estudar a [[wiki/concepts/fundacao-tecnica|fundação]] antes de estudar frameworks torna o aprendizado de qualquer framework muito mais rápido.

## Pré-requisito: Modelagem OO

Antes de estudar design patterns é obrigatório dominar [[modelagem-orientada-a-objetos]] — saber o que vira classe, o que vira atributo e como os objetos se relacionam. Sem esse fundamento, o dev não tem critério para avaliar quando um pattern é adequado. O resultado é [[over-engineering]]: patterns aplicados em todo lugar sem problema correspondente.

## Recorte prático: cinco padrões

[[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] seleciona [[wiki/concepts/strategy-pattern|Strategy]], [[wiki/concepts/observer-pattern|Observer]], [[wiki/concepts/adapter-pattern|Adapter]], [[wiki/concepts/finite-state-machine|máquina de estados]] e [[wiki/concepts/retry-backoff|retry]] com [[wiki/concepts/circuit-breaker|circuit breaker]]. Só os três primeiros são do catálogo GoF: os outros usam "design pattern" no sentido amplo de solução recorrente. A fonte não diz quando não aplicar, e é aí que entra [[wiki/concepts/over-engineering]].

## Equivalente em interface

O design de interface tem seu próprio catálogo, com a mesma justificativa de linguagem comum: [[wiki/concepts/padroes-de-interface]], catalogados pelo [[wiki/entities/ui-patterns-com]] ([[wiki/sources/ui-patterns-com-biblioteca-de-padroes]]).

## No JavaScript Ninja, semana 19, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-regexp]], o fecho do bloco de regex anuncia: "em breve vamos começar a falar de teste, de design pattern em JavaScript".

## Padrões como consistência (Ousterhout, cap. 17)

Em [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]], padrões de projeto (o exemplo é model-view-controller) são um dos níveis de consistência: usar um padrão existente acelera, aumenta a chance de funcionar e deixa o código óbvio para quem conhece o padrão. A 17.3 põe o limite: aplicar um padrão a uma tarefa que não se encaixa nele gera complexidade e confusão. O autor remete à 19.5 para a crítica completa ao uso por hábito ([[wiki/sources/filosofia-do-design-de-software-livro-completo]]). A tradução usa "padrões de projeto" e mantém MVC em inglês.

## No JavaScript Ninja, semana 29 (Fernando Daciuk)

Os design patterns anunciados desde a semana 19 começam pelo [[wiki/concepts/module-pattern|module pattern]] ([[wiki/sources/javascript-ninja-module-pattern]]) e pelo [[wiki/concepts/revealing-module-pattern|revealing module pattern]] ([[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]), padrões de linguagem do JavaScript ES5 e não do catálogo GoF.

## O risco é aplicar demais (Ousterhout, cap. 19)

A 19.5 de [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]]: padrões são uma alternativa ao design (aplicar uma solução consolidada em vez de inventar), e quase sempre é bom; quando um padrão cabe, é difícil fazer melhor. O risco é forçar o problema no padrão quando uma solução própria seria mais limpa: "quanto mais padrões, melhor" não se segue. A 19.6 dá o caso de getters e setters em Java ([[wiki/concepts/getters-e-setters]]). Ver [[wiki/concepts/over-engineering]].

## "A maioria é antipadrão" (Yegor Bugayenko)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] diz de passagem que a maior parte dos padrões do GoF é antipadrão, porque factory, singleton e afins não representam nada do mundo real. O mesmo post depende de dois deles, [[wiki/concepts/decorator-pattern]] e [[wiki/concepts/template-method-pattern]]. `[external]` Em [post de 2016](https://www.yegor256.com/2016/02/03/design-patterns-and-anti-patterns.html) ele avalia um a um: aprova Decorator, Composite, Adapter e Strategy, acha Abstract Factory aceitável, e reprova Singleton, Facade, Builder e Template Method. A nota individual é bem mais branda que o "a maioria".

## Key Sources

- [[wiki/sources/akita-como-aprender-programacao]] — quando *não* estudar patterns; origem em Christopher Alexander; relação com GoF e Java; patterns como nomes para o que você já fazia
- [[wiki/sources/aprender-antes-de-aplicar-fundamentos-e-otimizacao-prematura]] — modelagem OO como pré-requisito; over-engineering como sintoma de pular estágios
- [[wiki/sources/arquitetura-limpa-na-pratica]] — [[wiki/concepts/template-method-pattern|Template Method]] implementado via composição (não herança) num controlador web, citando a recomendação do próprio livro GoF de favorecer composição sobre herança
- [[wiki/sources/recriando-zustand-javascript-puro-sem-provider]] — [[wiki/concepts/observer-pattern|Observer]] e [[wiki/concepts/singleton-pattern|Singleton]] combinados para recriar o mecanismo central do [[wiki/concepts/zustand|Zustand]] com JavaScript puro
- [[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] — [[wiki/concepts/factory-pattern|Factory]] e [[wiki/concepts/observer-pattern|Observer]] usados lado a lado como dois estágios progressivos de desacoplamento (não como escolhas concorrentes), numa refatoração incremental de um jogo em JavaScript
- [[wiki/sources/extrair-melhor-codigo-de-agentes-ia-planejamento-plan-mode-skills]] — catálogo do [[wiki/entities/refactoring-guru|Refactoring Guru]] empacotado como `references/design-patterns.md` de uma skill, para a IA escolher e aplicar o pattern certo em refatorações
- [[wiki/sources/design-pattern-decorator-renato-augusto]] — [[wiki/concepts/decorator-pattern|Decorator]] (estrutural) ensinado via pipeline de `ImageProcessor`, com foco em composição recursiva e Open/Closed
- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — recorte prático com cinco padrões; mistura GoF com padrões de resiliência e máquina de estados
- [[wiki/sources/ui-patterns-com-biblioteca-de-padroes]] — padrões de interface como linguagem comum entre designers, paralelo aos patterns de software
- [[wiki/sources/javascript-ninja-objeto-regexp]]: JavaScript Ninja, semana 19, vídeo 03: design patterns em JS anunciados
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.1 e 17.3: padrão como consistência (MVC); padrão forçado onde não cabe gera complexidade
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: module pattern
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: revealing module pattern
- [[wiki/sources/filosofia-do-design-de-software-cap-19-tendencias-de-software]] — 19.5: padrões quando cabem; aplicação excessiva como risco
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — GoF como antipadrão, com exceções
