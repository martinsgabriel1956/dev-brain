---
type: concept
title: "Efeito Colateral"
aliases: ["side effect", "efeitos colaterais", "funções puras"]
date_created: 2026-04-25
date_updated: 2026-12-04
source_count: 12
tags: [efeito-colateral, software-design, clean-code, funcional]
skill: tech-mentor-backend
status: stub
---

# Efeito Colateral

Um **efeito colateral** é qualquer coisa que uma função faz além de computar e retornar um valor: mutar estado externo, escrever no banco, enviar um e-mail, logar, chamar uma API.

## Funções puras vs. com efeitos

```typescript
// função pura — sem efeitos colaterais
function calcularTotal(itens: Item[]): number {
  return itens.reduce((acc, item) => acc + item.preco, 0);
}

// função com efeito colateral — muta estado externo
function fazerCompra(valor: number) {
  estadoGlobal.saldo -= valor; // efeito colateral: muta estado global
}
```

Funções puras são previsíveis: mesmo input → sempre mesmo output. Funções com efeitos colaterais dependem do estado do mundo.

## Quando efeitos colaterais são necessários

Sistemas úteis precisam de efeitos (persistir dados, enviar notificações, fazer requisições). O objetivo não é eliminar efeitos colaterais, mas **isolá-los e torná-los explícitos**:

- Efeitos no nível mais externo possível (controllers, use cases)
- Lógica de negócio sem efeitos (domain entities, transformações)
- Testes fáceis para código sem efeitos; mocks para código com efeitos

## Relações

- [[estado-compartilhado]] — mutar estado global é o efeito colateral mais problemático
- [[imutabilidade]] — dados imutáveis eliminam a classe de efeitos de mutação
- [[acoplamento]] — efeitos colaterais ocultos criam acoplamento implícito e imprevisível
- [[wiki/concepts/idempotencia]] — funções idempotentes têm efeitos colaterais controlados e repetíveis

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], o mesmo critério do vídeo anterior: `toString` e `concat` "não modificou o array principal", enquanto `push`, `pop`, `unshift` e `shift` mudam o original. A comparação ao vivo é `push(5)` contra `concat(6)`.

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], o par mais confundível: `slice` "não modifica o array principal" e `splice` "modifica o array principal". A aula pede "muito cuidado ao utilizar os dois".

## Efeito colateral na documentação de interface (Ousterhout, cap. 13)

A 13.5 de [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] dá uma definição pelo lado de quem chama: efeito colateral é "qualquer consequência do método que afeta o comportamento futuro do sistema, mas que não faz parte do resultado", como guardar um valor numa estrutura interna que outras chamadas vão ler ou gravar no sistema de arquivos. Todo efeito colateral deve estar no comentário de interface, porque a assinatura não o mostra.

## Key sources

- [[wiki/sources/acoplamento-abstracao-estado]]

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — `enableBlackFriday` só muta um `discount` global e não retorna nada: a ordem das chamadas altera o resultado. Ver [[wiki/concepts/dependencia-externa-oculta]].

## Key sources (adição 2026-10-09)

- [[wiki/sources/cqrs-quando-faz-sentido-cqs-bernardo-lobato]] — [[wiki/concepts/cqs]]: query não pode ter efeito colateral observável; exemplo `visualizarNotificacoes` que também marca como lida, separado em `obterNaoLidas` + `marcarComoLidas`

## No JavaScript Ninja, semana 2, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-unarios]], o critério na escala de um operador: `-x` "não causa efeito colateral. Se eu chamar o valor de x aqui, vai continuar sendo 3"; `++` e `--` "causam o efeito colateral" porque gravam o novo valor na variável ([[wiki/concepts/operadores-unarios-javascript]]).

## No JavaScript Ninja, semana 3, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto]], `pessoa.aniversario()` não devolve nada e muda `pessoa.idade`; `pessoa.nomeCompleto()` só devolve. O método com efeito altera o objeto compartilhado, visível por qualquer referência a ele.

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], o critério vai para os métodos de array: `join` "não modificou meu array", enquanto `reverse` e `sort` "têm efeito colateral" porque mudam "o array principal que você está aplicando esse método". `[external]` Como devolvem o próprio array, o efeito atinge toda referência a ele (verificado). `toSorted` e `toReversed` são as versões sem efeito.

## No JavaScript Ninja, semana 20, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]], a coleção viva de `getElementsByTagName` é chamada de efeito colateral: "aquela variável tem dois itens, e depois aquela variável [é] automaticamente alterada", o que "pode ser um problema [em] aplicações grandes". `[external]` O sentido é largo: a variável guarda sempre o mesmo objeto, que é uma vista viva do DOM; ninguém a reatribui. O risco prático é o mesmo do estado compartilhado mutável, e a saída da aula (`querySelectorAll`, estático) é a recomendada hoje ([[wiki/concepts/htmlcollection-e-nodelist]]).

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]], uma função que calcula `true`/`false` e só faz `console.log` tem efeito (imprimir) e nenhum resultado (`undefined`). "Funções devem sempre retornar valores": vale para funções que calculam; as que existem pelo efeito podem retornar `undefined`. O erro é misturar os dois papéis.

## Key sources (adição 2026-11-03)

- [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] — testar notificações exige não enviar e-mail de verdade ao cliente; Strategy com dependência injetada como solução
- [[wiki/sources/javascript-ninja-operadores-unarios]]: JavaScript Ninja, semana 2, vídeo 02: -x puro × ++/-- com efeito
- [[wiki/sources/javascript-ninja-metodos-de-objeto]]: JavaScript Ninja, semana 3, vídeo 02: aniversario com efeito × nomeCompleto puro
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: reverse e sort com efeito × join sem
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: concat sem efeito × push, unshift e shift com
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice sem efeito × splice com
- [[wiki/sources/javascript-ninja-js-no-browser-queryselector-e-colecoes-vivas]]: JavaScript Ninja, semana 20, vídeo 03: coleção viva do DOM como "efeito colateral"
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.5: definição de efeito colateral e obrigação de documentá-lo na interface
- [[wiki/sources/javascript-ninja-diferencas-entre-console-log-e-return]]: JavaScript Ninja, aula bônus, vídeo 05: função que imprime em vez de retornar
