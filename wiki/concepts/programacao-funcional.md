---
type: concept
title: "Programação Funcional"
aliases: ["functional programming", "FP", "paradigma funcional"]
date_created: 2026-05-31
date_updated: 2026-12-10
source_count: 17
tags: [programacao-funcional, imutabilidade, efeitos-colaterais, clojure, scala, paradigma]
skill: tech-mentor-backend
status: stable
---

# Programação Funcional

## TL;DR

Paradigma que trata computação como avaliação de funções matemáticas puras. Proíbe (ou torna explícito) estado mutável e efeitos colaterais. Resolve estruturalmente as principais fontes de [[complexidade-acidental]] em sistemas grandes.

## Princípios Centrais

### Funções Puras
Dado o mesmo input, sempre retorna o mesmo output. Sem efeitos colaterais.

```clojure
; Função pura — determinística
(defn calcular-preco [item desconto]
  (* (:preco item) (- 1 desconto)))

; Impura — efeito colateral escondido (envia email, salva no banco)
(defn calcular-preco! [item desconto]
  (let [preco (* (:preco item) (- 1 desconto))]
    (send-email! ...)     ; efeito colateral inesperado
    (save-db! ...)        ; efeito colateral inesperado
    preco))
```

### [[wiki/concepts/imutabilidade]]
Variáveis não mudam após criadas. Elimina toda uma classe de bugs de estado compartilhado.

### [[wiki/concepts/efeitos-colaterais]] Explícitos
Efeitos colaterais existem (I/O é inevitável), mas são declarados explicitamente e empurrados para as periferias do sistema.

## Por que Resolve Complexidade

A programação funcional força:
1. **Funções pequenas** com responsabilidade única
2. **Composição** em vez de herança e estado compartilhado
3. **Testabilidade** — funções puras são testadas com input/output, sem mocks
4. **Raciocínio local** — você entende uma função sem ler o sistema todo

## Linguagens

| Linguagem | Nível Funcional | JVM |
|-----------|----------------|-----|
| [[clojure]] | 100% funcional | ✅ |
| Haskell | 100% puro | ❌ |
| Scala | Multi-paradigma | ✅ |
| Kotlin | Multi-paradigma | ✅ |
| Elixir | Funcional | ❌ |

## Conexão com DDD e Event Sourcing

[[ddd]] + programação funcional são complementares:
- Domínio puro no centro = funções puras sem efeitos colaterais
- Adapters na borda = onde os efeitos colaterais são explicitamente isolados

[[wiki/concepts/event-sourcing]] é naturalmente funcional: `estado_atual = reduce(eventos, estado_inicial)`.

## Código Envelhece como Vinho

Sistemas funcionais com [[ddd]] e [[wiki/concepts/event-sourcing]] têm menor taxa de degradação. Contraste com sistemas Java/Ruby OO tradicionais onde mutabilidade acumulada vira legado intocável — "código que envelhece como leite".

## Uso no Nubank

O [[nubank]] escolheu [[clojure]] (Lisp funcional sobre JVM) como linguagem principal baseado explicitamente nos benefícios de [[imutabilidade]] e controle de [[efeitos-colaterais]] para sistemas financeiros de alta escala.

## Influência sobre linguagens orientadas a objetos

[[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] lembra as raízes no cálculo lambda e em Lisp, e cita lambdas e streams em Java como influência funcional sobre linguagens tradicionalmente associadas à [[wiki/concepts/programacao-orientada-a-objetos|POO]]. Segundo o autor, conhecer FP valia pouco profissionalmente nas décadas de 1990 e 2000, comparado a dominar POO.

## No JavaScript Ninja, semana 13, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-foreach-every-some]], o `forEach` é apresentado como o `for` "de uma forma mais funcional", e `every` como "um predicado do array". `[external]` O `forEach` só existe para efeito colateral (devolve `undefined`); o estilo funcional de verdade começa com `every`/`some` e, no vídeo seguinte, `map` e `filter`.

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], `map` transforma e `filter` seleciona sem mudar o original, e os dois se encadeiam. `[external]` A cadeia percorre o array uma vez por método; `flatMap`, `reduce` ou os iteradores do ES2025 fazem numa volta (verificado).

## Key Sources

- [[wiki/sources/nubank-clojure-datomic-event-sourcing]]

## No JavaScript Ninja, semana 7, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], a primeira menção no curso: guardar uma função num array e chamá-la depois é "algumas coisas de programação funcional no JavaScript"; passar função por parâmetro fica "mais para frente" ([[wiki/concepts/funcoes-de-primeira-classe]]).

## No JavaScript Ninja, semana 8, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], o fecho anuncia o próximo vídeo: "a gente fala um pouquinho sobre a programação funcional em JavaScript". A aula prepara o terreno lembrando que função é objeto e mantendo as anônimas para "alguns casos específicos".

## No JavaScript Ninja, semana 8, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] define o paradigma como "uma forma de você programar" em que os programas "são baseados em funções, ou nas características que as funções têm", e o liga às funções de primeira classe do JavaScript. É uma definição mais larga que a desta página: funções de primeira classe são o pré-requisito da linguagem; pureza, imutabilidade e efeitos explícitos são a disciplina do estilo, que JavaScript permite mas não impõe (leitura da wiki). A aula contrasta com Java, "executando linha a linha"; `[external]` Java tem lambdas e streams desde a versão 8 (2014).

## No JavaScript Ninja, semana 8, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], a parte 2 da introdução: funções que retornam funções como "uma das coisas que o poder de uma linguagem funcional nos permite fazer", com o `adder` curried. A aula opõe isso às linguagens em que "você só consegue escrever programação imperativa". `[external]` O recurso necessário é função de primeira classe com [[wiki/concepts/closure-javascript|closure]], que linguagens imperativas como JavaScript, Python e Java 8+ têm; C não. Ver [[wiki/concepts/currying]].

## No JavaScript Ninja, semana 8, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], fecho da série: passar função por parâmetro é "o poder que a gente tem utilizando o formato de programação funcional", e o tema volta "muito" nas cerca de 30 aulas do curso. `[external]` Com o vídeo anterior, a série mostra os dois lados de [[wiki/concepts/funcao-de-ordem-superior|função de ordem superior]] sem dar o nome.

## No JavaScript Ninja, semana 9, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-funcoes]], o curso promete "bastante coisa funcional" nas próximas aulas e desafios, depois da dificuldade com o desafio 8, e segue com escopo de funções.

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]], `reduce` fecha o trio `map`/`filter`/`reduce`: reduz o array "a um único item" sem alterá-lo, e `reduceRight` faz a mesma dobra da direita para a esquerda.

## Disciplina sobre a atribuição (Martin)

Para [[wiki/entities/uncle-bob]], a funcional é o paradigma que tira a atribuição: o valor de um símbolo não muda ([[wiki/concepts/imutabilidade]]). Na arquitetura, ela disciplina onde ficam os dados e como são acessados ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]; [[wiki/concepts/paradigmas-de-programacao]]).

## Os quadrados em Java e em Clojure (aula 10 de Otávio Lemos)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]], o exemplo do cap. 6 de Martin: em Java, um laço muda a variável `i`; em [[wiki/entities/clojure]], `println`, `take`, `map` e `range` aplicados à lista infinita de inteiros, lidos de trás para frente, sem variável que mude. O argumento arquitetural é a [[wiki/concepts/concorrencia]]: sem variável mutável não há [[wiki/concepts/race-condition]] nem [[wiki/concepts/deadlock]]. Daí a [[wiki/concepts/segregacao-de-mutabilidade]].

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], programação funcional como próximo passo depois do curso: "uma forma de você pensar", que o JavaScript permite por ter [[wiki/concepts/funcoes-de-primeira-classe|funções de primeira classe]], [[wiki/concepts/funcao-de-ordem-superior|alta ordem]] e composição, numa linguagem multiparadigma.

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — o vídeo cita a tração de FP (funções autocontidas, sem side effects) e traços de FP em Python/TypeScript; ver [[wiki/concepts/dependencia-externa-oculta]].
- [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] — FP como paradigma paralelo à POO e influência posterior sobre Java e TypeScript
- [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]]: JavaScript Ninja, semana 3, vídeo 01: funções de primeira classe, só a atribuição (ver [[wiki/concepts/funcoes-de-primeira-classe]])
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: prévia de programação funcional com função no array
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: anuncia programação funcional para o vídeo seguinte
- [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]]: JavaScript Ninja, semana 8, vídeo 02: FP como "baseada em funções"; primeira classe como pré-requisito
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: retorno de funções e currying como poder funcional
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: função como parâmetro; fecho da série
- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: JavaScript Ninja, semana 9, vídeo 01: mais programação funcional prometida para as próximas aulas
- [[wiki/sources/javascript-ninja-arrays-foreach-every-some]]: JavaScript Ninja, semana 13, vídeo 03: forEach "mais funcional"; every como predicado
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: map, filter e encadeamento
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce e reduceRight
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-5-breve-historia-da-computacao]]: cálculo lambda (1936) e Lisp (1958): o primeiro paradigma a nascer, o último a ser adotado
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: disciplina sobre a atribuição; gerencia onde ficam e como se acessam os dados
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: programação funcional como próximo passo
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: quadrados em Java e Clojure; imutabilidade contra problemas de concorrência
