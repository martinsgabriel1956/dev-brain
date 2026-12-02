---
type: source
title: "Debug, parte 3 (JavaScript Ninja, semana 23, vídeo 03)"
aliases: ["JavaScript Ninja debug parte 3", "JS Ninja step into, console API e debugger", "03 - Debug - parte 3"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, debugging, devtools, breakpoint, step-into, console, debugger, producao, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-debug-parte-3.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Debug, parte 3 (JavaScript Ninja, semana 23, vídeo 03)

## TL;DR

Terceiro vídeo da semana 23 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 12,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]].

- **Desativar breakpoints:** o botão "Deactivate breakpoints" ignora todos sem apagá-los; clicar de novo reativa ([[wiki/concepts/breakpoint-de-depuracao]]).
- **Step into** (setinha para baixo com bolinha) entra na próxima chamada de função, mesmo sem breakpoint dentro dela; **step out** (setinha para cima) volta para quem chamou. Usado para entrar em `sum` e, de lá, no callback do `reduce`.
- **Avaliar na pausa:** no console, `typeof` das variáveis locais confirma que são números.
- **A API de console:** `console.log` já é debug, sem pausar. `console` é um objeto do browser, "não é do JavaScript", com vários métodos; `console.clear()` limpa ([[wiki/concepts/console-api]]).
- **A palavra `debugger`:** onde estiver, o código pausa como num breakpoint, mas só com o DevTools aberto. "Lembre-se de remover" antes de produção.
- Próximo vídeo: medir tempo de execução.

## Key Claims

### Desativar breakpoints

- "Tem esse cara aqui que desativa os breakpoints [...] quando você passar para o próximo, ele vai simplesmente ignorar todos os breakpoints [...]. Se você quiser voltar, você clica nele de novo e ele volta a funcionar normalmente."
- Avançar linha a linha às vezes cai no script de uma extensão do Chrome; é para ignorar.

### Step into e step out

- Parado na linha 9 (`console.log(sum(...))`), "digamos que você não tenha um breakpoint nessa função [...] mas eu quero entrar dentro dessa função": o botão "step into next function call [...] vai entrar na próxima chamada de função".
- "Eu consigo voltar também, clicando na setinha pra cima [...]. Ele volta onde você chamou aquele cara."
- Dentro de `sum`, o step over não entra no callback; para entrar, outro step into na linha do `reduce`. "Eu não tenho um breakpoint [...] na linha 6, mas eu posso parar sem utilizar especificamente" um breakpoint.
- Se se perder, "atualizou tal página e começa a debugar novamente".
- No console, durante a pausa, verifica com `typeof` que os dois valores são números: "ele vai fazer essa soma normal".

### A API de console

- "Outra forma que a gente tem de debugar, que a gente já está fazendo há algum tempo [...] é utilizar o console." O `console.log` "só não vai parar a nossa aplicação".
- "Console [...] é uma parte do browser, do navegador. Se você chamar o console aqui no console, você vai ver que ele é um objeto." Firefox e Edge também têm. "Essa API de console é um objeto do browser, e não é do JavaScript."
- A documentação do Chrome DevTools lista os métodos. `console.clear()` "vai limpar o console e vai dizer que o console foi limpo". Inspecionando `console`: `assert`, `clear`, `count`, `debug`, `group`, `groupCollapsed`, `log` e outros.

### A palavra debugger

- "Utilizando uma palavra chamada debugger [...]. Eu não vi isso aqui funcionando no Firefox. Eu sei que funciona no Chrome. [...] Ela não faz parte do JavaScript também, ela é específica do browser."
- "Ele é como se ele criasse um breakpoint [...] onde estiver aquele debugger, só meu código vai parar." Útil quando "você não quer abrir o teu arquivo aqui pra colocar qualquer breakpoint".
- "Tome cuidado de não esquecer essa palavra debugger [...] em produção." No Chrome só para com o console aberto: "se eu fechar o console e atualizar, ele não para". "Lembre-se de remover o código e não deixar o debugger de lá."

## Precisões e tensões com a wiki

`⚠️` Sem arquivo de referência na lang-dynamic para o depurador ou para a API de console. Precisões `[external]` pela MDN e pelo Console Standard do WHATWG, sem fetch; demo no Node 22.23.

1. **`debugger` faz parte do JavaScript.** É uma instrução do ECMAScript desde o ES5 (*DebuggerStatement*). Sem depurador conectado, é no-op: verificado no Node, a linha roda sem efeito. O Firefox também pausa nela `[external]` ([MDN, debugger](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/debugger)).
2. **`console` não é do ECMAScript, de fato.** É especificado pelo Console Standard do WHATWG e implementado por navegadores, Node, Deno e Bun `[external]`. A aula acerta aqui e erra no `debugger`; as duas afirmações aparecem juntas.
3. **Esquecer o `debugger` em produção:** para quem abre o DevTools. A regra `no-debugger` do ESLint e a opção `drop_debugger` de minificadores como o Terser cobrem isso `[external]`.
4. **Step into em código assíncrono:** no Chrome atual, step into segue para o callback agendado (por exemplo `setTimeout`) `[external]`. A aula usa só código síncrono.
5. **Legenda:** "bem estar"/"brinco pois"/"Brics pois"/"blog pois"/"brinde pois"→breakpoint(s), "santinha"/"senti que"/"certinhas"→setinha(s), "BLOG QUE QUER estepe neste ponto focal"→botão que é step into next function call, "Santa"/"são"→sum, "consola apontam"→console.clear, "propaganda"/"de barganha"/"de banheiro"/"blogueira"/"pedido"/"cliente"→debugger, "Brasil"/"Braudel"→browser. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/chrome-devtools]]: a ferramenta.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/breakpoint-de-depuracao]]
- [[wiki/concepts/console-api]]
- [[wiki/concepts/debugging]]
- [[wiki/concepts/typeof-javascript]]

## Open Questions

- **"breakpoint"** (legenda: "bem estar"), **"uma blusinha do breakpoint"** (o ícone de breakpoint riscado?), **"step into next function call"** (legenda: "estepe neste ponto focal"), **"setinha [pra] cima"** (legenda: "tática cima"), **"console.clear"** (legenda: "consola apontam"), **"assert, constructor, debug, group, collapsed"** (legenda: "pontuações de E.coli construtor de banco de grupo colapso"): média.
- **"Leiria pop como Lady Gaga"** (talvez `typeof` + nome da variável), **"Tapioca aqui do item"** (talvez `typeof item`), **"uma lixeira"**, **"Cada vez que você passa... bem. Então você tinha azul"**, **"como você viu, a qual eu usei"**, **"Você também consegue mudar o código... estavam lá"**, **"dá postar"**, **"Essa pesquisa que você tinha"**, **"porque estava se sentindo"**, **"um bando de navegador"**, **"sentido de debug, como o novo"**, **"O público pode perceber"**, **"especificamente sobre que pode"**, **"o controle e o console"**, **"dois games"**, **"seu quintal, mostrando somente sua memória"**, **"onde sempre gostei"**, **"procurou imitar"**, **"no Microsoft Shield"** (talvez Edge), **"Tiver vida aqui"**, **"buscar o seu código"** (talvez debugar), **"o Chrome de todos aqueles Cds revela para outro que não me importo de roubar dentuço"**, **"o elemento neutro"**, **"no perfil dos seus favoritos"**, **"de bem estar"**, **"30min"**, **"funciona com o balde"** (talvez Edge), **"um código cheio"**, **"o meu sorriso aberto"**, **"o tempo de produção"**, **"o tempo dia"**: literais.

## Raw quotes

- "onde estiver aquele debugger, só meu código vai parar"
- "Lembre-se de remover o código e não deixar o debugger de lá"
