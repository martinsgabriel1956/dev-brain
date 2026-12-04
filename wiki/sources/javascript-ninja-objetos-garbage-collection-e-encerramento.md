---
type: source
title: "Objetos, garbage collection, ponto e vírgula e encerramento (JavaScript Ninja, aula bônus, vídeo 06)"
aliases: ["JS Ninja objetos e encerramento", "06 - Objetos e encerramento (aula bônus)", "JS Ninja garbage collector", "JS Ninja ASI e linters"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, objetos, referencia, tipos-primitivos, garbage-collection, memory-leak, escopo-global, window, iife, asi, ponto-e-virgula, linter, jscs, jshint, eslint, standard-js, estilo-de-codigo, espaco-em-branco, livros, programacao-funcional, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-objetos-garbage-collection-e-encerramento.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# Objetos, garbage collection, ponto e vírgula e encerramento (JavaScript Ninja, aula bônus, vídeo 06)

## TL;DR

Sexto e último vídeo da aula bônus, e do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 24 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Cinco assuntos e a despedida.

- **Objetos por referência:** `var b = a` faz as duas variáveis apontarem para o mesmo objeto; `b.prop2 = 2` aparece em `a`, e `a === b` é `true`. Dois literais iguais são objetos diferentes (`false`). Tudo que não é primitivo (o curso conta cinco: number, string, boolean, null, undefined) é objeto, inclusive função e array ([[wiki/concepts/valor-e-referencia-javascript]], [[wiki/concepts/tipos-primitivos-javascript]]).
- **Garbage collector:** limpa da memória o objeto que ninguém mais usa; objeto local some quando o escopo termina. Pendurado no `window`, nunca é coletado enquanto a página estiver aberta. Acumular isso é *memory leak*, e é "a verdadeira ideia por trás de você nunca utilizar variáveis globais". Remédio: escopo local, dentro de uma IIFE ([[wiki/concepts/garbage-collection-javascript]], [[wiki/concepts/poluicao-do-escopo-global]]).
- **Ponto e vírgula é opcional** por causa da [[wiki/concepts/insercao-automatica-de-ponto-e-virgula|ASI]], desde que nenhuma linha comece com `(` ou `[`; ou ponha `;` antes, como em `;(function(){...})()`. O curso cobrou `;` "o curso inteiro" e vai continuar cobrando enquanto se aprende.
- **Estilo de código e linters:** espaço antes do parêntese, espaço no `=`, tudo "irrelevante [pro] JavaScript" (o uglify tira) e por isso coisa de estilo. JSCS, JSHint e [[wiki/entities/eslint|ESLint]] fixam regras; o [[wiki/entities/standard-js|Standard JS]] vem com regras prontas e imutáveis (sem `;`, aspas simples, sem variável não usada), e o semistandard é o mesmo com `;` ([[wiki/concepts/linter]]).
- **Linha em branco separa ideias:** declarações de variável juntas; uma linha entre funções; nunca uma linha por comando ([[wiki/concepts/espaco-em-branco]]).
- **Livros:** *Clean Code* (de preferência em inglês), *JavaScript: O Guia Definitivo* (6ª edição), *JavaScript de Alto Desempenho* (Nicholas Zakas) e *Segredos do Ninja JavaScript* ([[wiki/entities/john-resig]]) ([[wiki/concepts/livros-recomendados-programador]]).
- **Próximos passos:** Angular, Backbone, React "agora que você sabe trabalhar com o JavaScript puro"; programação funcional (funções de primeira classe, alta ordem, composição) ([[wiki/concepts/programacao-funcional]]). Certificado proporcional aos desafios entregues; dúvidas no grupo do Slack ou por email.

## Key Claims

### Objetos e garbage collector

- "As duas variáveis agora, elas passam a apontar para o mesmo objeto [...] elas passam a ser ponteiros desse objeto."
- "Sempre que eu utilizo Black aqui, eu estou criando um novo objeto. Você está usando o `new Object` lá." ("Black": literal; o código é um objeto literal `{}`)
- O garbage collector "faz uma limpeza de memória quando existe algum objeto em memória que não está sendo mais utilizado".
- "Se esse objeto, ele está no escopo local, ele sabe que, a partir do momento em que esse escopo for executado e ele não foi mais chamado, aquele objeto não precisa mais estar em memória."
- Com `window.b = b`: "o garbage collector não consegue limpar esse `b` da memória. Por quê? Porque ele está pendurado no objeto global."
- "Criar uma variável fora da minha IIFE [...] é como se você fizesse o `window.ar` igual a esse objeto."
- "Essa é a verdadeira, verdadeira ideia por trás de você nunca utilizar variáveis globais."

### Ponto e vírgula, estilo e linters

- "Se você não colocar o ponto e vírgula no final das suas linhas, não vai ter problema algum [...] desde que você siga algumas pequenas regras."
- "No caso dos parênteses, você pode colocar um ponto e vírgula antes, como eu fiz aqui na IIFE."
- "Enquanto a gente está aprendendo JavaScript, é importante você escrever corretamente [...] depois que você entender bem [...] não tenho problema algum em você não utilizar ponto e vírgula."
- "Isso aqui é irrelevante [pro] JavaScript [...] E isso aqui é quando está no estilo de código, que você pode definir."
- Standard: "já tem um padrão predefinido, e você não precisa ficar definindo [...] para todo o projeto"; semistandard tem "basicamente as mesmas regras [...] só que com a diferença que ele utiliza o ponto e vírgula".
- "Declarar as variáveis sem espaço em branco entre elas [...] o espaço em branco para separar a função."

### Livros e carreira

- *Clean Code*: "Todo programador deveria ler esse livro."
- *O Guia Definitivo*: "boa parte do curso [...] está dentro desse livro, mas tem muita coisa que [a] gente ainda não viu."
- "Aprenda a trabalhar com essas ferramentas [...] porque você sabe agora como elas vão funcionar [...] por baixo dos panos."
- "JavaScript [é] uma linguagem multiparadigma. Ele pode ser tanto escrito orientado a objeto, como [...] de forma estruturada, como [...] de forma funcional."

## Precisões e tensões com a wiki

Skill lang-dynamic: `references/nodejs-diagnostics.md` (memory leak: "objeto que não é mais necessário mas ainda tem referência"; causas: listeners, closures, caches, timers), `references/typescript-patterns.md` (leaks em closures, WeakRef), `references/nap-tooling.md` e `references/nodejs-tooling-runtime.md` (Biome, oxlint, ESLint). Conferido no Node 22 e no npm em 2026-12-04.

1. **Sete primitivos, não cinco.** O ES2015 trouxe `symbol` e o ES2020 `bigint` (`typeof Symbol()` = `'symbol'`, `typeof 1n` = `'bigint'`, conferido). Cinco era a conta certa no ES5 ([[wiki/concepts/tipos-primitivos-javascript]]).
2. **O GC dos browsers decide por alcançabilidade** (mark-and-sweep a partir das raízes, como o objeto global e a pilha), não por "foi usado". Objeto local que escapou por closure, listener ou cache continua vivo depois que o escopo termina; é o caso mais comum de leak (skill). E o V8 não necessariamente "devolve ao sistema operacional" a memória liberada: reaproveita no próprio heap `[external]`.
3. **Global não é leak por si.** Um objeto no `window` fica a vida toda da página, mas ocupa sempre o mesmo espaço. O leak é o que cresce sem querer: um array global que só recebe `push`, listeners que nunca saem (skill, `nodejs-diagnostics.md`). O argumento da aula é forte para "não pendure coisas no global", mas a razão principal continua sendo colisão de nomes ([[wiki/concepts/poluicao-do-escopo-global]]).
4. **Só `var` (e função) no topo de script viram propriedade do `window`.** `let`/`const` no topo ficam num escopo global léxico, fora do `window`, mas também vivem a página inteira; módulos ES têm escopo próprio, e é isso que substitui a IIFE hoje `[external]`.
5. **A ASI tem uma armadilha que a aula não cita:** `return` seguido de quebra de linha devolve `undefined` (`function f(){ return\n 1 }` dá `undefined`, conferido). E a lista de inícios perigosos é maior que `(` e `[`: crase de template literal, `+`, `-` e `/` de regex. O caso clássico, `var b = a` e na linha seguinte `(function(){...})()`, vira `a(function...)` e lança `TypeError` (conferido) ([[wiki/concepts/insercao-automatica-de-ponto-e-virgula]]).
6. **JSCS acabou:** o npm responde "JSCS has merged with ESLint!" (conferido). JSHint ainda é publicado (2.13.6), ESLint está na 10.16, `standard` na 17.1.2 e `semistandard` na 17.0.0 (conferidos). Hoje a divisão comum é Prettier para formatação e ESLint para regras, ou uma ferramenta só, como Biome; oxlint como linter rápido complementar (skill, `nap-tooling.md`) ([[wiki/concepts/linter]]).
7. **Livros envelheceram:** *JavaScript: O Guia Definitivo* está na 7ª edição (2020, ES2020); *Segredos do Ninja JavaScript* teve 2ª edição em 2016 (ES6), com Josip Maras; *JavaScript de Alto Desempenho* é de 2010 e várias técnicas dele não valem nos motores atuais `[external]`. Sobre *Clean Code*, a wiki já registra ressalvas ([[wiki/concepts/livros-recomendados-programador]]).
8. **Backbone saiu de cena;** Angular (reescrito a partir do 2) e React seguem `[external]`.

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso, encerrado aqui.
- [[wiki/entities/eslint]]: linter citado.
- [[wiki/entities/standard-js]]: estilo pronto, com e sem ponto e vírgula.
- [[wiki/entities/uncle-bob]]: autor do *Clean Code* (não nomeado na aula).
- [[wiki/entities/john-resig]]: autor de *Segredos do Ninja JavaScript* (não nomeado na aula).

## Concepts

- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/garbage-collection-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/insercao-automatica-de-ponto-e-virgula]]
- [[wiki/concepts/linter]]
- [[wiki/concepts/espaco-em-branco]]
- [[wiki/concepts/livros-recomendados-programador]]
- [[wiki/concepts/programacao-funcional]]
- [[wiki/concepts/funcoes-de-primeira-classe]]
- [[wiki/concepts/funcao-de-ordem-superior]]

## Open Questions

- **"Fernando Daciuk"** ("Gelson Fernandes da Silva"), **"nossa aula bônus"** ("numa sala bônus"), **"garbage collector"** ("lugar de coleta", "Grupo Escolar", "gabinete completo", "Gabão escolher"): correções por contexto.
- **O exemplo de objetos** ("propriedade chamada profissão", "passar uma prova aqui", "o valor de cada estado", "comparação igual Romero, ele vai dizer que é hétero", "colocar ao vivo o canal propriedade 2", "objeto atemporal, ficou impróprio 2", "Wilder", "Black", "ver fotografia 12,2"): literal; o código é `var a = { prop: ... }; var b = a; b.prop2 = 2` e depois dois literais.
- **"está forçando o array"** ("o rei"), **"o número de falha de cinco tipos"**: "array" por contexto; o resto literal.
- **"`window.b = b`"** ("indo ao ponto B igual a ver") e **"`window.ar`"** ("o Windows Phone ar"): reconstruídos pelo contexto.
- **"memory [leak]"** ("o que chamo de Memory"): a palavra caiu da legenda. **"Então você gera ser mecânico"**: literal.
- **"ASI, ou ele disse ainda que, no caso, seria Automatic Semicolon Insertion"** ("esse ou ele disse ainda que [...] automático sempre com um site"): reconstruído.
- **"a rotina de Milwaukee mandar um espectro"**, **"um caractere de Larry"**, **"uma rede terá"**: literais.
- **Linters** ("jet set"/"já tem acesso" → JSCS; "Já a seguinte"/"até seguinte" → JSHint; "excelente" → ESLint; "Standard o de jazz" → Standard JS; "sempre standard" → semistandard): correções por contexto. **"até esse limite"**, **"Já passei 23 já ter esse limite"**, **"o estado estando"**, **"o futebol"**, **"um álibi"**, **"dão espaço para a estação"**, **"pouco depois do hífen"**: literais.
- **"*Clean Code*"** ("código livre") e **"Nicholas Zakas"** ("o único Sarkozy"): correções por contexto.
- **"o Channel JavaScript"**: literal; talvez *Functional JavaScript* (Michael Fogus), não confirmado.
- **"o monte de Petra"**, **"Os cursos do suíço [...] JavaScript funcional de mim que enganou Mongo"**, **"um curso de inglês que o tinha"**, **"aluno de intercâmbio"**, **"Racista aquilo"**: literais.
- **"Angular"** ("em Angola"), **"React"** ("rico"), **"Slack"** ("Black"), **"spam"** ("espantar"): correções por contexto.

## Raw quotes

- "Essa é a verdadeira, verdadeira ideia por trás de você nunca utilizar variáveis globais."
- "Isso aqui é irrelevante [pro] JavaScript."
