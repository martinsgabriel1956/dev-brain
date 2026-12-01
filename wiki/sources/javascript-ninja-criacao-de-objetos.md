---
type: source
title: "Criação de objetos: mutabilidade, referência e Object.prototype (JavaScript Ninja, semana 12, vídeo 01)"
aliases: ["JavaScript Ninja criação de objetos", "JS Ninja objetos por referência", "01 - Criação de objetos"]
date_created: 2026-11-27
date_updated: 2026-11-30
source_count: 0
tags: [javascript, objetos, mutabilidade, referencia, delete, new-object, object-create, prototype, cadeia-de-prototipos]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-criacao-de-objetos.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-11-27
---

# Criação de objetos (JavaScript Ninja, semana 12, vídeo 01)

## TL;DR

Primeiro vídeo da semana 12 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 11 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]], depois da revisão do desafio. Abre a fase "um pouco mais avançada" de [[wiki/concepts/objetos-javascript|objetos]]: "é bastante mesmo".

- **Mutáveis:** dá para mudar o valor de uma propriedade, apagá-la com `delete` e criá-la de novo; uma string "Fernando", não ([[wiki/concepts/imutabilidade]], [[wiki/concepts/tipos-primitivos-javascript]]).
- **Manipulados por referência:** dois literais iguais (`obj` e `obj2`) dão `false` na comparação, "dois objetos diferentes criados na memória"; `objCopy = obj` dá `true`, e mudar `objCopy.prop1` muda `obj` ([[wiki/concepts/valor-e-referencia-javascript]], [[wiki/concepts/igualdade-javascript]]).
- **Formas de criar:** literal (`{}`), construtor (`new Object()`, "exatamente a mesma coisa") e `Object.create`. O literal seria "sempre mais rápido" (sem medição).
- **Object.create sem argumento dá erro**, "Object prototype may only be an Object or null", e a explicação passa pelo protótipo.
- **Object.prototype:** cada objeto "herda do seu próprio protótipo"; Array, RegExp, String e os demais herdam de `Object.prototype`, "o pai" de todos: encadeamento de protótipos ([[wiki/concepts/prototipos-javascript]]).
- **Próximo:** "continuar falando sobre Object.create", confirmado em [[wiki/sources/javascript-ninja-object-create]].

## Key Claims

### Objetos são mutáveis

- "Os objetos, eles são [...] mutáveis, eles são manipulados por referência."
- Literal com `prop1` e `prop2`; muda o valor de `prop1` ("propriedade 1") e "continua sendo o mesmo objeto".
- "A palavra-chave delete [...] eu consigo deletar propriedades do objeto"; depois "eu tenho só a prop2". "Eu consigo mudar [...], eu consigo deletar, eu consigo adicioná-lo novamente."
- Contraste com primitivo: "uma string chamada Fernando. Esse valor, eu não consigo modificar [...] como ele é um valor literal."

### Manipulados por referência

- "Cada objeto que eu crio é um objeto diferente." `obj` e `obj2` com as mesmas propriedades e valores: "ele vai dizer que é falso, porque [...] são dois objetos diferentes criados na memória."
- `var objCopy = obj`: comparar dá verdadeiro "porque [...] o objeto copy, ele não tem uma cópia do objeto [...] ele simplesmente tem uma referência do mesmo objeto".
- `objCopy.prop1 = 'propriedade do objeto copy'`: "eu não mexi no objeto, eu mexi só no objeto copy [...] eu mudei também o valor de meu objeto."

### Formas de criar objetos

- "Existem basicamente três formas de criar objetos": literal ("simplesmente o abre e fecha chaves"), construtor com `new` (`new Object()`, "o objeto vazio") e, na sequência, `Object.create`.
- O construtor "faz exatamente a mesma coisa de criar um objeto como literal", e o literal é "sempre interessante e mais rápido".

### Object.create e Object.prototype

- "A palavra-chave Object, ele é uma função [...] que ele retorna o objeto vazio. Ele tem uma propriedade chamada create."
- Sem argumento, erro: "Object prototype may only be an Object [or null]". "Tem que conversar sobre o protótipo."
- "O Object, ele tem uma propriedade chamada prototype [...] o protótipo do objeto que está sendo criado." "Cada vez que você cria um objeto, ele herda do seu próprio protótipo."
- `Object.prototype` no console: "ele vai retornar um objeto vazio".
- Array, o objeto de expressões regulares e os outros "herdam Object.prototype. [...] Isso se chama encadeamento de protótipos." `Object.prototype` é "o pai [...] todos os objetos vão herdar dele".

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para objetos e protótipos; só toca `Object.prototype` como alvo de *prototype pollution* (`references/nodejs-security.md`). As precisões vêm da MDN e da especificação, marcadas `[external]`, sem fetch. As demos foram reproduzidas no Node 22.23.

1. **"Manipulados por referência" ≠ passagem por referência.** A variável guarda uma referência, e a atribuição copia essa referência. Reatribuir o parâmetro dentro de uma função não troca o objeto de fora (verificado: `f(o){ o.x = 1; o = {}; o.y = 2 }` deixa `{ x: 1 }`). `[external]` O nome técnico é *call by sharing* ([[wiki/concepts/valor-e-referencia-javascript]]).
2. **Cópia de verdade.** `objCopy = obj` não copia; `{ ...obj }` e `Object.assign({}, obj)` fazem cópia rasa, `structuredClone` faz profunda (verificado) `[external]`.
3. **Mutável não depende de `var`.** `const k = { a: 1 }; k.a = 2` funciona (verificado): `const` trava a variável, não o objeto. Para travar o objeto, `Object.freeze` ([[wiki/concepts/imutabilidade]]).
4. **"O objeto, a função, eu não consigo modificar"** é lapso: o raciocínio e a frase seguinte dizem que consegue.
5. **`delete` devolve `true`, e a ordem muda.** Verificado: apagar `prop1` e recriar deixa as chaves `['prop2', 'prop1']`; a propriedade recriada vai para o fim. `[external]` `delete` só remove propriedade própria; não apaga variável nem mexe no protótipo.
6. **"Mais rápido" sem medição.** `{}` e `new Object()` dão o mesmo resultado, com o mesmo protótipo (verificado). `[external]` A preferência pelo literal se sustenta por legibilidade e por não depender do identificador global `Object`; a diferença de velocidade não foi medida na aula nem aqui.
7. **`create` é método, não "propriedade" qualquer.** `Object.create` é função estática do construtor `Object` (`typeof` dá `'function'`, verificado). O erro completo é `TypeError: Object prototype may only be an Object or null: undefined` (verificado): o primeiro argumento é obrigatório e vira o protótipo do novo objeto (`Object.create({ a: 1 }).a` dá 1).
8. **"Objeto vazio" tem 12 métodos.** O console do Node mostra `Object.prototype` como `[Object: null prototype] {}`, mas ele tem 12 propriedades próprias não enumeráveis (`toString`, `hasOwnProperty`...), e o protótipo dele é `null` (verificado) ([[wiki/concepts/prototipos-javascript]]).
9. **"Todos herdam de Object.prototype", com exceções.** Array, RegExp e Date chegam a `Object.prototype` em dois passos (verificado). Mas `Object.create(null)` cria objeto sem protótipo (`'toString' in n` é `false`, verificado), e o próprio `Object.prototype` não herda de ninguém.
10. **Cadeia × herança de classe.** "Herança" aqui é delegação: o objeto consulta o protótipo na hora da leitura, sem copiar nada. Já apareceu em [[wiki/concepts/for-in-javascript]] (`'toString' in car`) e em [[wiki/concepts/wrapper-objects-javascript]] (`String.prototype`).
11. **Legenda.** Trocas principais: "na índia"→Ninja, "da Silva"→Daciuk, "próprio"/"própria"/"propina"→prop1/prop2, "bilhete"/"bisneto"/"BJ"→objeto/obj, "COP"/"Cop"→copy, "inferência"/"diferentes"→referência, "quantificar"→modificar, "delitos"/"de lítio"→delete, "espinha"/"estranha"/"estilingue"→string, "vai nem me"→var name, "consultor(a)"→construtor, "mil bilhete"→new Object, "corrente"→create, "meio Libia no objeto diferente"→may only be an Object or null, "ponto top está"/"expondo o produto"→Object.prototype, "bilhete do cliente"/"objetos do cliente"→Object.create, "a Rui"/"Rey"→Array, "Java exclui"/"não havia script"→JavaScript, "era"/"eram"/"virar"→herda/herdam/herdar. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.

## Concepts

- [[wiki/concepts/operador-delete-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/valor-e-referencia-javascript]]
- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/imutabilidade]]
- [[wiki/concepts/igualdade-javascript]]
- [[wiki/concepts/tipos-primitivos-javascript]]
- [[wiki/concepts/wrapper-objects-javascript]]
- [[wiki/concepts/for-in-javascript]]
- [[wiki/concepts/programacao-orientada-a-objetos]]
- [[wiki/concepts/pitfalls-de-linguagem]]

## Open Questions

- **A semana.** A fala diz só "revisão da aula do Desafio Semanal". Semana 12 inferida pela ordem (a semana 11 fechou com os saltos) e por ser um novo `01` na pasta de transcrições. **Resolvida:** o fecho de [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]] diz "o desafio da semana 12 já está lançado".
- **"Para o filme"** (3×): aparece em `delete para o filme`, "o valor era para o filme" e, perto, "chamar para o arquivo novamente". Provavelmente `obj.prop1` ou o valor `'prop1'` (baixa). Literal no raw.
- **"O meu objeto um ponto que"**: talvez `obj.prop1` (média). **"objeto copy ponto prop1 máquina"**: "máquina" ilegível.
- **"Quando viu usual objetos"**: provavelmente "quando viu [wrapper] objects", o vídeo da semana 10 (média). **"um objeto que uniu objetos Gone ou Object"**: algo como "com new Object" (baixa).
- **"Passar aqui o BIOTA, o objeto, ou outro cliente"**: o argumento de `Object.create` (um objeto ou `null`?) (baixa).
- **"Um objeto deste objeto e"**: provavelmente o objeto `RegExp` (média). **"O objeto tem que estar"**: talvez `Date` (baixa). **"que o String, deixou o Alex"**: outros construtores embutidos (`Number`, `Boolean`?) (baixa). **"objetos do tipo único, que não era de nenhum"**: ilegível.
- **"Para que ele seja evitado"**, **"meu objeto velhota"**, **"a liderança dos objetos"** (herança?): literais no raw.
- **"Três formas" e "essas duas formas"**: a aula conta três, mostra duas e deixa `Object.create` para o próximo vídeo.

## Raw quotes

- "são dois objetos diferentes criados na memória"
- "ele simplesmente tem uma referência do mesmo objeto"
- "todos os objetos vão herdar dele"
