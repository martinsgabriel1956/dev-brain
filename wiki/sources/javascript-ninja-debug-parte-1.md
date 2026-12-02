---
type: source
title: "Debug, parte 1 (JavaScript Ninja, semana 23, vídeo 01)"
aliases: ["JavaScript Ninja debug parte 1", "JS Ninja console, Network e breakpoints", "01 - Debug - parte 1"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, debugging, devtools, chrome-devtools, breakpoint, console, network, call-stack, escopo, reduce, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-debug-parte-1.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Debug, parte 1 (JavaScript Ninja, semana 23, vídeo 01)

## TL;DR

Primeiro vídeo da aula 23 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 15 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], logo depois da revisão do desafio 22. A semana inteira é sobre [[wiki/concepts/debugging|debug]] no navegador, com o [[wiki/entities/chrome-devtools|Chrome DevTools]].

- **Por que debugar:** "pegar o teu código e entender o que está acontecendo [...] em cada linha", e vale "para qualquer linguagem de programação".
- **Exemplo da semana:** `sum`, que soma todos os argumentos com `Array.prototype.reduce.call(arguments, ...)` ([[wiki/concepts/call-e-apply-javascript]], [[wiki/concepts/arguments-javascript]]). `console.log(sum(1, 21, 32, 4))` mostra 58.
- **Console sempre aberto:** cada mensagem mostra `arquivo:linha` (`main.js:9`), e o link abre o arquivo na linha.
- **Aba Network:** tudo o que foi baixado, com status (200 OK, 404), método (GET), tipo, *initiator*, tamanho, tempo, timeline e preview ([[wiki/concepts/http-status-code]]).
- **Aba Sources:** árvore de arquivos e `Ctrl+P` para abrir um arquivo pelo nome.
- **Breakpoint:** clicar no número da linha; a execução pausa ali ("Paused in debugger"). Com a pausa dá para ver o Call Stack, o Scope (Local com `arguments` e `this`, Global) e passar o mouse em valores ([[wiki/concepts/breakpoint-de-depuracao]]).
- **Ordem:** com breakpoint na linha 5 (o `return ...reduce`), o callback da linha 6 não roda "logo depois"; as linhas 5 a 7 são "um comando só".
- **Step over** (setinha ou F10) avança linha a linha.

## Key Claims

### Por que debugar

- "É você pegar o teu código e entender o que está acontecendo com ele, [...] em cada ponto, em cada linha do código, para poder saber quando acontece algum erro."
- "Serve para qualquer outra ferramenta, para qualquer linguagem de programação. Você vai precisar saber debugar essa linguagem para poder entender onde estão os erros."

### O exemplo: `sum` com reduce emprestado

- `sum` "vai retornar todos os argumentos somados", com `Array.prototype` e `call` "para chamar o arguments", porque `arguments` não tem `reduce` (semana 22, [[wiki/concepts/array-like-javascript]]). O callback recebe "o valor acumulado, o meu item atual" e retorna a soma ([[wiki/concepts/metodos-de-array-javascript]]).
- A pergunta que motiva a aula: "como saber realmente o que está acontecendo aqui dentro", a cada iteração do `reduce`.

### Console e Network

- "Sempre que você tiver desenvolvendo, mantenha o console aberto, porque você vai precisar debugar." Cada mensagem mostra "o arquivo onde tem aquela mensagem, dois pontos, a linha onde foi chamado"; clicar abre "o arquivo main.js na linha 9".
- Chrome, Firefox e Edge têm ferramentas parecidas: "pode ser um pouco diferente, mas a ideia principal base é a mesma".
- Na aba Network fica "tudo o que foi baixado ou utilizou a banda da rede". O `main.js` veio com "status 200, ou seja, o status OK", pelo "método GET", tipo script, iniciado "no arquivo index, na linha 9". Ajax vem mais tarde no curso.
- Clicar no arquivo mostra o preview, "um endereço remoto, e várias coisas de rede": "200 OK, 404 não encontrado".

### Sources e breakpoints

- Na aba Sources, `Ctrl+P` (ou `Cmd` no Mac) "para abrir algum arquivo".
- "Breakpoint é um ponto de parada." Clicando no número da linha 5, a linha fica azul e o painel lista `main.js:5`. Ao atualizar: "ele pausou a minha aplicação [...] ele não está executando, mas ele parou exatamente nesse ponto".
- Parado, passar o mouse sobre `Array.prototype` mostra os métodos do array.
- **Call Stack:** "a pilha de execuções". Da linha 5 o fluxo vai para a 9, porque "a linha 6 [...] faz parte de um callback, e o callback não é executado logo depois da linha 5"; as linhas "5 a 6 e 7 é um comando só".
- **Scope:** "visualizar todas as variáveis que estão no meu escopo no momento em que eu parei". Em Local, o objeto `arguments` (0: 1, 1: 21, 2: 32, 3: 4) e o `this`; "algumas propriedades e métodos globais" em Global ([[wiki/concepts/escopo-javascript]]).
- Ter parado em `sum` prova que o `console.log` da linha 9 já foi avaliado: "se ele entrou na função sum, significa que ele passou pelo console.log".
- "Se você quiser saber linha a linha o que está acontecendo [...] você vai clicando aqui nessa setinha, ou apertando F10."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para o depurador do navegador; `references/nodejs-diagnostics.md` só cita `node --inspect` com o Chrome DevTools para heap snapshots. Precisões `[external]` pela documentação do Chrome DevTools (developer.chrome.com/docs/devtools) e pela MDN, sem fetch; demos no Node 22.23.

1. **"Ele passa pelo console.log e depois entra na função":** o argumento do `console.log` é avaliado antes; é a chamada a `sum` que empilha o frame. No Call Stack o frame de baixo é o script anônimo (linha 9) e o de cima `sum` (linha 5) `[external]`.
2. **"Linhas 5 a 7 são um comando só":** é uma instrução só (o `return`) com uma expressão de função dentro. Breakpoint na 6 pausa a cada chamada do callback, o que o vídeo 02 mostra ([[wiki/sources/javascript-ninja-debug-parte-2]]).
3. **O `this` no Scope:** a aula diz que ele "não está representando o window", sem explicar. Dentro de função chamada sem receptor, o `this` é `undefined` no modo estrito, que o curso usa desde a semana 16 ([[wiki/concepts/this-javascript]]); fora dele, o global. Não dá para confirmar pela transcrição qual era o caso.
4. **Edge:** desde 2020 é baseado no Chromium e usa o mesmo DevTools do Chrome `[external]`.
5. **Atalhos no Chrome:** F8 continua, F10 step over, F11 step into, Shift+F11 step out `[external]`.
6. **Legenda:** "divulgar"→debugar (dezenas), "boi que pode"/"boicote"/"bigode"/"bloco político"/"Boi Bonito"→breakpoint, "Windows"/"metro Windows"→(método) reduce, "Sammy"/"Sam"/"Samu"/"ação"→sum, "Harry ponto pronto"→Array.prototype, "meio ponto JS"/"membro do JS"→main.js, "linha Note"→linha nove, "aba Net"→aba Network, "Bay elementos"→aba Elements, "aba Acesso"→aba Sources, "contra o peito"→Ctrl+P, "qual Stack"→Call Stack, "call Bank"/"caubói"→callback. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chrome-devtools]]: a ferramenta da aula.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/debugging]]
- [[wiki/concepts/breakpoint-de-depuracao]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/metodos-de-array-javascript]]
- [[wiki/concepts/arguments-javascript]]
- [[wiki/concepts/call-e-apply-javascript]]
- [[wiki/concepts/http-status-code]]

## Open Questions

- **"JavaScript Ninja"** (legenda: "jovem se queríamos Sininho já"), **"main.js"** (legenda: "meio"), **"myFunction"** (legenda: "Man Foundation"), **"sum"** (legenda: "ação"), **"função"** (legenda: "fanpage"), **"console"** (legenda: "cursor"), **"Edge"** (legenda: "Edina"), **"index"** e **"script"** (legenda: "Hendrix", "escritório"), **"Sources"** (legenda: "Acesso"), **"Ctrl+P"** (legenda: "contra o peito"), **"F10"** (legenda: "e difíceis"), **"funções de debug do browser"** (legenda: "funções de banco do Brasil"): média.
- **"que posso fazer a revisão"** (talvez "depois de fazer"), **"o sabor da melhor forma possível"**, **"Array.prototype construídos com do"** (talvez `.reduce.call(arguments`), **"enganando o JavaScript em Python"**, **"Como disse desci do meu reduce, para que o arguments seja rei nesse dia como editor do array"**, **"Edge da Microsoft, Band, você consegue ter medo de mudar"**, **"ele baixou aquilo roxo"** (talvez o `localhost`), **"Aqui é impossível"** (talvez a aba Response), **"Barra da salvação"**, **"no seu bairro"** (talvez no Sublime), **"o conteúdo da cria"**, **"conduta"** (talvez "pare"), **"meu iPod"**, **"pausa, pausa para ver"** (talvez *Paused in debugger*), **"método com cara de carregamento do construtor, método entre Apple e Filter"**, **"propriedade lei, map, baixei duas do seu site, o reverse, shift, light"**, **"a função fantoche. Essa fala no chão. Essa aí enfia"**, **"minha nomeação"**, **"sabe o que eu posso ver"** (talvez o painel Scope), **"com destaque"**, **"fechar o buraco"**, **"o parâmetro do zero, né, como o valor"**, **"como falha de"**, **"a abertura da minha filha"**, **"dessa data"**: literais.

## Raw quotes

- "Breakpoint é um ponto de parada."
- "sempre que você tiver desenvolvendo, mantenha o console aberto, porque você vai precisar debugar"
- "o callback não é executado logo depois da linha 5"
