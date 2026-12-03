---
type: source
title: "Module pattern: separar a lib DOM, exportar pelo window e a função app (JavaScript Ninja, semana 29, vídeo 01)"
aliases: ["JS Ninja module pattern", "01 - Module Pattern (semana 29)", "JS Ninja window.DOM"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_count: 0
tags: [javascript, module-pattern, iife, escopo, window, modularizacao, es5, design-patterns]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-module-pattern.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-03
---

# Module pattern: separar a lib DOM, exportar pelo window e a função app (JavaScript Ninja, semana 29, vídeo 01)

## TL;DR

Primeiro vídeo da semana 29 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Começa a modularização prometida no fim da semana 28, em dois passos.

- **Separar em arquivos.** A lib `DOM` sai do `desafio-28.js` (195 linhas, "horrível para dar manutenção") para um `DOM.js` com [[wiki/concepts/iife|IIFE]] e `'use strict'`, carregado no HTML **antes** do script que a usa.
- **O erro esperado.** Carregar não basta: `DOM is not defined`, porque a função ficou no escopo da IIFE. A saída não é jogar tudo no global, e sim exportar só o necessário: `window.DOM = DOM` no fim do arquivo e, no consumidor, `window.DOM` entrando como parâmetro da IIFE ([[wiki/concepts/escopo-javascript]], [[wiki/concepts/poluicao-do-escopo-global]]).
- **O [[wiki/concepts/module-pattern|module pattern]].** Uma função `app` que retorna um objeto com métodos; `app().init()` dispara o módulo. As funções soltas do desafio vão para dentro de `app`.
- **O tropeço.** As variáveis declaradas dentro de `init` não existem nos outros métodos (erro com `$inputCEP`); a correção é subi-las para o escopo de `app`, onde todos os métodos as enxergam.
- **Fecho:** "a ideia é você criar uma função que você retorna a alguns métodos dessa função, que você acesse de fora". Outras formas ficam para o vídeo seguinte ([[wiki/sources/javascript-ninja-module-pattern-parte-2-revealing-module-pattern]]).

## Key Claims

### Por que modularizar

- "Primeiramente precisa separar o nosso código em módulos. A gente precisa aprender a modularizar o nosso código para que [...] nosso código seja reutilizado [...] seja legível."
- "O arquivo com 195 linhas de código é gigantesco e horrível para dar manutenção." Depois da separação, o `DOM.js` fica com 79 linhas: "tá bem melhor do que 200 linhas".

### Ordem dos scripts

- "Como a gente precisa dela antes do nosso script, então a gente vai sempre chamar as nossas libs [...] antes do nosso código. Então eu vou colocar aqui o DOM.js, e logo depois do DOM.js, aí sim eu vou chamar o desafio-28.js."

### A IIFE esconde dos dois lados

- Com o arquivo separado, o console mostra "DOM is not defined".
- "Quando a gente tem uma IIFE [...] ele é uma função [...] Então a função DOM tem em seu escopo dessa IIFE. Ou seja, nenhum código de fora consegue acessar essa minha lib DOM."
- "Nem dentro da lib DOM eu consigo acessar qualquer coisa aqui do meu desafio 28 [...] e nem dentro do meu desafio 28 eu consigo acessar o que está na lib DOM."

### Exportar só o necessário

- "Eu preciso colocar tudo no escopo global então para poder conversar? Não. O ideal é que mantenha o escopo local [...] Só que a gente vai exportar, ou colocar no escopo global, somente aquilo que a gente precisa."
- "No final do arquivo, eu vou dizer que o window.DOM recebe [...] estou criando uma propriedade do meu objeto, sendo que está recebendo a minha lib DOM."
- No consumidor: "Eu posso importar aqui a minha window.[DOM]. Lembra que eu posso importar objetos globais aqui na minha IIFE [...] quando eu passo um parâmetro com uma função, esse parâmetro fica com o escopo local."
- O erro de rede que sobra na demo é da internet desligada de propósito, "não é o erro do DOM".
- `window` e `document` também podem entrar como parâmetros da IIFE da lib, "até para manter boas práticas", mas usados uma vez "não vai fazer muita diferença".

### A função app

Estrutura, reconstruída pela fala:

```javascript
function app() {
  // variáveis do módulo aqui, fora do init (depois da correção)
  return {
    init: function () {
      // declarações e chamadas
    }
  };
}
app().init();
```

- "Ele é basicamente uma função [...] ela vai retornar alguns métodos [...] Esse objeto vai ter uma propriedade, um método chamado init."
- "Eu utilizo app, executou ela, porque é uma função. Ela vai retornar um objeto, e eu faço ponto [init]."
- "Vai ficar centralizado no app tudo aquilo que faz parte do nosso módulo."
- O problema: a variável `$inputCEP` criada dentro do `init` "só vai ser acessível dentro desse método. Ele não vai ser acessível de fora, e esses outros métodos estão fora do init [...] Eu preciso pegar essas variáveis e botar todas elas do lado de fora do meu init."
- Variante: sem `init`, a função só executa; ou "fazer um window ponto" para usar `app` em outro lugar.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem referência para o module pattern nem para IIFE (só ES Modules × CommonJS em `typescript-core.md` e closures como fonte de memory leak em `typescript-patterns.md`). Precisões `[external]` pela MDN (https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) e por Addy Osmani, *Learning JavaScript Design Patterns* (https://www.patterns.dev/vanilla/module-pattern), de memória, sem fetch.

1. **"Module pattern" é a função que devolve o objeto, não o arquivo separado.** A primeira metade da aula (arquivo próprio + `window.DOM`) é o padrão de *namespace global* que o module pattern costuma acompanhar; a privacidade vem do escopo da função ([[wiki/concepts/module-pattern]]).
2. **Na forma clássica, `app` é uma IIFE.** A aula declara `function app()` e a chama; a forma de Osmani é `var app = (function () { ... return {...}; })()`, que roda uma vez e deixa um único objeto (um [[wiki/concepts/singleton-pattern|singleton]]). Chamar `app()` duas vezes cria dois estados independentes.
3. **A correção do `init` é escopo, não magia.** Variáveis no escopo de `app` são vistas por todos os métodos porque eles são [[wiki/concepts/closure-javascript|closures]] sobre esse escopo, o assunto do vídeo 02. Verificado no Node 22: `$inputCEP` declarada no `init` e lida em outro método lança `ReferenceError`.
4. **A ordem dos `<script>` vira dependência implícita.** Trocar a ordem quebra sem aviso; o global `window.DOM` ainda pode colidir com outra lib. ES Modules (`<script type="module">`, `import`/`export`) resolvem as duas coisas: escopo por arquivo, dependência declarada e modo estrito por padrão. CommonJS (`require`/`module.exports`) faz o mesmo no Node ([[wiki/concepts/modulos-nodejs]], [[wiki/concepts/script-async-defer]]).
5. **Legenda.** Trocas principais: "Gelson Fernandes nasceu aqui"→Ninja, eu sou o Fernando Daciuk; "modo de perto"/"molde de Peter Bond"/"modo MP3"/"módulo Pet"/"molde de pedra"/"modo repetem"→module pattern; "libido"/"álibi do dono"/"alívio do dono"/"Líbia do dono"/"Alibi"/"ali Bidu"→lib DOM; "dono"/"vudu"/"filme"/"Google"→DOM; "dou um ponto de S"→DOM.js; "tele de"/"Tela de"/"TL de"/"tio além de"/"chefe de"/"time de"→desafio; "é f"/"e fiquei"/"e afirmou"/"fila"/"filha"→IIFE; "uso Switch"→use strict; "the field"→defined; "fugindo"/"Windows"/"lindo"/"ídolo"→window; "documento"→document; "EPP"/"EP"/"rap"→app; "Int"/"Kinect"/"limite"/"laptop"→init; "impoluto sépia"/"input Sepp"→$inputCEP; "Sepe"→CEP. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/module-pattern]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/closure-javascript]]
- [[wiki/concepts/encapsulamento]]
- [[wiki/concepts/modulos-nodejs]]
- [[wiki/concepts/script-async-defer]]

## Open Questions

- **"função f"** (×3: "fora da função f", "uma função f que vai englobar", "joguei toda uma função f"): talvez `app` ou IIFE; literal.
- **"Blatter falha"** na mensagem de erro do `$inputCEP` (talvez "is not defined") e **"Nesse clima, serve para quem quiser ter fair play"**: literais.
- **"uma blog de fora"**: provavelmente a API de CEP do desafio 28; literal.
- **"fora do nosso colo"**, **"is not falhas"**, **"que eu já vi esse cliente"**, **"Errado isso"**, **"vá pelo escopo global"**, **"era só como a de propriedade que mudou"**, **"o DOM está isso como global"**, **"aumentou no init"**, **"em outra equipe"**, **"isso foi tela para o window"**, **"esse aspecto, se esses módulos"**: literais.
- **"A ideia era ter 30, né"**: o curso previa 30 semanas; o vídeo 02 confirma que vai passar.

## Raw quotes

- "Eu preciso colocar tudo no escopo global então para poder conversar? Não."
- "Vai ficar centralizado no app tudo aquilo que faz parte do nosso módulo."
- "A ideia é você criar uma função que você retorna a alguns métodos dessa função, que você acesse de fora."
