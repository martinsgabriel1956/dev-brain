---
type: source
title: "Prototype (JavaScript Ninja, semana 22, vídeo 03)"
aliases: ["JavaScript Ninja prototype", "JS Ninja prototype em construtores", "03 - Prototype"]
date_created: 2026-12-02
date_updated: 2026-12-02
source_count: 0
tags: [javascript, prototipo, prototype, funcao-construtora, heranca, shadowing, this, es5]
skill: lang-dynamic
status: draft
source_file: "/home/nemomartins/Documentos/new/dev-study/raw/javascript-ninja-prototype.md"
source_url: ""
author: "Fernando Daciuk"
date_published: ""
date_ingested: 2026-12-02
---

# Prototype (JavaScript Ninja, semana 22, vídeo 03)

## TL;DR

Terceiro vídeo da semana 22 do [[wiki/entities/javascript-ninja|JavaScript Ninja]] (cerca de 13 min), de [[wiki/entities/fernando-daciuk|Fernando Daciuk]]. Volta ao protótipo da semana 12, agora pelo lado da função construtora ([[wiki/concepts/prototipos-javascript]], [[wiki/concepts/funcao-construtora-javascript]]).

- **`prototype` dos objetos padrão:** Object, String, Array e os demais têm "uma propriedade chamada prototype", onde ficam "todos os métodos [...] que nós vamos herdar". Um array de três itens "não tem nenhum método", mas herda de `Array.prototype`. "A partir do protótipo a gente consegue fazer herança."
- **Estendendo um construtor:** `MyFunction(name, lastName)` com `this.name` e `this.lastName`; fora dele, `MyFunction.prototype.fullName = function () { return this.name + ' ' + this.lastName }`. A instância `new MyFunction('Fernando', 'Daciuk')` acessa `fullName`; o `this` do método é a instância.
- **Sem `new` não funciona:** `MyFunction.fullName` "não é uma função"; o método está em `MyFunction.prototype`.
- **Protótipo vivo:** o que se adiciona ao `prototype` depois de criar a instância aparece nela (`age = 30`). Bom para bibliotecas que outros podem estender.
- **Ordem de leitura:** primeiro "no objeto", depois "no protótipo"; propriedade própria criada no construtor (`this.age = 34`) vence a do protótipo. A aula sugere usar isso para "proteger" valores como a versão da biblioteca (não protege, ver Precisão 3).
- O próximo vídeo: array-like.

## Key Claims

### Os objetos padrão

- "Os objetos principais de JavaScript [...] todos eles, eles têm uma propriedade chamada prototype. Essa propriedade prototype é onde tem todos os métodos do nosso objeto principal, que nós vamos herdar."
- Um objeto vazio mostra `{}`, "mas na verdade eu tenho algumas propriedades desse objeto. Por exemplo, toString". O array "só tem esses três itens, não tem nenhum método, [...] porque esse cara herda do Array.prototype".
- "O prototype, na verdade, é o protótipo do array [...] dos nossos construtores. E a partir do protótipo a gente consegue estender o objeto."

### Estendendo um construtor

- "Construtores começam com a letra maiúscula, [...] você vai utilizar o this dentro do seu construtor." `fernando = new MyFunction('Fernando', 'Daciuk')`.
- "Eu vou estender [...] um método chamado fullName", que "vai retornar o this.name, um espaço" e o `lastName`. "Ele está fora da função principal."
- O objeto instanciado "vai ter uma propriedade chamada name, uma propriedade chamada lastName, mas ele não vai ter uma propriedade chamada fullName"; ela vem do protótipo, e ali o `this` "representa o mesmo this que está sendo instanciado".
- Sem o `prototype`, `MyFunction.fullName = ...` cria "uma propriedade dessa função", e `fernando.fullName()` dá "não é uma função". `MyFunction.prototype.fullName` chamado direto existe, mas `name` e `lastName` "não existem" ali.
- Chamar `MyFunction` "como uma função normal [...] não tem propriedade lastName", "porque eu não utilizei o new".

### Protótipo vivo

- "Depois de instanciar o meu objeto", `MyFunction.prototype.age = 30`: "com o prototype, ele mantém esse objeto vivo, esse construtor vivo. [...] ainda que eu já tenha objetos instanciados desse cara, se eu adicionar mais coisas no prototype, eu consigo ter acesso".
- "Isso vai ser bacana quando tiver escrevendo bibliotecas", para que outros possam "adicionar funcionalidades a mais".

### Sobrescrita e ordem de leitura

- Reatribuir no protótipo (`age = 20` depois de `30`) muda o valor lido: "eu consigo sobrescrever a ação padrão".
- Com `this.age = 30` no construtor e `age` diferente no protótipo, vale o do construtor: "propriedades de objeto [...] são lidas antes das propriedades do protótipo". A leitura "verifica se existe no objeto"; se não existe, "verifica se no protótipo".
- Uso proposto: a versão da biblioteca dentro do construtor; "se alguém tentar mudar essa versão pelo prototype [...] ele vai mostrar a versão" original. "Essa é uma das formas [...] de quando você deve utilizar o prototype, quando você deve utilizar de fato uma propriedade dentro do construtor."

## Precisões e tensões com a wiki

`⚠️` A skill lang-dynamic não tem arquivo de referência para protótipos (só *prototype pollution*, em `references/nodejs-security.md`). Precisões `[external]` pela MDN, demos no Node 22.23.

1. **"O prototype é o protótipo do array"** mistura duas coisas, como na semana 12: `Array.prototype` é o objeto que vira protótipo das instâncias; o array em si não tem `.prototype` ([[wiki/concepts/prototipos-javascript]]).
2. **Protótipo vivo, verificado:** `F.prototype.age = 30` depois do `new` aparece na instância. Funciona porque é delegação na leitura, não cópia. A exceção: trocar o objeto inteiro (`F.prototype = {...}`) não afeta instâncias antigas, que guardam o link para o objeto anterior `[external]`.
3. **Propriedade própria não é proteção.** Verificado: com `this.age = 34` própria, mudar `F.prototype.age` não altera a instância (shadowing), mas `fernando.age = 'outro'` altera direto, e `delete fernando.age` faz o do protótipo voltar (verificado: 20). Para valor imutável, `Object.defineProperty` com `writable: false` ou `Object.freeze` `[external]`. Método no construtor custa uma cópia por instância; no protótipo, uma só ([[wiki/concepts/funcao-construtora-javascript]]).
4. **Estender protótipos nativos** (`Array.prototype.x = ...`) foi a fonte do conflito "SmooshGate" com MooTools e é desaconselhado; o conselho de "deixar a biblioteca extensível pelo prototype" vale para os construtores da própria biblioteca `[external]`. Ver *prototype pollution* em [[wiki/concepts/prototipos-javascript]].
5. **`class` (ES2015)** é a sintaxe atual para o mesmo padrão: métodos do corpo da classe vão para o `prototype` ([[wiki/concepts/programacao-orientada-a-objetos]]).
6. **Legenda.** Trocas principais: "fonema"/"fúnebre"/"Funil"/"Funny"/"Full Time"/"formei me"/"que fundei"/"o ponto polêmico"→fullName, "mais fundo"/"mais formal"/"mais famoso"/"infantil"→MyFunction, "nem me"/"Ney"/"anime"→name, "lesionei"/"MSN"/"leste nem me"→lastName, "dito ponto nem"→this.name, "rio"/"uniu"→new, "consultor"/"consultório"→construtor, "distanciado"→instanciado, "estilingue rei D."→String, Array, Date, "era do Rei. Pronto tipo"→herda do Array.prototype, "o livro"→vivo, "relax"→array-like. Lista completa no [[wiki/log]].

## Entities

- [[wiki/entities/fernando-daciuk]]: instrutor.
- [[wiki/entities/javascript-ninja]]: o curso.
- [[wiki/entities/javascript]]: assunto.
- [[wiki/entities/mdn-web-docs]]: referência das precisões.

## Concepts

- [[wiki/concepts/prototipos-javascript]]
- [[wiki/concepts/funcao-construtora-javascript]]
- [[wiki/concepts/this-javascript]]
- [[wiki/concepts/objetos-javascript]]
- [[wiki/concepts/programacao-orientada-a-objetos]]

## Open Questions

- **"herdar"** (legenda: "dar"), **"String, Array, Date"** (legenda: "estilingue rei D."), **"herda do Array.prototype"** (legenda: "era do Rei. Pronto tipo"), **"o name passado por parâmetro"** (legenda: "o Ney no passado preparando"), **"fullName"** (legenda: "que fundei", "o ponto polêmico"), **"this"** (legenda: "isso"), **"name, uma propriedade chamada lastName"** (legenda: "anime [...] MSN"), **"o lastName"** (legenda: "Alonso nem"), **"vivo"** (legenda: "o livro"), **"criei uma instância"** (legenda: "Queria uma história"), **"sobrescrever"** (legenda: "sobre isso ele vê"), **"prototype"** (legenda: "produtor", "produto"), **"array-like"** (legenda: "relax"): média.
- **"o SP não ver"**, **"um lance inicial achei que eu tinha esse método, visuais indisponível"**, **"como que trabalhem nisso"**, **"this.fulano"**, **"um espacinho"**, **"Fernando IBM. Vai ser fácil"** (talvez os argumentos `'Fernando', 'Daciuk'`), **"Fernando Couto"**, **"instalações ficaram aqui"**, **"MyFunction.prototype outro nem"**, **"eu disse. Por outro lado, ele vai recebê-la, nem"**, **"mas o ponto que levo"** (talvez `this.lastName`), **"o mais falado show"**, **"this ponto da emissão passando na"**, **"eu volto"**, **"e o this por outro lado"**, **"uma fonte"**, **"nem no nem me"**, **"de maio falei"**, **"só vai tirar o hino [...] da idade"**, **"quando é feliz"**, **"na MLS"**, **"o meu bisneto"**, **"nem minha família"**, **"estou feliz"**, **"instancia em minha palavra"**, **"Depois da morte"**, **"um ponto prototype ponto é igual a 30"** (talvez `MyFunction.prototype.age`), **"o Web"** e **"o Haiti definitivo"** (talvez `age` e `undefined`), **"depois de ter lançado"**, **"O prototype típico"**, **"da tua livre biblioteca"**, **"para tanta gente"**, **"retorna vídeos"**, **"dispondo de até 30"** (talvez `this.age = 30`), **"Como é que eu já vi esse cliente"**, **"fora do ponto aí"**, **"o expediente"**, **"foto ali Bin Laden"**, **"dar um murro e pronto, álibi"**, **"versão para alívio"**, **"o ponto baixo"**, **"uma toalha de mesa"**, **"na proximal"**, **"com uma raiz"**: literais.

## Raw quotes

- "com o prototype, ele mantém esse objeto vivo, esse construtor vivo"
- "propriedades de objeto [...] são lidas antes das propriedades do protótipo"
- "o prototype, ele vai ser o cara que vai ser usado para estender os nossos objetos"
