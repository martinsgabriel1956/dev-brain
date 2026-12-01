---
type: source
title: "JS no browser: parâmetros da IIFE, window, alert, with e prompt (JavaScript Ninja, semana 20, vídeo 01)"
aliases: ["JavaScript Ninja window alert prompt", "JS Ninja with e if de uma linha", "01 - JS no browser - Selecionar elementos do DOM"]
date_created: 2026-12-01
date_updated: 2026-12-01
source_count: 0
tags: [javascript, navegador, window, iife, alert, prompt, with, if, else, chaves, objeto-global, es5, frontend]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-js-no-browser-window-alert-with-prompt.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-01
---

# JS no browser: parâmetros da IIFE, window, alert, with e prompt (JavaScript Ninja, semana 20, vídeo 01)

## TL;DR

Primeiro vídeo depois da revisão do desafio da semana 19 do [[wiki/entities/javascript-ninja|JavaScript Ninja]], de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Fim do bloco de regex; o curso "vai começar de verdade" a falar de JavaScript no browser. O arquivo se chama "Selecionar elementos do DOM", mas o vídeo não chega no DOM: isso fica para os vídeos seguintes da pasta.

**A legenda tem um buraco de cerca de 5 minutos** (de 1:49 a 6:56): a demonstração de passar `window` como parâmetro da [[wiki/concepts/iife|IIFE]] não está no texto. Sobram a abertura e o resto da aula (cerca de 13 min no total).

- **Parâmetros da IIFE:** quando o código precisa de "um objeto global, ou algo que está fora do nosso alcance local", ele entra como parâmetro, pelos parênteses do fim da IIFE ([[wiki/concepts/escopo-javascript]]).
- **`window`:** o objeto global do navegador, "referência à janela", com propriedades, métodos e objetos "pendurados nele" ([[wiki/concepts/window-e-bom]]).
- **`alert`:** caixinha com a mensagem e um OK. Bloqueia "toda navegação"; hoje se usa caixa feita com CSS por bibliotecas ([[wiki/concepts/alert-confirm-prompt]], [[wiki/concepts/modal]]).
- **`with`:** encurta o caminho de um objeto aninhado, mas "tem alguns problemas, alguns efeitos colaterais" e "está sendo removido do JavaScript". Não usar ([[wiki/concepts/with-javascript]]).
- **Global sem prefixo:** tudo o que está em `window` funciona sem escrever `window.`; o JavaScript "vai entender que eu estou tentando puxar aquela propriedade de window".
- **`prompt`:** pergunta com campo de resposta, OK e Cancelar; o retorno vai num `if`.
- **`if`/`else` sem chaves:** só a próxima linha fica dentro; um `console.log` logo depois roda "sempre". Regra do curso: evitar `else` e, se usar `if` sem chaves, só "de uma única linha" ([[wiki/concepts/estruturas-condicionais-javascript]], [[wiki/concepts/pitfalls-de-linguagem]]).

## Key Claims

### Parâmetros para a IIFE

- "A gente já conversou sobre a IIFE, que é aquela função autoexecutável. Agora eu quero mostrar [...] como a gente pode passar parâmetros pra ela e quem deveria passar parâmetros pra ela."
- O exemplo usa um `index.html` e um `main.js` com a IIFE.
- "Quando eu preciso utilizar um objeto global, ou algo que está fora do nosso alcance local [...] a gente pode passar um parâmetro", "da mesma forma que a gente executa [...] seus parênteses aqui no final". O resto da explicação caiu no buraco da legenda.

### O objeto window

- "No browser a gente tem o objeto window [...] referência à janela aqui do navegador." Tem "várias propriedades, vários métodos, vários objetos pendurados nele, que é esse cara, objeto global."

### alert

- `window.alert` "dá uma mensagem na tela": "essa caixinha de alerta com a mensagem que eu passei, um botãozinho de OK."
- "O usuário dificilmente hoje em dia precisa utilizar" o alert: "em várias bibliotecas [a] gente consegue fazer com CSS [...] os estilos bonitinhos", porque o nativo "bloqueia toda navegação". "Interessante conhecer [...] mas não necessariamente vai utilizar."

### with

- Serve "para diminuir a quantidade de vezes [que] a gente vai chamar um objeto": com um objeto que tem `prop1`, que tem `prop2`, que tem `prop3`, o `with` no caminho deixa pegar `prop3` direto "dentro do escopo do with".
- "Como ele tem alguns problemas, alguns efeitos colaterais, ele está sendo removido do JavaScript." Funciona "por questão de retrocompatibilidade, para não quebrar [...] aplicações que já existem", mas "em breve ele não vai funcionar mais [em] nenhum browser" (ver Precisões 2).
- Conhecer, "porque você vai ver alguns [...] códigos que vai utilizar ele", mas "não é legal utilizar".

### Globais sem window

- "Tudo o que tem na window a gente pode utilizar também sem chamar o window [...] porque ele vai funcionar exatamente da mesma forma."
- "Todos os objetos globais, eu não preciso referenciar ele. Se ele não referencia, o JavaScript vai entender que eu estou tentando puxar aquela propriedade de window."

### prompt

- `prompt` "vai fazer uma pergunta [...] vai esperar uma resposta". "Você consegue responder, e [...] você cancele ou [...] você dê OK."
- Uso no `if`: "se a resposta for OK", loga "resposta OK"; senão, "resposta não OK". Na demo, OK dá "resposta OK"; o que o Cancelar dá ficou ilegível na legenda (ver Open Questions).

### if e else de uma linha

- "Da mesma forma que eu uso o if de uma linha, eu posso usar também o [else] de uma linha [...] não precisa também [...] das chaves": o `if` sem chaves pega só "a próxima linha".
- Um `console.log` logo abaixo "vai mostrar sempre, porque ele não está dentro do if e nem está dentro do else"; "ele só entende uma linha quando você não utiliza as chaves."
- "Se você, por segurança, quiser utilizar as chaves, você pode." Regra do curso, já cobrada "em algumas condições de desafio": não usar `else`, "no máximo um if", e "no máximo ifs de uma única linha".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para `window`, diálogos nem `with` (é a mesma lacuna da [[wiki/sources/javascript-ninja-js-no-browser|semana 15]]). As precisões vêm da MDN e da especificação HTML, marcadas `[external]`, com o que dá para testar verificado no Node 22.23.5.

1. **Por que passar `window` para a IIFE.** `[external]` O padrão da época é `(function (win, doc, undefined) { ... })(window, document)`, popularizado pelo jQuery. Os ganhos: o minificador encurta `win` mas não pode encurtar o global `window`; a dependência fica explícita no topo; o lookup local é um degrau mais curto (ganho desprezível nos motores atuais); e o parâmetro `undefined` não recebido garante um `undefined` de verdade, num tempo em que `undefined` era reatribuível (ES3). Com módulos ES e bundlers, o padrão perdeu a razão de ser ([[wiki/concepts/iife]]). Confiança média sobre o que a aula mostrou, porque o trecho está no buraco da legenda.
2. **`with` não está sendo removido.** `[external]` O `with` continua na especificação; a MDN o marca como não recomendado (deprecated). Ele já é `SyntaxError` no [[wiki/concepts/modo-estrito-javascript|modo estrito]], o que inclui módulos ES e classes (verificado no Node 22: `Strict mode code may not include a with statement`). Em script clássico, nenhum navegador vai tirá-lo, pela regra de "não quebrar a web" que a própria aula cita como retrocompatibilidade ([MDN, with](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with)). A conclusão prática da aula (não usar) está certa; a previsão ("em breve [...] nenhum browser") não. Confiança alta. Ver também [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]], onde o curso já mostrou o `with` e a proibição no estrito.
3. **Nem todo global está em `window`.** `[external]` `var` e `function` no topo de um script clássico viram propriedades de `window`; `let`, `const` e `class` no topo são globais, mas ficam fora dele. Verificado no Node 22 com `vm.runInThisContext`: `var gv` aparece em `globalThis.gv`, `let gl` não. Em módulos ES, nada do topo vai para `window` ([[wiki/concepts/poluicao-do-escopo-global]], [[wiki/concepts/window-e-bom]]). A regra da aula vale ao contrário: o que está em `window` se lê sem prefixo.
4. **`prompt` devolve string ou `null`.** `[external]` OK devolve o texto digitado (string vazia se nada foi digitado); Cancelar devolve `null` ([MDN, Window.prompt](https://developer.mozilla.org/en-US/docs/Web/API/Window/prompt)). Num `if (resposta)`, a string vazia e o `null` são os dois falsy ([[wiki/concepts/truthy-e-falsy]]): OK com o campo vazio cai no "não OK", igual ao Cancelar (verificado no Node com os valores). Para separar os casos, `resposta === null`. Para sim/não, `confirm` devolve `true`/`false` ([[wiki/concepts/alert-confirm-prompt]]).
5. **O que o `alert` bloqueia.** `[external]` `alert`, `confirm` e `prompt` são modais e síncronos: pausam o JavaScript da página até o usuário responder, e a aba não responde a cliques. O resto do navegador (outras abas) segue normal. O Chrome bloqueia esses diálogos vindos de iframe de outra origem desde a versão 92, e o usuário pode silenciar uma página que abusa deles. A alternativa nativa atual é `<dialog>` com `showModal()`, sem biblioteca ([[wiki/concepts/modal]]).
6. **`if` sem chaves.** A demo está certa: sem chaves, o `if` e o `else` pegam uma instrução cada, e o `console.log` seguinte roda sempre (verificado no Node: `null`, `""` e `"sim"` imprimem todos "sempre"). `[external]` É a armadilha do *goto fail* da Apple, que a wiki já registra em [[wiki/concepts/pitfalls-de-linguagem]]; a regra `curly` do ESLint obriga as chaves. A orientação do curso ("ifs de uma única linha") só é segura com a instrução na mesma linha do `if`.
7. **Sem `alert`/`prompt` no Node.** `[external]` Os três diálogos são do navegador; no Node 22, `typeof alert` é `'undefined'` (verificado). Deno implementa `alert`, `confirm` e `prompt` no terminal.
8. **Legenda.** Trocas principais: "Brasil"→browser, "ideia de"/"f"→IIFE, "Windows"/"indo"→window, "Windows 8 (Wallet)"→window.alert, "Wallet"→alert, "wi fi"/"Wi-Fi"→with (bloco do with) e if (bloco do prompt), "site"→with (×1), "bolso"/"tal"→else, "prova"/"Drop um"/"próprio terei"/"próprio 3"→prop/prop1/prop3, "Como prometi"/"promotor"→Com o prompt/prompt, "ponto logo"→.log, "sei"→sempre, "em fins"→ifs, "parentes"→parênteses, "metros"→métodos. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/iife]]
- [[wiki/concepts/window-e-bom]]
- [[wiki/concepts/alert-confirm-prompt]]
- [[wiki/concepts/modal]]
- [[wiki/concepts/with-javascript]]
- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/escopo-javascript]]
- [[wiki/concepts/poluicao-do-escopo-global]]
- [[wiki/concepts/estruturas-condicionais-javascript]]
- [[wiki/concepts/pitfalls-de-linguagem]]
- [[wiki/concepts/truthy-e-falsy]]

## Open Questions

- **Buraco de 1:49 a 6:56 na legenda.** A parte central (passar `window`, e talvez `document`, como parâmetro da IIFE) não foi transcrita. Vale re-transcrever esse trecho do vídeo.
- **"Se eu clicar em cancelar, ele vai dar resposta OK"**: pela lógica do `if`, o Cancelar dá "resposta não OK"; provavelmente um "não" engolido pela legenda. Literal no raw.
- **"Windows 8" / "Windows 8 Wallet"** corrigidos para `window.alert` (média): o "8" pode ser o "ponto" falado.
- **"O meu de uma linha"**: pelo contexto, o `else` de uma linha (média); literal.
- **"Esse e-mail já está estável"**, **"uma coisa que aqui sempre que acontece"**, **"na tela do portátil"**, **"o alertado"**, **"o site, que ele bloqueia toda navegação"** (provavelmente o alert), **"Quem te viu"**, **"o objetivo é passar um objeto"**, **"está sendo d para quem detalhes"** (talvez "deprecated"), **"Para onde foi que a resposta foi que um pouco mais assim"**, **"do DAC das chaves"**, **"se foram ela"**, **"essa gente"**, **"no próximo mês"**, **"coisas legais de ídolo"**, **"O abraço chega até lá"**: literais.
- O nome do arquivo ("Selecionar elementos do DOM") não bate com o conteúdo. A pasta tem as partes 2, 3 ("Selecionando elementos do DOM") e 4 ("Formulários e eventos"), ainda não ingeridas.
- O vídeo seguinte é [[wiki/sources/javascript-ninja-js-no-browser-confirm-e-dom]] (semana 20, vídeo 02): `confirm` e os seletores `getElement(s)By*`.

## Raw quotes

- "quando eu preciso utilizar um objeto global [...] a gente pode passar um parâmetro"
- "ele está sendo removido do JavaScript"
- "ele só entende uma linha quando você não utiliza as chaves"
