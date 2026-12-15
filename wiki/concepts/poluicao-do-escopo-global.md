---
type: concept
title: "Poluição do escopo global (JavaScript)"
aliases: ["poluição do escopo global", "global namespace pollution", "variável global implícita", "implicit global", "global leak", "globais acidentais"]
date_created: 2026-11-24
date_updated: 2026-12-15
source_count: 19
tags: [javascript, escopo, escopo-global, var, modo-estrito, memoria, boas-praticas]
skill: lang-dynamic
status: stub
---

# Poluição do escopo global (JavaScript)

Colocar nomes no escopo global sem necessidade. Num script de navegador, todos os scripts da página dividem o mesmo global, então qualquer nome ali pode colidir com outro, ser sobrescrito por outro script e ficar vivo até a aba fechar ([[wiki/concepts/escopo-javascript]]).

## Como acontece

- `var` ou `function` no topo de um script (não módulo): viram propriedade de `window`/`globalThis`. `[external]`
- **Global implícita:** atribuir a um nome nunca declarado (`total = 0`, inclusive dentro de função) cria a global no modo não estrito, no momento em que a linha roda. No modo estrito é `ReferenceError`. `[external]`
- `let`/`const` no topo de um script ficam no global léxico: não viram propriedade de `window`, mas ainda colidem entre scripts.

## Por que é ruim

- **Colisão de nomes:** dois scripts com `var config` se sobrescrevem; `var name` troca `window.name`. `[external]`
- **Memória:** o global é raiz do coletor de lixo, então o que ele referencia nunca é coletado enquanto a referência existir ([[wiki/concepts/gerenciamento-de-memoria]]).
- **Acoplamento:** qualquer função pode ler e alterar o valor; o fluxo de dados fica invisível. No servidor, o mesmo problema aparece como estado mutável compartilhado entre requisições ([[wiki/concepts/estado-global-em-servidor]]). Constantes sem mutação são a exceção inofensiva ([[wiki/concepts/estado-global-inofensivo]]).

Crockford põe as globais no topo das "partes horríveis" do JavaScript (*JavaScript: The Good Parts*, 2008, apêndice A). `[external]`

## Remédios

- Declarar sempre (`const`, `let`; na era ES5, `var`) ([[wiki/concepts/var-let-const]]).
- `'use strict'`, ou código em módulos ES e classes, onde o modo estrito é o padrão.
- Módulos ES: cada arquivo tem escopo próprio; só sai o que for exportado.
- Na era ES5: IIFE (`(function () { ... })()`) e um único objeto namespace (`var App = {}`).
- Lint: `no-undef` e `no-implicit-globals` do ESLint. `[external]`

## No JavaScript Ninja, semana 4, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]], o escopo global "é algo ruim" e "um erro de design da linguagem". Mostra a global implícita (atribuir sem `var` dentro da função cria a variável no global depois da invocação) e cita dois custos: "conflito de nomes" e memória que o JavaScript "não vai poder limpar". Remédio da aula: "sempre utilize a palavra-chave var". O modo estrito, a IIFE e os módulos não aparecem.

## No JavaScript Ninja, semana 6, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operador-virgula-e-switch]], trocar as vírgulas de `var a = 1, b = 2, c = 3` por ponto e vírgula "cria a, b, c como variáveis globais, porque eu não estou utilizando a palavra-chave pra eles". Na verdade só `b` e `c` viram globais implícitas (o `a` continua com `var`), e só fora do modo estrito. A versão mais traiçoeira da mesma armadilha é `var a = b = c = 3`.

## No JavaScript Ninja, semana 9, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-hoisting]], `myFunction` declarada no topo do arquivo está "no escopo global" e acessível "de qualquer lugar do meu código". `[external]` No arquivo executado pelo Node (CommonJS) ela fica no escopo do módulo: `typeof globalThis.myFunction` dá `'undefined'` (verificado). Num `<script>` do navegador, vira `window.myFunction`.

## No JavaScript Ninja, semana 9, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-iife]], a IIFE é a resposta do curso ao global: "você fecha um escopo local". O exemplo: com "30 arquivos JavaScript", uma variável global mudada em um muda em todos. "Quanto menor for o teu escopo, melhor para você." Daí em diante, todos os desafios vêm dentro de uma IIFE ([[wiki/concepts/iife]]). `[external]` O compartilhamento vale para `<script>` clássicos; módulos ES e arquivos do Node têm escopo próprio.

## No JavaScript Ninja, semana 15, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser]], a demonstração concreta dos "30 arquivos": `name` criada em `main.js` aparece num `console.log` em `main2.js`, e `main2` a sobrescreve. "Isso é bastante perigoso." O remédio é a IIFE em todo arquivo, e o que precisar ser compartilhado será exportado "como global" de propósito. `[external]` A variável escolhida, `name`, já existe no global do navegador (`window.name`): o setter converte para string e o valor fica na aba entre recarregamentos, o que explica o "João" que a aula viu sobreviver ao reload ([[wiki/concepts/window-e-bom]]).

## No JavaScript Ninja, semana 15, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-o-objeto-this]], outra porta para o global: um construtor chamado sem `new` tem `this` igual ao `window`, e `this.prop1 = ...` cria `window.prop1`. A aula liga isso à variável sem `var` da aula anterior. `[external]` Modo estrito transforma os dois casos em erro (`TypeError` no construtor, `ReferenceError` na atribuição sem declaração) ([[wiki/concepts/funcao-construtora-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]], o remédio que faltava na semana 4: `'use strict'` transforma a variável sem `var` em `ReferenceError` dentro da função ([[wiki/concepts/modo-estrito-javascript]]). O curso junta os dois remédios da era ES5, IIFE e diretiva dentro dela. `[external]` Verificado no Node 22: sem a diretiva `typeof myName` dá `'string'` fora da função; com ela, o erro sai na atribuição.

## No JavaScript Ninja, semana 16, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], a segunda porta para o global fechada pelo modo estrito: o construtor chamado sem `new` deixa de criar `window.name`, `window.lastName` e `window.age` e passa a lançar erro ([[wiki/concepts/modo-estrito-javascript]]). "Esse é um problema bem grande que a gente tem."

## No JavaScript Ninja, semana 16, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]], `delete` não apaga variável declarada. `[external]` A global implícita é exceção: é propriedade configurável do objeto global, e `delete` a remove (verificado). Mais uma diferença entre esquecer o `var` e declarar ([[wiki/concepts/operador-delete-javascript]]).

## No JavaScript Ninja, semana 20, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]], tudo o que está em `window` "a gente pode utilizar também sem chamar o window", e um global entra na IIFE como parâmetro. `[external]` Só `var` e `function` no topo de script clássico viram propriedades de `window`; `let`, `const` e `class` ficam num registro global à parte, que ainda polui o escopo compartilhado mas não o objeto ([[wiki/concepts/window-e-bom]]).

## No JavaScript Ninja, semana 29, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-module-pattern]], a promessa da semana 15 se cumpre: para dois arquivos conversarem, "eu preciso colocar tudo no escopo global [...]? Não. O ideal é que mantenha o escopo local [...] exportar [...] somente aquilo que a gente precisa". Um nome só, `window.DOM`, sai da IIFE da lib; no vídeo 02, `window.app` ([[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]). `[external]` É o namespace único da era ES5; ainda depende da ordem dos `<script>` e pode colidir, o que os módulos ES resolvem ([[wiki/concepts/module-pattern]]).

## No JavaScript Ninja, semana 30, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]], um `counter` solto é alterado por outra função (vai a 50) e o `increment` segue dali: "eu não sei se vai ter uma ou outra função de alguma outra biblioteca [...] que pode talvez afetar essa variável global [...] por isso é ruim". O remédio é o contador dentro de uma IIFE.

## No JavaScript Ninja, aula bônus (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-uglifyjs-parte-2]], um custo novo do global: o minificador não renomeia `window` nem nada que possa vir de fora; passado à IIFE como parâmetro, encolhe. Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], o argumento final do curso: objeto pendurado no `window` nunca é coletado, e acumular isso é memory leak, "a verdadeira ideia por trás de você nunca utilizar variáveis globais" ([[wiki/concepts/garbage-collection-javascript]]). Precisão: global ocupa memória a página toda, mas leak é o que cresce sem querer; a colisão de nomes continua sendo o motivo principal.

## Sobrescrever uma função global (`console.log`)

Problema vizinho, citado em [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: trocar o `console.log` global por outra implementação. Centraliza o log, mas o time pode não saber da troca, e uma falha de performance ali atinge todo código que usa a função. Melhor importar um logger explícito.

## Key sources

- [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]]: JavaScript Ninja, semana 4, vídeo 03: global como erro de design; variável sem var; conflito de nomes e memória
- [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 01: retornar objeto da função em vez de criá-lo no global (germe do module pattern)
- [[wiki/sources/javascript-ninja-operador-virgula-e-switch]]: JavaScript Ninja, semana 6, vídeo 01: ponto e vírgula no lugar da vírgula vira global implícita
- [[wiki/sources/javascript-ninja-hoisting]]: JavaScript Ninja, semana 9, vídeo 02: função no topo do arquivo; global no navegador, módulo no Node
- [[wiki/sources/javascript-ninja-iife]]: JavaScript Ninja, semana 9, vídeo 03: IIFE contra o global; 30 arquivos no mesmo escopo
- [[wiki/sources/javascript-ninja-js-no-browser]]: JavaScript Ninja, semana 15, vídeo 01: main.js e main2.js dividem o global; window.name sobrevive ao reload
- [[wiki/sources/javascript-ninja-o-objeto-this]]: JavaScript Ninja, semana 15, vídeo 02: construtor chamado sem new pendura as propriedades no window
- [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]]: JavaScript Ninja, semana 16, vídeo 01: use strict transforma global implícita em ReferenceError
- [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]]: JavaScript Ninja, semana 16, vídeo 02: use strict impede o construtor sem new de pendurar propriedades no window
- [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]]: JavaScript Ninja, semana 16, vídeo 03: global implícita é apagável com delete, var não
- [[wiki/sources/javascript-ninja-js-no-browser-window-alert-with-prompt]]: JavaScript Ninja, semana 20, vídeo 01: global entra na IIFE por parâmetro; globais sem o prefixo window
- [[wiki/sources/javascript-ninja-module-pattern]]: JavaScript Ninja, semana 29, vídeo 01: exportar só window.DOM em vez de tudo no global
- [[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]: JavaScript Ninja, semana 29, vídeo 02: window.app = app(): um global com só os métodos revelados
- [[wiki/sources/javascript-ninja-closure-e-manipulacao-de-css]]: JavaScript Ninja, semana 30, vídeo 01: counter global mexido por outra função
- [[wiki/sources/javascript-ninja-uglifyjs-parte-2]]: JavaScript Ninja, aula bônus, vídeo 03: globais não são renomeadas pelo mangle
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: objeto no window nunca é coletado; memory leak
- [[wiki/sources/alternativa-ao-console-log-nodejs-pacote-debug-erick-wendel]]: por que não substituir o `console.log` global

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

O mesmo problema no CSS: uma classe `.Button` em arquivo global estiliza qualquer `.Button` do app ([[wiki/sources/react-the-complete-guide-modulo-05-02-delineando-o-problema]]). [[wiki/concepts/css-modules]] resolve gerando nomes únicos por arquivo no build ([[wiki/sources/react-the-complete-guide-modulo-05-10-css-modules]]).
