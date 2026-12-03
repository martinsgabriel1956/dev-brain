---
type: source
title: "Entendendo o ciclo Red, Green, Blue (JavaScript Ninja, semana 33, vídeo 03)"
aliases: ["JS Ninja Red Green Blue", "03 - Entendendo o escopo Red - Green - Blue (semana 33)", "JS Ninja baby steps"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, tdd, red-green-refactor, baby-steps, fake-it, triangulation, chai, expect, error, undefined, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-red-green-blue.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Entendendo o ciclo Red, Green, Blue (JavaScript Ninja, semana 33, vídeo 03)

## TL;DR

Terceiro vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Quatro voltas do ciclo de [[wiki/concepts/tdd|TDD]] sobre o `sum`, cada uma com o menor código que passa.

- **Red, Green, Blue (Refactor):** vermelho é o teste que quebra; verde, o que passa (o [[wiki/entities/mocha|Mocha]] pinta de verde); o refactor "vai manter tudo funcionando".
- **`expect(sum(1, 9)).to.equal(10)`** falha com "expected undefined to equal 10": função sem `return` devolve `undefined`.
- **Green com `return 10`:** "Mas essa função não deveria somar?" Não ainda: o teste só pede 10 para 1 e 9.
- **Mais testes = melhor documentação:** a lista de `it` "você encara [como] uma documentação".
- **`sum(2, 3)` deveria ser 5** quebra o `return 10` e força `return num1 + num2`. "Os próximos testes [...] não devem quebrar os anteriores."
- **Erro com um parâmetro só:** `expect(sum(1)).to.be.an('error')`; o código ganha `if (!num1 || !num2) return new Error('Passe dois números por parâmetro')`.
- **Erro se não for número:** `sum('a', 'b')` concatena em `'ab'`, e o teste vermelho fica para o vídeo 04.

## Key Claims

### O ciclo

- "O Red vai ser o teste que você vai escrever, que vai quebrar [...] E o verde é um teste que vai passar."
- "Você lembra que uma função em JavaScript, quando ela não tem retorno, ela retorna `undefined`."
- "Agora preciso escrever com um mínimo de código possível [...] retornando simplesmente dez para a função, que é exatamente o que você está esperando aqui."
- "Isso significa que eu terminei uma implementação? Não, significa que você ainda precisa fazer mais testes."
- "Essa é a menor quantidade de código que eu posso escrever pra que esses testes passem."
- "Os próximos testes que você escrever não podem, não devem quebrar os anteriores."

### Erros

- "Eu preciso escrever o mínimo de código possível para retornar o erro se os dois parâmetros não foi passado."
- `new Error`: "Você pode utilizar [...] utilizando `new`, passando uma frase pra ele, que você consegue pegar o erro."
- "Quando eu passei duas strings, então ele vai concatenar [...] Mas ele deveria retornar um erro, porque eu não quero que ele some isso."

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-patterns-tdd-bdd.md` (armadilha "escrever muito código antes de rodar o teste"). Código reconstruído das legendas e rodado com `mocha@12` + `chai@4` no Node 22: os cinco testes da semana passam com 100% de cobertura (vídeo 06).

1. **`return 10` e depois `num1 + num2` são Fake It e Triangulation** `[external]` (Kent Beck, *TDD by Example*): o segundo exemplo existe para obrigar a generalizar ([[wiki/entities/kent-beck]]).
2. **Devolver `new Error` em vez de lançar.** O idioma é `throw new Error(...)`, testado com `expect(() => sum(1)).to.throw()`. Devolvido, o erro vira valor comum: o chamador precisa checar `instanceof Error`, e `sum(1) + 1` dá a string `"Error: Passe dois números por parâmetro1"`. Conferido: `expect(() => sum(1)).to.not.throw()` passa na versão da aula.
3. **`!num1 || !num2` rejeita o zero.** Na reconstrução, `sum(0, 5)` devolve o erro "Passe dois números", porque `0` é falsy ([[wiki/concepts/truthy-e-falsy]]). A checagem de "não passado" é `num2 === undefined` (ou `arguments.length < 2`). Plausível, não confirmado: o código só existe na legenda. O teste que pegaria isso (`sum(0, 5)` = 5) é um caso de borda que a suíte da aula não tem.
4. **"Quanto mais testes, melhor documentada"** tem limite: testes duplicados custam manutenção sem documentar nada novo. O critério é um teste por comportamento ([[wiki/concepts/criterios-de-bom-teste]]).
5. **`to.be.an('error')` checa o tipo pelo `Object.prototype.toString`** (`[object Error]`), o mesmo truque que o vídeo 04 usa para números ([[wiki/concepts/object-prototype-tostring-javascript]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: as armadilhas da linguagem que os testes expõem.
- [[wiki/entities/mocha]], [[wiki/entities/chai]]: runner e asserções.
- [[wiki/entities/kent-beck]]: Fake It e Triangulation (precisão externa).

## Concepts

- [[wiki/concepts/tdd]]
- [[wiki/concepts/refatoracao]]
- [[wiki/concepts/criterios-de-bom-teste]]
- [[wiki/concepts/living-documentation]]
- [[wiki/concepts/truthy-e-falsy]]
- [[wiki/concepts/object-prototype-tostring-javascript]]

## Open Questions

- **"Teve uma edição britânica, tendo, por exemplo, 10 pés"**, **"Quando eu conheci Bill 2"**, **"pensei, eu sei que eu posso entrar na densidade"**: literais.
- **"esperava que ele fale de seus jogadores"**, **"suas melhores séries"**: literais.
- **"dizendo que são cinco, o PS 2 e 3"**, **"passar dois [e] três, preparei muito, para ela"**: literais (o teste de 2 e 3 = 5).
- **"Manter a mesma orientação que te contei antes"**, **"eu e o objeto no JavaScript"** (`Error` é o objeto?), **"da linha"**: literais.
- **"Então, eu espero que não seja um erro"**: a fala diz "não seja", mas o teste espera que *seja*; literal.
- **"espero que seja uma caução"**, **"ele nunca pensou aqueles dois valores"**: literais.

## Raw quotes

- "Isso significa que eu terminei uma implementação? Não."
- "Os próximos testes que você escrever não podem, não devem quebrar os anteriores."
