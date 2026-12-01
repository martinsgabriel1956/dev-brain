---
type: source
title: "use strict: criação de variáveis sem o var (JavaScript Ninja, semana 16, vídeo 01)"
aliases: ["JavaScript Ninja use strict", "JS Ninja use strict parte 1", "01 - use strict - Criação de variáveis sem o var"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, use-strict, modo-estrito, escopo, var, iife, ecmascript, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-use-strict-variaveis-sem-var.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# use strict: criação de variáveis sem o var (JavaScript Ninja, semana 16, vídeo 01)

## TL;DR

Primeiro vídeo da semana 16 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois da revisão do desafio da semana 15. Apresenta a diretiva `'use strict'` ([[wiki/concepts/modo-estrito-javascript]]), primeira parte de uma série sobre ela.

- **Origem:** entrou no [[wiki/concepts/ecmascript|ECMAScript 5]] para corrigir "problemas" do ES3; o principal mostrado é a variável sem `var` que vira global ([[wiki/concepts/poluicao-do-escopo-global]]).
- **Demo sem a diretiva:** dentro de uma [[wiki/concepts/iife|IIFE]], `var myName` não existe fora (`myName is not defined`); sem `var`, a atribuição cria uma global ([[wiki/concepts/var-let-const]], [[wiki/concepts/escopo-javascript]]).
- **Com a diretiva:** a mesma atribuição lança `ReferenceError` **dentro da função**, na linha da atribuição, não no `console.log` de fora.
- **É só uma string:** "uma string normal, que ela não faz nada"; navegadores que não entendem ignoram, por isso é compatível com o ES3. Tem que ser a primeira coisa da função.
- **Escopo da diretiva:** no topo do arquivo vale para todo o escopo global (`name2 is not defined`); dentro de uma função vale só para ela.
- **Regra do curso:** daqui em diante, sempre IIFE com `'use strict'` dentro dela, porque no global ela quebraria código de terceiros não preparado para o modo estrito.
- Anuncia `eval` e `with` ("não deveriam usar") e outras restrições para os vídeos seguintes.

## Key Claims

### ECMAScript e a diretiva

- "Existe uma diretiva que você vai utilizar no JavaScript. Ele foi introduzido a partir do ECMAScript 5."
- O ECMAScript "é como se fosse um consórcio ou um lugar onde eles criam os padrões para a linguagem JavaScript"; "na real o JavaScript se chama ECMAScript", que "diz o que vai entrando": métodos, funções, objetos.
- "Se eu não me engano a partir do IE 8, eles já rodam ECMAScript 5. Antes dele rodava com ECMAScript 3." Os métodos vistos no curso "são todos relacionados ao ECMAScript 5".
- "O JavaScript tem alguns problemas [...] quando você declara no escopo local sem utilizar palavras-chave, ele declara a variável de escopo global."
- Promete `eval` e `with`, que "não deveriam usar", mas que vale conhecer "para saber como funciona e por que existem".

### Demo sem a diretiva

- Dentro da IIFE, `var name = 'Fernando Daciuk'` e `console.log(name)` mostram o nome, "porque está dentro de uma função auto-executável". Fora, `console.log(name)` mostra "Fernando" de uma execução anterior.
- Com `myName`, nova: fora da IIFE, "myName is not defined".
- Clicar no nome do arquivo ao lado da mensagem do console leva à linha que a gerou.
- Sem `var`: "ele vai criar aquela variável global [...] e isso vai causar um problema lá na frente."

### Com a diretiva

- "Ela te lança de cara um ReferenceError quando a variável é declarada sem o var."
- "Ele lançou dentro da função e não lançou fora [...] porque eu estou atribuindo um valor à primeira variável sem utilizar a palavra-chave var."
- Com `var`, volta a mostrar o nome.
- "Para manter a compatibilidade com a versão 3, você não faz nada, você simplesmente escreve o código normal."
- "É uma string normal, que ela não faz nada. [...] Se você não atribuir a uma variável, não vai mostrar nada."
- "Ela tem que ser a primeira coisa que aparece no início da tua função", e "tudo o que tem aqui dentro dessa função vai estar em um escopo estrito".

### Escopo da diretiva

- No topo do arquivo, fora da função, "ela vai funcionar para toda a função aqui": um `name2` sem `var` dá `name2 is not defined`, porque "ele está pegando todo o escopo global [...] do meu arquivo".

### Regra do curso

- "São duas coisas que a gente vai sempre utilizar daqui pra frente: a IIFE e o use strict dentro da IIFE."
- Por que dentro: a página pode ter "códigos de terceiros que não estejam com use strict, ou que não estejam testados no novo formato", e a diretiva no global "vai fazer quebrar esse código de terceiros".
- Os desafios passam a vir com a diretiva, porque "o use strict [...] não vai deixar esses problemas passarem direto".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para modo estrito (o *strict mode* de `typescript-core` é a flag do compilador TypeScript, outra coisa). As precisões vêm da MDN e da especificação, marcadas `[external]`. Demos reproduzidas no Node 22.23 com `vm.runInNewContext` (script clássico, não módulo).

1. **IE 8 não tem modo estrito.** `[external]` O IE 8 implementou só partes do ES5 (`JSON`, `defineProperty` restrito ao DOM); o ES5 completo chegou no IE 9 e o modo estrito só no IE 10 (https://caniuse.com/use-strict). No IE 8 e 9 a diretiva é ignorada, o que bate com o argumento de compatibilidade da aula, mas o código roda em modo normal.
2. **ECMAScript não é um consórcio.** `[external]` ECMAScript é a especificação (ECMA-262); quem a publica é a Ecma International, pelo comitê TC39. "JavaScript" é a marca (da Oracle) das implementações ([[wiki/concepts/ecmascript]]).
3. **O erro sai na atribuição, não na leitura.** `[external]` Verificado: sem diretiva, `(function(){ myName = "x" })()` deixa `typeof myName` como `'string'`; com `'use strict'` na primeira linha, `ReferenceError: myName is not defined` no momento da atribuição. É o que a aula mostra ("lançou dentro da função").
4. **Fora da primeira posição, a diretiva é só uma string.** `[external]` Verificado: `var a = 1; "use strict"; b = 2` cria `b` global sem erro. Pode vir depois de comentários e de outras diretivas, nunca depois de código ([[wiki/concepts/pitfalls-de-linguagem]]).
5. **O motivo de não usar no global tem nome: concatenação.** `[external]` Bundlers e concatenadores juntavam arquivos num só; um `'use strict'` no topo do primeiro arquivo passava a valer para todos os outros (ou sumia, se o arquivo estrito viesse depois). A IIFE limita a diretiva ao próprio código, que é o argumento da aula ([[wiki/concepts/iife]]).
6. **Hoje o modo estrito costuma vir de graça.** `[external]` Módulos ES (`import`/`export`, `<script type="module">`) e corpos de `class` são sempre estritos; nesses casos a diretiva é redundante. Node em CommonJS e `<script>` clássico continuam no modo normal sem ela.
7. **O que mais ele muda (prévia dos próximos vídeos).** `[external]` Verificado: `with` vira `SyntaxError`; `eval` ganha escopo próprio (o `var` criado dentro não vaza); `this` de função solta é `undefined`, não o global ([[wiki/concepts/this-javascript]]); `delete` de variável é `SyntaxError`; `arguments` e `eval` não podem ser nome de variável ([[wiki/concepts/arguments-javascript]], [[wiki/concepts/identificadores-javascript]]).
8. **"Fernando" que sobrevive.** O `name` do topo, que manteve "Fernando" de antes, é o `window.name` de [[wiki/sources/javascript-ninja-js-no-browser]]: global do navegador que persiste na aba ([[wiki/concepts/window-e-bom]]). Inferência (alta): é o mesmo projeto de exemplo.
9. **Legenda.** Trocas principais: "na índia"→Ninja, "da Silva"→Daciuk, "uso e sei"/"uso suíte"/"existente"/"uso histórico"/"da Intel"/"iOS e Swift"→use strict, "equipe de cinco"/"meus filhos de cinco"/"grupo de cinco"→ECMAScript 5, "meus filhos de três"/"escolha dos três"→ECMAScript 3, "f"/"FIA"/"fila"→IIFE, "mínimo"/"menino"/"May Need"→myName, "vai"/"barulho"/"baixo"→var, "refrão"/"referência erro"→ReferenceError, "Evaldo e Wi-Fi"→eval e with, "Bráulio"/"Brasil"→browser. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/var-let-const]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/ecmascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/identificadores-javascript]]
- [[wiki/concepts/funcao-construtora-javascript]]

## Open Questions

- **"Não deveria usar mais íntima e conhecer"**: provavelmente "mas é bom conhecer"; literal.
- **"Alice completou Baltar"**: algo como "quando você recarrega a página"; ilegível, literal.
- **"O quem inseriu foi até que isso foi até o meio dia"**: talvez sobre o `main.js` incluído; literal.
- **"A ti ti ti ti lança"**, **"declara com valentia"**, **"nem mesmo a Tiffany está"** (talvez "nem mesmo undefined"), **"o bom líquido use strict"**: literais.
- **"Como a Radio antiga"**: talvez "a versão antiga"; literal.
- **"Eu mais nem menos nada de dentro da função pública"**: provavelmente a mensagem de erro lida em voz alta; literal.
- **"Escopo restrito"** × **"escopo estrito"**: a aula usa os dois; o termo da especificação é *modo* estrito (*strict mode*), não escopo.
- Próximos vídeos prometem `eval`, `with` e outras coisas que a diretiva barra. Os arquivos seguintes são `02 - use strict - uso do with e global this === undefined` e `03 - use strict - o operador delete, objetos e funções`.
- O vídeo 02 da série virou [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]].

## Raw quotes

- "é uma string normal, que ela não faz nada"
- "ela tem que ser a primeira coisa que aparece no início da tua função"
- "a IIFE e o use strict dentro da IIFE"
