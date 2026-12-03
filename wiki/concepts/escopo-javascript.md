---
type: concept
title: "Escopo em JavaScript (global, de função e de bloco)"
aliases: ["escopo", "scope", "escopo de função", "escopo de bloco", "escopo global", "escopo léxico", "lexical scope", "function scope", "block scope"]
date_created: 2026-11-24
date_updated: 2026-12-03
source_count: 20
tags: [javascript, escopo, funcoes, var, let, const, closure]
skill: lang-dynamic
status: stub
---

# Escopo em JavaScript (global, de função e de bloco)

Escopo é a região do código onde um nome existe. `[external]` https://developer.mozilla.org/en-US/docs/Glossary/Scope

| Escopo | Quem cria | O que vive nele |
|---|---|---|
| Global | o script (ou o módulo, que tem escopo próprio) | o que é declarado fora de tudo |
| De função | cada `function` | `var`, parâmetros e o que for declarado dentro |
| De bloco | cada `{ }` (`if`, `for`, bloco solto) | `let`, `const` e `class` |

- **Léxico:** de dentro se enxerga o de fora, nunca o contrário. O escopo é decidido por onde a função foi **escrita**, não por onde é chamada. Uma função que continua usando variáveis do escopo onde nasceu, mesmo depois que ele terminou, é uma *closure* ([[wiki/concepts/stale-closure]]).
- **Sombreamento:** um nome declarado dentro esconde o de mesmo nome de fora.
- **Sem declaração:** atribuir a um nome nunca declarado cria uma global no modo não estrito e lança `ReferenceError` no estrito (`'use strict'`, padrão em módulos ES e classes).
- **Ler de fora** um nome que só existe dentro lança `ReferenceError: x is not defined` ([[wiki/concepts/null-e-undefined]]: não é `undefined`).
- `var` × `let`/`const`: o primeiro ignora o bloco e respeita a função; os outros respeitam os dois ([[wiki/concepts/var-let-const]]).

Escopo é um dos motivos para funções: o que é de dentro não vaza nem colide com o resto do programa ([[wiki/concepts/funcoes-javascript]]).

## No JavaScript Ninja (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-funcoes]], `var fernando` dentro de `function qualquer()` não existe fora ("não está definido"), nem depois de invocar a função; já o `x` de fora é lido e alterado de dentro. "As funções criam um escopo: toda variável declarada dentro da função, ela só existe dentro daquela função." Para tirar o valor de lá, `return`. Escopo de bloco não aparece, porque a aula só usa `var`.

## No JavaScript Ninja, semana 4, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]], a aula volta ao tema com dois escopos, global ("fora de função") e local ("dentro de uma função"), e acrescenta: atribuir sem `var` dentro da função cria uma global, mas só depois da invocação; parâmetros também são locais; e o global "é algo ruim", "um erro de design da linguagem" ([[wiki/concepts/poluicao-do-escopo-global]]). Escopo de bloco e de módulo ainda não aparecem (era ES5).

## No JavaScript Ninja, semana 6, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-virgula-e-switch]], a lista `var a, b = 2, c` dentro de uma função deixa as três variáveis locais: fora dela, `a` "não foi definido". Retoma a aula de escopo e a global implícita ([[wiki/concepts/poluicao-do-escopo-global]]).

## No JavaScript Ninja, semana 8, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], o `adder` mostra o escopo léxico funcionando depois do fim da função de fora: a função interna retornada ainda soma o `x` que `adder` recebeu ("o 2 que eu já tinha passado na primeira vez"). `[external]` Cada chamada de `adder` cria um escopo novo, então `add2` e `add10` não se misturam (verificado). A aula não usa o nome [[wiki/concepts/closure-javascript|closure]].

## No JavaScript Ninja, semana 9, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-funcoes]], a função passa a ser dona de outra função: `sum`, declarada dentro de `myFunction`, não existe fora ("o escopo dela é aquela função onde ela está dentro"; fora, `ReferenceError`), mas lê `number1` e `number2` da função de fora, que valem "para toda essa função". A posição da declaração no corpo não muda o resultado, porque a `function` sobe para o topo do escopo ([[wiki/concepts/hoisting-javascript]]).

## No JavaScript Ninja, semana 9, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-hoisting]], a recapitulação: `myFunction`, "fora de qualquer função", está no escopo global, e `sum`, dentro dela, no local. Variáveis "existem dentro do escopo onde elas estão, mas elas só estão disponíveis a partir do momento onde elas foram declaradas" ([[wiki/concepts/hoisting-javascript]]). `[external]` Num arquivo executado pelo Node (CommonJS), o topo é escopo de módulo, não global (verificado).

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a IIFE cria um escopo de função só para isolar o código ([[wiki/concepts/iife]]). O nome próprio de uma função atribuída a variável existe "dentro desse escopo", não fora.

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], o escopo global do navegador é um só para todos os `<script>` clássicos da página. Dentro de uma função, atribuir sem `var` muda a global ("as duas viram local"); com `var`, "o JavaScript cria duas variáveis" com o mesmo nome, a local sombreando a global.

## No JavaScript Ninja, semana 15, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-arguments]], um parâmetro chamado `arguments` "vai virar local" e esconde o objeto implícito da função: o mesmo sombreamento de [[wiki/sources/javascript-ninja-js-no-browser]], agora entre um parâmetro e um nome que a linguagem cria ([[wiki/concepts/arguments-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], a global implícita da semana 4 deixa de existir dentro de uma função com `'use strict'`: a atribuição sem `var` lança `ReferenceError` na própria linha. A diretiva também tem escopo: no topo do arquivo vale para todo o script, dentro da função só para ela ([[wiki/concepts/modo-estrito-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], o `with` mexe na cadeia de escopo: dentro dele, um nome solto é procurado primeiro no objeto ([[wiki/concepts/with-javascript]]). "Esses caras aqui dentro [...] podem se confundir com variáveis fora do escopo." `[external]` É o único caso em que o escopo de um nome depende de um valor em execução, e por isso o modo estrito o proíbe.

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], o que está "fora do nosso alcance local" (um objeto global) entra na [[wiki/concepts/iife|IIFE]] como parâmetro e passa a ser local a ela. O nome solto, sem parâmetro, também funciona: a busca sobe a cadeia de escopo até o global, e o `with` põe um objeto na frente dessa cadeia ([[wiki/concepts/with-javascript]]).

## No JavaScript Ninja, semana 21, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-settimeout]], o contador do `setTimeout` recursivo fica fora da função: "o counter precisa ficar fora, porque senão ele vai sempre iniciar zerado". Cada chamada cria um escopo novo; o valor que sobrevive entre as voltas está no escopo de fora (a IIFE), alcançado por closure.

## No JavaScript Ninja, semana 23 (Fernando Daciuk)

O depurador mostra o escopo: parado num [[wiki/concepts/breakpoint-de-depuracao|breakpoint]], o painel Scope lista Local (`arguments`, `this`) e Global ([[wiki/sources/javascript-ninja-debug-parte-1]]). O console da pausa enxerga as variáveis do callback; depois que ele termina, "ele é local; só existe aqui dentro" ([[wiki/sources/javascript-ninja-debug-parte-2]]).

## No JavaScript Ninja, semana 29 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]], o escopo de função separa arquivos: nem a lib `DOM` enxerga o `desafio-28.js`, nem o contrário, porque cada um está numa IIFE; a ponte é uma propriedade de `window`. Dentro do `app`, a variável declarada no `init` não existe nos métodos vizinhos e sobe para o escopo de `app`. Em [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]], o mesmo escopo, preservado depois que `app` termina, é chamado de [[wiki/concepts/closure-javascript|closure]].

## No JavaScript Ninja, semana 30 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], "o JavaScript tem escopo léxico [...] cada função tem um escopo próprio". O `scope` local de `checkScope` sombreia o de fora ("está sobrescrevendo ali fora"; `[external]` nada é sobrescrito, o de fora segue `'global scope'`), e "o de dentro é sempre o mais próximo".

## Key sources

- [[wiki/sources/javascript-ninja-funcoes]]: var dentro da função não existe fora; o de fora é acessível de dentro
- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: JavaScript Ninja, semana 4, vídeo 03: global × local, global implícita, parâmetros locais
- [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 01: criar o escopo na função e expor o retorno, sem objeto global
- [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 02: parâmetro com nome diferente da variável de fora
- [[wiki/sources/javascript-ninja-operador-virgula-e-switch]]: JavaScript Ninja, semana 6, vídeo 01: variáveis da lista com vírgula ficam locais
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: escopo léxico preservado na função retornada (closure)
- [[wiki/sources/javascript-ninja-escopo-de-funcoes]]: JavaScript Ninja, semana 9, vídeo 01: função aninhada só existe dentro da externa e lê o escopo dela
- [[wiki/sources/javascript-ninja-hoisting]]: JavaScript Ninja, semana 9, vídeo 02: global × local na recapitulação; existir × estar disponível
- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: IIFE como escopo local; nome da função só dentro dela
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: global compartilhado entre scripts; sem var muda a global, com var sombreia
- [[wiki/sources/javascript-ninja-objeto-arguments]]: JavaScript Ninja, semana 15, vídeo 03: parâmetro chamado arguments sombreia o objeto
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict barra a global implícita; diretiva com escopo de arquivo ou de função
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: with põe um objeto na cadeia de escopo
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: global como parâmetro da IIFE; with na cadeia de escopo
- [[wiki/sources/javascript-ninja-settimeout]]: JavaScript Ninja, semana 21, vídeo 02: contador fora da função para sobreviver às chamadas
- [[wiki/sources/javascript-ninja-debug-parte-1]]: JavaScript Ninja, semana 23, vídeo 01: painel Scope (Local e Global) numa pausa
- [[wiki/sources/javascript-ninja-debug-parte-2]]: JavaScript Ninja, semana 23, vídeo 02: console da pausa enxerga as locais; fora dela, não
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: IIFE por arquivo; variável do init não existe nos outros métodos
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: escopo de app preservado por closure
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: sombreamento; o de dentro é o mais próximo
