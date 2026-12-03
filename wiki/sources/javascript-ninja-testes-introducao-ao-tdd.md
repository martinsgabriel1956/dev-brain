---
type: source
title: "Testes: introdução ao TDD (JavaScript Ninja, semana 33, vídeo 01)"
aliases: ["JS Ninja Testes", "01 - Testes (semana 33)", "JS Ninja introdução ao TDD"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, nodejs, testes, tdd, mocha, describe-it, test-runner, api-rest, metodos-http, es5, lang-dynamic]
skill: tech-mentor-testing
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-testes-introducao-ao-tdd.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Testes: introdução ao TDD (JavaScript Ninja, semana 33, vídeo 01)

## TL;DR

Primeiro vídeo da semana 33 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fecha a semana 32 de [[wiki/concepts/api-rest|API REST]] e abre a parte de testes com [[wiki/concepts/tdd|TDD]] e o [[wiki/entities/mocha|Mocha]].

- **Fecho da API REST:** GET busca, POST envia e salva; existem PUT (atualizar) e DELETE (apagar) ([[wiki/concepts/metodos-http]]). "A partir do que a gente já viu você consegue seguir tranquilamente sozinho."
- **TDD:** "Test Driven Development [...] Desenvolvimento Guiado por Testes": "Você não vai escrever nenhum tipo de código sem ele ter um teste por trás dele"; o teste vem antes do código.
- **Estrutura:** diretórios `src` e `test`, arquivo `src/sum.js` (a "calculadora") e `test/sum.test.js`.
- **Ferramenta:** testes em Node, na linha de comando, com o Mocha, instalado com `npm install -g mocha` ([[wiki/concepts/test-runner]]).
- **Interface do Mocha:** `describe(descrição, callback)` agrupa os testes de um módulo; cada `it(descrição, callback)` é um teste.
- **Antes de testar, defina o módulo:** "você nunca vai começar a [...] escrever testes aleatoriamente". O `sum` recebe dois números e devolve a soma; se algum não for número, devolve um erro.
- **Testes como documentação** (anunciado; mostrado nos vídeos 02 e 04) ([[wiki/concepts/living-documentation]]).

## Key Claims

### Fecho da semana 32

- GET e POST "basicamente são os que você vai precisar utilizar quando você for fazer uma requisição"; GET "para buscar informações", POST "para enviar informações para o servidor e salvar".
- "Por exemplo, tem o método PUT, para fazer a atualização também, da mesma forma como o método POST; ele funciona apenas de uma forma pouco diferente. Tem um método DELETE, que [é] quando você precisar apagar um item."

### TDD

- "Tudo aquilo que você for desenvolver [...] vai ser guiado por um tipo de teste."
- "A gente vai escrever primeiros testes antes mesmo de escrever o nosso código."

### Mocha, describe e it

- O Mocha "é uma ferramenta que ela vai servir para executar os nossos testes"; "o comando `mocha`, ele vai executar os nossos testes".
- `describe`: "O primeiro parâmetro, a descrição do teste, do módulo [...]. E uma função; dentro dessa função de callback é onde vai ficar todos os outros testes baseados nesse módulo."
- `it`: "Qual o primeiro parâmetro? Vai ser descrevendo o seu teste. E o segundo parâmetro vai ser a função de callback que vai ser executada quando esse teste for executado."

### O contrato do módulo antes dos testes

- "Você precisa saber exatamente o que o módulo vai fazer [...] não precisa talvez você saber o que todo módulo vai fazer, mas você precisa ter pelo menos uma ideia base dele."
- As três regras: somar dois números; receber dois números por parâmetro; se algum não for número, "retornar uma mensagem de erro, ao invés de retornar a soma".

## Precisões e tensões com a wiki

Skill tech-mentor-testing: `references/test-patterns-tdd-bdd.md` (ciclo red-green-refactor, quando TDD vale o custo) e `references/testing-emerging-topics-2026.md` (`node:test` embutido). lang-dynamic como domínio secundário. Precisões `[external]` de memória, sem fetch.

1. **"Nenhum código sem teste" é a versão estrita.** A skill lista onde TDD não compensa: spike de API desconhecida, protótipo descartável, UI cujo "correto" é subjetivo, infraestrutura como código. A wiki já registra a mesma ressalva em [[wiki/concepts/tdd]].
2. **"Teste antes" sozinho é [[wiki/concepts/test-first-development|test-first]].** TDD é o ciclo com refactor, que a aula só apresenta no vídeo 02.
3. **Mocha global (`-g`) é desaconselhado hoje.** Prefira devDependency, com `npx mocha` ou `"test": "mocha"` no `package.json`. A própria aula instala local no vídeo 06, por causa do Istanbul. Projeto Node puro pode usar `node:test`, que já vem com `describe`/`it`, mocks e cobertura (skill).
4. **PUT × POST:** a diferença que a aula não diz é a idempotência. PUT substitui o recurso numa URL conhecida e pode ser repetido sem efeito extra; POST cria e não é idempotente (RFC 9110) `[external]` ([[wiki/concepts/metodos-http]]).
5. **"Retornar uma mensagem de erro" vira `return new Error(...)` no vídeo 03.** O idioma é lançar (`throw`); ver [[wiki/sources/javascript-ninja-red-green-blue]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/mocha]]: o test runner.
- [[wiki/entities/nodejs]]: onde os testes rodam.

## Concepts

- [[wiki/concepts/tdd]]
- [[wiki/concepts/test-first-development]]
- [[wiki/concepts/test-runner]]
- [[wiki/concepts/living-documentation]]
- [[wiki/concepts/metodos-http]]
- [[wiki/concepts/api-rest]]

## Open Questions

- **"Então há uma API REST em vários conceitos"** ("pen USB" na legenda) e **"como criar o REST utilizando o Node"** ("o Echo utilizando um molde"): correções por contexto.
- **"falar muito a fundo sobre se tal"**, **"que você escreva antes de você escrever ter um código [...] Pudesse editar. Saiu falando"**: literais.
- **"tem o `src` e o `test`, dois diretórios"** ("o sangue de outros dois"): correção por contexto; **"a nossa fábrica"**, **"a gente pode dar uso aqui"**, **"para formar espaços"**, **"esse tipo de teste, ELISA"**: literais.
- **"o seu, o seu técnico, que está fazendo"** (módulo?), **"a gente vai ser um teste"** (ter?), **"primeiro tempo definindo"** (estar?), **"não pude fazer soube de forma correta"**: literais.
- **"os parâmetros não são números"** ("não sou uma mulher"): correção por contexto.

## Raw quotes

- "Você não vai escrever nenhum tipo de código sem ele ter um teste por trás dele."
- "Você nunca vai começar a fazer, escrever testes aleatoriamente."
