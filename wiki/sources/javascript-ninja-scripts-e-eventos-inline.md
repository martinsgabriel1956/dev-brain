---
type: source
title: "Scripts e eventos inline (JavaScript Ninja, semana 25, vídeo 01)"
aliases: ["JavaScript Ninja scripts inline", "JS Ninja javascript:void(0)", "JS Ninja onclick inline", "01 - Scripts e eventos inline"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, dom, eventos, void, javascript-url, onclick, eventos-inline, mdn, separacao-de-responsabilidades, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-scripts-e-eventos-inline.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Scripts e eventos inline (JavaScript Ninja, semana 25, vídeo 01)

## TL;DR

Primeiro vídeo da semana 25 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 16 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], gravado depois da revisão do desafio 24. Mostra três coisas que existem no HTML e que, segundo a aula, não se deve usar. Por isso ficam documentadas como "você vai ver por aí".

- **`javascript:` no `href`:** `<a href="javascript:boom()">` executa o código no clique em vez de navegar ([[wiki/concepts/eventos-inline-html]]).
- **`void`:** `javascript:void(0)` é o link que "não faz nada". `void` é palavra reservada que "significa nada"; não é função, o parêntese só delimita. A aula compara com o `void` de retorno das linguagens "fortemente tipadas" ([[wiki/concepts/operador-void-javascript]]).
- **Alternativa já vista:** `addEventListener` + `preventDefault` no `a` faz o mesmo sem misturar JavaScript no HTML ([[wiki/concepts/event-listener-javascript]]).
- **Mais eventos:** a página de referência de eventos da [[wiki/entities/mdn-web-docs|MDN]], com tabela de tipo e especificação (`abort` no DOM Level 3, `afterprint` no HTML5, eventos de animação CSS). O curso vai cobrir os "mais importantes", sobretudo os de formulário.
- **`onclick` inline:** atributo no elemento, o "esquema dos primórdios". O handler roda antes do `href`. A boa prática é o arquivo externo com `<script src>` e a [[wiki/concepts/separacao-de-responsabilidades|separação de responsabilidades]].

## Key Claims

### javascript: no href

- "Ao invés de você direcionar o href, o link, para a URL, você coloca um código JavaScript nele." Tudo depois de `javascript:` "é um código JavaScript válido".
- Exemplo: `href="javascript:boom()"` com `function boom() { alert('boom') }`. "Ele executa esse código JavaScript."
- "Essa é uma forma de utilizar script inline que você não deve utilizar. [...] Isso é pra você saber que é possível fazer isso, que o HTML permite fazer isso, mas não significa que você vai utilizar."

### void

- `javascript:void(0)` aparece "por aí". "O JavaScript tem uma palavra reservada, a void, que na verdade ele significa nada." `void 0`, `void 1`, "void de qualquer coisa, não vai retornar nada"; no console, o valor é `undefined`.
- Comparação: em linguagens "fortemente tipadas" a função declara o tipo de retorno, e `void` marca a que "não deve retornar nada". JavaScript "tem tipagem dinâmica [...] é fracamente tipado", não exige tipo de retorno, mas a palavra existe e "simplesmente funciona".
- "O void não é uma função." "O parênteses é só para delimitar o conteúdo ali."
- Uso típico: quando se quer que o clique no `a` "não faça nada, ou quando [se] vão manipular o link de alguma outra forma". O `preventDefault` num evento resolve: "a gente não precisa utilizar isso aqui".

### A lista de eventos da MDN

- O link vai na descrição; a MDN é "praticamente a documentação completa de JavaScript".
- A tabela mostra tipo e especificação: `abort` ("o carregamento de um recurso que foi abortado", DOM Level 3, "já existia há muito tempo"); `afterprint` (impressão iniciada ou prévia fechada, HTML5, "em navegadores que suporta HTML5"); eventos de animação CSS (iniciada, repetida, completada).
- "Se eu fosse ficar aqui falando para vocês todos os eventos, tem umas mil horas de curso." O click "é um evento do mouse"; o curso verá "os mais importantes [...] principalmente eventos de formulário".

### onclick inline

- "Eventos inline é um evento que você coloca diretamente no elemento": `<a onclick="boom()">`. "Eu não preciso passar javascript", porque o que vem no `onclick` "já é JavaScript".
- Com `href` para um site, o clique mostra o alert e "depois ele fez a ação do href". Com `javascript:` no `href`, "ele vai simplesmente ignorar a ação padrão do link".
- O equivalente separado: `querySelector` + `addEventListener('click', fn, false)`; com `event.preventDefault()` não navega, e sem ele "faz o boom e direciona".
- "Uma boa prática é você criar um arquivo externo, usar o script com o src [...] para que você consiga fazer a separação de responsabilidades." Assim o HTML não fica "dependente de JavaScript": o link mantém a ação normal, e o controle fica no código.

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para eventos do DOM, `void` ou URLs `javascript:`. Precisões `[external]` pela MDN; demos no Chrome 156 (navegador embutido, página local).

1. **`void` avalia e descarta.** É operador unário: avalia a expressão e devolve `undefined` (verificado: `void 0`, `void 22`, `typeof void 0` → `"undefined"`). O link "não faz nada" por causa disso: numa URL `javascript:`, se o resultado não for `undefined`, o navegador **substitui a página** pelo valor. Verificado: `href="javascript:'oi'"` trocou o documento pela palavra "oi"; `javascript:void 0` não mudou nada. `javascript:boom()` funciona porque `boom` não retorna valor ([[wiki/concepts/operador-void-javascript]]).
2. **Tipagem: dois eixos misturados.** O `void` de retorno é marca das linguagens de tipagem **estática** (C, Java, TypeScript), não das "fortemente tipadas". JavaScript é dinâmico e fraco (coerção implícita); Python é dinâmico e forte. E o `void` de JavaScript é outra coisa: operador de expressão, não tipo. O `void` de retorno existe em [[wiki/entities/typescript|TypeScript]] ([[wiki/concepts/sistema-de-tipos]]).
3. **"Não use" tem motivo concreto.** Além da separação, handlers inline e URLs `javascript:` são bloqueados por uma [[wiki/concepts/csp|Content Security Policy]] sem `'unsafe-inline'`, que é a configuração recomendada contra XSS `[external]`. Para o "link que não navega", o elemento certo costuma ser `<button type="button">`.
4. **Ordem inline × href:** o `onclick` roda antes da ação padrão; no inline, `return false` (ou `event.preventDefault()`) cancela a navegação `[external]` ([[wiki/concepts/eventos-inline-html]]).
5. **A página "Event reference" da MDN** foi reorganizada desde a gravação: os eventos hoje ficam documentados por interface (`Element: click event`, `Window: afterprint event`), e a tabela por especificação não existe mais no mesmo formato `[external]`.
6. **Legenda.** Trocas principais: "Garret"/"garrafa"/"HSBC"/"HF"→href, "Bump"/"bom"/"álbum"→boom, "flash"→alert, "vai de zero"/"Boyd"/"voto"/"Word"/"vídeo"→void, "extirpado"/"estipuladas"/"dissipadas"/"antecipadas"/"equipada"/"espada"→tipado/tipadas, "dia de folga"/"proveito de folk"/"depoimento de Foley"→preventDefault, "on line"/"online"→inline, "aborde a bola"→abort, "ft 20"→afterprint, "SNC"→src, "revela pouco o Mozilla pontuais"→developer.mozilla.org. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: a referência de eventos indicada na aula.
- [[wiki/entities/typescript]]: onde o `void` de retorno existe de fato (precisão).

## Concepts

- [[wiki/concepts/eventos-inline-html]]
- [[wiki/concepts/operador-void-javascript]]
- [[wiki/concepts/event-listener-javascript]]
- [[wiki/concepts/separacao-de-responsabilidades]]
- [[wiki/concepts/sistema-de-tipos]]
- [[wiki/concepts/csp]]

## Open Questions

- **"isso que é script inline"** (legenda: "isso que preciso em lay off"), **"vamos ver aqui funcionando"** (legenda: "uma vez aqui funcionando"), **"um index.html"** (legenda: "uma ideia de HTML"), **"no elemento a"** (legenda: "dormente no ar"), **"function boom"** (legenda: "como um bom"), **"o meu a, de href"** (legenda: "ao meu lado Garret"), **"Void 1"** (legenda: "Vai de uma vez"), **"Ela é undefined"** (legenda: "Ela define editar"), **"Para que que é o void"** (legenda: "para quem que o vídeo"), **"O void, em linguagens"** (legenda: "Boa noite em linguagens"), **"função string"** (legenda: "função estranhíssimo"), **"retornar um número"** (legenda: "se tornar humano"), **"o void zero"** (legenda: "que o vai dizer"), **"nesse link"** (legenda: "nessa linha"), **"developer.mozilla.org"**, **"afterprint"** (legenda: "ft 20", "Entramos"), **"já é JavaScript"** (legenda: "já havia"), **".querySelector"**, **".addEventListener"** (legenda: "a ponto de venda Liz Lee"), **"ele vai parar a ação padrão"** (legenda: "para eliminação padrão"), **"que tem na MDN"** (legenda: "que tenham ideia"): média.
- **"e scripts, com script do JavaScript"**, **"qualquer um engano"**, **"Está sempre em cadenciar"**, **"alguma falhar no teste"**, **"no programa Description ativado"** (talvez "porque JavaScript não é tipado"), **"do tipo void 1,2 ano igual"**, **"se tornou mais definida, aí é que no início vai ter esse fim"**, **"22 fotos"** (talvez `void 22`), **"no lugar certo"** (talvez "no href"), **"para essa linha ele que está a marcar"**, **"o site aprender até agora"**, **"Essa réplica [...] está no nome dele"**, **"eventos padrão de jogos"**, **"ele mexemos"**, **"uma sétima animação"** e **"onde mais tarde"** (talvez `animationend`, `animationiteration`, `animationstart`), **"meu da reta final"**, **"só no meu nome"** (talvez o texto do link), **"não te ouviu falar"**, **"vice competidores pelo nome"**, **"a mão ela aqui Marrakech"**, **"um clique informal"**, **"algo como RS"**, **"faça uma foto"**, **"fique de fora"** (talvez `preventDefault`), **"aqui um escrito"**, **"O controle do escrevo"**, **"como os lá"**, **"Ler o código"**, **"em time"**, **"Nos dê um abraço"**: literais.

## Raw quotes

- "Isso é pra você saber que é possível fazer isso, que o HTML permite fazer isso, mas não significa que você vai utilizar."
- "O void não é uma função."
- "Se eu fosse ficar aqui falando para vocês todos os eventos, tem umas mil horas de curso."
