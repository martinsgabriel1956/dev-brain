---
type: source
title: "JS no browser (JavaScript Ninja, semana 15, vídeo 01)"
aliases: ["JavaScript Ninja JS no browser", "JS Ninja script no navegador", "01 - JS no browser"]
date_created: 2026-11-30
date_updated: 2026-11-30
source_count: 0
tags: [javascript, navegador, tag-script, carregamento-de-scripts, cache, escopo, escopo-global, iife, window, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-js-no-browser.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-30
---

# JS no browser (JavaScript Ninja, semana 15, vídeo 01)

## TL;DR

Primeiro vídeo depois da revisão do desafio da semana 14 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 17,5 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Depois de funções, objetos e arrays, o curso entra em JavaScript no navegador.

- **A tag `<script>`:** ou com `src` apontando para um arquivo, ou com o código dentro dela. Pode ir "tanto no head como no body" e funciona "exatamente da mesma forma" ([[wiki/concepts/carregamento-de-scripts]]).
- **Servidor é opcional por enquanto:** sobe um `SimpleHTTPServer` do Python em `localhost:9000`, mas diz que dá para abrir o arquivo direto, ou usar Apache ou Node.
- **Head × fim do body:** no head, o browser "primeiro vai baixar aquele script, vai parsear", e só depois continua carregando a página. Com muitos scripts, a página espera todos. Por isso, script "sempre no final, antes do fechamento do body" ([[wiki/concepts/script-async-defer]]).
- **Externo em vez de inline:** o arquivo separado o navegador põe em cache e, na próxima vez, "pega na memória"; o inline vem junto do HTML toda vez ([[wiki/concepts/http-caching]]).
- **Dois arquivos, um global:** `name = "Fernando"` em `main.js` aparece num `console.log(name)` em `main2.js`, porque scripts clássicos dividem o escopo global. `main2` reatribui e "sobrescreveu" ([[wiki/concepts/poluicao-do-escopo-global]]).
- **Sem `var` dentro da função, muda a global; com `var`, são "duas variáveis" com o mesmo nome** ([[wiki/concepts/escopo-javascript]], [[wiki/concepts/var-let-const]]).
- **Regra do curso:** no browser, todo código dentro de uma [[wiki/concepts/iife|IIFE]]. Quando um arquivo precisar compartilhar algo com outro, "exportar esse cara como global", assunto prometido para depois.

## Key Claims

### A tag script

- "A gente tem uma tag chamada script. Essa tag [...] vai colocar uma propriedade chamada src, que vai apontar para o nosso arquivo JavaScript, ou a gente vai colocar dentro dessa tag script ou nosso script."
- O JavaScript "pode ser incluído basicamente em qualquer parte do texto HTML, tanto no head como no body".
- O `console` vale "tanto no browser como no Node".

### Servidor local

- Sobe "um servidor básico em Python", `SimpleHTTPServer`, e acessa `localhost` na porta 9000. Alternativas: Apache, Node, ou "abrir diretamente o arquivo".
- "Em alguns momentos a gente vai precisar ter algum servidorzinho iniciado." Promete deixar no repositório do curso como subir "um servidorzinho simples com Node".

### Head × body

- "Antigamente, no início da era da internet, o correto era se colocar no head, porque tudo o que seria lógica da [...] página HTML deveria ficar no head."
- "Quando você coloca isso no head, o browser primeiro vai baixar aquele script, vai parsear [...] e depois que ele fizer isso, ele vai continuar carregando [...] a página."
- "A tua página que está aqui no body seria carregada somente depois que todos os scripts fossem carregados." Daí o script "sempre no final, antes do fechamento do body".

### Externo × inline

- "Não é muito recomendado [inline]. O recomendado é você utilizar um script externo [...] porque com isso externo você faz cache desses scripts."
- "Na próxima vez que ele for carregado, se o script já tiver sido carregado a primeira vez, ele simplesmente pega na memória interna [...] e carrega."
- Cria `main.js` na raiz e depois o move para uma pasta `JS`, ajustando o caminho no `src`.

### Escopo global entre arquivos

- `main.js` tem uma variável `name` com "Fernando"; `main2.js` só faz `console.log(name)`. "Ele retornou Fernando pra mim", porque a variável foi criada "no [...] escopo global. Eu não coloquei dentro de nenhuma função."
- "Isso é bastante perigoso": em `main2.js`, `name` igual a "João" sobrescreve o valor do outro arquivo.
- Com a variável dentro da IIFE em `main.js`, `main2` continua mostrando "João", e depois "ninja": "está pensando em algo que ficou na memória", "ainda que eu atualize meu browser" (ver Precisões 1).

### Global × local na função

- Global `name = "global"`; dentro da função, `name = "local"` sem `var`: "as duas viram [...] local". "Como eu não [...] coloquei var pra essa variável aqui, ele acabou modificando a variável global."
- Com `var` dentro da função: "o JavaScript cria duas variáveis: uma name no escopo global e uma name no escopo local [...] apesar de ter o mesmo nome".

### A regra

- "Quem for trabalhar no browser [...] a gente vai sempre trabalhar dentro de uma IIFE." "Quando eu quiser compartilhar [...] alguma coisa de um arquivo com um outro, aí a gente vai exportar esse cara como global. Isso eu vou mostrar pra vocês mais pra frente."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para a tag script nem para o global do navegador. As precisões vêm da MDN e da especificação HTML, marcadas `[external]`, sem fetch nem reprodução no navegador.

1. **O "João" que sobrevive ao reload é o `window.name`.** `[external]` Num script clássico, `var name` no topo não cria uma variável nova: `name` já é uma propriedade de `window`, o nome da aba. Atribuir a ela chama o setter, que converte tudo para string, e esse valor fica guardado na aba entre recarregamentos da mesma página ([MDN, Window.name](https://developer.mozilla.org/en-US/docs/Web/API/Window/name)). Por isso "João" e depois "ninja" continuaram aparecendo depois que a atribuição foi apagada. Com qualquer outro nome (`userName`), o reload cria um global novo e vazio, e o `console.log` de `main2` daria `ReferenceError`. A conclusão da aula ("ficou na memória" porque é global) está errada no mecanismo, mas o exemplo reforça o ponto dela: o global do navegador já vem cheio de nomes. Confiança alta.
2. **Cache do arquivo pode confundir a demo.** `[external]` `SimpleHTTPServer` manda `Last-Modified` sem `Cache-Control`, e o navegador pode usar cache heurístico do `.js` num reload comum. Se o arquivo editado não aparece, é cache, não escopo ([[wiki/concepts/http-caching]]). Hard reload ou DevTools com "Disable cache" evita.
3. **Fim do body era o remédio da era ES5; hoje é `defer`.** `[external]` `<script src defer>` (ou `type="module"`) no head baixa em paralelo e executa depois da leitura do HTML, na ordem. O script no fim do body só começa a baixar quando o parser chega nele ([[wiki/concepts/carregamento-de-scripts]], [[wiki/concepts/script-async-defer]]). A aula descreve bem o bloqueio do parser, mas não cita `defer` nem `async`.
4. **Inline também tem vantagem.** `[external]` Script inline economiza uma requisição e serve para código pequeno e crítico. O ganho do externo vem do cache entre páginas e visitas, e depende dos headers de cache. A aula trata o externo como sempre melhor; é o padrão certo para código de aplicação.
5. **`console.log` no começo da função com `var` mais abaixo.** O trecho em que a aula diz que o log "vai chamar a função local primeiro [...] e depois [...] a global" está truncado na legenda. `[external]` Pelo [[wiki/concepts/hoisting-javascript|hoisting]], se a função declara `var name` em qualquer ponto, um `console.log(name)` antes da declaração mostra `undefined`, não a global ([[wiki/sources/javascript-ninja-hoisting]]).
6. **Global compartilhado só em scripts clássicos.** `[external]` Com `<script type="module">`, cada arquivo tem escopo próprio e compartilha só o que exporta. O "exportar como global" prometido é o padrão da era ES5: pendurar um objeto em `window` (`window.App = ...`) de dentro da IIFE ([[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/window-e-bom]]).
7. **`SimpleHTTPServer` é do Python 2.** `[external]` No Python 3: `python3 -m http.server 9000`. No Node: `npx http-server` ou `npx serve`. Abrir via `file://` funciona para scripts clássicos, mas módulos ES e `fetch` exigem servidor.
8. **Legenda.** Trocas principais: "jovem ninja"→JavaScript Ninja, "nasci Silva"→Daciuk, "Brasil"/"Braudel"/"progresso"→browser, "rádio"/"Red"/"Reddit"/"rede"→head, "bar"/"baile"/"Balaio"→body, "tecla"/"escrita"→tag/script, "C"→src, "único ponto HTML"→index.html, "esquetes"→cache, "meio"/"em dois"→main/main2, "nem"/"nem me"→name, "a FIA"/"gafe"/"FPF"/"esfera"/"é f"→IIFE, "servidor vizinho"→servidorzinho, "suportar"→exportar. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/carregamento-de-scripts]]
- [[wiki/concepts/script-async-defer]]
- [[wiki/concepts/http-caching]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/iife]]
- [[wiki/concepts/var-let-const]]
- [[wiki/concepts/hoisting-javascript]]
- [[wiki/concepts/window-e-bom]]

## Open Questions

- **"Que posso fazer a revisão"**: provavelmente "e após fazer a revisão" (média). Literal no raw.
- **"Criei um diretório que JavaScript que nem de exemplos"**: talvez "JavaScript Ninja de exemplos"; literal.
- **"Vou abrir o meu, me abrir, e ainda vou ter na timeline"**: talvez o editor (Sublime?); literal.
- **"A gente vai criar aqui e montar inscritos"**: provavelmente "uma tag script"; literal.
- **"Ter menos ele"**: provavelmente `-m`, de `python -m SimpleHTTPServer`; literal. "Passaporte aqui" talvez "Python aqui".
- **"Na metade do século 20"**, **"ACM Neto"**, **"detonar Fernando [...] encomendou isso"**, **"o nome de humanos"**, **"essa mulher"**: trechos ilegíveis da legenda; literais.
- **"Head titular de mídia"**: talvez "head, title e meta"; literal.
- O vídeo promete mostrar como "exportar esse cara como global" e continuar o assunto no próximo vídeo. Na wiki, o seguinte é [[wiki/sources/javascript-ninja-o-objeto-this]] (semana 15, vídeo 02).

## Raw quotes

- "porque com isso externo você faz cache desses scripts"
- "isso é bastante perigoso"
- "a gente vai sempre trabalhar dentro de uma IIFE"
