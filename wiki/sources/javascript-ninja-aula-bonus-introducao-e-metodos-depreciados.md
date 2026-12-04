---
type: source
title: "Aula bônus: introdução e métodos depreciados (JavaScript Ninja, aula bônus, vídeo 01)"
aliases: ["JS Ninja aula bônus introdução", "01 - Introdução (aula bônus)", "JS Ninja métodos depreciados"]
date_created: 2026-12-04
date_updated: 2026-12-04
source_count: 0
tags: [javascript, es5, es6, ecmascript, deprecated, mdn, regexp, modo-estrito, performance, minificacao, lang-dynamic]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-aula-bonus-introducao-e-metodos-depreciados.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-04
---

# Aula bônus: introdução e métodos depreciados (JavaScript Ninja, aula bônus, vídeo 01)

## TL;DR

Primeiro vídeo (cerca de 9 min) da aula bônus do [[wiki/entities/javascript-ninja|JavaScript Ninja]], de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. A aula 33 foi "a última aula com um desafio do curso"; a bônus junta assuntos que ficaram para trás.

- **Funcionalidades depreciadas:** toda linguagem tem recursos que ficam obsoletos e saem "com o tempo", porque a forma como funcionam "está gerando mais problemas". A página da [[wiki/entities/mdn-web-docs|MDN]] de recursos depreciados e obsoletos é para consultar "de vez em quando", não todo dia.
- **Nada do curso está depreciado.** O exemplo da MDN: as propriedades estáticas de `RegExp` (os "cosméticos" da legenda, provavelmente `RegExp.$1` e vizinhas) estão depreciadas, mas os padrões de substituição em `replace` continuam valendo, "exatamente como a gente aprendeu" ([[wiki/sources/javascript-ninja-regex-parte-3]], `$1` e `$2` na substituição).
- **`use strict` como ponte ES3 → ES5:** uma diretiva em forma de string, para o código ES3 antigo não quebrar e o browser rodar em modo estrito só onde ela aparece ([[wiki/concepts/modo-estrito-javascript]]).
- **ES6 / ECMAScript 2015 não torna o ES5 obsoleto:** "ele não tira, não remove a funcionalidade de nada", só facilita ([[wiki/concepts/ecmascript]]).
- **Anúncio da aula:** performance e [[wiki/concepts/minificacao-de-codigo|uglify]] ("significa feio", é "enfear o código"): tirar do código o que a máquina não precisa ler. Vídeos de no máximo 10 minutos daqui para a frente.

## Key Claims

- "Toda linguagem, ela tem funcionalidades [...] que com o tempo elas podem ficar depreciados, ou obsoletas, ou com o tempo elas podem ser removidas da linguagem."
- "JavaScript é uma linguagem praticamente criada, cuidada, mantida pela comunidade."
- "O JavaScript é uma linguagem que tem mais de 20 anos, e nesses 20 anos pouca coisa mudou."
- O `use strict` "existe exatamente para reparar, remover vários problemas que a gente tinha com a versão anterior de JavaScript, que era o ECMAScript 3".
- "Tudo o que a gente mostrou no curso está dentro dos padrões do JavaScript."
- Sobre `RegExp`: "as seguintes propriedades estão depreciados [...] mas isso não afeta o seu uso em `replace`, somente strings."
- "O ES6 era uma nova forma [...] mas ele não tira, não remove a funcionalidade de nada que já existe."

## Precisões e tensões com a wiki

Skill lang-dynamic: o índice não tem referência sobre recursos depreciados nem sobre o processo do TC39; conferi o caso de `RegExp` no Node 22.

1. **Quem mantém a linguagem é o TC39,** comitê da Ecma International formado sobretudo por empresas (fabricantes de browser à frente), com propostas públicas no GitHub `[external]`. "Mantida pela comunidade" vale para a discussão aberta, não para a decisão ([[wiki/concepts/ecmascript]]).
2. **"Nesses 20 anos pouca coisa mudou"** valia até 2015: depois do ES2015 a especificação passou a sair todo ano. Hoje a linguagem tem 31 anos (1995) `[external]`.
3. **Depreciado raramente vira removido na web.** O princípio é não quebrar sites que já existem ("don't break the web"); por isso o ES6 não remove nada, e o modo estrito foi opt-in. `RegExp.$1` está depreciado e ainda funciona: no Node 22, depois de `/(\w+)@(\w+)/.test('a@b')`, `RegExp.$1` dá `'a'` e `replace(re, '$2@$1')` dá `'b@a'` (conferido).
4. **O curso é ES5.** "Nada está depreciado" segue verdade para a linguagem, mas o estilo envelheceu: `var` em vez de `let`/`const`, IIFE em vez de módulos ES ([[wiki/concepts/iife]]).

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/mdn-web-docs]]: a página de recursos depreciados.

## Concepts

- [[wiki/concepts/ecmascript]]
- [[wiki/concepts/modo-estrito-javascript]]
- [[wiki/concepts/minificacao-de-codigo]]

## Open Questions

- **"Fernando da Silva que é"** → "Fernando Daciuk, e": correção por contexto (o instrutor de sempre).
- **"os *deprecated* métodos"** ("depois que a métodos" na legenda): correção por contexto.
- **"Você poderia pegar aqui os cosméticos que ele fazia"**: literal; provavelmente as propriedades `$1`–`$9` de `RegExp`.
- **"Eu estava antenado depreciado"**, **"que já existe hoje no Mac"**, **"ter muito mais esperto formas"**, **"Como trabalhar com plataformas"**, **"a gente vai ver se sob fogo fato"**: literais.
- **"o ES6"** ("uma equipe de seis" na legenda): correção por contexto.

## Raw quotes

- "Ele não tira, não remove a funcionalidade de nada que já existe."
- "É exatamente isso que está dizendo esse nome: significa feio."
