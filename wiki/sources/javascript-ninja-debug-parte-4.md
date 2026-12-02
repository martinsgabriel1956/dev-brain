---
type: source
title: "Debug, parte 4 (JavaScript Ninja, semana 23, vídeo 04)"
aliases: ["JavaScript Ninja debug parte 4", "JS Ninja console.time e console.table", "04 - Debug - parte 4"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, debugging, console, console-time, console-table, performance, bloqueio, thread, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-debug-parte-4.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Debug, parte 4 (JavaScript Ninja, semana 23, vídeo 04)

## TL;DR

Último vídeo da semana 23 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Dois métodos da [[wiki/concepts/console-api]] e o fechamento da semana.

- **`console.time(label)` / `console.timeEnd(label)`:** com o mesmo rótulo, mede o tempo entre as duas chamadas. Um `for` síncrono com 10 mil `console.log('calculando')` levou cerca de 2,8 s, e travou a página nesse tempo ([[wiki/concepts/javascript-assincrono]], [[wiki/concepts/thread]]).
- **`console.table(array)`:** um array de objetos com as mesmas chaves (`item`, `preco`) vira uma tabela com o índice na primeira coluna. Uma chave nova (`peso`) vira coluna.
- **O que mais importa:** "o que você vai precisar mesmo é dos breakpoints" ([[wiki/concepts/breakpoint-de-depuracao]]).
- **Desafio 23:** sem conteúdo novo além de debug; a semana é para exercitar. Conselho: escrever muito código, sem autocomplete, até "gravar".

## Key Claims

### Medindo tempo

- "Uma forma de debugar o nosso código vendo quanto tempo o nosso código está demorando para executar."
- O exemplo é "um código imperativo [...] que ele vai bloquear nessa thread": `for (var i = 0; i < 100; i++) console.log('calculando')`, depois mil e 10 mil voltas.
- Retoma a semana 21: código síncrono que "vai consumir muito processamento [...] bloqueia [...] a tela principal do navegador. Você não consegue navegar" ([[wiki/sources/javascript-ninja-sync-vs-async]]).
- `console.time('Calculando o tempo do for')` antes do loop e `console.timeEnd` "com a mesma mensagem" depois: "ele vai ter que pegar o valor inicial, o valor final, vai fazer o cálculo". Não há callback; o `for` roda inteiro antes da linha seguinte.
- Resultado: cerca de 2,6 a 2,9 mil milissegundos, "quase 3 segundos".

### console.table

- Um `console.log` de um array de objetos (lista de compras: arroz 10, feijão 20, macarrão 12, carne 30) obriga a "abrir cada um para visualizar".
- "Existe um método chamado console.table [...] ele vai colocar o array numa tabela", quando "todos os itens têm as mesmas propriedades". Índice 0 arroz 10 reais, índice 1 feijão 20, e assim por diante.
- Acrescentando `peso` ("um quilo, dois quilos de macarrão e meio quilo de carne"), "a tabela vai ser montada também com esse valor".

### Fechamento

- "Tem várias outras formas de debugar o seu código, mas, basicamente, o que você vai precisar mesmo é dos breakpoints."
- "O desafio da semana 23 [...] não teve nada [...] de conteúdo novo [...] além de debug. Mas a gente vai exercitar [...] começar a criar alguns projetos."
- "Você precisa exercitar e escrever bastante código, ignorar [o] autocomplete do teu [...] editor, [...] para que você consiga de fato gravar." A meta é "não depender de ficar olhando uma documentação".

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na lang-dynamic para a API de console; `references/nodejs-diagnostics.md` cobre profiling e `perf_hooks`, não `console.time`. Precisões `[external]` pela MDN, sem fetch; demos no Node 22.23.

1. **Os 2,8 s eram do `console.log`, não do loop.** Verificado: um `for` vazio de 10 mil voltas leva cerca de 0,15 ms no Node 22. O custo está em criar e desenhar 10 mil mensagens no DevTools. A medição mede o trecho, mas a conclusão "o processamento é pesado" vale para o log, não para o cálculo ([[wiki/concepts/event-loop-performance-js]]).
2. **Alternativas:** `performance.now()` dá o tempo em alta resolução no código; o painel Performance do DevTools mostra o que ocupou a thread principal; `console.timeLog(label)` mede parciais sem encerrar `[external]`.
3. **`console.table` verificado:** colunas são a união das chaves; quem não tem a chave fica vazio. Segundo argumento opcional filtra colunas (`console.table(lista, ['item'])`) `[external]`.
4. **"Ignorar o autocomplete para gravar"** é conselho do instrutor, sem dados. Conversa com [[wiki/concepts/active-recall]] (recuperar em vez de reconhecer).
5. **Legenda:** "forte vara é igual a zero"→for, var i igual a zero, "sei mais mais controle ponto largue"→cem, i++, console.log, "Ponto em que"/"Fontaine"/"apontou o time"→console.time, "quando está em mim"/"por Sayid"→timeEnd, "função de cabeça"→callback, "Conselho ponto que tem bom"/"em pouco tempo"→console.table, "clima Rei"/"uma rede"→um array, "bilhetes"→objetos, "Caine"→carne, "stick"→setinha. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chrome-devtools]]: onde a tabela e o tempo aparecem.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/console-api]]
- [[wiki/concepts/breakpoint-de-depuracao]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/javascript-assincrono]]
- [[wiki/concepts/thread]]
- [[wiki/concepts/active-recall]]

## Open Questions

- **"console.time"** (legenda: "Ponto em que", "Fontaine"), **"console.timeEnd"** (legenda: "quando está em mim", "por Sayid"), **"console.table"** (legenda: "em pouco tempo", na parte da tabela), **"carne"** (legenda: "Caine"), **"setinha para baixo"** (legenda: "stick para baixo"), **"que a gente viu"** (legenda: "quem te viu"): média.
- **"debugando o nosso blog"**, **"rápida análise dá mais"**, **"código funcional, de um código imperativo, que é o código imperativo proporcional"**, **"8, 4, 3, 3000, 3D, 61"** (o contador do console), **"bloqueia a tua... pede a tela principal"**, **"2 mil seiscentos e 1961 pontos em 58 milissegundos"**, **"dois mil 8C 60 milissegundos"**, **"o pó de arroz"**, **"cm que é"**, **"forma legal de borracha"**, **"uma TV internet"**, **"no set"**, **"sou muito obrigado"**, **"menos aqui, qual"**, **"debugar o que eu pode"**, **"pode ser ligado quando está montando objetos"**, **"dentro do arrastão"**, **"debugar o teu olho"**, **"já estava tirando"**, **"uma idiotice"**, **"contar provas, se virar para está com você"**, **"o Maurício Rabi comenta. O grupo reconhece"**: literais.

## Raw quotes

- "o que você vai precisar mesmo é dos breakpoints"
- "ignorar [o] autocomplete [...] para que você consiga de fato gravar tudo aquilo que está sendo aprendido"
