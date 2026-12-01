---
type: index
date_updated: 2026-11-30
---


















# Wiki Index

## Sources

| Página | TL;DR |
|---|---|
| [[wiki/sources/filosofia-do-design-de-software-cap-02-natureza-da-complexidade]] | Tradução do usuário do cap. 2 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): complexidade relativa à tarefa e ponderada pelo tempo ($C = \sum_p c_p t_p$); três [[wiki/concepts/sintomas-de-complexidade-ousterhout\|sintomas]] com o banner da Figura 2.1; [[wiki/concepts/causas-de-complexidade-ousterhout\|dependências e obscuridade]]; [[wiki/concepts/complexidade-incremental\|complexidade incremental]] e tolerância zero. Corrige a leitura do podcast: amplificação de mudanças não exige dependência oculta |
| [[wiki/sources/filosofia-do-design-de-software-cap-03-codigo-funcional-nao-e-suficiente]] | Tradução do usuário do cap. 3 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/programacao-tatica-vs-estrategica\|programação tática vs. estratégica]], o [[wiki/concepts/tornado-tatico\|tornado tático]], régua de 10–20% e payback de 6–18 meses (opinião sem dados), Facebook vs. Google/VMware. Corrige a wiki: Ousterhout usa "dívida técnica", não a cunha |
| [[wiki/sources/filosofia-do-design-de-software-cap-04-modulos-devem-ser-profundos]] | Tradução do usuário do cap. 4 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): interface e implementação, [[wiki/concepts/interface-formal-e-informal\|parte formal e informal]], falsa abstração, [[wiki/concepts/modulo-profundo\|profundidade]] como custo-benefício (Figura 4.1), E/S do Unix e coletor de lixo vs. lista encadeada, [[wiki/concepts/classite\|classite]] no I/O do Java, caso comum simples |
| [[wiki/sources/filosofia-do-design-de-software-cap-05-ocultacao-de-informacao-e-vazamento]] | Tradução do usuário do cap. 5 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/ocultamento-de-informacao\|ocultamento]] e vazamento pela porta dos fundos, [[wiki/concepts/decomposicao-temporal\|decomposição temporal]], servidor HTTP dos alunos (`getParams`, valores padrão), `private` ≠ ocultar. Corrige a wiki: "uma causa comum", não "a mais comum" |
| [[wiki/sources/filosofia-do-design-de-software-cap-06-modulos-de-proposito-geral-sao-mais-profundos]] | Tradução do usuário do cap. 6 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/modulo-de-proposito-geral\|um tanto de uso geral]], classe de texto do editor (`backspace` vs. `insert`/`delete`), três perguntas, especialização para cima e para baixo, `History` de desfazer, [[wiki/concepts/eliminar-casos-especiais\|seleção vazia]]. Corrige a wiki: a API geral precisa de `findNext` |
| [[wiki/sources/filosofia-do-design-de-software-cap-07-camada-diferente-abstracao-diferente]] | Tradução do usuário do cap. 7 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/camada-diferente-abstracao-diferente\|cada camada, uma abstração]] (arquivos, TCP); [[wiki/concepts/metodo-de-repasse\|métodos de repasse]] (`TextDocument`, 13 de 15) e Figura 7.1; dispatcher e drivers como duplicação aceitável; decorators rasos e quatro alternativas; API por caracteres sobre linhas; variável de passagem e [[wiki/concepts/objeto-de-contexto\|objeto de contexto]]. Confere com o livro completo |
| [[wiki/sources/filosofia-do-design-de-software-cap-08-puxe-a-complexidade-para-baixo]] | Tradução do usuário do cap. 8 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/puxar-complexidade-para-baixo\|puxar a complexidade para baixo]] (interface simples acima de implementação simples); classe de texto por caracteres; [[wiki/concepts/parametro-de-configuracao\|parâmetros de configuração]] como desculpa fácil, intervalo de retentativa medido; três critérios da 8.3 e `backspace` como vazamento. Confere com o livro completo |
| [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] | Tradução do usuário do cap. 9 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): [[wiki/concepts/juntar-ou-separar\|juntar ou separar]] (custos de dividir, quatro indícios, quatro regras); cursor e seleção separados com `Position`; classe de *logging* rasa dissolvida; Figura 9.3 sobre dividir métodos; [[wiki/concepts/metodos-siameses\|métodos siameses]]; resposta a *Clean Code* ("a profundidade é mais importante do que o tamanho"). Corrige a atribuição das 20 linhas no livro completo |
| [[wiki/sources/filosofia-do-design-de-software-cap-10-defina-os-erros-para-fora-da-existencia]] | Tradução do usuário do cap. 10 de *A Philosophy of Software Design* ([[wiki/entities/john-ousterhout\|Ousterhout]]): por que exceções custam caro (secundárias, verbosas, não testadas; 92% das falhas catastróficas no estudo da OSDI 2014) e quatro técnicas: [[wiki/concepts/definir-erros-para-fora-da-existencia\|eliminar por definição]] (`unset`, Unix vs. Windows, `substring`), [[wiki/concepts/mascaramento-de-excecoes\|mascarar]] (TCP, NFS), [[wiki/concepts/agregacao-de-excecoes\|agregar]] (despachante Web, RAMCloud) e abortar (`ckalloc`); limite na 10.9. Corrige o custo da promoção no RAMCloud |
| [[wiki/sources/agile-is-dead-long-live-agility-dave-thomas]] | Post de [[wiki/entities/dave-thomas]] (2014), fonte primária do argumento do adjetivo: "Agile" virou substantivo e marca vendida por consultores; os valores seguem válidos; agilidade cabe num [[wiki/concepts/ciclo-basico-da-agilidade\|ciclo de quatro passos]] e no desempate pela opção mais fácil de mudar; trocar "agile" por "agility" |
| [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]] | Semana 7, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10 min): [[wiki/concepts/metodos-de-array-javascript\|push]] adiciona no fim ("push significa empurrar") e devolve o novo `length`; entra objeto, `null`, array e até uma função `soma` chamada pelo índice (prévia de [[wiki/concepts/funcoes-de-primeira-classe\|função como valor]]); o [[wiki/concepts/estruturas-de-repeticao-javascript\|for]] junta inicialização, condição e expressão final no cabeçalho, com duas variáveis na inicialização. `push` muta e aceita vários itens; array empurrado aninha; `soma()` dá `NaN`; as três partes do for são expressões opcionais |
| [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]] | Semana 8, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): a partir de agora, [[wiki/concepts/naming\|sempre nomear]] [[wiki/concepts/funcoes-javascript\|funções]], mesmo atribuídas a variável e de preferência com o mesmo nome, porque o [[wiki/concepts/debugging\|debugger]] usa o nome; função é objeto e tem a propriedade `name`; anônima × nomeada × "literal". O `name` vazio da demonstração caiu no ES2015 (inferência pela variável); continua vazio em callback; `function () {}` solto é SyntaxError de declaração |
| [[wiki/sources/javascript-ninja-introducao-a-programacao-funcional]] | Semana 8, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): [[wiki/concepts/programacao-funcional\|programação funcional]] como estilo "baseado em funções", possível porque funções são [[wiki/concepts/funcoes-de-primeira-classe\|cidadãos de primeira classe]] ("tudo que você faz com objetos [...] faz com funções"); objeto literal × função literal; atribuir a variável; função que retorna objeto. Definição mais larga que a da wiki (sem pureza nem imutabilidade); Java tem lambdas desde o 8; `f.name` × `f().name` |
| [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]] | Semana 8, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 8 min): função que retorna função, `function adder(x) { return function (y) { return x + y; }; }`; `add2 = adder(2)` e `add2(3)` dá 5; `adder(5)(8)` dá 13 em duas invocações seguidas. É [[wiki/concepts/closure-javascript\|closure]] e [[wiki/concepts/currying\|currying]], nomes que a aula não usa; o `;` depois do return não é obrigatório (ASI), a quebra de linha é que quebra; a função retornada fica sem nome |
| [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]] | Semana 8, vídeo 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): objeto como parâmetro (`car.color`, com um `;` dentro do literal que dá SyntaxError) e função como parâmetro, `showFunction(fn) { return fn(); }`, passada pelo nome "sem invocar" ou anônima direto. É [[wiki/concepts/callback-javascript\|callback]] e [[wiki/concepts/funcao-de-ordem-superior\|função de ordem superior]], nomes que a aula não usa; `fn()` no lugar de `fn` dá TypeError; nome "tanto faz", contra a regra do vídeo 01; curso de "umas 30 aulas" |
| [[wiki/sources/javascript-ninja-escopo-de-funcoes]] | Semana 9, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): função dentro de função (`myFunction` declara `sum` e retorna `sum()`, 3); a interna não existe fora ([[wiki/concepts/escopo-javascript\|escopo]] é "aquela função onde ela está dentro") e lê `number1`/`number2` da externa; a posição da declaração não muda o resultado; `function` depois do `return` funciona, "que magia é essa?": [[wiki/concepts/hoisting-javascript\|hoisting]], próximo vídeo. O erro é ReferenceError; a interna sobrevive se devolvida (closure); `var` sobe só o nome (`NaN`), função em `const` dá TDZ |
| [[wiki/sources/javascript-ninja-hoisting]] | Semana 9, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 14,5 min): [[wiki/concepts/hoisting-javascript\|hoisting]] como "içamento ou elevação"; a "função literal" sobe inteira e vale para todo o escopo; em `var`, sobe como `undefined` e dá "is not a function"; `console.log` antes de `var` mostra `undefined`, nunca declarada dá "não foi definida"; myFunction global × sum local; dica: variáveis no topo, funções, `return` no fim. Declaração × expressão; TypeError × ReferenceError; let/const na TDZ; declarar no topo é conselho da era var; early return |
| [[wiki/sources/javascript-ninja-iife]] | Semana 9, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13 min): [[wiki/concepts/iife\|IIFE]], "função auto executável"; invocar pelo nome, pela variável (`sum2`) ou pela propriedade de objeto; o nome próprio de `var sum3 = function nome` só existe dentro dela; declaração com `()` dá erro sintático; parênteses a tornam [[wiki/concepts/expressao-javascript\|expressão]]; `()` dentro ou fora; vantagem: escopo local, contra o global de 30 arquivos; desafios passam a vir em IIFE. Named function expression; `!`/`void`/arrow; armadilha do `;`; módulos ES e blocos substituem a IIFE |
| [[wiki/sources/javascript-ninja-wrapper-objects]] | Semana 10, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): primitivo não tem propriedades, mas `'Daciuk'.length` dá 6 pelo [[wiki/concepts/wrapper-objects-javascript\|wrapper object]], "um envoltório" criado e descartado; `new String`/`new Number` com `valueOf`; sem `new`, `String`, `Number` e `Boolean` são conversores (`String(52) + 2` concatena, `Boolean({})` é true, como `!!`); conversão atribuída à "tipagem dinâmica" (é a fraca) |
| [[wiki/sources/javascript-ninja-typeof]] | Semana 10, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 14 min): [[wiki/concepts/typeof-javascript\|typeof]] como operador unário; confiável para número, string e Boolean, `object` para objeto, array e `null` (bug que o ES6 não corrigiu, ao contrário do previsto); `sum('JS', 2)` concatena, `-` dá `NaN`; guarda `typeof === 'number'` em `subtract` (deixa `NaN` passar); `!valor` × `=== null` |
| [[wiki/sources/javascript-ninja-lacos-loops]] | Semana 11, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): `while` testa antes, `do...while` executa uma vez e testa depois (com o contador em 10, só o segundo imprime); `;` do `do...while` dito obrigatório (é estilo, ASI cobre); revisão do `for`; [[wiki/concepts/for-in-javascript\|for...in]] nas chaves de um carro, `car[prop]` para o valor, operador `in`; "mais lento que o for" sem medição; não avisa das chaves herdadas |
| [[wiki/sources/javascript-ninja-saltos]] | Semana 11, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 12,5 min): saltos ("não é sobre sapatos de salto alto"): `return` só em função e no meio dela; early return sem `else` ("uma variável a menos"); [[wiki/concepts/break-e-continue-javascript\|break]] no `switch` (fall-through 10, 2, `default`) e no `for` (para em 4); `continue` pula o 5 e filtra ímpares com `%`. `break` não vale "em qualquer lugar"; `continue` no `while` pode travar; nada de `break` no `forEach` |
| [[wiki/sources/javascript-ninja-criacao-de-objetos]] | Semana 12, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): objetos mutáveis (`delete` e recriar) e [[wiki/concepts/valor-e-referencia-javascript\|manipulados por referência]] (`obj === obj2` falso, `objCopy` muda `obj`); literal, `new Object()` e `Object.create` (sem argumento, `TypeError`); [[wiki/concepts/prototipos-javascript\|Object.prototype]] e encadeamento de protótipos. "Literal mais rápido" sem medição; não mostra como copiar nem `Object.create(null)` |
| [[wiki/sources/javascript-ninja-object-create]] | Semana 12, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10,5 min): `Object.create(obj)` parece vazio mas lê `x` e `y` do pai; pai muda e o filho vê, filho muda e o pai não; cadeia de três; `toString` de `Object.prototype`; `for...in` lista herdadas, `hasOwnProperty` filtra. "Não é uma referência" é meia verdade (o protótipo é); filho "modificar o herdado" é *shadowing*; `Object.hasOwn` não citado |
| [[wiki/sources/javascript-ninja-metodos-de-objeto-keys-isprototypeof-json]] | Semana 12, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13 min): `Object.keys` (array das chaves, `.length` conta); `isPrototypeOf` em cadeia (`obj` é protótipo de `obj3`); [[wiki/concepts/json\|JSON.stringify/parse]]; arrays: `arr[12]` cria buracos, `push` e `pop` (devolve o removido). Erra "o protótipo é sempre o objeto principal"; `push` devolve o `length`; `keys` e `stringify` ignoram herdadas |
| [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]] | Semana 12, vídeo 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 5 min): `join` (separador, vírgula por padrão, não muta); `reverse` e `sort` mudam o array original ([[wiki/concepts/efeito-colateral\|efeito colateral]]). O `sort` padrão compara strings por UTF-16, não por ordem alfabética (`[10, 9, 1, 100]` vira `[1, 10, 100, 9]`); `toSorted`/`toReversed` não mutam. Confirma a semana 12 |
| [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]] | Semana 13, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): `toString` do array (o `join()` sem separador, sem colchetes; objeto dá `[object Object]`); `concat` gera array novo sem mutar e "não quebra" o multidimensional; `unshift` adiciona no começo (devolve o `length`) e `shift` remove o primeiro (devolve o item). `concat` espalha um nível dos argumentos e é cópia rasa; `shift`/`unshift` são O(n) |
| [[wiki/sources/javascript-ninja-arrays-slice-e-splice]] | Semana 13, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11,5 min): `slice(início, fim)` devolve um pedaço num array novo (fim exclusivo, negativo conta do fim, `slice(2, 1)` vazio); `splice(início, quantos, ...itens)` remove, insere e substitui no próprio array e devolve os removidos. "Ele vai estourar" está errado (não estoura); `splice(1, undefined)` não remove; `toSpliced` (ES2023) não muta |
| [[wiki/sources/javascript-ninja-arrays-foreach-every-some]] | Semana 13, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): `forEach` como o `for` "mais funcional" (item, índice, array; soma dá 28), com o aviso de que o `for` é mais rápido; `every` ("predicado do array", todos passam) e `some` (algum passa, `% 2 === 0`). A soma 28 é de 1 a 7, não de 1 a 8; `every`/`some` param no primeiro resultado que decide; `[].every` é true; `forEach` não tem `break` |
| [[wiki/sources/javascript-ninja-arrays-map-e-filter]] | Semana 13, vídeo 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10,5 min): `map` (array novo com o retorno da função; `item + 1`, `{ index, item }`), o mesmo com `forEach` + `push`, `filter` (`> 2` dá 3 a 5) e o encadeamento `map(+10).filter(> 13)`, que dá 14 e 15. "O map recebe o retorno do filter" está invertido; `map(parseInt)` e objeto em arrow function pegam; confirma a semana 13 |
| [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]] | Semana 14, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11,5 min): `reduce(fn, inicial)` com callback (acumulado, atual, índice, array); `[1..5]` dá 1, 3, 6, 10, 15; sem inicial o primeiro item vira o acumulado; letras viram o nome; `reduceRight` inverte. "Retornam um número" vale só para a demo; `[].reduce` sem inicial lança TypeError; objetos pedem inicial; ordem importa em `-` e `**`; semana 14 inferida |
| [[wiki/sources/javascript-ninja-arrays-indexof-lastindexof-e-isarray]] | Semana 14, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10,5 min): `indexOf(valor, início)` dá o índice ou -1 (`[1..5].indexOf(3)` é 2; letras de "Daciuk"); checar com `> -1` porque 0 é índice; `lastIndexOf` procura do fim mas devolve o índice normal; `Array.isArray` porque `typeof []` é `'object'`. `indexOf` usa `===` e não acha `NaN` (`includes` acha); início negativo; legenda cola "2" nos índices |
| [[wiki/sources/javascript-ninja-js-no-browser]] | Semana 15, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 17,5 min): tag `script` com `src` ou inline; no head o parser espera baixar e executar, então script no fim do body (sem citar `defer`); externo pelo cache; `main.js` e `main2.js` dividem o global; sem `var` na função muda a global; IIFE em todo arquivo. O "João" que sobrevive ao reload é `window.name` |
| [[wiki/sources/javascript-ninja-o-objeto-this]] | Semana 15, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 19,5 min): `this` em método é o objeto, em função solta é o `window` (`global` no Node), em construtor com `new` é a instância; `new Object() === new Object()` é `false`; construtor com maiúscula por convenção; sem `new`, `this.prop1` vaza para o `window`. Sem modo estrito, `call`/`bind`, arrow nem `class` |
| [[wiki/sources/javascript-ninja-objeto-arguments]] | Semana 15, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 5,5 min): `arguments` implícito em toda função, array-like (índice e `length`, sem `map`; `Array.isArray` é `false`); parâmetro chamado `arguments` o esconde (erro só em modo estrito). Sem rest parameter. Fecha com o desafio da semana 15 |
| [[wiki/sources/javascript-ninja-use-strict-variaveis-sem-var]] | Semana 16, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): [[wiki/concepts/modo-estrito-javascript\|'use strict']] como diretiva do ES5, só uma string que motores antigos ignoram; dentro da IIFE, `myName` sem `var` vira `ReferenceError` na atribuição; tem que ser a primeira instrução; no topo do arquivo vale para o global; regra: IIFE com a diretiva dentro, por causa de código de terceiros. IE 8 não tem modo estrito (só IE 10); ECMAScript é especificação, não consórcio; módulos e classes já são estritos |
| [[wiki/sources/javascript-ninja-use-strict-with-e-this-undefined]] | Semana 16, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9,5 min): [[wiki/concepts/with-javascript\|with]] encurta `obj.prop1.prop2.prop3`, mas os nomes "podem se confundir com variáveis fora do escopo", então o [[wiki/concepts/modo-estrito-javascript\|modo estrito]] dá `SyntaxError`; `this` de função solta é `window` no normal e `undefined` no estrito; `Person` sem `new` pendura `name`/`lastName`/`age` no `window`, com a diretiva lança `TypeError`. O `with` põe o objeto na cadeia de escopo (não "diminui o objeto"); a regra do `this` é da chamada, não do escopo global; desestruturação substitui |
| [[wiki/sources/javascript-ninja-use-strict-delete-objetos-e-funcoes]] | Semana 16, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 8 min): [[wiki/concepts/operador-delete-javascript\|delete]] apaga propriedade (`true`); `delete myVar` e `delete obj` dão `false` no normal e erro no [[wiki/concepts/modo-estrito-javascript\|estrito]]; propriedade duplicada no literal: vence a última; parâmetros `(a, a, b)` dão 5 no normal e `SyntaxError` no estrito. A propriedade duplicada não é bug do Chrome: o ES2015 liberou; o erro do `delete` de variável é `SyntaxError` de análise; `delete` não apaga objetos nem libera memória |
| [[wiki/sources/javascript-ninja-objeto-string]] | Semana 16, vídeo 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13 min): [[wiki/concepts/metodos-de-string-javascript\|objeto String]] com `'Fernando'`: `length` pelo [[wiki/concepts/wrapper-objects-javascript\|wrapper]] `new String`, `charAt` e colchetes, `concat`, `indexOf`/`lastIndexOf`, `replace` (só a primeira: "Ferzando"), `slice(3, 6)` e `split('n')` (`['Fer','a','do']`); `split` + `join` substitui todas. Nenhum método modifica a string (não só o `concat`); `length` conta UTF-16; `replaceAll` (ES2021) e `/g` substituem o truque; `$&` no `replace` |
| [[wiki/sources/javascript-ninja-objeto-string-parte-2]] | Semana 16, vídeo 05 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 5,5 min): `substring` como o `slice`, mas inverte início > fim; `toLowerCase`/`toUpperCase`; primeira maiúscula com `fer[0].toUpperCase() + fer.slice(1)`; [[wiki/concepts/encadeamento-de-metodos\|métodos encadeados]] porque o método devolve outra string. Desafio 16. `substring` também zera negativos; `''[0].toUpperCase()` quebra (`charAt` não); `'ß'` vira `'SS'` |
| [[wiki/sources/papinho-tech-valdemar-neto-senior-mais-tech-lead]] | Papinho Tech com [[wiki/entities/valdemar-neto\|Valdemar Neto]] ([[wiki/entities/tech-leads-club\|Tech Leads Club]]): liderança técnica é prática, não cargo; quem mais quer ser tech lead é o pleno, e sem referências nem tempo livre a [[wiki/concepts/promocao-prematura-a-tech-lead\|promoção prematura]] vira burnout; IE + controle de ego para formar os outros e virar staff ("impacto entre times"); [[wiki/concepts/disagree-and-commit\|disagree and commit]] por convicção; teste e maturidade de entrega antes de arquitetura; over engineering só contra métricas acordadas; decidir por escrito; IA não conserta fluxo nem cultura (meça antes); pós/MBA de 400h não protege; livros XP, Staff Engineer's Path, Projeto Fênix, DDIA |
| [[wiki/sources/principais-modelos-de-ia-e-o-que-diferencia-cada-um]] | Vídeo de divulgação (canal não identificado): ChatGPT por gerações (GPT-3.5 a GPT-5.2), Gemini pelo ecossistema Google, Claude por segurança e texto longo, DeepSeek por raciocínio e eficiência, Llama como modelo base, [[wiki/entities/perplexity\|Perplexity]] como busca com citações, Grok pelo tempo real via X, Midjourney por imagem. Mistura [[wiki/concepts/modelo-vs-produto-de-ia\|modelo e produto]], chama Llama de "código aberto" e trata como exclusivo o que já é comum (multimodal, contexto longo) |
| [[wiki/sources/opentelemetry-padrao-de-instrumentacao-e-telemetria-fabricio-veronez]] | [[wiki/entities/fabricio-veronez\|Fabrício Veronez]]: introdução ao [[wiki/concepts/opentelemetry\|OpenTelemetry]] — observabilidade em três pilares, instrumentação (expor) vs. telemetria (coletar e enviar), o problema de um SDK e um formato por backend, e a resposta: SDK único + OTLP + [[wiki/concepts/opentelemetry-collector\|Collector]]. Demo em Docker Compose: três apps Python A→B→C com erro e latência simulados → Collector → Prometheus, Loki, Jaeger e Grafana. Sem sampling, correlação nem config do Collector |
| [[wiki/sources/encurtador-de-url-do-brainstorm-ao-mvp-augusto-galego]] | [[wiki/entities/augusto-galego\|Augusto Galego]] faz um [[wiki/concepts/encurtador-de-url\|encurtador de URL]] ao vivo: duas ações, MVP = lógica de negócio, intuição [[wiki/concepts/hashmap\|hashmap]] (O(1)) corrigida para chave-valor persistida, MongoDB (DynamoDB se sério), checagem com IA (Abacus, patrocínio), escala com Lambda + DynamoDB + SPA em S3/CDN + WAF; código Express + Mongoose em JS puro, ID com Math.random/shortid, bug de schema antigo no Mongo. Sem cache, 301/302 ou ID Base62 |
| [[wiki/sources/chatbot-com-openai-e-vercel-ai-sdk-diego-fernandes]] | [[wiki/entities/diego-fernandes\|Diego Fernandes]] (Rocketseat, ~2023): IA vale mais como feature de produto do que para escrever código (exemplo: títulos de aula gerados do slug); chatbot em Next.js com [[wiki/concepts/design-by-copy-and-paste\|shadcn/ui]] e a primeira versão da [[wiki/entities/vercel-ai-sdk\|Vercel AI SDK]] (`ai` + `openai-edge`, rota Edge com GPT-3.5 Turbo em streaming, `useChat`); system message para formato e RAG como próximos passos. API hoje desatualizada |
| [[wiki/sources/better-auth-no-front-end-com-react-diego-fernandes]] | [[wiki/entities/diego-fernandes\|Diego Fernandes]] (Rocketseat): front-end Vite + React ligado a um backend Bun/Elysia com [[wiki/entities/better-auth\|Better Auth]]; `signIn.email`/`signUp.email` com React Hook Form + Zod; três tropeços didáticos: [[wiki/concepts/cors\|CORS]] com `*` + credentials, 403 `invalid origin` (`trustedOrigins`, defesa anti-[[wiki/concepts/csrf\|CSRF]]) e `credentials: 'include'` no fetch; sessão stateful em cookie, JWT opcional; hooks e plugin de organizações |
| [[wiki/sources/nextjs-16-cache-components-use-cache-diego-fernandes]] | [[wiki/entities/diego-fernandes\|Diego Fernandes]] (Rocketseat): o cache do [[wiki/entities/nextjs\|Next.js]] 16 refeito com [[wiki/concepts/use-cache-nextjs\|`'use cache'`]] em função, componente ou página; Suspense obrigatório para dado lento; `cacheLife` por perfil; `cacheTag` + `revalidateTag(tag, 'max')` (SWR) × `updateTag` (read-your-writes); `'use cache: private'` para cookies; Vercel Workflows anunciado |
| [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]] | Páscoa Dev: [[wiki/entities/jev\|Jev]] lido como "tornar estados inválidos irrepresentáveis" para IA — System 1 vs. 2, choice/score/Noul, RLCD vs. RLHF, limites (só texto, ruim em matemática, injection continua), números auto-reportados da TypeSafe com ressalva, paradoxo de Jevons no nome; teste caseiro com 34 comentários (Jev ~4,5x mais rápido que Claude, zero fora de formato, discordâncias nos ambíguos). Calibração contestada por pesquisa externa ([[wiki/concepts/calibracao-de-probabilidade\|calibração]]) |
| [[wiki/sources/javascript-ninja-arrays-propriedade-length]] | Semana 7, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min): [[wiki/concepts/array\|array]] como objeto embutido com propriedades e métodos; `length` dá "a quantidade de itens"; array com string, `null`, `true`, objeto e função; percurso de trás para frente com `while` e `qtd = array.length`, de `array[qtd--]` (lê o 5, `undefined`, e pula o 0) até `array[--qtd]` (4 a 0); `array[3].bola` dá "azul"; anuncia métodos. `length` é maior índice + 1, não contagem; `array[-1]` é `undefined` (use `at(-1)`); `null.bola` lança TypeError |
| [[wiki/sources/javascript-ninja-operador-modulo]] | Semana 7, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): o [[wiki/concepts/operadores-aritmeticos-javascript\|operador %]] devolve o resto da divisão (bolas e carros, `5 % 2` é 1); par quando `n % 2 === 0`; pares de 0 a 20 com `while`, com off-by-one (`<= 20`) e um erro ao vivo (incremento antes do teste mostra os ímpares); "você vai errar"; anuncia arrays como "objetos disfarçados". `%` é resto, não módulo (`-13 % 2` dá -1); com fração não é inteiro; `n += 2` dispensa o `%` |
| [[wiki/sources/javascript-ninja-estrutura-de-repeticao-while]] | Semana 6, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9,5 min): primeira [[wiki/concepts/estruturas-de-repeticao-javascript\|estrutura de repetição]]; `while (cond)` converte em booleano e repete "enquanto esse valor for verdadeiro"; contador de 0 a 9; `while (true)` trava o navegador; 0 na condição não entra (`0 == false`); contador descendente com `counter--` no corpo (10 a 1) e na condição (9 a 0); desafio 6 com o mesmo fluxo de fork. O "último retorno" é o valor de conclusão; `> 0` é mais seguro que truthy; `counter--` testa o valor antigo e termina em -1; faltam `do...while`, `break`, `continue` |
| [[wiki/sources/javascript-ninja-operador-virgula-e-switch]] | Semana 6, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13,5 min): [[wiki/concepts/operador-virgula-javascript\|operador vírgula]] "junta várias expressões", da esquerda para a direita; `var a, b = 2, c` com um só `var` (e as três ficam locais); `return x += 1, x` = `return ++x`; o curso prefere um `var` por variável. `switch` com `case` por `===`, `break` e `default`; o `break` esquecido cai no `default`; é o `if`/`else if` "mais legível". A vírgula do `var` não é o operador; com `;` só `b` e `c` viram globais; fall-through executa sem testar os `case` |
| [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]] | Semana 5, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 8 min): espelho do vídeo 01, a função recebe array e objeto; sem argumento devolve "definitivo" (`undefined`); `arg[1]` com `[1, 2, 3]` dá 2; literal direto na chamada (`[1, 5, 7, 8]`); objeto com `propriedade` e `curso`, devolvido inteiro ou `arg.curso`; sem argumento, "não conseguiu ler propriedade curso [de] indefinido". Faltam a referência compartilhada (mutar dentro muda fora), o nome `TypeError` e as defesas atuais (padrão, `?.`) |
| [[wiki/sources/javascript-ninja-retorno-de-funcoes-com-arrays-e-objetos]] | Semana 5, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min, "quinta aula"): objetos e funções como "as duas partes mais importantes"; revisão do retorno de primitivos; um `return` só, o segundo é ignorado; para devolver vários valores, `return [1, 2, 3]` e `f()[0]`; ou um objeto literal com `prop1`, `prop2` e método, lido com ponto ou guardado em variável; escopo na função em vez de objeto global. Hoje se lê o retorno com desestruturação; cada chamada cria objeto novo; germe do module pattern; método precisa de `this` |
| [[wiki/sources/javascript-ninja-escopo-de-variaveis-e-funcoes]] | Semana 4, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10 min): escopo global ("fora de função") × local ("dentro de uma função"); de dentro lê o global, de fora o local "não está definido"; global como "erro de design da linguagem"; garbage collection elimina o local que não será usado; atribuir sem `var` cria [[wiki/concepts/poluicao-do-escopo-global\|global implícita]] após a invocação; conflito de nomes e memória; parâmetros são locais. Faltam bloco, módulo e modo estrito; o GC mede alcance (closures seguram o local); "não definido" é ReferenceError |
| [[wiki/sources/frontpush-ia-o-que-acontece-no-backstage-da-ia]] | Parte 3 da teoria de IA do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 14 min, sem slides): recap dos oito conceitos; LLM como "Jarvis do Homem de Ferro" (abreviações, Sul × Nordeste); [[wiki/concepts/harness\|harness]] "de cabresto" e "o que mais diferencia um modelo do outro"; o bolo do tamanho "daquilo que você pagou"; chat entrega tutorial × [[wiki/concepts/agente-ia\|agente]] que entra no PC, pede permissão, roda testes e repete ("a cereja do bolo"); "cuidado com a Skynet". Precisões: "não é IA se tem que mexer" contradiz a parte 1, cabresto certo mas harness ≠ modelo, imagens melhores vêm do modelo, "vai na internet" só com tool, sem aprendizado na inferência |
| [[wiki/sources/javascript-ninja-condicional-ternario]] | Semana 4, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): o [[wiki/concepts/operador-ternario-javascript\|ternário]] "substitui o if" em uma linha; `condição ? se truthy : se falsy`; `1 === 2 ? true : false`; atribuição direta no desafio 3 (`pessoa.sexo === 'feminino' ? 'a' : 'o'`); `'sim' ? 'porta' : 'janela'`; só "para verificações pequenas"; "as coisas têm que ser na hora certa". Ternário é expressão (a aula diz instrução); `? true : false` é redundante; precedência e aninhamento |
| [[wiki/sources/frontpush-ia-o-que-sao-as-llms]] | Parte 2 da teoria de IA do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 21 min, slides "O que são LLM's?" pt. 1 e 2): LLM = deep learning gigante sobre Transformers, treinado em texto; "prevê o próximo token. Só isso. Mas em escala gigantesca"; LLM como "tradutor" do deep learning ("o árabe"); ENEM com a internet inteira; "o céu está..." azul 74%; fluxo prompt → tokens → janela → Transformer → probabilidades → próximo token; quatro pilares (tokens, contexto, attention, parâmetros); alucinação por falta de contexto, chat longo perde informação, recurso finito (energia, água). Precisões: "harness" usado como arquitetura do modelo, correção não muda pesos ([[wiki/concepts/bajulacao-llm\|bajulação]]), parâmetros ≠ contexto, token ≠ palavra-chave, sem busca não há "confirmar em vários lugares" |
| [[wiki/sources/javascript-ninja-truthy-e-falsy]] | Semana 4, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], inferido; 10 min, "quarta aula"): truthy é o que, "booleanamente falando", vira true; teste com `if`/`else`; falsy listados: `NaN`, `0`, `-0`, `''` (aspas simples e duplas), `null`, `false`; `'0'`, `'Fernando'`, `{}` e `[]` são truthy; `!!valor` mostra o booleano sem `if`. Faltam `undefined` (ilegível), `0n` e a crase; truthy ≠ `== true` (`'0' == false`); `!!x` = `Boolean(x)` |
| [[wiki/sources/frontpush-ia-o-que-voce-deve-saber-de-ia]] | Aula teórica do módulo de IA do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 16 min, slides "O que é a IA?" pt. 1 a 3): "a IA é probabilidade" (não pensa, não sente, prevê a próxima palavra); hierarquia IA ⊃ ML ⊃ redes neurais ⊃ deep learning ⊃ LLMs; escada regras → ML → redes neurais → deep learning → Transformers → LLMs → harness → agentes; [[wiki/concepts/sistema-especialista\|if/else]] e "milhões de regras", spam no Gmail com ML, [[wiki/concepts/engenharia-de-features\|o humano escolhe as features]], redes ajustam pesos, deep learning esbarra em GPUs, Big Data e arquiteturas. Precisões: regras são determinísticas, spam clássico é Naive Bayes (não "curva de Gauss"), pesos são aprendidos no ML clássico, ordem didática ≠ cronológica, GPU não ganhou em gigahertz |
| [[wiki/sources/frontpush-dashboards-wireframes-e-fluxos]] | Aula 07 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 20 min, iPad e Figma): do levantamento às telas: fluxos do login (sucesso, esqueci a senha, Google), Home como hub (continue de onde parou, troféus, sugestões), entidades na sidebar e conta na top bar, ícone de ADM por perfil, checkout via trilhas; ticar cada requisito; modo escuro "por ser plataforma de vídeo" |
| [[wiki/sources/frontpush-dashboards-levantamento-de-requisitos-dashclass]] | Aula 06 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 13 min, no iPad): levantamento simplificado do [[wiki/entities/dash-class\|DashClass]]: três atores (aluno, funcionário, admin), três entidades (user, venda, cursos) com CRUD virando telas; gamificação do Como se virar como requisito (mal classificado como não funcional); roteiro da reunião com o cliente. Modelo com furos: muitos-para-muitos, CPF como chave, minimização |
| [[wiki/sources/frontpush-dashboards-principios-parte-2]] | Aula 05 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 17 min, no iPad): levantamento de requisitos antes de patterns e wireframes: funcionais × não funcionais ("perfumaria", contestado), atores em hierarquia, manter = CRUD, atributos que viram campos, relacionamentos que viram filtros; uma ação por tela, dois botões, fluxos com nome específico |
| [[wiki/sources/frontpush-dashboards-principios-parte-1]] | Aula 04 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 18 min, no iPad): quatro princípios contra o excesso de informação: hierarquia visual (contraste, alto e à esquerda, card maior), fluxos definidos com uma ação por tela e passos numerados (login e recuperar senha), gráficos coerentes (pizza para porcentagem, contestável; linha para meses) e pesquisa com o usuário |
| [[wiki/sources/javascript-ninja-metodos-de-objeto-continuacao]] | Semana 3, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 14 min): revisão (propriedade é "variável" dentro do objeto, método é a função); desafio 3 com placeholders `[NOME] [SOBRENOME]`; fluxo de fork com `origin` (`fdaciuk`) e `upstream` (`da2k`), master espelhando o curso, `checkout -b challenge-03`, commit, push e pull request. `fetch` não cria branch local; hoje há *Sync fork* e `main` |
| [[wiki/sources/javascript-ninja-metodos-de-objeto]] | Semana 3, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10 min): método é a propriedade cujo valor é função; reatribuir `pessoa = {...}` perde tudo, `pessoa.cor = ...` acrescenta; `andar`, `aniversario` (`idade++`, sem retorno) e `nomeCompleto` (só retorno). Métodos usam `pessoa` em vez de `this`; reatribuir troca a referência; `nomeCompleto()` confirma o sobrenome Daciuk |
| [[wiki/sources/javascript-ninja-tipos-de-dados-e-objetos]] | Semana 3, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min, "terceira aula"): primitivos (number, string, boolean, null, undefined) × objetos, "todos os outros"; objeto como "conjunto de propriedades" com nome e valor; literal com chaves e leitura com ponto (`pessoa`, `carro`); funções são objetos "de primeira classe" e podem ser anônimas numa variável. Faltam `symbol` e `bigint`; primeira classe é mais que atribuir; a anônima ganha `name` |
| [[wiki/sources/javascript-ninja-instrucoes-condicionais-if]] | Semana 2, vídeo 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 10 min): `if` como controle para "tomar decisões"; condição vira booleano; `&&` e `\|\|` no `if`; condição falsa ignora o bloco; `else` "como senão"; `else if` "como se fosse mais um if". Condição não precisa ser booleana; `if` é instrução (ternário é a expressão); chaves evitam o *goto fail* |
| [[wiki/sources/javascript-ninja-estrutura-lexica]] | Semana 2, vídeo 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13 min, "nossa segunda aula"): estrutura léxica como regras de escrita; case sensitive (`animal` × `Animal`); `//` e `/* */`; literais; identificadores com letra, `_`, `$` e dígitos, `π` vale mas "não deve"; palavras reservadas pela MDN. Literal ≠ imutável; emoji não é identificador; a lista de reservadas mudou desde o ES5 |
| [[wiki/sources/javascript-ninja-operadores-unarios]] | Semana 2, vídeo 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 6 min): `+x` converte para número ou dá `NaN` (que é do tipo number); `-x` converte e inverte o sinal, sem efeito colateral; `+` binário concatena string com número; `++`/`--` gravam na variável. "Sempre concatena" vale só para o `+` (`'3' - 1` é 2); faltam `typeof`, `void`, `delete`, `~` |
| [[wiki/sources/javascript-ninja-operadores-logicos]] | Semana 2, vídeo 01 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min): `&&` só true com os dois lados true, `\|\|` com pelo menos um, `!` inverte; `x === 3 && y === 7`; negar comparação com `!` "não é utilizado"; volta ao `!=` × `!==` com `'3'`. `&&`/`\|\|` devolvem operando, não booleano; curto-circuito e precedência (`!x === 3`) ficam de fora |
| [[wiki/sources/javascript-ninja-funcoes]] | Aula 04 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 13 min, REPL do Node): função como bloco nomeado invocado com `()`; `soma` × `soma()`; ponto e vírgula "sempre"; reuso alterando o `x` de fora; escopo de função; `return`; parâmetros e `NaN`. Função pode ser anônima; parâmetro ≠ argumento; ASI; efeito colateral |
| [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]] | Aula 03 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 11 min, REPL do Node): `=` atribui, `==`/`!=` comparam e convertem (`'1' == 1`), "tipagem fraca, dinâmica"; `===`/`!==` testam o tipo e são "mais seguros"; relacionais com o mnemônico do jacaré. `!==` não é "mesmo tipo"; relacionais convertem diferente (`'10' < '9'`) |
| [[wiki/sources/javascript-ninja-operadores-aritmeticos]] | Aula 02 do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 9 min, REPL do Node): expressão como "frase" avaliada; quatro aritméticos (+ - * /); espaços só por legibilidade; ++/-- pré e pós pelo eco do REPL; +=, -=, *=, /=. var x = 0 é instrução, não expressão; faltam % e **; ++ converte string, += concatena |
| [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]] | Aula 01, parte 2, do [[wiki/entities/javascript-ninja\|JavaScript Ninja]] ([[wiki/entities/fernando-daciuk\|Fernando Daciuk]], 15 min, REPL do Node, era ES5): variável como "nome simbólico" com `var`; number (inteiro e float), string (aspas simples = duplas), boolean, null e undefined "a mesma coisa"; objeto literal com ponto; array indexado a partir de 0; "arrays são objetos" via `pessoa['altura']`. undefined ≠ variável inexistente (ReferenceError); ponto não é "mais rápido" |
| [[wiki/sources/frontpush-dashboards-grids-e-patterns]] | Aula 03 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 15 min): três grids de 12 colunas tipo Left com offset para a sidebar (70/30/240, 80/30/120, 66/30/280) em 1440 × 900, container curto para PCs de empresa; sete patterns (login, sidebar, top bar, cards e gráficos, listas e tabelas, formulários, modais); "psicologia das cores" que é cor semântica |
| [[wiki/sources/frontpush-dashboards-overview-do-projeto-dashclass]] | Aula 02 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 13 min): o [[wiki/entities/dash-class\|DashClass]] como mix de [[wiki/entities/finclass\|Finclass]], [[wiki/entities/como-se-virar\|Como se virar]] e a plataforma de [[wiki/entities/gustavo-web\|Gustavo Web]], sem copiar fluxos de cliente; "Hotmart mais específica"; escopo, grid de 12 colunas recuado pela sidebar; tour pelos fluxos de usuário, cursos, pagamento, ajuda, login e painel admin |
| [[wiki/sources/frontpush-dashboards-introducao-para-que-serve-utilidades-tipos]] | Aula 01 do módulo de dashboards do [[wiki/entities/frontpush\|FrontPUSH]], o [[wiki/entities/dash-class\|Dash Class]] ([[wiki/entities/nasser\|Násser]], 10 min): dashboard como painel de gestão do back-office; genérico × plataforma própria; dados para decidir ("me tragam dados", atribuição a Deming duvidosa); cinco tipos (operacional, financeiro, estratégico, tático, plataformas), que misturam eixos; origem na [[wiki/entities/finclass\|Finclass]] |
| [[wiki/sources/frontpush-mentoria-ui-design-referencias-patterns-leitura-z-f-contraste]] | Mentoria ao vivo do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 54 min) sobre "os principais itens de UI": pesquisa antes de tudo, patterns de e-commerce (Kabum, Magalu, Netshoes), três fontes diárias (Lapa Ninja, Dribbble, Behance), [[wiki/concepts/modelar-referencias\|modelar, não copiar]] no projeto Nubank, arquivo de wireframes, tópicos, botão vs. link, leitura em Z e em F, Who Can Use, três cores de fundo e 60-30-10 |
| [[wiki/sources/frontpush-ia-como-eu-crio-imagens-e-videos-com-ia]] | Módulo de IA, aula 01, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), 38 min: mídia de um site de produto "estilo Apple" para um joystick, com [[wiki/concepts/animacao-por-sequencia-de-frames-no-scroll\|frames no scroll]]; [[wiki/concepts/pipeline-de-midia-com-ia\|fluxo]] ChatGPT/Gemini escreve os prompts por áudio → [[wiki/entities/midjourney\|Midjourney]] (foto do zero) ou [[wiki/entities/nano-banana-pro\|Nano Banana Pro]] (alterar foto, tirar logos) → [[wiki/entities/kling-ai\|Kling AI]] ([[wiki/concepts/start-frame-e-end-frame\|start/end frame]]) → [[wiki/entities/topaz-video\|Topaz Video]] ([[wiki/concepts/upscaling-com-ia\|upscale]] 2x, 4K60) → 1080p30 no site; "quando você não especifica ele inventa"; custos de cada ferramenta; método antes de IA nova. Precisões: "CleanAI" = Kling, tirar o logo não tira o desenho industrial, SynthID, upscale inventa detalhe, preços com lapsos |
| [[wiki/sources/frontpush-monetizacao-freelancer-workflow-de-apresentacao-de-freelas]] | Módulo Monetização e Freelancer, aula 10 ("boas ofertas, parte 2"), do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), 23 min: [[wiki/concepts/workflow-de-reunioes-do-freela\|quatro reuniões]] (pré-briefing + metodologia + contrato; wireframes, jornada e conteúdo; alta fidelidade e dev; só entrega) com [[wiki/concepts/pagamento-por-etapas\|pagamento 30/20/30/20]]; "nunca comece sem receber", recusar 30% de entrada é sinal de mau cliente, "pagou 80%" não some; formulário de [[wiki/concepts/briefing\|pré-briefing]] de marca; orçamento em 5-7 dias, cronograma de ~39 dias. Precisões: falta o que vai no contrato (revisões, escopo, direitos), percentuais e prazos somados |
| [[wiki/sources/frontpush-monetizacao-freelancer-modelos-de-orcamento-e-invoice]] | Material de apoio do módulo Monetização e Freelancer do [[wiki/entities/frontpush\|FrontPUSH]]: [[wiki/concepts/orcamento-de-freela\|orçamento]] real (valores apagados) do dashboard de cursos com gamificação, em dois blocos (UI dashboard com telas por jornada; style guide como extra), e modelo genérico de invoice em inglês (traduzido; números de placeholder, "VAT 21%"). Precisões: invoice ≠ NFS-e, escopo sem limite de revisões |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-criar-boas-ofertas]] | Módulo Monetização e Freelancer, aula 09, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), 18 min com slides: valor antes do preço, "não fale o preço de cara" ([[wiki/concepts/criar-consciencia-no-cliente]]); "qualidade + preço baixo" porque o freela não tem custos de agência e cobre UI e dev, chamado de [[wiki/concepts/dumping-de-preco\|dumping]], "cuidado, não prostitua o mercado"; explique o processo (pesquisa, mood board, responsivo, CMS, wireframes, style guide), "as pessoas não pagam aquilo que elas não entendem"; "onde devo investir? Você". Precisões: dumping ≠ liderança em custo, tensão com o preço por valor, ancoragem pelo valor |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-cobrar-hora-ou-projeto]] | Módulo Monetização e Freelancer, aula 08, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), 25 min com slides: [[wiki/concepts/escada-de-cobranca-hora-projeto-valor\|escadinha de cobrança]] hora → projeto → projeto + valor; hora para iniciantes, "ser pago para ter experiência", e depois só para manutenção e consultoria ([[wiki/concepts/calculo-do-valor-da-hora\|valor da hora]]: salário CLT ÷ 22 ÷ horas, custos, mercado um pouco abaixo); hora pune a eficiência e a criatividade; projeto exige saber se o cliente sabe o que quer; projeto + valor com o exemplo da gamificação ("mais um quilômetro, parabéns", [[wiki/concepts/goal-gradient-effect]]) e "criar consciência" no cliente. Precisões: CLT ÷ horas subestima a hora de PJ, risco de escopo no preço fechado, 10 mil horas, área pequena |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-descobrir-o-nicho-ideal]] | Módulo Monetização e Freelancer, aulas 06 e 07 (um vídeo em duas partes, 19 min), do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/escolha-de-nicho\|nicho]] na interseção de quatro círculos (demanda: o que querem; interesses: o que você ama; aptidão: o que já é bom; mercado: que problema resolve e para quem), o T-shaped virado em "autoconhecimento do mercado"; websites como demanda pós-pandemia e o [[wiki/concepts/terreno-alugado-vs-terreno-proprio\|terreno alugado]] ("condomínio do Marcos Zuckerberg"); cliente que quer plataforma de cursos fora da Hotmart, com gamificação; "o dinheiro é a ponta". Precisões: forma do ikigai, sem critério para medir demanda, sites simples comoditizados pela IA |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-construir-um-portfolio]] | Módulo Monetização e Freelancer, aula 05, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), 29 min em tela compartilhada: site próprio "não é necessário, mas é bom" (mais para design e freela); [[wiki/concepts/estrutura-de-portfolio\|portfólio como envelope]] (capa → trabalhos diversos com objetivo → sobre, "pessoas contratam pessoas" → contato e CV); [[wiki/concepts/estrutura-de-curriculo\|CV preto no branco]], sem cores, gráficos nem "sei 80% de tal tecnologia", título único e T-shaped como "expertise e outras skills"; página por projeto como próximo passo; [[wiki/concepts/estrutura-de-readme\|README]] como portfólio mínimo (Rocketshoes, MeetApp, AnimaVita); designers seguem o mesmo padrão. Precisões: ATS, "80% a 90% da vaga" mais exigente que o usual, grafias de nomes só da legenda |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-conseguir-a-primeira-vaga]] | Módulo Monetização e Freelancer, aula 04, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], se nomeia), 27 min no iPad, primeira vaga em cinco passos: T-shaped (o júnior "Full Stack UX UI Motion Designer" está "desconexo"); mercado (React, Vue ou Angular; React e Figma pela [[wiki/concepts/comunidade-tecnica\|comunidade]]; "nada mais é do que JS", [[wiki/concepts/fundamentos-antes-do-framework]]); descrição da vaga (front do front × back do front; UX e UI, Product Design; pedir demais = "trabalho de dois pagando por um", [[wiki/concepts/vaga-junior-vira-pleno]]); [[wiki/concepts/demonstrar-experiencia-na-primeira-vaga\|demonstrar experiência]] ("trazer algo do mundo das ideias para a realidade"; to-do list, blog com CRUD, narrativa Nubank → JS → blog; "fiz porque estava na pauta [...] não é resposta"); alinhamento empresa × você ("é um contrato"); README bem feito no GitHub. Precisões: tensão com a aula 03 (júnior), estático ≠ sem funcionalidade, CRA descontinuado, Product Design além de UX+UI |
| [[wiki/sources/frontpush-monetizacao-freelancer-profissional-t-shaped-autoconhecimento-vantagens]] | Módulo Monetização e Freelancer, aula 03, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], se nomeia), 20 min, [[wiki/concepts/profissional-t-shaped\|T-shaped]]: "designer de quê?" deixa "no limbo"; design = objetivo (carro esportivo × popular); web designer e webmaster que faziam tudo × áreas de hoje; exercício da "sopinha de letrinhas" (laranja = muito bom, azul = sabe avaliar) e o mapa dele (front visual, interaction, React, motion, UI); "não queira ser bom em tudo", não serve para júnior; história do pato (segundo em tudo, mal valorizado); título "Full Stack Desenvolvedor UX UI Motion Designer" ([[wiki/concepts/posicionamento-no-mercado]]); médicos especialistas, escolher "Dev front"; vantagens: liderança e delegação, visão de produto e de riscos, [[wiki/concepts/sindrome-do-impostor]], influência. Precisões: fábula de Reavis, tensão com a aula 02, o mapa dele parece o título que critica, clínico geral é a triagem, acessibilidade em branco |
| [[wiki/sources/frontpush-monetizacao-freelancer-como-ganhar-dinheiro-erros-e-principais-pontos]] | Módulo Monetização e Freelancer, aula 02, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], se nomeia), 24 min: sete erros (não saber se vender, comunicação, autoconhecimento, oferta × demanda, mercado, execução, intermediários) e sete acertos "que funcionaram para mim"; vender pede confiança e confiança pede processo ([[wiki/concepts/metodologia-e-clareza]]); preço sobe com a fila, "coloco ele inflado", perguntas de escopo de site; padrões reduzem a [[wiki/concepts/carga-cognitiva]] e viram componente, e cobrar por hora "sabota a sua produtividade" ([[wiki/concepts/precificacao-por-valor-vs-por-hora]]); comunicação como redação de vestibular; [[wiki/concepts/branding-pessoal]] ("vai lembrar do Násser"); generalista que sabe identificar ([[wiki/concepts/profissional-t-shaped\|T-shaped]]); eliminar intermediários; moeda forte "cinco vezes" ([[wiki/concepts/dolarizacao-de-renda]]). Precisões: câmbio nominal × PPP, risco de escopo no preço fechado, preço inflado só com fila cheia, Krug e lei de Jakob, "Briel" sem grafia |
| [[wiki/sources/frontpush-monetizacao-freelancer-introducao-tres-pilares-metodologia-prospeccao-monetizacao]] | Módulo Monetização e Freelancer, aula 01, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], se nomeia), 7,5 min, "as regras do jogo": não é só freela, é "o mercado como um todo" (dev e design, CLT, iniciante, conciliar os dois; "saia do seu CLT [...] muito pelo contrário"); base na experiência dele, formato podcast; três pilares em triângulo: [[wiki/concepts/metodologia-e-clareza\|metodologia]] na base (também para entrevista), [[wiki/concepts/prospeccao-ativa-e-passiva\|prospecção]] ([[wiki/concepts/bons-e-maus-clientes]]) e monetização (contrato, oferta); 12 aulas: ganhar dinheiro, [[wiki/concepts/profissional-t-shaped\|T-shaped]], generalista × expertise, posicionamento, portfólio, clareza, clientes, prospecção, ofertas e pré-briefing, execução, estratégias, invoice e contrato. Precisões: aulas 10 e 11 só no slide (lacuna de 14 s na legenda), "retorno de agência" e "pré-briefing, não tem briefing" literais |
| [[wiki/sources/frontpush-mentoria-identidade-visual-marca-minimalista-gradiente-paleta-tipografia]] | Mentoria ao vivo do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], 54 min) sobre a marca-coruja de um aluno: referências no [[wiki/entities/shutterstock]] e no [[wiki/entities/dribbble]]; [[wiki/concepts/logo-minimalista]] (Nike, BMW, Burger King × McDonald's, Apple; desenhar sobre um quadrado); caso Black Dev (K de CMYK, `->` do PHP, Brand Book); [[wiki/concepts/gradiente]] pelo círculo cromático (bad gradient vermelho → ciano, vizinhas, monocromático); [[wiki/concepts/psicologia-das-cores]]; Nina Talks: extremos de [[wiki/concepts/luminosidade-das-cores\|luminosidade]], rosa só de destaque; pontas afastam, arredondar suaviza; Poppins + monoespaçada, sem serifa do [[wiki/entities/google-fonts]]; Madero e [[wiki/entities/nubank]]; ruído em overlay no Figma. Precisões: história do swoosh, K = key, números de luminosidade divergentes, interpolação em OKLCH, Bar e Neta (2006) |
| [[wiki/sources/frontpush-hostgator-parte-3-upload-public-html-filezilla-dominios-adicionais-autossl]] | Módulo de hospedagem, aula 06, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 20 min, fim do tutorial da [[wiki/entities/hostgator]]: `public_html` como raiz do domínio principal (portfólio estático com [[wiki/entities/gsap]] por script, sem npm); por que portfólio e página de vendas são estáticos ("qual é a funcionalidade [...]? Nenhuma"); upload por "carregar" no [[wiki/entities/cpanel]] ou pelo [[wiki/entities/filezilla]] (FTP sem criptografia, "clicar em sim"); `/Nubank` e `/Spider-Man` em subpastas; FrontPUSH e CreatorPUSH como domínios adicionais em `public_html/frontpush` e `/creatorpush` ([[wiki/concepts/virtual-host]]); FrontPUSH em PHP por ter página de cadastro ("com PHP é bem mais fácil" que rota em React); AutoSSL verde/vermelho. Precisões: build de React não roda no servidor, páginas ligadas por link são estáticas (o motivo real do PHP seria o formulário), SFTP ≠ FTPS, domínio adicional também abre como subpasta, URLs diferenciam maiúsculas, AutoSSL valida o DNS, TLS e não SSL, IP `.25` × `.29` |
| [[wiki/sources/frontpush-hostgator-parte-2-cpanel-recursos-ftp-ssl-email]] | Módulo de hospedagem, aula 05, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], se nomeia), 11 min, tour pelo [[wiki/entities/cpanel]] da [[wiki/entities/hostgator]]: domínio na Registro.br separado do host ("um precisa combinar com o outro"); login em "domínio barra cPanel"; [[wiki/entities/phpmyadmin]] e MySQL prontos × `apt-get install mysql-server` no servidor cru; gerenciador de arquivos e `public_html`; [[wiki/concepts/ftp]]; domínios adicionados; e-mail `contato@frontpush.com.br`; largura de banda estourada; SSH; SSL grátis nos três domínios; preparado para [[wiki/entities/wordpress]], "eu indico" para PHP. Precisões: FTP em texto claro (SFTP/FTPS), `public_html` = raiz do domínio principal, "banda" = transferência mensal, SSH é shell remoto, e-mail próprio depende do MX (SPF/DKIM/DMARC), AutoSSL cobre `mail.`, phpMyAdmin não cria o banco, MariaDB no Debian |
| [[wiki/sources/frontpush-hostgator-parte-1-plano-turbo-name-servers-registro-br]] | Módulo de hospedagem, aula 04, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 8,5 min, primeira prática: escolher host ("naquelas maiores"); planos P, M e Turbo da [[wiki/entities/hostgator]] (Turbo por SSD, SSL grátis, processamento); [[wiki/entities/hostinger]] "melhor" (Git, SSH, CDN), mas o plano "já está pago"; e-mail técnico com name servers `nspro34`/`nspro35.hostgator.com.br` ("master e slave"), IP e acesso ao [[wiki/entities/cpanel]]; domínio pago direto na [[wiki/entities/registro-br]] (R$ 40/ano, CPF/CNPJ); delegar aos servidores do host, "demora algumas horas". Precisões: [[wiki/concepts/name-server\|name server]] é nome, não IP; delegar × registro A; primário/secundário; atraso = TTL; domínio grátis via Registro.br só `.br` (conferir titular); SSL grátis virou padrão; "R$ 185 por dois anos" é outro período |
| [[wiki/sources/frontpush-website-estatico-vs-aplicacao-web-php-apache-xampp-react]] | Módulo de hospedagem, aula 03, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 8 min: "por que você não utilizou [...] ReactJS"; [[wiki/concepts/site-estatico-vs-dinamico\|website estático]] = HTML, CSS e JS "que o browser entende", sem instalar nada, mas "não consegue construir funcionalidades complexas" (to-do list no F5, local storage); aplicação web = back-end, API, banco, configuração; FrontPUSH em [[wiki/entities/php]] só abre com o Apache ligado no [[wiki/entities/xampp]] (80/443); [[wiki/entities/react]] em `localhost:3000` precisa de build e "de um MySQL"; terminal; HostGator/Hostinger com Apache pronto; CreatorPUSH é estático. Precisões: estático é do servidor, não da funcionalidade; build de React é estático (SPA + redirect); React não precisa de MySQL; Apache sozinho não roda PHP; a demo mostra falta de servidor; Hostinger usa LiteSpeed; a pergunta do React não é respondida de frente |
| [[wiki/sources/frontpush-ip-e-dns-ipv4-ipv6-ip-publico-privado-registro-br]] | Módulo de hospedagem, aula 02, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 9 min, "bem superficial": [[wiki/concepts/endereco-ip\|IP]] "é um protocolo" que identifica o dispositivo como um CPF; IPv4 (4 grupos, 32 bits) × [[wiki/concepts/ipv6]] (8 grupos, 128 bits) por causa da IoT; a pergunta da aula 01 respondida: no celular, `192.168.1.92:5500` na mesma rede ([[wiki/concepts/localhost]]); [[wiki/concepts/ip-publico-vs-ip-privado\|IP público × privado]] com faixas "Classe A/B/C"; `ping frontpush.com.br` → `162.241.61.29` (HostGator); [[wiki/concepts/dns]] converte nome em IP; [[wiki/entities/registro-br]] para domínios no Brasil. Precisões: público ≠ fixo, "demodulação" = NAT, classes × CIDR (RFC 1918), IPv4 esgotou em 2011 e IPv6 já é usado, ping é ICMP, IP de hospedagem compartilhada mostra a página padrão, Registro.br só `.br` |
| [[wiki/sources/frontpush-introducao-hospedagem-de-websites-url-localhost-porta]] | Módulo de hospedagem, aula 01, do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 9 min, "módulo bônus": [[wiki/concepts/hospedagem-de-sites\|hospedagem]] = "serviço online que permite a publicação de um site ou aplicação web" ("tem diferença"); por que `127.0.0.1:5500/index.html` não abre no celular da mesma casa ([[wiki/concepts/localhost]]); esquema da [[wiki/concepts/url]] (protocolo, host, [[wiki/concepts/porta-de-rede\|porta]], arquivo ou diretório); slide: GitHub/Netlify/Heroku "Gratuitos*", Amazon/Google/Azure "Clouds", Hostinger/HostGator "Pagos"; deploy pelo Git em vez de FTP; FrontPUSH, CreatorPUSH e portfólio no mesmo servidor. Precisões: 80 é do HTTP (HTTPS 443), o servidor serve o `index.html`, loopback × IP privado × NAT, free da Heroku extinto em 2022, GitHub Pages só estático, virtual host, FTP sem criptografia |
| [[wiki/sources/frontpush-estrutura-svg-viewport-viewbox-formas-basicas-path-defs]] | Propriedades SVG, aula 03, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 19,5 min: entender a estrutura "para [...] pelo menos se guiar" no código exportado do [[wiki/entities/figma\|Figma]]; plano cartesiano com quatro quadrantes; [[wiki/concepts/viewbox-svg\|viewport × viewBox]] ~ "tela × resolução" (janelinha que corta; viewBox 150 = zoom in, 600 = zoom out; tira `width`/`height` e deixa o CSS); formas básicas (`circle r cx cy` preto por padrão, `rect`, `line`, `polyline`, `ellipse`, `polygon`); `fill` × `background` ("talvez mude"); [[wiki/concepts/path-svg\|path]] com `M`/`L`/`A`/`Z` e o `C` que ele não conhece ("eu nunca entendi de fato"), morph do Spotify; `defs` com filtros (`feBlend`, drop shadow) e gradiente linear chamado por ID no `fill`; propriedades exclusivas (`clip-rule`, `fill-*`, `stroke-*`); `filter0_d` repetido entre exports. Precisões: Y cresce para baixo, viewBox tem 4 números + `preserveAspectRatio`, `background` não pinta formas, presentation attributes perdem para o CSS, `M` é um ponto só, `C` = Bézier cúbica, morph pede comandos iguais, `defs` guarda elementos, cadeia de filtro do Figma, background blur via `foreignObject`, atributo `transform` ≠ CSS, `fill-rule` |
| [[wiki/sources/frontpush-como-usar-svg-img-background-object-inline]] | Propriedades SVG, aula 02, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 13,5 min: [[wiki/concepts/formas-de-inserir-svg\|quatro formas]], "acredito que são as únicas quatro": `<img>` (ícones estáticos; "não tem edição no DOM"), `background-image` (`url()` relativo ao CSS, `cover`, "um height fixo"), `iframe`/`object`/`embed` ("muito ruim", "lento"; data URI "só vi desvantagem") e inline ("o módulo que eu mais utilizo": DOM, CSS por parte, "não precisa fazer request HTTP"; preço: "volume de código", include por JS ou PHP); [[wiki/entities/can-i-use\|Can I Use]] (IE 6–8, Android antigo); SVG 8KB × PNG 728KB, "91 vezes mais leve"; Sass com "inserção de WebKit". Precisões: faltam sprite `<use>`, máscara CSS e build (SVGR), `<style>` interno anima via `<img>`, `cover` recorta, `object` ≠ data URI (base64 +33%, URL-encoded), inline sem cache e repetido, IDs de gradiente colidem, include por JS volta a requisição, WebKit é do Autoprefixer, a11y das quatro formas |
| [[wiki/sources/frontpush-propriedades-svg-introducao-o-que-e-por-que-usar]] | Propriedades SVG, aula 01, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 11,5 min: [[wiki/concepts/formato-svg\|SVG]] é "vetorial no formato XML que suporta animações", "literalmente código", "adimensional"; "pense como um espelho do Figma" (export "não muda em nada"; layer blur, background blur, inner shadow); export não responsivo, mas pode ser fluido; [[wiki/concepts/densidade-de-pixels\|densidade]]: o zoom não pixela, sem exportar 1x/1,5x/2x; vetores separados (Ctrl-Shift-G) manipuláveis pelo CSS; "Liquid Motion", árvore no DOM, JS; [[wiki/concepts/stroke-svg\|stroke]] redondo e dash array; "Photoshop da web"; desvantagem: "precisa estar no estilo inline". Precisões: XML ≠ "assim como o PHP", "mais leve" depende, nitidez ≠ desempenho, `width`/`height` fixos × `viewBox`, background blur sem filtro SVG, *gooey*, `round` come o vão, inline só para CSS/JS da página, DPR × tamanho de tela, a11y de SVG ausente |
| [[wiki/sources/frontpush-propriedade-animation-pratica-keyframes-parent-box-varias-animacoes]] | Básico CSS, aula 05, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 9 min: `@keyframes box` (`rotateX` 0 → 360deg) e `parent` (`rotateY`) sobre a estrutura com [[wiki/concepts/perspective-css\|preserve-3d]]; `animation: box 3s ease infinite alternate`, "a configuração que eu mais utilizo"; "aqui é sempre a duração, aqui é sempre o delay"; contagem 3 volta ao estado inicial; `changeColor` (`background-color`) na mesma classe por vírgula, gradiente atrapalhando; `ease` trocado por `cubic-bezier`; "biblioteca de efeitos na sua cabeça". Precisões: `ease alternate` em giro vira pêndulo (`linear` para giro contínuo), propriedades diferentes não brigam, gradiente é `background-image` por cima da cor, `background-color` repinta, listas do shorthand pareadas por posição, loops sem pausa |
| [[wiki/sources/frontpush-propriedade-animation-parte-2-curvas-cubic-bezier-editor-chrome]] | Básico CSS, aula 04, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 7 min: curvas no editor do [[wiki/entities/chrome-devtools\|DevTools]] (`ease-in-out`, `ease-out`, *out sine*, *out back*), curva própria com `cubic-bezier` ("um padrão que é só o meu"), [[wiki/entities/cubic-bezier-com\|cubic-bezier.com]] com comparação ao `linear` e *copy*; gráfico tempo × progressão; o carro freando. Precisões: "o ease [...] devagar e depois mais rápido" é o `ease-in`, velocidade é inclinação, y fora de 0–1 = overshoot ("ir e voltar"), presets de Penner, `linear()` para mola, demo em trechos sem fala |
| [[wiki/sources/frontpush-propriedade-animation-parte-1-keyframes-from-to-duration-direction-fill-mode]] | Básico CSS, aula 03, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 20 min: transition tem dois estados, animation N, "mas é o mesmo princípio"; [[wiki/concepts/keyframes-css\|@keyframes]] com `from`/`to` ou porcentagens, anima "toda e qualquer propriedade" (demo: `width` 0 → 100 px); todas as subpropriedades (name, duration, direction, iteration-count, fill-mode, delay, timing-function, play-state) com os exemplos "Play it" do [[wiki/entities/w3schools\|W3Schools]]; shorthand `animation: box 3s ease infinite alternate`, "infinite e alternate" como padrão. Precisões: o "W3C" era o W3Schools, só propriedades animáveis, `width` refaz layout, fill-mode padrão é `none`, `forwards` guarda o último keyframe executado e vence a cascata, `infinity` é inválido, delay negativo, timing function por intervalo, ordem dos tempos no shorthand, WCAG 2.2.2 |
| [[wiki/sources/frontpush-propriedade-transform-parte-2-transform-origin-transform-style-preserve-3d]] | Básico CSS, aula 02, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 15 min: "dominem essa propriedade"; [[wiki/concepts/transform-origin-css\|transform-origin]] (X, Y com palavras-chave, comprimento ou %, Z só comprimento) numa demo de `rotate(180deg)` no hover com `transition: all 1s ease` e origens `center`, `0% 0%`, `50% 0%`, `100%`; importante em SVG; `transform-style`: `flat` × `preserve-3d` com `.parent` (`perspective: 200px`, `rotateY`) e `.box` (`rotateX`) ([[wiki/concepts/perspective-css\|perspectiva]]); "o CSS já faz isso", bibliotecas "auxiliam". Precisões: o "W3C" é o W3Schools (texto do slide), eixos das palavras-chave trocados na fala, `:hover` é pseudo-classe, `transition: all`, hover no toque, palpite do "pai do pai" certo, `preserve-3d` não herdado e anulado por overflow/opacity/filter, `transform-box: fill-box` no SVG |
| [[wiki/sources/frontpush-propriedade-transform-parte-1-translate-scale-rotate-skew-matrix-perspectiva]] | Básico CSS, aula 01, do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 21 min: o módulo cobre transform, transition, opacity, position, animation; reset `*` com `border-box` e body em flex; `rotate` em deg em torno do centro; `translate` em px com Y invertido e Z invisível sem perspectiva, "hack" de layout; `scale` como juros (1,2 = +20%, 0,7 = −30%); `skewX`/`skewY`; funções combinadas; [[wiki/concepts/transform-matrix-css\|matrix]] "não é muito intuitivo"; [[wiki/concepts/perspective-css\|perspectiva]] no pai faz o flip 3D (`rotateX(50deg)` sem ela ≈ `scaleY(0,7)`). Precisões: W3C × W3Schools, prefixo de transform desnecessário, box-sizing × overflow, sentido do rotate, `transform-origin` 0 0 no SVG, translate é um vetor só e a ordem importa entre funções, skew 50/50 espelha, números do matrix são tangentes, propriedade × função `perspective()`, flip 3D sem JS (aula 04) |
| [[wiki/sources/frontpush-bibliotecas-js-vs-css-puro-otimizacao-vs-facilidade]] | Aula 04 do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 13 min: biblioteca JS ou CSS puro? "Depende": dualidade otimização × facilidade ([[wiki/concepts/css-puro-vs-biblioteca-de-animacao\|quadro 2×2]]); "é o CSS que manipula todo e qualquer elemento de Motion", JS "consegue mandar no CSS" pelo DOM, "lá no fundo [...] é CSS"; bibliotecas CSS e JS: facilidade, mas conflitos e "uma porrada de código"; [[wiki/entities/anime-js\|anime.js]] "uma das minhas preferidas"; CSS puro ♥: nativo, sem mediador, "código na unha"; 3D pede biblioteca. Precisões: JS calcula os quadros na thread principal, JS faz o que CSS não faz (canvas, física, controle), Web Animations API como meio-termo, tree-shaking, CSS só é rápido com `transform`/`opacity`, 3D simples existe em CSS, tensão com o AxlePUSH, biblioteca CSS = Animate.css (inferência) |
| [[wiki/sources/frontpush-principios-motion-linha-do-tempo-keyframes-transicao-entre-estados]] | Aula 03 do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 11 min: princípios vindos do [[wiki/entities/after-effects\|After Effects]]: linha do tempo ("o tempo transcorrido", 2 s), [[wiki/concepts/keyframes-css\|keyframes]] ("key vem de chave, frame vem de foto", N estados de 0% a 100%, escala/opacidade/translado/skew, analogia com 60 fps) e transição entre estados ([[wiki/concepts/easing\|easing]]: frear um carro, linear "irreal", "ease invertido"); demo da animação de "três dias para o lançamento": `bounce in` e órbitas a 360deg em 7 s, "uma linha do tempo para cada elemento". Precisões: não são os 12 da Disney (inferência da aula 01 corrigida), frame é quadro, keyframes ≠ fps, "breakpoint" ≠ breakpoint de layout, `@keyframes` é at-rule, "ease invertido" = `ease-out`, curva é progresso × tempo, duas animações de `transform` brigam, `fill-mode`, timeline do GSAP |
| [[wiki/sources/frontpush-como-usar-o-motion-vantagens-boas-praticas-pontos-de-atencao]] | Aula 02 do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 13,5 min, teórica: motion cria pontos de atenção e guia a jornada (e-commerce), "não [é] puramente estético"; erro vermelho, vibração, piscar; visão periférica; [[wiki/concepts/microinteracao\|microinterações]] (botão que cresce com sombra, barrinha no menu); "não coloque motion em tudo" (contraste, como a [[wiki/concepts/hierarquia-visual\|hierarquia]] do texto); diferencial, cobrar mais, clientes pelo site; "sentimento de descoberta"; preço: "o sistema pode ficar mais lento", site exagerado porque "é o meu produto"; SVG desenhado no scroll cria identidade. Precisões: cor não é o único sinal (WCAG 1.4.1/3.3.1), limite de piscar (2.3.1), sem Vibration API no iOS, hover não existe no toque, `box-shadow` repinta, SVG inline infla o DOM, descoberta × encontrabilidade, Saffer (2013) |
| [[wiki/sources/frontpush-introducao-motion-design-css-animations-grade-do-curso]] | Aula 01 do mini curso de CSS Animations do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome; legenda: "Patch CA"), 6 min: [[wiki/concepts/motion-design\|motion design]] é "o gráfico em movimento no espaço da tela e no tempo"; motion para web com HTML, CSS e JS; "transição entre estados com [...] níveis de velocidade diferentes"; método por exemplos ("biblioteca de exemplos na sua cabeça"); grade: princípios → propriedades CSS → [[wiki/concepts/formato-svg\|SVG]] → animações → bibliotecas JS × CSS puro → exemplos → bônus. Precisões: CSS não é linguagem de marcação, CSS3 é rótulo, SVG é XML (não HTML), velocidade variável é easing, princípios não nomeados, grade sem `prefers-reduced-motion` |
| [[wiki/sources/frontpush-otimizacao-de-animacoes-pipeline-renderizacao-transform-opacity-compositor]] | Aula 07 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 21,5 min, última do módulo: animação comunica (como a cor), tela de carregamento com [[wiki/entities/gsap\|GSAP]] e timeline (Spider-Man, "Paybank"), "teste, teste, teste" no celular via Live Server e "capa no celular"; [[wiki/concepts/taxa-de-quadros-60fps\|60 fps / 16,6 ms]]; pipeline estilo → layout → pintura → composição; `width` × `scaleX`, `opacity`, `will-change`; "o que conta é o bom senso"; CSS puro na thread do compositor. Precisões: a thread principal não "passa na frente" (leitura invertida do web.dev), nem todo quadro passa pelas quatro etapas, `transform` e `opacity` são da mesma classe, CSS só vai ao compositor com `transform`/`opacity`, GSAP roda na principal, `will-change` custa memória, ~10 ms de orçamento e 120 Hz, loader atrasa o LCP, falta `prefers-reduced-motion`, "uma tarefa por vez" é por núcleo |
| [[wiki/sources/frontpush-relatorio-pagespeed-imagens-render-blocking-dom-regra-80-20]] | Aula 06 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 4,5 min, parte 2 do PageSpeed: avisos de diagnóstico um a um, formatos de última geração ("ele quer em WebP"; a ferramenta cita AVIF), tamanho adequado ("4K num celular 320p"), recursos que impedem a renderização (lido como "JavaScript não utilizado", jogar "lá pra baixo"), payload (fotos e vídeos), texto visível (chamado de acessibilidade), DOM grande (ícones, SVG com "mil camadas de gradiente"); [[wiki/concepts/principio-de-pareto\|80-20]]: "grande parte disso é mídia". Precisões: render-blocking ≠ JS sem uso, `defer` > fim do body, CSS crítico inline, texto visível é `font-display` (desempenho), limites de DOM (~800/1.400 nós), SVG inline × `<img>`, vídeo sem `loading`, avisos viraram "insights", mídia domina bytes mas JS domina CPU |
| [[wiki/sources/frontpush-google-pagespeed-core-web-vitals-acessibilidade-meta-tags]] | Aula 05 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 18,5 min: [[wiki/concepts/core-web-vitals\|Core Web Vitals]] como experiência (FCP até 2,5 s, interação até 100 ms, mudança de layout como "dark pattern"); quatro notas; acessibilidade como "tipografia" (16 px), contraste no Who Can Use (#999/#777/#666), `alt`; [[wiki/concepts/seo\|SEO]] por `nav`/`header`; meta tags: `lang`, `theme-color`, `keywords` via ChatGPT, [[wiki/concepts/open-graph\|Open Graph]]. Precisões: é LCP e não FCP, 100 ms é o FID aposentado (INP ≤ 200 ms), CLS não é dark pattern, nota ≠ ranking, Best Practices ≠ semântica, a11y é axe-core, AA é a meta, `keywords` ignorada desde 2009, `lang` é atributo, sitemap |
| [[wiki/sources/frontpush-otimizacao-de-imagens-mobile-desktop-classes-mixin]] | Aula 04 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], autoria confirmada pelo usuário), 10 min: PageSpeed pede imagens "de acordo com o tamanho do dispositivo" (1920×1080 horizontal no desktop, vertical menor no mobile; redimensionar por CSS "continua pesando"); classes `.desktop`/`.mobile` com o [[wiki/concepts/mixin-sass\|mixin]] `responsive` (960 px) e `display: none`, ou imagem por breakpoint na própria regra; "nem sempre" vale; imagens são "70%". Precisões: `<img>` escondida é baixada igual, `srcset`/`sizes` e `<picture>` resolvem, mixin só economiza com `background-image` (que atrasa o LCP), PageSpeed compara tamanho exibido × densidade e não orientação, celular 2–3× não é "resolução menor", dois menus duplicam HTML |
| [[wiki/sources/frontpush-otimizacao-de-imagens-svg-webp-lazy-loading]] | Aula 03 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 11,5 min: primeiro "dá para vetorizar?" ([[wiki/concepts/formato-svg\|SVG]]: texto, escala, CSS; logo da Adidas no Image Tracer do Figma); foto comprimida no "site do panda" e convertida para [[wiki/concepts/formato-webp\|WebP]] (PageSpeed: "formatos de última geração"); imagens "resolve[m] 60%, 70%"; `loading="lazy"` nativo × JS por distância, conferido no [[wiki/entities/can-i-use\|Can I Use]]. Precisões: base64 não vetoriza, SVG traçado pesa e CSS só alcança inline, panda é o TinyPNG, AVIF > WebP com `<picture>`, lazy não vai na imagem do LCP (nem no logo), faltam `width`/`height`, `loading` não vale para vídeo; domínio nasseryousef.com.br |
| [[wiki/sources/frontpush-cache-e-cdn-css-js-inline-incorporado-externo]] | Aula 02 do módulo de otimização do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 15 min: web app é exceção ("o CSS quebrado lá é mais vantajoso"); prefira a `.min` das bibliotecas; evite CSS/JS inline e incorporado (geradores, ActiveCampaign, page builders) porque arquivo externo vai para o [[wiki/concepts/http-caching\|cache]] e o HTML "sempre vai ler de novo"; hard refresh como prova; [[wiki/concepts/cdn\|CDN]] para bibliotecas (trocar versão no link, servidor mais perto, "não cai"), código próprio local. Precisões: divisão é code splitting e não VDOM, styled-components injeta `<style>`, cache vem dos headers, CSS crítico inline é recomendado, [[wiki/concepts/cache-busting\|cache busting]], cache particionado, polyfill.io e SRI, CDNs caem (Fastly 2021); GSAP 3.12.2 data em 2023 |
| [[wiki/sources/frontpush-introducao-otimizacao-web-minificacao-css-js]] | Aula 01 do módulo de otimização de páginas web do [[wiki/entities/frontpush\|FrontPUSH]] 3.0 ([[wiki/entities/nasser\|Násser]], diz o nome), 15 min: otimização como "fase de acabamento"; PageSpeed 97/90/95/100 e FCP, INP, TTFB ([[wiki/concepts/core-web-vitals\|Core Web Vitals]]); aba Network com Disable Cache; [[wiki/concepts/pipeline-de-assets\|minificar]] CSS e JS só em produção, Sass "cospe" CSS único; web app "otimiza sozinho" × landing page; browser como "caminhãozinho" de requisições, 50K > 5×10K, Bootstrap em arquivo único. Precisões: é PageSpeed (Lighthouse + CrUX), FCP/TTFB são diagnóstico, ranking ≠ indexação, "caminhão" é o HTTP/1.1, CSS gigante bloqueia o render e perde cache, gzip/brotli > minificação, VDOM não otimiza o carregamento; INP data a aula em 2023–2024 |
| [[wiki/sources/axlepush-por-que-usar-o-spline-webgl-threejs]] | Aula 01 do [[wiki/entities/axlepush\|AxlePUSH]] ([[wiki/entities/nasser\|Násser]], inferido), 15 min sem código: curso de assets 3D para a web (HTML/CSS/JS são pré-requisito); 3D no browser exige [[wiki/concepts/webgl\|WebGL]] e [[wiki/entities/three-js\|Three.js]], com modelos do Blender ou do Cinema 4D em [[wiki/concepts/formato-gltf\|GLB/glTF]], tudo em código e renderizado pela GPU; o [[wiki/entities/spline\|Spline]] simplifica (sem toda a luz e sombra, GLB limitado), é web-based e colaborativo, integra com o Webflow e exporta foto e vídeo. Precisões: aula do fim de 2023 (Webflow Conf), GPU não melhora "o desempenho geral" da página, biblioteca não é obrigatória (`<model-viewer>`), WebGPU, limite de GLB não documentado |
| [[wiki/sources/frontpush-jsx-webpack-babel-react-createelement-create-react-app]] | Aula 06 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 14 min, última teórica: componentes "tripartidos"; [[wiki/concepts/jsx\|JSX]] "parece com o HTML, mas não é", virando `React.createElement` no REPL do Babel; inicial maiúscula "por convenção"; Babel converte JS novo em antigo (arrow function, CSS Grid); Webpack importa CSS e imagens e faz Live Reload ([[wiki/concepts/bundler\|bundler]]); curso usa create-react-app. Precisões: maiúscula muda o tipo, `class` é `className`, nova transformação do React 17 (`_jsx`), React Element é objeto, Babel não toca CSS, CRA descontinuado em 2025 |
| [[wiki/sources/frontpush-spa-componentes-estrutura-app-js-componentizacao]] | Aula 05 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 6,5 min: [[wiki/concepts/single-page-application\|SPA]] como "uma única página HTML" com rotas sem recarregar; `App.js` com header, sidebar, content e footer (KaBuM: só sidebar e content mudam); [[wiki/concepts/componentizacao\|componentes]] encapsulados, com estado próprio, aninhados e reusáveis (botão com parâmetros "como se fosse uma função"). Precisões: frase da antiga home do React, estado compartilhado sobe, performance é da reconciliação, CSS global por padrão, componentes e SPA são independentes |
| [[wiki/sources/frontpush-spa-metodos-tradicional-vs-spa-json-api-multiplos-clientes]] | Aula 04 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome; veio do PHP), 20 min: "método tradicional" (KaBuM com `?codigo=`, Ctrl+U, PHP com `$_GET`, `new Produto`, ProdutoDAO e `echo`; servidor monta ~50 KB de HTML e CSS; front e back atrelados, webmaster, servidor sobrecarregado) × "método SPA" (só [[wiki/concepts/json\|JSON]], ~5 KB; endpoints e `api.github.com`; uma API para web, Swift iOS e Kotlin Android; back em qualquer linguagem). Precisões: é SSR × CSR, 5 KB omite o bundle da 1ª visita, espelho é failover e não capacidade, DAO = Data Access Object, GET ≠ query string, API única tem o limite do BFF |
| [[wiki/sources/frontpush-conceitos-gerais-react-interface-dinamica-spa-virtual-dom-jsx]] | Aula 03 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), 14 min teóricos: React do Facebook (2013); [[wiki/concepts/site-estatico-vs-dinamico\|interface dinâmica]] não é motion, é página reconstruída por rota (KaBuM: TV × cooler); React.js biblioteca × ecossistema React framework (react-router, styled-components, axios, Formik); SPA, [[wiki/concepts/ui-declarativa\|abordagem declarativa]], Virtual DOM; "tudo é o JS que faz"; Babel, Webpack, JSX. Precisões: KaBuM recarrega (é servidor, não SPA), declarativo ≠ atualizar só o necessário, VDOM não é o mais rápido, atualizar só o chat é AJAX |
| [[wiki/sources/frontpush-o-que-preciso-saber-de-javascript-antes-do-react]] | Aula 02 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 8 min sem código: [[wiki/concepts/fundamentos-antes-do-framework\|a linguagem antes da biblioteca]] (framework "não faz nada além do que aquela linguagem faz"; frameworks mudam, a base fica); checklist: objetos, arrow functions, arrays e métodos (JSON das APIs), DOM, JS assíncrono, requisições, Modules JS → SPA; distinguir o que é JS e o que é React. Precisões: React traz modelo próprio (declarativo, JSX, Hooks), "Index" não é método, DOM imperativo é o que o React substitui, falta desestruturação no slide |
| [[wiki/sources/frontpush-intro-modulo-reactjs]] | Aula 01 do módulo de ReactJS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 48 s sem código: [[wiki/entities/react\|React]] como "módulo de biblioteca JavaScript", prometido e lançado depois; conceitos mais projetos práticos "para fixar"; o módulo de [[wiki/concepts/ecmascript\|JavaScript ES6+]] foi feito como base. Precisões: agora "biblioteca" (antes "framework"); conferir create-react-app × Vite nas próximas aulas |
| [[wiki/sources/frontpush-desestruturacao-objetos-arrays-mousemove]] | Aula 18 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência): [[wiki/concepts/desestruturacao-javascript\|desestruturação]] como pré-requisito de React e Vue; `mousemove` com `clientX`/`clientY`, `const { clientX, clientY } = event`, desestruturação no parâmetro do callback e de array (`[marca1, ...] = carros`). Precisões: renomear exige `{ clientX: eixoX }`, evento é `"mousemove"` minúsculo, client × page × offset, o caso de funções é o `useState` |
| [[wiki/sources/frontpush-modules-js-import-export-default]] | Aula 17 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): [[wiki/concepts/modulos-nodejs\|ES Modules]] no navegador; `type="module"` + Live Server; `export function` e `import { } from "./retângulo.js"`; objeto exportado como `default`, importado com nome livre. Precisões: servidor por causa do CORS (`file://`), `import * as` em vez de objeto default (tree-shaking), `retangulo.perimetro` não bate com o shorthand |
| [[wiki/sources/frontpush-axios-cdn-get-then-encapsulamento-xhr]] | Aula 16 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): [[wiki/entities/axios\|Axios]] como "encapsulamento do XML HTTP request" com Promise; carregado por [[wiki/concepts/cdn\|CDN]] (npm/yarn ficam para o framework); "a parafernália" da aula 15 vira `axios.get(url).then(...)`; resposta com `config`, headers e `request`. Precisões: dados em `response.data`, cache-control é header, falta o `.catch` (rejeita fora de 2xx) |
| [[wiki/sources/frontpush-promises-resolve-reject-then-catch]] | Aula 15 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência): o XHR da aula 14 dentro de `new Promise(function (resolve, reject) {...})`, `resolve` no status 200 e `reject` no resto; `Promise {<pending>}` como prova do assíncrono; [[wiki/concepts/promise-javascript\|then/catch]] como "cascata" e "bandeirinha verde/vermelha"; teste do erro com URL quebrada. Precisões: executor roda na hora, log nunca mostra o valor, encadeamento de `then`, rejeitar com `Error` |
| [[wiki/sources/frontpush-ajax-xmlhttprequest-open-send-readystate]] | Aula 14 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): primeira prática de requisição, juntando as aulas 11 a 13; `new XMLHttpRequest()` como primeira "classe", `open('GET', <API do GitHub>)`, `send(null)`, aba Network, `onreadystatechange` + `readyState` 4 + `JSON.parse(responseText)`. Precisões: 4 é DONE, não sucesso (falta `status`); "and" no nome AJAX; `new` chama construtor |
| [[wiki/sources/frontpush-api-e-protocolo-http-metodos-get-post-put-delete]] | Aula 13 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), conceitual: [[wiki/concepts/api\|API]] como meio da requisição front → back, pública ou autenticada; API do [[wiki/entities/github\|GitHub]] (`/users`) e lista Public APIs; HTTP "como se fosse um canal" e HTTPS; GET, POST, PUT, DELETE, HEAD. Precisões: CORS mal definido, PUT sem GET antes, falta PATCH, API não deve espelhar o banco |
| [[wiki/sources/frontpush-javascript-assincrono-sincrono-vs-assincrono]] | Aula 12 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência), 4 min sem código: síncrono como "ideia de ordem", assíncrono "no fundo da aplicação"; requisição → JSON → objeto → cadastro; anuncia AJAX, Axios, Promises, Fetch, async/await; recarregar só uma seção. Precisão: é concorrência numa thread, não paralelismo |
| [[wiki/sources/frontpush-json-parse-stringify-comunicacao-front-back]] | Aula 11 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência): [[wiki/concepts/json\|JSON]] como "linguagem unificada" entre front e back (analogia do inglês; Node ou PHP); `produto.json` com aspas duplas, sem vírgula final, objeto e array aninhados; `JSON.parse` e `JSON.stringify`. Precisões: não é marcação, falta `null`, "em uma linha" é da string JS, `const JSON` quebraria |
| [[wiki/sources/frontpush-dom-parte-3-eventos-addeventlistener-target-keydown]] | Aula 10 do módulo de JavaScript ES6+ do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], "Anás" na legenda): "tudo que você faz no seu browser é um evento"; [[wiki/concepts/event-listener-javascript\|addEventListener]] com callback nomeado por referência; `event.currentTarget` (quem escuta) × `target` (onde clicou) numa `.box` com filhos; type, path; lista de eventos; `classList.toggle('red')` + transition; `keydown`/`resize` no window, `event.key` com if/else if. É [[wiki/concepts/propagacao-de-eventos-dom\|bubbling]] (não nomeado); `path` removido (composedPath); this é o elemento; div não recebe keydown sem foco; keypress obsoleto; toggle acumula cores; div clicável sem teclado |
| [[wiki/sources/frontpush-dom-parte-2-criar-elementos-createelement-appendchild]] | Aula 09 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], pela sequência): criar HTML só com JavaScript como "princípio" da [[wiki/concepts/single-page-application\|SPA]] e do React; [[wiki/concepts/criacao-de-elementos-dom\|createElement('a')]], `setAttribute('href', ...)`, `createTextNode` + `appendChild`, anexado a `div#app` via `querySelector`. CRA usa `#root` (não vem de `#app`); React não renderiza CSS e compara árvores; `<a>` nasce sem href; nó de texto não é elemento; textContent/append mais curtos; createElement é seguro contra XSS |
| [[wiki/sources/frontpush-dom-parte-1-arvore-de-elementos-queryselector]] | Aula 08 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], "Nácio" na legenda): [[wiki/concepts/dom\|DOM]] como "interface que representa o HTML por meio de objetos"; painel Elements; criar/retirar tags, atributos, classes, por eventos (clique, scroll, arrastar, tecla); [[wiki/concepts/window-e-bom\|window]] → location, document → html/head/body; pesquisar "de forma leiga"; `querySelector` com seletor de CSS, `innerText`, `classList` (DOMTokenList), `id`. Estilos são do CSSOM; `window.x.y` é BOM, não a árvore; location não é metadado; querySelector só o primeiro (ou null) |
| [[wiki/sources/jstack-controller-de-usuarios-e-sistema-de-rotas]] | Aula 06 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]]): `UserController` (objeto com `listUsers`) como lugar de "toda a regra de negócio" e do [[wiki/concepts/crud\|CRUD]]; `require('../mocks/users')` ao mover de pasta; `routes.js` com `{ endpoint, method, handler }`, handler passado por referência; `routes.find(...)` + `route.handler(req, res)` ou 404. Correções: [[wiki/concepts/controller\|controller]] é borda HTTP (regra em service/use case, senão fat controller), referência de método de classe perde o `this`, comparação exata não casa `/users/:id`, `require` relativo ao arquivo × fs ao cwd, `UserController.js` × `userController` quebra no Linux |
| [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]] | Aula 07 do módulo de JavaScript ES6+ do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): dados do back-end "em XML ou JSON"; [[wiki/concepts/callback-javascript\|callback]] a partir do `addEventListener`; `forEach` ("each vem para cada") com item, índice e array, nomes livres, ordem fixa; arrow em uma linha; `map` "devolve um array modificado", `forEach` "não devolve nada"; `marcas.map` + `carros[index]` junta os arrays. forEach recebe (não devolve) callback; nenhum dos dois muda o original; e como nome de item confunde; forEach não aceita break/await |
| [[wiki/sources/frontpush-arrays-e-loops-for-while-javascript]] | Aula 06 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): JSON do back-end como motivo; [[wiki/concepts/array\|array]] como "variável com vários compartimentos", índice como gaveta a partir de 0, aninhado, `pop`/`push`/`length`; [[wiki/concepts/estruturas-de-repeticao-javascript\|for e while]] com "como começa, termina, modifica"; 13 voltas em vez de 12; loop infinito ao vivo trava o browser; `i < frutas.length`. O while não vê mudanças externas (thread única); incremento do for é no fim; for...of/forEach evitam off-by-one; JSON é texto |
| [[wiki/sources/jstack-criando-a-primeira-rota-da-api]] | Aula 05 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]]): `request.method`/`request.url`, favicon do navegador; `if (url === '/users' && method === 'GET')` como primeira [[wiki/concepts/roteamento-http\|rota]]; `application/json` + `JSON.stringify`; dados em `src/mocks/users.js`; 404 "Cannot GET /asd" no formato do Express, 405 citado e descartado. Correções: `request.url` inclui query string (usar `new URL().pathname`), URL refletida em HTML sem escapar ([[wiki/concepts/xss\|XSS]]), 405 com `Allow`, `end` aceita Buffer, "mocks" ≠ test doubles, Chrome já formata JSON |
| [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]] | Aula 05 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): programação resolve problemas, [[wiki/concepts/abstracao\|abstração]] com a caneta (características → atributos, funções → métodos); [[wiki/concepts/objetos-javascript\|objeto]] `{}` com `typeof` object; `quadrado` e `retangulo` com ponto, referência × execução, `this`, method shorthand do ES6; mutação e propriedade nova; "filho de outro objeto", métodos de string e número. `lado: 4` mistura comprimento e número de lados; primitivo não é objeto (autoboxing); métodos de string não são API do browser; `lastChild` não é de string; molde (class/fábrica) responderia "está muito fixo" |
| [[wiki/sources/frontpush-functions-e-arrow-functions-javascript]] | Aula 04 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], "Nácia" na legenda): funções como "blocos de códigos que são reaproveitados" (`areaRetangulo`); parâmetro × argumento; método × propriedade no `console`; `return` × só executar; declaração → expressão em `const` → [[wiki/concepts/arrow-functions\|arrow]] → retorno implícito; um parâmetro sem parênteses (`upperName`). Arrow não é "exatamente a mesma coisa" (`this`, `arguments`, `new`); declaração é içada; retorno implícito é por expressão; string não "vira objeto" |
| [[wiki/sources/frontpush-estruturas-condicionais-booleanos-comparadores-javascript]] | Aula 03 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): condicional "só entende" true/false; [[wiki/concepts/truthy-e-falsy\|truthy/falsy]] (string vazia, 0, undefined, NaN); `>`/`>=`, `==` "conteúdo" × `===` conteúdo e tipo; [[wiki/concepts/estruturas-condicionais-javascript\|if / else if / else]] como "estrutura encadeada", vários if "teoricamente errado"; `&&`/`||` com parênteses; switch com case, break e default; console.log como hábito. Faltam -0, 0n e null; `==` converte por regras próprias; if separados são outra lógica; && e || devolvem operandos; switch usa === |
| [[wiki/sources/jstack-criando-o-servidor-http]] | Aula 04 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]]): primeira API em Node puro antes do [[wiki/entities/express\|Express]] ("só um framework"); código em `src/` por organização; `http.createServer((request, response) => ...)`, `writeHead(200, {'Content-Type': 'text/html'})`, `end('<h1>...')`, `listen(3000, callback)`; o Node não recarrega o código, reinício manual e nodemon citado. Correções: `node --watch` nativo desde o 22, `text/html` sem [[wiki/concepts/charset\|charset]] com "olá", handler único responde a qualquer rota (e ao favicon), `listen` sem host escuta em todas as interfaces, handle do listen mantém o processo vivo |
| [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]] | Aula 02 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz nome e sobrenome): variável como "espacinho na memória"; [[wiki/concepts/var-let-const\|var, let e const]] com bloco solto (var vaza, let respeita, const não reatribui); case sensitive; "sete tipos" com typeof, seis mostrados; "tudo é objeto", objeto como "classe gigante"; concatenação e [[wiki/concepts/template-literals\|template string]]; [[wiki/concepts/operadores-aritmeticos-javascript\|operadores aritméticos]]. var é de função, não global; const não é imutável; faltam null e bigint; primitivos não são objetos |
| [[wiki/sources/jstack-o-que-sao-modulos]] | Aula 03 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]]): `code .` e `node index.js`; "módulos são conjuntos de código, ponto"; três tipos (próprios, nativos, npm); `printName is not defined` → `is not a function` → [[wiki/concepts/modulos-nodejs\|module.exports]]; objeto com shorthand, [[wiki/concepts/desestruturacao-javascript\|desestruturação]] no require e `exports.x = ...`; `require('os')` e `os.type()`. Correções: é CommonJS e o ESM ficou de fora, extensão opcional só no CJS, armadilha `exports` × `module.exports`, cache de módulos, prefixo `node:` |
| [[wiki/sources/frontpush-introducao-javascript-es6-ecmascript]] | Aula 01 do módulo de JavaScript ES6 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): módulo para iniciantes, para "nivelar" antes do React, com HTML e CSS como pré-requisito; roteiro de lógica, DOM e eventos, JS assíncrono; ES vem de [[wiki/concepts/ecmascript\|ECMAScript]], versões pelo ano (ES6 = 2015); jQuery como sintoma do JS "arcaico"; [[wiki/entities/javascript\|JavaScript]] como linguagem de programação que torna a página dinâmica (e-commerce), no front, no back e no mobile. ECMAScript é a especificação (TC39/Ecma), Babel e Webpack são ferramentas, e o e-commerce funciona sem JS |
| [[wiki/sources/jstack-http-e-apis-rest]] | Aula 02 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]], inferido): API como ponte de vários clientes para "a mesma fonte de dados"; request em cinco blocos (URL/endpoint, [[wiki/concepts/query-string\|query params]], [[wiki/concepts/metodos-http\|método]], [[wiki/concepts/http-headers\|headers]] com `X-Org-ID`, body em JSON ou multipart); response com [[wiki/concepts/http-status-code\|status code]]; DevTools Network; REST como "representação do estado" (JSON ✅ × HTML ❌), recursos no plural. Correções: REST é estilo de [[wiki/entities/roy-fielding\|Fielding]], HTML também é representação ([[wiki/concepts/content-negotiation\|content negotiation]]), body não é só POST/PUT, PUT × PATCH, status não é header (pseudo-header no HTTP/2), 401 ≠ 403, `X-` desaconselhado (RFC 6648), content-length em bytes |
| [[wiki/sources/jstack-como-funciona-o-nodejs]] | Aula 01 do [[wiki/entities/jstack\|JStack]] ([[wiki/entities/mateus-silva\|Mateus Silva]], inferido): Node é runtime, não linguagem; [[wiki/entities/v8\|V8]] (2008) levado ao servidor por [[wiki/entities/ryan-dahl\|Ryan Dahl]] (2009); call stack LIFO com printDouble/double/multiply; single thread × [[wiki/concepts/non-blocking-io\|non-blocking I/O]]; [[wiki/entities/libuv\|libuv]] com [[wiki/concepts/thread-pool\|thread pool]], callback queue e event loop num `db.query`. Correções: I/O de rede não usa o pool, "bloqueante" com sentido trocado, V8 é JIT, fases + microtasks, loop dorme no epoll |
| [[wiki/sources/nlw-2-dia-4-back-end-node-express-nunjucks-proffy]] | Dia 4 da [[wiki/entities/next-level-week\|NLW #2]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: back-end como cozinheiro e [[wiki/concepts/regra-de-negocio\|regra de negócio]] (o preço do sapato); [[wiki/entities/nodejs\|Node]] LTS 12, Git Bash, `src/` + `public/`; npm init, package.json, JSON; [[wiki/entities/express\|Express]] (rotas, arrow function, req/res, sendFile, static), nodemon; [[wiki/entities/nunjucks\|Nunjucks]] com for/if/loop.index; filtros por req.query; cadastro com push, Object.keys e redirect; imprecisões: `==` frouxo string x número, push sem validação, POST "esconde", porta 80 x 443, `-D` "outro lugar", static relativo ao cwd, URL do WhatsApp sem encode, [[wiki/concepts/dados-em-memoria-vs-persistencia\|dados em memória]] |
| [[wiki/sources/nlw-2-dia-5-banco-de-dados-sqlite-proffy]] | Dia 5 (último) da [[wiki/entities/next-level-week\|NLW #2]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: [[wiki/concepts/sqlite\|SQLite]] via sqlite-async; três tabelas (proffys, classes, class_schedule) e [[wiki/concepts/normalizacao-de-dados\|normalização]]; [[wiki/concepts/async-await\|async/await]], lastID, map + Promise.all; JOIN e WHERE EXISTS; horário em "minutos"; refatoração (utils/format, pages.js); POST, req.body, redirect filtrado; tensões: toda a SQL interpolada ([[wiki/concepts/sql-injection\|SQL injection]]), aspas duplas como texto, `convertHoursToMinutes` concatena string, Promise.all "um por um", sem transação nem REFERENCES, IF NOT EXISTS não migra, catch sem resposta |
| [[wiki/sources/nlw-2-diego-fernandes-dia-1-react-typescript-mobile-first-proffy]] | Dia 1 da trilha de [[wiki/entities/diego-fernandes\|Diego Fernandes]] na [[wiki/entities/next-level-week\|NLW #2]] (Proffy): [[wiki/entities/react\|React]] como lib de UI para [[wiki/concepts/single-page-application\|SPA]], `react` × `react-dom`; CRA com template TypeScript, `react-scripts` (Webpack + Babel), div#root; componentes e JSX; HTML e CSS do zero em [[wiki/concepts/mobile-first]]: raiz 60%/62,5%, rem, variáveis de cor, Archivo/Poppins; landing com [[wiki/concepts/css-grid\|grid]] `2fr 1fr 1fr` + template-areas; [[wiki/entities/react-router]] v5 (exact, Link × a na aba Network); `PageHeader` com `title` via `React.FC<Props>` e `props.children`; `:focus-within::after`; `TeacherItem`; tensões: `children` implícito sumiu no React 18, import React/ReactDOM.render/RR v5/CRA, "contém" é prefixo, SPA não nasceu no Angular, rem ≠ em, peso 500 sem face, 100vw com scrollbar |
| [[wiki/sources/nlw-2-diego-fernandes-dia-2-api-rest-node-express-knex-proffy]] | Dia 2 da trilha de [[wiki/entities/diego-fernandes\|Diego Fernandes]] na [[wiki/entities/next-level-week\|NLW #2]] (Proffy): front × back (restaurante), cabeçalho e corpo, Full MVC × [[wiki/concepts/api-rest\|API REST]] com JSON, [[wiki/concepts/non-blocking-io\|non-blocking I/O]]; TypeScript + ts-node-dev; [[wiki/entities/express\|Express]], rotas, recursos, [[wiki/concepts/metodos-http\|métodos]], [[wiki/entities/insomnia\|Insomnia]], body/route/query params; casos de uso pelo layout; [[wiki/entities/knex\|Knex]] + SQLite, knexfile, [[wiki/concepts/database-migration\|migrations]] TS (users, classes, class_schedule, connections) com FK CASCADE; horários em minutos; POST /classes com [[wiki/concepts/database-transactions\|transaction]] e try/catch; controllers; GET /classes com join + whereExists/whereRaw; conexões com count; CORS; tensões: `classes.*`+`users.*` sobrescreve id, `??` é binding de identificador, CASCADE sem PRAGMA, 400 em vez de 500, async sem catch no Express 4, `as string`, sem validação, REST ≠ JSON, porta 80/443, CORS é do navegador |
| [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]] | Dia 3 da trilha de [[wiki/entities/diego-fernandes\|Diego Fernandes]] na [[wiki/entities/next-level-week\|NLW #2]] (Proffy): description opcional com [[wiki/concepts/renderizacao-condicional\|&&]]; `main` + [[wiki/concepts/formulario-html\|fieldset/legend]]; `Input`/`Textarea`/`Select` com `InputHTMLAttributes` + rest/spread e `options` via `map` com key; grid `2fr 1fr 1fr` nos horários; interface declarativa, [[wiki/concepts/useState\|useState]] e [[wiki/concepts/imutabilidade\|imutabilidade]] (`[...items, novo]`, `{...item, [field]: value}`); [[wiki/concepts/componente-controlado\|inputs controlados]], `FormEvent` + preventDefault; [[wiki/entities/axios\|Axios]] com baseURL, [[wiki/concepts/useEffect\|useEffect]] no total de conexões, `post('classes')` + `useHistory`, `get('classes', { params })`, `TeacherItem` com `interface Teacher`, `wa.me` + post de conexão; tensões: key `week_day` duplica, ids repetidos nos horários, "não observa/não modificável", `&&` com 0, `_blank` sem rel, busca sem catch/loading/vazio, conexão conta cliques |
| [[wiki/sources/nlw-2-diego-fernandes-dia-4-mobile-react-native-expo-navegacao-proffy]] | Dia 4 da trilha de [[wiki/entities/diego-fernandes\|Diego Fernandes]] na [[wiki/entities/next-level-week\|NLW #2]] (Proffy): app só para alunos em [[wiki/entities/react-native\|React Native]] + [[wiki/entities/expo\|Expo]] (blank TS, Expo Client, emulador, rede); View/Text, StyleSheet camelCase, sem herança (exceto Text aninhado), flex column; PNG 1x/2x/3x e `declare module '*.png'`; fragment; Expo Google Fonts + AppLoading; RectButton/BorderlessButton; [[wiki/entities/react-navigation\|React Navigation]] com [[wiki/concepts/mobile-navegacao\|abas dentro da pilha]] e um NavigationContainer; `ImageBackground` na tela "dar aulas"; Ionicons via `@expo/vector-icons` com cor da aba ativa; `PageHeader` que volta sempre à landing; tensões: APIs de 2020 (expo init, AppLoading, `tabBarOptions`, Ionicons 4 × 5), pontos × pixels no iPhone X, "sem semântica" e voltar sem rótulo, AsyncStorage ≠ localStorage, flex do RN ≠ web |
| [[wiki/sources/nlw-2-diego-fernandes-dia-5-listagem-filtros-api-favoritos-mobile-proffy]] | Dia 5 (último) da trilha de [[wiki/entities/diego-fernandes\|Diego Fernandes]] na [[wiki/entities/next-level-week\|NLW #2]] (Proffy): `TeacherItem` mobile (`source={{ uri }}` com tamanho, bordas separadas), `ScrollView` + `contentContainerStyle`; filtros por `TextInput` no `PageHeader` (`children`) e ícone Feather via `headerRight: ReactNode`; [[wiki/entities/axios\|Axios]] com o [[wiki/concepts/endereco-ip\|IP local]], código web reaproveitado, `onChangeText`; `Linking.openURL('whatsapp://...')` ([[wiki/concepts/mobile-deep-links\|deep link]]) + post de conexão; favoritos em [[wiki/concepts/mobile-armazenamento-local\|AsyncStorage]] (JSON, ids, `push`/`findIndex`+`splice`), `useFocusEffect`; limite sem [[wiki/concepts/context-api\|Context]]; desafios da versão 2.0; tensões: `useState(favorited)` não acompanha a prop (o bug que sobrou), `useFocusEffect` sem `useCallback`, `splice(-1, 1)`, favorito com objeto congelado, ScrollView × FlatList, "não passar nada" ≠ true, deep link sem canOpenURL/catch, IP fixo, filtro em texto livre |
| [[wiki/sources/frontpush-grid-system-sass-parte-1]] | Aula 10 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome), primeira prática: por que um grid system de classes "parecido com o do Bootstrap" (o `flex-grow` do projeto Nubank só "se aproxima"); 12 × 96 + 24 = 1416 com largura em %; container de `max-width` por causa dos monitores 21:9; mixin `responsive($device)` `xl`–`xs`, mas quase só 960. 540/960/1140 são containers do Bootstrap 4; `$container` está em 1200, não 1416; sem flex/grid sobra float. Continua na parte 2 |
| [[wiki/sources/frontpush-funcoes-sass]] | Aula 09 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): função "retorna sempre um valor", mixin é "Ctrl+C, Ctrl+V"; `@function grid($col, $total: 12)` → `($col / $total) * 100%` para um grid fluido ("uma sanfona", 1920 → 1366); `darken`/`lighten`/`transparentize`, `sass:color`, `pow` e `invert`; operadores. `transparentize(x, 0.7)` deixa 30% de opacidade; funções globais e `/` estão deprecadas; com gutter, 5 colunas = 40,68%, não 41,67% |
| [[wiki/sources/frontpush-for-while-each-sass]] | Aula 08 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): `@for $i from 1 through 12` gerando `.grid-#{$i}` (interpolação; 12 × 96 px + gutter 24, contra o `flex-grow` "no olho"); `@while` dentro de `@function scale-below` (razão 1.618); `@each` em lista de tamanhos e mapa de ícones; mixin × função dito certo. O `@while` divide até ficar abaixo da base; `lighten()` e `/` estão deprecados; CSS Grid substitui classes `.grid-N` |
| [[wiki/sources/frontpush-if-else-sass]] | Aula 07 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): `@if`/`@else if`/`@else` para tema light/dark por `$layout` (`#EFEFEF`/`#101010`); "undefined variable" resolvido declarando o padrão fora do `@if`; no projeto Nubank, mixins de tipografia (Sora/Source Sans Pro, `h1`–`h5` × desktop/mobile) e de breakpoints `xl`–`xs` (1440/1140/960/540). Tema de compilação não troca no navegador (precisa de custom properties); mapas substituem a cadeia de `@if` |
| [[wiki/sources/frontpush-mixin-e-content-sass]] | Aula 06 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): `@mixin` "como se fosse uma função" com argumento padrão e `@content`; mixin `responsive` (media query `max-width: 960px` + `@content`) chamado dentro do próprio `h1`, depois `responsive-tablet`/`-mobile` (960/720) para a tipografia (72/48/36 px). Mixin não devolve valor (isso é `@function`); um mapa de breakpoints evita mixins duplicados; `clamp()` e `@media` aninhada nativa fazem parte do trabalho |
| [[wiki/sources/frontpush-nesting-aninhamento-sass]] | Aula 05 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): aninhamento de tags (menu `ul > li > a`), `&` para colar (`&:hover`, `a.active` × `a .active`, `&::before`), aninhamento de propriedades (`border: { style; color }`, "não utilizo muito"). "Efeito cascata" é seletor descendente, não cascata; cada nível soma especificidade; link ativo pede `aria-current` |
| [[wiki/sources/frontpush-variaveis-sass]] | Aula 04 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): `$variável` "como se fosse em PHP" para cores, tipografia e propriedades inteiras; consistência do style guide do Nubank (matiz 277 × 286 é "um pecado no design"); botão roxo com sombra do Smooth Shadow numa variável em `_shadows.scss`, aplicada no hover com transition. Não é "copia e cola" (valor é expressão), e o underline não resolve erro de compilação |
| [[wiki/sources/frontpush-import-e-partials-sass]] | Aula 03 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): `@import` junta arquivos por categoria (cores, tipografia, layout, botões) num CSS só, para ter menos requests; "a ordem importa" (mixin antes de quem usa); `colors.scss` → `_colors.scss` como partial para não gerar `colors.css`. `@import` está deprecado desde o Dart Sass 1.80 (`@use`/`@forward`), e "o CSS lê linha a linha" confunde compilação com cascata |
| [[wiki/sources/frontpush-instalacao-sass-live-sass-compiler-scout-app]] | Aula 02 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): [[wiki/entities/live-sass-compiler\|Live Sass Compiler]] no VS Code ("Watch Sass", gera `.css` + `.map` com `-webkit-`/`-ms-`) e [[wiki/entities/scout-app\|Scout-App]] como plano B; linha de comando evitada; modos expandido e `compressed`. A extensão original foi arquivada em 2022, o Scout-App parou em 2021 (LibSass), e o "Open with Live Server" é outra extensão |
| [[wiki/sources/frontpush-introducao-sass-pre-processador-sass-vs-scss]] | Aula 01 do módulo de CSS Sass do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): Sass como pré-processador que compila para CSS ("não é lido pelo browser"); vantagens: mixins, variáveis com valor inteiro (`box-shadow`), pseudo-elementos e estados, prefixos; Can I use com `transform`; Sass indentado vs SCSS no CodePen, SCSS escolhido porque "a tecnologia é maior que a ferramenta". Quem põe o `-webkit-` é o Autoprefixer, e custom properties não são só cores |
| [[wiki/sources/nlw-2-dia-3-formulario-dar-aulas-javascript-proffy]] | Dia 3 da [[wiki/entities/next-level-week\|NLW #2]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: favicon e theme-color; `header.css` e `forms.css` ([[wiki/concepts/refatoracao\|refatoração]]); give-classes com [[wiki/concepts/formulario-html\|fieldset/legend]], required, url/number/time, textarea, `name[]` e `form=`; irmão adjacente `+`, `!important` evitado, transition + translateY, grid no desktop; primeiro JavaScript: objetos, `document.location.href`, querySelector, `<script>` no fim do body, [[wiki/concepts/null-e-undefined\|null]] e [[wiki/concepts/carregamento-de-scripts\|defer]], addEventListener + cloneNode + appendChild + querySelectorAll/forEach; imprecisões: labels soltos sem id, `[]` é convenção do servidor, WhatsApp em number, flex "não muda o display", defer "depois de um tempo", const "constante" |
| [[wiki/sources/frontpush-mentoria-pratica-com-css-grid]] | Mentoria do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], inferido): grid em vez de flex quando linhas e colunas se mesclam ("flexbox dentro do flexbox [...] uma salada"); layout desenhado como "mesclar e centralizar" no Excel, linha do tamanho do menor card; matriz 5 × 5 em `grid-template-areas` + `grid-area` + `grid-gap`; media query `max-width: 960px` troca só o template. Na fala, a área D some da matriz e os nomes vêm colados (precisam de espaço) |
| [[wiki/sources/nlw-2-dia-2-landing-page-grid-pagina-de-estudo-proffy]] | Dia 2 da [[wiki/entities/next-level-week\|NLW #2]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: CSS em `styles/partials`; landing do Proffy no celular (hero image, botões com border-radius, hover e transition) e no desktop com [[wiki/concepts/css-grid\|grid]] (`2fr 1fr 2fr`, template-areas, align/justify-self) a partir de 1100 px; root 62,5% acima de 700 px; página study com header, [[wiki/concepts/formulario-html\|form]] (label, select, input time, submit), linha de foco com `:focus-within::after` + absolute, card de professor em `article` e filtros em `repeat(4, 1fr)`; imprecisões: label `for` → `name` (é `id`), root 40%, media query "sobrescrita" é ordem da cascata, text-align/width tratados como herança, `::after` "elemento HTML", select sem [[wiki/concepts/indicador-de-foco\|indicador de foco]] |
| [[wiki/sources/nlw-2-dia-1-programacao-web-html-css-proffy]] | Dia 1 da [[wiki/entities/next-level-week\|NLW]] #2 (Proffy) com [[wiki/entities/mayk-brito\|Mayk Brito]]: mesmo roteiro do dia 1 da NLW #1 (algoritmo, cliente-servidor, HTTP/URL, VS Code, Live Server) e esqueleto da página inicial; fundamentos de CSS: [[wiki/concepts/especificidade-css\|id > classe > tag]], pais e filhos ([[wiki/concepts/heranca-css\|herança]]), `/style.css` a partir da raiz, variáveis do Figma, px/%/rem/em com root 60%, [[wiki/concepts/mobile-first]], box model com `box-sizing`, block/inline/flex, Poppins; imprecisões: "força de cascata" = especificidade, herança tratada como força, rem "flexível" ao dispositivo, px num 4K, 60% ≠ 10 px, "Universal Resource Location" |
| [[wiki/sources/frontpush-flexbox-pratica-2-desafio-estrutura-de-divs]] | Aula 11 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): prática 2, layout-desafio sem código; menu com CTA e hambúrguer por media query (como no Nubank); container no grid, três flex-itens que quebram "ABC em coluna" (media query ou `flex-wrap` + `flex-basis`); flex dentro de flex com filhos diretos |
| [[wiki/sources/frontpush-flexbox-pratica-1-layout-youtube-estrutura-html]] | Aula 10 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): prática 1, página de vídeo no estilo do YouTube "utilizando apenas Flexbox"; grid de 12 × 96 px + gutter 24 (~1440 px) vira o container; caixas desenhadas sobre o design antes do código; HTML com header, lista de links e `section.container`; "árvore de classes" (BEM sem o nome) |
| [[wiki/sources/frontpush-order-e-align-self]] | Aula 09 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): `order` (padrão 0 = ordem do HTML) para pôr o texto antes da ilustração no mobile, mas muda só o visual (leitor de tela e Tab seguem o HTML); `align-self` sobrescreve o `align-items` para um item; fim da teoria, antes dos projetos |
| [[wiki/sources/frontpush-flex-shrink-e-flex-shorthand]] | Aula 08 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/flex-grow-shrink-basis\|flex-shrink]] (padrão 1; 0 mantém a base) quase não aparece nas demos, porque o `wrap` monta as linhas sem déficit; o atalho `flex` (grow, shrink, basis; padrão `0 1 auto`; `flex: 1` = `1 1 0`), recomendado pelo W3C; a fórmula dele: `1 1 300px` |
| [[wiki/sources/frontpush-flex-basis-tamanho-base-flex-itens]] | Aula 07 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/flex-grow-shrink-basis\|flex-basis]] `auto` (segue o conteúdo), `0` (itens quase uniformes, limitados pela maior palavra) e fixo, que ele chama de mínimo (é a base; com `wrap`, age como mínimo); cards com base + wrap + grow; diz que o grow "é mais ligado ao padding" (não é) |
| [[wiki/sources/frontpush-flex-grow-crescer-espaco-disponivel]] | Aula 06 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): começa as propriedades dos itens com [[wiki/concepts/flex-grow-shrink-basis\|flex-grow]]; padrão 0; só age com espaço livre ("aumentar quando está disponível"); fatores iguais não mudam nada; demo 1, 2, 4 (a proporção é da sobra, não do tamanho) |
| [[wiki/sources/frontpush-align-content-linhas-flex-wrap]] | Aula 05 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): `align-content` só faz diferença com muitos itens e `flex-wrap` ligado (distribui as linhas, não os itens); flex-start, flex-end, stretch, center, space-between, space-around; pouco usado ("na maioria das vezes eu coloco três"); testar trocando para column |
| [[wiki/sources/frontpush-justify-content-align-items-box-sizing]] | Aula 04 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): errata `wrap-reverse`; `justify-content` (center e space-between são os que mais usa; space-around para menu) e `align-items` (diz que o padrão é flex-start; é stretch); "o combo desses três" para centralizar no body; `box-sizing: border-box` "em todos os projetos" |
| [[wiki/sources/frontpush-flex-direction-flex-wrap-flex-flow]] | Aula 03 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): `flex-direction` (row padrão, reverse, column) e a troca row → column numa media query de 960 px como "princípio do sistema responsivo"; `flex-wrap` (nowrap padrão, wrap, wrap-reverse); `max-width` em vez de `width`; `flex-flow` como atalho pouco usado |
| [[wiki/sources/frontpush-display-flex-flex-container-filhos-diretos]] | Aula 02 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): `display: flex` no container ("a div da parte de fora") torna os filhos diretos [[wiki/concepts/flex-container-e-flex-item\|flex-itens]], lado a lado; antes, em block, um embaixo do outro a 100% do pai; `margin: 0 auto` centraliza o container; 12 itens transbordam (quebra é `flex-wrap`, no contêiner) |
| [[wiki/sources/frontpush-intro-flexbox-flex-container-flex-item]] | Aula 01 do módulo de Flexbox do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): Flexbox "serve para layout" (o esqueleto responsivo), o CSS básico serve para estilo; dois estudos, [[wiki/concepts/flex-container-e-flex-item\|flex-container e flex-itens]]; teoria + prática + repetição, refazer "sem olhar as minhas aulas"; projeto no estilo do YouTube |
| [[wiki/sources/frontpush-conclusao-modulo-css-estilo-layout-animacao-documentacao]] | Aula 08, conclusão do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): HTML = conteúdo, CSS = estilo + layout responsivo nativo; flexbox, grid e grid system com Sass a partir do Figma; documentação "é dever de todo programador" (Google, [[wiki/entities/mdn-web-docs\|MDN]], comunidade); escadinha estilo → layout → animação (`@keyframes`); próximo passo: projeto do [[wiki/entities/nubank]]; índice das oito aulas; erro: "versão 3 do CSS" |
| [[wiki/sources/frontpush-position-css-relative-absolute-coordenadas]] | Aula 07 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/css-position\|position]] "não é muito comum" para layout; `absolute` como sistema de coordenadas X/Y (desenhado no Figma); sem pai `relative`, `top: 0` vai à janela; "relative fica no pai, absolute fica no filho"; top/left/right/bottom; bolinhas, "nzinho" e selo do site em `absolute`, o resto em flexbox; erro: `body` relative por padrão |
| [[wiki/sources/frontpush-layout-css-botao-hover-flexbox-media-query]] | Aula 06 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): CSS = estilo + layout; botão do zero (borda 0, fundo, padding, [[wiki/concepts/border-radius\|radius]] 4 px/50%), `:hover` com [[wiki/concepts/transition-e-transform-css\|transform: scale e transition]]; do Figma ao CSS "de maneira plena"; [[wiki/concepts/flexbox\|display: flex]] (filhos viram itens, `row` padrão) e `@media (max-width: 960px)` com `column` ([[wiki/concepts/breakpoint]]); erros: `:hover` como pseudo-element, "0.05", radius como chanfro; desktop-first |
| [[wiki/sources/frontpush-box-model-margin-padding-display-unidades]] | Aula 05 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/box-model]] com `section.container` e três `div.item`, "coloca borda na div"; margin fora, padding dentro, [[wiki/concepts/shorthand-css\|shorthand]] no sentido horário; [[wiki/concepts/display-css\|block, inline, inline-block]] ("pega dos dois mundos"); width/height; [[wiki/concepts/unidades-de-medida-css\|px, pt, in, %]] e [[wiki/concepts/unidades-de-viewport\|vw/vh]]; erros: `h1` como inline, inline "ignora o espaçamento"; faltam box-sizing e colapso de margens |
| [[wiki/sources/frontpush-seletores-css-filho-irmao-atributo-nth-child-pseudo-elements]] | Aula 04 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/seletores-css\|seletores]] na prática: `section > p` x `section p`, `p + span`, `*` como base, `input[type="text"]`, `h1, h2, h3`; `::first-letter`, `:nth-child`/`first-child`/`last-child` ([[wiki/concepts/pseudo-classe-css\|pseudo-classes]]); `::before`/`::after` "como se fosse duas divs" ([[wiki/concepts/pseudo-elemento-css\|pseudo-elements]], setinha do botão do FrontPUSH) com `relative` + `absolute`; erros: pseudo-elements "antes e depois" do elemento, "capitalized" |
| [[wiki/sources/frontpush-css-classes-e-ids-seletores-link-style-css]] | Aula 03 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): menu `header` > `nav` > [[wiki/concepts/listas-html\|ul/li]]; HTML "pobre visualmente", CSS como "segundo agente"; `style.css` por `<link>` com [[wiki/concepts/caminho-relativo\|caminho relativo]]; fundo `#0f0f0f`, links e listas [[wiki/concepts/estilos-padrao-do-navegador-e-reset\|resetados]]; "tudo são caixinhas"; [[wiki/concepts/seletores-css\|seletor]] de tag x classe (`.`) x ID (`#`, "dois CPFs"); classe vence tag ([[wiki/concepts/especificidade-css\|especificidade]], sem o termo) |
| [[wiki/sources/frontpush-o-que-e-html-linguagem-de-marcacao-tags-semantica]] | Aula 02 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): [[wiki/concepts/html-hipertexto\|HTML]] é linguagem de marcação, tags como etiquetas do conteúdo; Emmet `html:5` no [[wiki/entities/vs-code]]; tags de título, seção, texto, `img`, `form`/`input`; [[wiki/concepts/html-semantico]] contra div dentro de div (Google, refatoração); aninhamento, `html`/`head`/`body`, [[wiki/concepts/head-html-metadados\|meta charset, viewport, title]]; erros: h1–h6 como escala tipográfica, UTF-8 ligado ao teclado ABNT2, "sinal de maior" |
| [[wiki/sources/frontpush-configurando-o-ambiente-git-node-yarn-vs-code-extensoes]] | Aula 01 do módulo de front-end do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]], diz o nome): só HTML, CSS e JS pedem apenas um editor; ordem [[wiki/concepts/git\|Git]] → [[wiki/entities/nodejs\|Node]] LTS → Yarn → [[wiki/entities/vs-code]]; versionamento (rollback, time), GitHub x GitLab; Can I use e `backdrop-filter` no Firefox ([[wiki/concepts/compatibilidade-entre-navegadores]]); extensões: vscode-icons, Thunder Client, Prettier, Live Server, Live Sass Compiler ([[wiki/concepts/pre-processador-css]]), Color Highlight, temas; Git Bash como terminal; erros: Git for Windows "é um kernel", su = "super user" |
| [[wiki/sources/nlw-1-diego-fernandes-dia-5-upload-validacao-github-deploy-ecoleta]] | Dia 5 (último) da trilha de [[wiki/entities/diego-fernandes|Diego Fernandes]] na [[wiki/entities/next-level-week|NLW #1]]: upload com [[wiki/entities/multer]] (diskStorage, nome com crypto), [[wiki/concepts/multipart-form-data]], image_url serializada; Dropzone no React com [[wiki/concepts/levantamento-de-estado|callback como prop]] e FormData; validação com celebrate + [[wiki/entities/joi]]; GitHub com [[wiki/concepts/gitignore]]; mapa de deploy (Heroku, DigitalOcean, AWS; [[wiki/entities/netlify]], Vercel, S3); imprecisões: uploads em disco somem no PaaS ([[wiki/concepts/sistema-de-arquivos-efemero|disco efêmero]]), upload sem filtro → XSS armazenado, arquivo gravado antes da validação, gitignore apaga os SVGs dos itens, master/HTTPS/Heroku free datados |
| [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]] | Dia 4 da trilha de [[wiki/entities/diego-fernandes|Diego Fernandes]] na [[wiki/entities/next-level-week|NLW #1]]: app Android/iOS com [[wiki/entities/react-native]] e [[wiki/entities/expo]]; [[wiki/entities/metro-bundler]], QR code, emulador e Snack; View/Text, StyleSheet e Yoga, tudo flexbox, sem cascata; [[wiki/concepts/densidade-de-pixels|imagens 1x/2x/3x]], Expo Google Fonts, RectButton; [[wiki/entities/react-navigation]] em [[wiki/concepts/navegacao-em-pilha|pilha]]; [[wiki/entities/react-native-maps]], IP no lugar de localhost, expo-location e [[wiki/concepts/renderizacao-condicional]]; route.params; MailComposer e WhatsApp por Linking; [[wiki/concepts/safe-area]], KeyboardAvoidingView; imprecisões: densidade com números errados, "map é reservada", RN "sem semântica", key string, SafeAreaView só iOS, APIs de 2020 |
| [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]] | Dia 3 da trilha de [[wiki/entities/diego-fernandes|Diego Fernandes]] na [[wiki/entities/next-level-week|NLW #1]]: div#root e CSR, JSX, componentes, [[wiki/concepts/props-react|props]] com React.FC e [[wiki/concepts/generics-typescript|generics]], useState e imutabilidade; Home, [[wiki/entities/react-router]], formulário com [[wiki/entities/leaflet]], itens via [[wiki/entities/axios]] + useEffect, UF/cidades do IBGE, [[wiki/concepts/componente-controlado|inputs controlados]], [[wiki/concepts/geolocation-api]], submit; imprecisões: APIs de 2020 (import React, ReactDOM.render, React.FC, RR v5, react-leaflet v2), race UF→cidades sem cleanup, '0' e [0,0] enviados, li clicável inacessível |
| [[wiki/sources/nlw-1-diego-fernandes-dia-2-back-end-express-knex-sqlite-ecoleta]] | Dia 2 da trilha de [[wiki/entities/diego-fernandes|Diego Fernandes]] na [[wiki/entities/next-level-week|NLW #1]]: rota x recurso, métodos HTTP, [[wiki/entities/insomnia]], [[wiki/concepts/parametros-de-requisicao|params, query e body]]; SQL x NoSQL, SQLite e o [[wiki/concepts/query-builder]] [[wiki/entities/knex]]; migrations up/down, [[wiki/concepts/seed-de-banco-de-dados|seeds]], pivô [[wiki/concepts/relacionamento-muitos-para-muitos|N:N]] com [[wiki/concepts/chave-estrangeira|FKs]]; express.static, transação, controllers, whereIn + distinct, CORS; imprecisões: commit esquecido e falso rollback (FKs desligadas no SQLite), 400 em vez de 404, "navegador só faz GET", insert/decimal não portáveis, CORS como controle de acesso |
| [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]] | Dia 1 da trilha de [[wiki/entities/diego-fernandes|Diego Fernandes]] na [[wiki/entities/next-level-week|NLW #1]]: layout web e mobile do Ecoleta; Node LTS por Homebrew/Chocolatey; por que [[wiki/concepts/api-rest|API REST]] (JSON para vários clientes) e não MVC com template engine; por que [[wiki/entities/typescript]] (IntelliSense, cinco mitos); Express em TS com [[wiki/concepts/arquivo-de-declaracao-de-tipos|@types]], ts-node e ts-node-dev; [[wiki/entities/react]] e SPA, [[wiki/concepts/componentizacao]], create-react-app; [[wiki/entities/react-native]] e [[wiki/entities/expo]]; imprecisões: Node 11 "LTS", package-lock "cache", cinst removido, CRA descontinuado, JavaScriptCore → Hermes |
| [[wiki/sources/nlw-1-dia-5-banco-de-dados-sqlite-cadastro-pesquisa-ecoleta]] | Dia 5 (último) da [[wiki/entities/next-level-week\|NLW #1]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: por que um banco; SQL, tabelas e relacionamento; [[wiki/concepts/sqlite\|SQLite]] com `sqlite3` (CREATE/INSERT com `?`/SELECT/DELETE), [[wiki/concepts/chave-primaria\|chave primária]] AUTOINCREMENT, [[wiki/concepts/callback-javascript\|callbacks]] e `this`; `for`/`if` no Nunjucks; [[wiki/concepts/query-string\|query strings]] → POST com `req.body`; busca com LIKE; imprecisões: [[wiki/concepts/sql-injection\|SQL injection]] na busca, POST "escondido", sem PRG nem validação, items em texto, rem |
| [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]] | Dia 4 da [[wiki/entities/next-level-week\|NLW #1]] com [[wiki/entities/mayk-brito\|Mayk Brito]]: back-end como cozinheiro (regras de negócio, dados); [[wiki/entities/nodejs\|Node.js]] LTS, Git Bash, localhost/IP/portas; `public/` + `src/`; [[wiki/concepts/package-json\|package.json]] e npm; servidor [[wiki/entities/express]] em três linhas, rotas GET, req/res, nodemon, `express.static`; [[wiki/concepts/template-engine\|template engine]] [[wiki/entities/nunjucks]] (variáveis, include, extends/block, set); imprecisões: "2 a 6 meses", porta 80 x 443, Git Bash não é Linux, package-lock opcional, noCache sem condição |
| [[wiki/sources/nlw-1-dia-3-itens-de-coleta-modal-pagina-de-resultados-ecoleta]] | Dia 3 da [[wiki/entities/next-level-week\|NLW #1]] com [[wiki/entities/mayk-brito\|Mayk Brito]] (autoria confirmada): bug das cidades corrigido e `required`; itens de coleta em [[wiki/concepts/css-grid\|grid]] com [[wiki/concepts/atributos-data-html\|data-id]], [[wiki/concepts/classlist-javascript\|classList.toggle]] e findIndex/filter/push; [[wiki/concepts/modal]] de busca com position fixed e classe `hide`; página de resultados com cards, `object-fit`, `body::after` + `z-index`; imprecisões: `li` sem `ul`, [[wiki/concepts/igualdade-javascript\|== x ===]] "tanto faz", modal sem foco/Esc |
| [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]] | Dia 2 da [[wiki/entities/next-level-week\|NLW #1]] com [[wiki/entities/mayk-brito\|Mayk Brito]] (inferido): [[wiki/concepts/refatoracao\|refatoração]] do CSS em três arquivos; media queries por largura e altura no Device Toolbar; [[wiki/concepts/formulario-html\|formulário]] de cadastro com fieldset, select desabilitado e `box-sizing: border-box`; beabá de JavaScript no [[wiki/entities/codepen]] ([[wiki/concepts/var-let-const\|var/let/const]], tipos, objeto, array, [[wiki/concepts/funcoes-javascript\|funções]], if, for); [[wiki/concepts/fetch-api\|fetch]] + [[wiki/concepts/promise-javascript\|promise]] na API do [[wiki/entities/ibge]] e [[wiki/concepts/event-listener-javascript\|change]] para as cidades; imprecisões: label for sem id, "tanto faz" var/let/const, sem catch |
| [[wiki/sources/nlw-1-dia-1-programacao-web-html-css-ecoleta]] | Dia 1 da [[wiki/entities/next-level-week\|NLW #1]] da [[wiki/entities/rocketseat]], com [[wiki/entities/mayk-brito\|Mayk Brito]] (inferido), para quem nunca programou: algoritmo, lógica e sintaxe "cruel e destruidora"; cliente-servidor com garçom, HTTP e URL; página inicial do Ecoleta no [[wiki/entities/vs-code]] com Emmet e Live Server: HTML5, Google Fonts, [[wiki/concepts/box-model]], [[wiki/concepts/flexbox]], `margin: 0 auto`, fundo SVG, [[wiki/concepts/variaveis-css\|variáveis CSS]], `:hover`, `::after`, media query de 900 px; imprecisões: "Universal Resource Location", cascata = seletor descendente, `left: 50px` |
| [[wiki/sources/classes-e-ids-no-css]] | Aula 02 de Básico CSS do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]): CSS externo como padrão; [[wiki/concepts/seletores-css\|classe]] para vários elementos (`.`), ID para um só (`#`, "o seu CPF"); reset `*` com border-box; hierarquia em escala de cinza por tag; `.btn` com `btn-primary` verde e `btn-secondary` com borda; ID `btn-checkout`; ID duplicado não dá erro. Tensão: [[wiki/concepts/especificidade-css\|especificidade]] do ID |
| [[wiki/sources/seletores-e-pseudo-elements-css]] | Aula 05 "Básico CSS" da pasta FrontPush (de [[wiki/entities/nasser\|Násser]], inferido): seletores para criar "a menor quantidade de classes possíveis"; tour pelo Try CSS Selector do [[wiki/entities/w3schools]] (classe, ID, vírgula, descendente, filho, adjacente, universal, atributo para formulários); "pseudo-elements" que são quase todos [[wiki/concepts/pseudo-classe-css\|pseudo-classes]] (`:checked` do menu hambúrguer, `:focus`, `:hover`, `:nth-child`, `:root`) |
| [[wiki/sources/basico-css-o-que-e-sintaxe-inline-incorporado-externo]] | Aula 1 do módulo de [[wiki/concepts/css\|CSS]] do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]], inferido): CSS = folhas de estilo, "o poder está na junção" com o HTML; propriedades de estilo, layout e motion; [[wiki/concepts/regra-css\|regra]] `elemento { propriedade: valor; }`; externo (`<link>`, o mais usado), incorporado (`<style>`) e inline (`style`), com prioridade pela [[wiki/concepts/cascata-css\|cascata]]; demo no [[wiki/entities/vs-code]] com Emmet e Live Server |
| [[wiki/sources/box-model-tudo-e-caixa-tags-semanticas-padding-margin-border]] | Aula 03 do módulo "Básico CSS" do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/html-semantico\|tags semânticas]] mudam o significado, não o visual (motivo dado: Google); "tudo é caixa" ([[wiki/concepts/box-model]]); [[wiki/concepts/unidades-de-medida-css\|unidades]] fixas x relativas; padding, margin e border com [[wiki/concepts/shorthand-css\|shorthand]] em sentido horário; [[wiki/concepts/border-radius]] 50% = elipse/círculo; "W3C" com "try it yourself" (W3Schools) |
| [[wiki/sources/principais-propriedades-css-color-background-font]] | Aula 04 de "Básico CSS" do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]], inferido), a primeira de código na wiki: color x background-color; imagem por `<img>` (caminho do HTML, `width: 100%`, `margin: 0 auto`) ou [[wiki/concepts/background-css\|background-image]] (caminho do CSS com `../`, cover x contain, no-repeat, position); [[wiki/concepts/display-css\|block x inline]]; border vermelho "como printf"; [[wiki/entities/google-fonts]] por `<link>`, font-weight, small-caps, line-height, letter-spacing; erros: `<img>` não é bloco, small-caps não é caixa alta |
| [[wiki/sources/position-css-static-relative-absolute-fixed-sticky]] | Aula 06 do Básico CSS do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/css-position\|position]] com dois quadrados; static é o padrão; relative "em relação a ele mesmo" (−1000 px + `transition` para o menu mobile); absolute pelo pai posicionado (slide: "diferente de static"); fixed "só olha para a sua tela" ([[wiki/concepts/menu-fixo]]); sticky "transita" para fixed; `body` com `100vh` ([[wiki/concepts/unidades-de-viewport]]) |
| [[wiki/sources/buscadores-e-outsourcing-galego]] | Aula curta do curso de carreira de [[wiki/entities/augusto-galego]] (inferido): onde procurar vaga primeiro. [[wiki/concepts/job-board\|Job boards]]: [[wiki/entities/linkedin]] (o melhor, Brasil e gringa), [[wiki/entities/lever]] com busca booleana, [[wiki/entities/indeed]], [[wiki/entities/glassdoor]], [[wiki/entities/wellfound]]. [[wiki/concepts/empresa-de-outsourcing-remoto\|Outsourcing]]: [[wiki/entities/bairesdev]] (volume, opiniões mistas), [[wiki/entities/x-team]] e Cake (qualidade), [[wiki/entities/toptal]] e [[wiki/entities/revelo]] |
| [[wiki/sources/onde-encontrar-vagas-workshop-roadmap-emprego-galego]] | Aula do workshop "Roadmap pro seu próximo emprego" ([[wiki/entities/augusto-galego]], inferido): [[wiki/concepts/tres-canais-de-vaga-internacional\|três canais]] (site da empresa, job boards, outsourcing); Total Compensation via levels.fyi; busca booleana, posts de recrutadores, Lever, Who is Hiring; [[wiki/concepts/outsourcing-como-porta-de-entrada-internacional\|outsourcing]] PJ como primeiro degrau |
| [[wiki/sources/onde-procurar-vagas-guia-definitivo]] | PDF do mesmo workshop: links de 24 Big Techs, 10 job boards e 12 outsourcings; manual de [[wiki/concepts/busca-booleana-de-vagas\|busca booleana]] no LinkedIn e no Google (`site:`, `intitle:`, Google for Jobs) |
| [[wiki/sources/big-techs-salarios-vagas-processo-de-aplicacao]] | Aula "Big Techs" do módulo Mapeando Vagas de [[wiki/entities/augusto-galego]] (inferido): [[wiki/concepts/big-tech]] além da FANG; salário por nível e país no [[wiki/entities/levels-fyi]] (Google Brasil L3 ≈ R$ 15 mil/mês) e no [[wiki/entities/glassdoor]]; vesting 38/32/20/10; [[wiki/concepts/contratacao-por-time-em-big-tech\|contratação por time]] e reaplicação a cada 6 meses; relocation, visa sponsor, referral; [[wiki/concepts/processo-de-entrevista-big-tech\|processo em 7 etapas]] |
| [[wiki/sources/interfaces-web-introducao-workflow-grids-pagemap-wireframes-style-guide]] | Abertura do módulo de interfaces web da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): "vamos projetar de verdade"; [[wiki/concepts/workflow-de-interface-web\|workflow]] pesquisa → [[wiki/concepts/wireframe\|wireframes]] → protótipo final UI; grids por dispositivo; [[wiki/concepts/page-map]] como flow de dobras; biblioteca de wireframes; [[wiki/concepts/style-guide]] (branding, cor, tipografia desktop/mobile, componentes); case [[wiki/entities/nubank]] |
| [[wiki/sources/wireframes-parte-1-o-que-e-uso-foco-page-map-papel-e-caneta]] | Parte 1 de [[wiki/concepts/wireframe\|wireframes]] da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): "design barato e rápido", telinhas preto e branco para levantar requisitos com o cliente e corrigir na prototipagem, não no software; foco em proporção, jornada, conteúdo e posição, não em visual; [[wiki/concepts/page-map]] das dobras; começa em papel e caneta (brinde: sketchbook) |
| [[wiki/sources/wireframes-parte-2-briefing-objetivo-page-map-leitura-f-z]] | Aula 2 de [[wiki/concepts/wireframe\|wireframes]] da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/briefing]] como levantamento de requisitos (marca, [[wiki/concepts/branding]], diferencial, carro-chefe, objetivo da interface); [[wiki/concepts/page-map]] a partir de patterns pesquisados ([[wiki/entities/ui-movement]]); CTA repetido do FrontPUSH; leitura em F (conteúdo pesado) e em Z (pontos de atenção) |
| [[wiki/sources/wireframes-pratica-1-hero-page-map-frankenstein-referencias]] | Aula 08 do [[wiki/entities/frontpush\|FrontPUSH]], primeira prática de [[wiki/concepts/wireframe\|wireframes]] (de [[wiki/entities/nasser\|Násser]], inferido): catálogo de [[wiki/concepts/secao-hero\|seções Hero]] (app, headline + ilustração "coringa", perspectiva, desktop, depoimentos, cadastro); parágrafo carregado vira tópicos (benefícios do [[wiki/entities/nubank]]); a página como "Frankenstein" de modelos guiado pelo [[wiki/concepts/page-map\|PageMap]]; "não existe bloqueio criativo", existe falta de [[wiki/concepts/biblioteca-de-wireframes\|referência]] |
| [[wiki/sources/wireframes-pratica-2-page-map-por-referencias-hero-processo-cta]] | Aula 09 do [[wiki/entities/frontpush\|FrontPUSH]] ([[wiki/entities/nasser\|Násser]]), prática 2 de [[wiki/concepts/wireframe\|wireframes]]: o [[wiki/concepts/page-map]] do portfólio saiu de referências ([[wiki/entities/jonas-miller]]: menu de quatro itens, frase de efeito, "solicitar proposta"; [[wiki/entities/fabio-freire]]: "Olá, eu sou...", "get in touch"); hero, cases, CTA no começo e no fim, quem sou eu; ele acrescenta processo (autoridade) e workflow ("ninguém compra [...] algo que seja confuso"); "funciona em qualquer dispositivo"; o FrontPUSH nasceu do redesign do site pessoal |
| [[wiki/sources/o-que-e-um-bom-design-atributos-util-aprendizado-memoravel-eficaz-desejavel-prazeroso]] | Aula 04 da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): "você sempre projeta para o outro"; seis [[wiki/concepts/atributos-de-bom-design\|atributos de um bom design]] (útil, fácil aprendizado, memorável, eficaz, desejável, prazeroso); Photoshop mudando atalhos, jogos, Uber/iFood/Amazon; KISS no slide; "treino, treino, treino" |
| [[wiki/sources/grids-parte-1-colunas-bootstrap-8pt-fixo-fluido-adaptativo-responsivo]] | Grids, parte 1, da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): grid como esqueleto em colunas para alinhar e para responsividade; 12 colunas na landing page do [[wiki/entities/frontpush\|FrontPUSH]]; [[wiki/entities/twitter-bootstrap\|Bootstrap]] e [[wiki/concepts/grid-de-8-pontos\|oito pontos]] como os dois padrões; [[wiki/concepts/layout-fixo-fluido-adaptativo-responsivo\|fixo, fluido, adaptativo e responsivo]]; [[wiki/concepts/breakpoint]] de 960 por media query; "é uma coluna" de distância |
| [[wiki/sources/elementos-de-composicao-pratica-figma-orbitas-pontilhado-cometas-playstation]] | Aula prática de [[wiki/concepts/elementos-de-composicao\|elementos de composição]] da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): "perfume na sua interface"; stroke 3 sem preenchimento, elipses com pontilhado 2, 10 e cap round como órbitas, planetinha na cor de contraste com sombra da própria cor, cometa com gradiente a 45°; branding de "boost" do [[wiki/entities/frontpush]], projeto [[wiki/entities/playstation]], "Confetti Kit"; tem que ser simples e consistente |
| [[wiki/sources/teoria-das-cores-introducao-natureza-objetivos-fenomeno-fisico]] | Abertura do módulo de [[wiki/concepts/teoria-das-cores\|teoria das cores]] da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): natureza como guia (céu = gradiente suave; pássaro azul-ciano + abóbora e arara amarela + azul = [[wiki/concepts/harmonia-de-cores\|complementares]]); objetivos da cor ([[wiki/concepts/contraste]], [[wiki/concepts/hierarquia-visual\|hierarquia]], [[wiki/concepts/cor-semantica\|informação]], estilo, categorização na Globo, identidade, [[wiki/concepts/psicologia-das-cores\|psicologia]]); [[wiki/concepts/espectro-visivel]] de 400 a 700 nm, prisma, branco e preto; [[wiki/entities/apple]] (link azul, branco x cinza); [[wiki/concepts/regra-60-30-10]]; próximo: [[wiki/concepts/modelos-de-cor\|HSB, hex, RGB x CMYK]] no Figma |
| [[wiki/sources/paleta-de-cores-na-pratica-dribbble-hsb-variacoes-cores-neutras]] | Aula prática de cores (de [[wiki/entities/nasser\|Násser]]): esquemas (complementar, neutra + uma cor, monocromática, análoga); roxo de base e amarelo de destaque; referências do [[wiki/entities/dribbble]] por hexadecimal; [[wiki/concepts/modelo-de-cor-hsb\|HSB]] no primeiro quadrante; escurecer = brilho −10–15 e saturação +; [[wiki/concepts/neutros-tingidos\|neutros com a matiz da base]] |
| [[wiki/sources/variacao-de-cores-tons-claros-escuros-hsb-padrao-de-luminosidade]] | Aula teórica de [[wiki/concepts/variacao-de-cores|variação de cores]] da edição "W7" (autoria de [[wiki/entities/nasser|Násser]] inferida): hover, hierarquia, monocromática e neutros tingidos (preto azulado do Facebook, [[wiki/entities/meta]]); tom claro = mais brilho e menos saturação, escuro = menos brilho e mais saturação; [[wiki/concepts/luminosidade-das-cores]] (amarelo 89%, azul 11%: luma Rec. 601) explica branco sobre amarelo ilegível; [[wiki/concepts/regra-60-30-10]]; sem preto puro nem sombra preta; [[wiki/entities/who-can-use]]: verde + branco reprova, preto AAA |
| [[wiki/sources/tipografia-e-cores-contraste-hierarquia-textual-cor-como-informacao]] | Aula 06 do módulo de [[wiki/concepts/tipografia\|tipografia]] do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]]): tipografia tem que ter [[wiki/concepts/contraste]]; hierarquia textual por escala, peso, caixa alta e escala de cinza ([[wiki/entities/google]]: títulos azuis); [[wiki/concepts/cor-semantica\|cor como informação]] (verde = sucesso; [[wiki/entities/twitter-bootstrap\|Bootstrap]]); [[wiki/concepts/luminosidade-das-cores\|luminosidade]] (amarelo, ciano, verde claros); peso, escala, inversão; verde e laranja do FrontPUSH com texto preto ([[wiki/concepts/razao-de-contraste\|1.65]] no branco); [[wiki/entities/who-can-use]] |
| [[wiki/sources/tipografia-introducao-variaveis-classificacoes-css]] | Abertura do módulo de [[wiki/concepts/tipografia]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): "a maioria da web é texto"; WhatFont; escala, altura de linha, largura de texto, alinhamento, kerning/tracking; classificações; Google Fonts e `<link>` x `@import` |
| [[wiki/sources/tipografia-escala-tamanho-hierarquia-textual-escala-do-figma]] | Aula de [[wiki/concepts/tipografia]] da edição "W7" ([[wiki/entities/nasser\|Násser]], inferido): seguir uma [[wiki/concepts/escala-tipografica\|escala]] por consistência; [[wiki/concepts/legibilidade-e-leiturabilidade\|legibilidade]] primeiro, corpo de 14 a 21 px; tamanho versus espaço ([[wiki/entities/new-york-times\|NYT]] 14 px, Framer 106/32, [[wiki/entities/apple]] 80/28); o maior se enxerga primeiro; style guide do [[wiki/entities/nubank]] com desktop e mobile; até 6 variações (h1–h6), usa 4; escala do [[wiki/entities/figma]] + 8pt: 14, 16, 18, 24, 36, 48, 52, 64, 72, 84, 96 |
| [[wiki/sources/altura-de-linha-e-largura-do-texto]] | Aula 03 do módulo de [[wiki/concepts/tipografia]] (edição "W7", de [[wiki/entities/nasser\|Násser]]): [[wiki/concepts/altura-de-linha\|altura de linha]] 140–160% no corpo e 90–120% nos títulos; [[wiki/concepts/largura-do-texto\|largura]] de 60–90 caracteres (9–15 palavras); razão = line-height ÷ fonte no [[wiki/entities/whatfont\|WhatFont]]; Wikipedia cansa, NYT contém a coluna |
| [[wiki/sources/classificacoes-tipograficas-serifa-sem-serifa-script-monoespacada-display]] | Aula 07 do módulo de UI Design do [[wiki/entities/frontpush\|FrontPUSH]] (autoria de [[wiki/entities/nasser\|Násser]] inferida): [[wiki/concepts/classificacao-tipografica\|classificações tipográficas]]; serifada (Times New Roman, [[wiki/entities/new-york-times\|NYT]] como exceção) e sem serifa (Helvetica, Arial; corpo de texto) dominam a web; serifada grossa, script, blackletter e display só em título, anúncio e botão ([[wiki/concepts/legibilidade-e-leiturabilidade\|legibilidade]]); monoespaçada para código; [[wiki/entities/google-fonts]] espelhado no Figma e filtros do [[wiki/entities/adobe-fonts]] |
| [[wiki/sources/tipografia-negrito-italico-tracking-kerning-maiusculas]] | Aula 05 do módulo de [[wiki/concepts/tipografia]] do [[wiki/entities/frontpush\|FrontPUSH]] (edição "W7", de [[wiki/entities/nasser\|Násser]]): negrito e itálico como [[wiki/concepts/contraste]] ([[wiki/concepts/peso-tipografico]]); [[wiki/concepts/tracking]] aberto em maiúsculas, menus e botões; Inspect do [[wiki/entities/figma]] → `letter-spacing` e `font-weight`; estilo "falso" quando o peso não foi carregado; [[wiki/concepts/kerning]] para marcas (KernType); [[wiki/concepts/texto-em-maiusculas\|maiúsculas]] sobem a hierarquia no mesmo tamanho |
| [[wiki/sources/escolhendo-e-combinando-tipografias-pesquisa-contraste-duas-typefaces]] | Aula que fecha a parte de [[wiki/concepts/tipografia]] da edição "W7" (autoria inferida: [[wiki/entities/nasser\|Násser]]): escolher fonte é pesquisa (mensagem, empresas similares, público, [[wiki/concepts/licenca-de-fontes\|pago ou gratuito]]); placa de pare sem serifa, restaurante italiano serifado; [[wiki/concepts/combinacao-de-fontes\|duas typefaces]] com contraste visível, título temático e corpo sem serifa; Ubuntu + Mukta no site do autor; oito pares do [[wiki/entities/google-fonts]]; pesquisar por [[wiki/concepts/classificacao-tipografica]] |
| [[wiki/sources/alinhamento-e-espacamento-de-texto]] | Aula 4 de [[wiki/concepts/tipografia]] da edição "W7" (autoria de [[wiki/entities/nasser\|Násser]] inferida): [[wiki/concepts/alinhamento-de-texto\|alinhamento]] à esquerda é o coringa (leitura LTR, padrão do CSS, borda fixa no responsivo), centralizado só em títulos e cards curtos, direita rara, justificado nunca (sem hifenização); [[wiki/concepts/espacamento-entre-paragrafos\|parágrafos]] de 4 a 8 linhas com vão do tamanho do line-height, igual no site inteiro; [[wiki/entities/new-york-times]] e G1 como referência |
| [[wiki/sources/botoes-e-links-guiar-jornada-consistencia-anatomia-hover]] | Aula teórica de [[wiki/concepts/botoes-em-interfaces\|botões e links]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): botões guiam a jornada de A a B; exemplos [[wiki/entities/frontpush]] (grade do curso + inscreva-se), [[wiki/entities/apple]] (link branco, texto cinza), [[wiki/entities/sketch]] (See pricing, tente de graça), Framer e Adobe XD; [[wiki/concepts/consistencia-visual\|consistência]] (altura, padding, radius iguais); primário preenchido + secundário vazio; [[wiki/concepts/area-clicavel\|área clicável]] de 44 px (usa 56); label curto; cor de [[wiki/concepts/contraste]]; hover com sombra da cor do botão |
| [[wiki/sources/formas-de-botoes-reto-arredondado-circular-chanfrado-diagonal-hexagonal]] | Aula teórica de [[wiki/concepts/formas-de-botoes|formas de botões]] da edição "W7" (de [[wiki/entities/nasser|Násser]]): retangular (seriedade; Madero e arquitetura como contraste), arredondado (o "coringa"), circular ([[wiki/entities/nubank]], [[wiki/entities/apple]]; aproxima), chanfrado (futurista; jogo do Homem-Aranha), diagonal (movimento; PES, FIFA) e hexagonal (gamificado, crianças); geométrico puro "fica muito longe da pessoa" |
| [[wiki/sources/style-guide-pratica-parte-2-documentacao-para-dev-sombra-gradiente-estados]] | Aula 16 do módulo de Interfaces Web do [[wiki/entities/frontpush]] (de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/style-guide]] como "o mapa que traduz o design para o CSS"; [[wiki/concepts/handoff-design-dev\|o que passar ao dev]] num card: sempre gradiente (220deg, paradas), camadas de `box-shadow` copiadas do Inspect, cor em RGBA e hex, [[wiki/concepts/border-radius]] proporcional ao card (38 px); padding no botão (48 px) em vez de largura; `position` do [[wiki/entities/figma]] descartado (flexbox e grid); três estados: normal, hover, clicável |
| [[wiki/sources/grids-pratica-figma-12-colunas-alinhamento-blocos-equilibrio-menu]] | Primeira aula prática de grids do [[wiki/entities/frontpush\|FrontPUSH]] (de [[wiki/entities/nasser\|Násser]], inferido): Layout Grid do [[wiki/entities/figma]] com 12 colunas tipo Center, 72 + 36 = 1260 como principal (1216, 1416, 1504, 1548 para telas maiores e TV); "sempre pense em blocos [...] tudo é div"; o grid "é um guia"; distribuir horizontal spacing; [[wiki/concepts/equilibrio-visual\|equilíbrio]] do menu por contagem de colunas (1, 4, 4 → 3, 4, 4) |
| [[wiki/sources/botoes-pratica-figma-padding-gradiente-contraste-smooth-shadow]] | Aula prática de [[wiki/concepts/botoes-em-interfaces\|botões]] no [[wiki/entities/figma]] da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): 56 px de altura, padding 64/96 medido à mão ("no CSS é muito fácil"), gradiente da marca, branco ou preto pelo [[wiki/concepts/contraste]], radius 16; [[wiki/concepts/sombra-em-interfaces\|sombra]] com Smooth Shadow (4–6 layers), [[wiki/entities/pegasus-design-system]] e o "curinga" (blur = 2× offset, marca a ≤40%, spread negativo, 80% do elemento) |
| [[wiki/sources/style-guide-documentacao-padronizacao-elementos-visao-do-desenvolvedor]] | Aula teórica de [[wiki/concepts/style-guide]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): documento de design e comportamento para "passar o bastão" ao dev; levels de complexidade (padaria x Dropbox); light e dark, paleta no Sass, [[wiki/concepts/tipografia]] desktop x mobile (48/36/24 no [[wiki/entities/nubank]]), ícones, estados de cards, botões e inputs, animações com links de apoio; evoluir por link no [[wiki/entities/figma]]; CSS da aba inspect; labels `card-hover`, `$orange` ([[wiki/concepts/design-tokens]]) |
| [[wiki/sources/style-guide-pratica-figma-estilos-de-cor-texto-e-efeito]] | Style guide na prática (parte 1): documentação viva por link, referências na Community (Pegasus) e guidelines, color/text/effect styles com nome `Grupo / nome`; "medium = 600" e offset centralizado como tensões |
| [[wiki/sources/acessibilidade-wcag-contraste-textos-invisiveis-kiss-patterns]] | Aula de [[wiki/concepts/acessibilidade]] do módulo de interfaces web do [[wiki/entities/frontpush\|FrontPUSH]] (logo "W7"; de [[wiki/entities/nasser\|Násser]], inferido): nós não somos o usuário; [[wiki/concepts/wcag]] grande demais, só as principais; [[wiki/concepts/contraste]] guia a jornada, notas A/AA/AAA (AA no mínimo, AAA para governo), Contrast Ratio e [[wiki/entities/who-can-use]]; "textos invisíveis" para text-to-speech ([[wiki/concepts/texto-alternativo]]); [[wiki/concepts/kiss]]; patterns, UI Kits e guidelines reduzem a [[wiki/concepts/carga-cognitiva]] |
| [[wiki/sources/wireframes-parte-3-passo-a-passo-fidelidade-escala-de-cinza-segredo]] | Aula teórica de [[wiki/concepts/wireframe\|wireframes]], parte 3, da edição "W7" (de [[wiki/entities/nasser\|Násser]], inferido): requisitos → [[wiki/concepts/page-map]] → referências ([[wiki/entities/ui-movement]]) → papel → wireframe cinza de [[wiki/concepts/fidelidade-de-prototipo\|média fidelidade]] → protótipo final com [[wiki/concepts/style-guide]]; tópicos são "mais palatáveis"; pulou o wireframe cinza no FrontPUSH; o segredo é "fazer mil vezes e ter uma biblioteca na sua mente" |
| [[wiki/sources/usabilidade-facilmente-tres-esferas-boas-praticas-auxilio-emergencial]] | Aula 2 do módulo de interfaces web do [[wiki/entities/frontpush]] (de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/usabilidade]] é alcançar "facilmente" os objetivos e não se nota quando existe; app do auxílio emergencial da [[wiki/entities/caixa-economica-federal]] como contraexemplo ("a mesmíssima experiência" da fila física); três esferas (usuário, dev, gerente; "usa-se em torno de 20%"); padrões do site da [[wiki/entities/apple]] (menu fixo, seções repetidas, ícones), "não reinventar a roda"; jornada sem bifurcação, confirmações visuais e textuais, [[wiki/concepts/teste-de-usabilidade\|testes]], "o menos possível" |
| [[wiki/sources/grids-parte-2-colunas-bootstrap-breakpoints-8-pontos]] | Aula de grids, parte 2 (edição "W7"; de [[wiki/entities/nasser\|Násser]], inferido): [[wiki/concepts/grid-de-colunas\|grid de colunas]] "baseado no Bootstrap" com width, columns, gutter e max-width por dispositivo (12 / 6 / 4 colunas; 72–96 + 24–36; 1200–1440, 620–720, 320–396); 12 pela divisão; [[wiki/concepts/breakpoint\|breakpoints]] 576 / 720 / 960 / 1200 (720 e 960 são containers no Bootstrap); resolução ≠ polegada; [[wiki/concepts/grid-de-8-pontos\|regra dos oito pontos]] de 8 a 288 para tudo |
| [[wiki/sources/grids-pratica-2-material-de-apoio-bootstrap-material-design-flexbox-grid]] | Prática 2 de grids de [[wiki/entities/nasser\|Násser]] (inferido), só links do Notion: Grid System Library (iOS, Android, Bootstrap; calculadora de colunas), grid do [[wiki/entities/twitter-bootstrap\|Bootstrap]] (4.5 x 5), [[wiki/concepts/grid-de-8-pontos]], [[wiki/entities/material-design]] (4/8/12 colunas, grid fluido), Flexbox Grid, [[wiki/concepts/design-responsivo\|responsivo]] x [[wiki/concepts/design-adaptativo\|adaptativo]]; o horizontal que empilha e o formulário que vira botão no mobile ([[wiki/entities/dropbox]], [[wiki/entities/dribbble]]) |
| [[wiki/sources/harmonia-das-cores-monocromatica-complementar-analoga-triadica]] | Aula de [[wiki/concepts/harmonia-de-cores|harmonia das cores]] da edição "W7" (de [[wiki/entities/nasser|Násser]]): monocromática (hierarquia de texto), complementar (contraste, guiar; arara, capas azul e laranja), análoga (gradiente; céu rosa → azul), triádica (Homem-Aranha, Superman); tour pelo [[wiki/entities/adobe-color]], cita o [[wiki/entities/color-hunt]] |
| [[wiki/sources/paleta-de-cores-base-enfoque-monocromatica-analoga-triadica]] | Aula teórica de [[wiki/concepts/paleta-de-cores\|paleta de cores]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): "princípios, não regras"; paleta garante [[wiki/concepts/contraste]], sentimento e [[wiki/concepts/identidade-visual]] (McDonald's); base + enfoque (roxo + verde da [[wiki/entities/rocketseat]]) pela [[wiki/concepts/regra-60-30-10]]; monocromática, análoga e triádica pelo [[wiki/concepts/harmonia-de-cores\|círculo cromático]]; classificar paletas no [[wiki/entities/color-hunt]] |
| [[wiki/sources/aplicando-paleta-de-cores-base-destaque-hierarquia-gradiente-icones]] | Aula prática no [[wiki/entities/figma\|Figma]] (de [[wiki/entities/nasser\|Násser]]) sobre como aplicar a [[wiki/concepts/paleta-de-cores\|paleta]] "base e enfoque" (roxo de base, amarelo de destaque, neutros): amarelo no que importa e branco no resto como [[wiki/concepts/hierarquia-visual\|hierarquia]], escala de cinza na versão monocromática, gradiente linear quando falta [[wiki/concepts/contraste]], 60% da interface em branco e roxo só no hero, ícones em tons pastéis, Move x Scale; paleta reproduzida do [[wiki/entities/quarto-criativo\|Quarto Criativo]] |
| [[wiki/sources/representacao-da-cor-em-codigos-hsb-hexadecimal-rgb]] | Aula prática de cor no [[wiki/entities/figma]] (autoria inferida: [[wiki/entities/nasser|Násser]]): [[wiki/concepts/modelos-de-cor|HSB]] para compor (hue 0–359, saturação = presença da cor, brilho 0 = preto; evitar a cor pura), hex e RGB para o código, modo CSS = RGB + alfa; `#RRGGBB` em [[wiki/concepts/sistema-hexadecimal|base 16]]. A conta da aula dá 144 com F = 16; o certo é 143 |
| [[wiki/sources/icones-pratica-figma-plugins-icones-proprios-cards-constraints]] | Aula prática de [[wiki/concepts/icones-em-interfaces\|ícones]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): plugins da comunidade do [[wiki/entities/figma]] ([[wiki/entities/feather-icons]], Bootstrap Icons, Material Design Icons, Iconify); arquivo do Piqo ([[wiki/entities/iconly]]) com bold, bulk, light, broken, two-tone; ícones próprios para os módulos do site (laranja = UI Design) + Feather, as duas [[wiki/concepts/familia-de-icones\|famílias]]; ícone dentro de círculo ou card para equilibrar; [[wiki/concepts/constraints-no-figma\|constraints]] para não deformar |
| [[wiki/sources/icones-comunicacao-senso-comum-dicas-consistencia]] | Aula teórica de [[wiki/concepts/icones-em-interfaces\|ícones]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): ícones como pistas visuais; senso comum (engrenagem > chave de boca; carta, balão, escudo, carrinho) e a viagem a Viena ([[wiki/concepts/padroes-de-interface\|patterns]]); dicas: clareza com label, legibilidade (simples + [[wiki/concepts/formato-svg\|SVG]]), alinhamento em cards ([[wiki/concepts/centralizacao-optica]]), personalidade linha x preenchido; [[wiki/concepts/familia-de-icones\|uma família]], no máximo duas; [[wiki/entities/feather-icons]], [[wiki/entities/eva-icons]], Basicons gratuitos |
| [[wiki/sources/imagens-e-ilustracoes-vetorizar-icones-figma-pen-tool-bend-tool]] | Vetorizar ícones no [[wiki/entities/figma]] (edição "W7"; de [[wiki/entities/nasser\|Násser]]): o "app telefone" é todo vetor (fundo como união, gradiente verde, sombras); telefone traçado com a [[wiki/concepts/vetorizacao-com-pen-tool\|Pen Tool]] sobre imagem de referência, com o mínimo de pontos e simetria; Bend Tool para arredondar; alças para refinar; export em [[wiki/concepts/formato-svg\|SVG]] |
| [[wiki/sources/imagens-e-ilustracoes-svg-no-figma-undraw-mockup-iphone-codigo]] | Como funciona o [[wiki/concepts/formato-svg\|SVG]] no [[wiki/entities/figma]] (edição "W7"; de [[wiki/entities/nasser\|Násser]]): wireframes isométricos com gradiente e sombra; ilustração do [[wiki/entities/undraw]] com 9KB, toda editável; "o grande pulo do gato": ilustração é um conjunto de formas, mockup de iPhone com opacidade 20% e [[wiki/concepts/operacoes-booleanas-em-formas\|subtração]]; export em SVG (2KB); o código: defs, gradiente linear, filtros de sombra, caminhos manipuláveis por [[wiki/concepts/css]] |
| [[wiki/sources/imagens-e-ilustracoes-pratica-figma-importar-editor-plugins-exportacao]] | Prática de imagens e ilustrações no [[wiki/entities/figma]] (edição "W7"; de [[wiki/entities/nasser\|Násser]]): importar (Place Image, Ctrl Shift K), plugin do [[wiki/entities/unsplash]], editor de imagem nativo, [[wiki/concepts/texto-sobre-imagem\|título branco]] sobre retângulo preto a 20%; plugins Blobs, isométricos, ondas e "skill-depth"; [[wiki/concepts/ilustracao-isometrica\|isometria]] com 45° + altura a 50%; TinyImage Compressor; export pelo frame |
| [[wiki/sources/imagens-e-ilustracoes-ilustracoes-compreensao-consistencia-svg-tinyimage]] | Aula de [[wiki/concepts/ilustracoes-em-interfaces\|ilustrações]] da edição "W7" (de [[wiki/entities/nasser\|Násser]]): ilustração ajuda na compreensão do conteúdo; [[wiki/concepts/consistencia-visual\|consistência]] com fundo cinza e destaque só na cor da marca, o [[wiki/concepts/contraste]] como "ímã" que aponta o motion; uma biblioteca só (não misturar [[wiki/entities/undraw]] com [[wiki/entities/avataaars]]); plugins de isometria e licença; SVG recolorido com o hex da marca; TinyImage no [[wiki/entities/figma]] |
| [[wiki/sources/imagens-e-ilustracoes-introducao-svg-bancos-texto-branco-resolucoes-formatos]] | Abertura de imagens e ilustrações (edição "W7"; de [[wiki/entities/nasser\|Násser]]): [[wiki/concepts/formato-svg\|SVG]] com caminhos manipuláveis por CSS como base do motion; imagem precisa de um porquê (foto genérica "brega"); [[wiki/concepts/banco-de-imagens\|bancos]] ([[wiki/entities/unsplash]], [[wiki/entities/shutterstock]] para branding) e licença; [[wiki/concepts/texto-sobre-imagem\|texto branco]] com capa preta; não esticar; tamanhos por dispositivo via media query; PNG, JPG e SVG (sem WebP) |
| [[wiki/sources/espacamento-e-linhas-pratica-figma-grid-12-colunas-nudge-8pt]] | Prática da aula de espaçamento no [[wiki/entities/figma]] (de [[wiki/entities/nasser\|Násser]]): wireframe desalinhado e refeito no [[wiki/concepts/grid-de-colunas\|grid de 12 colunas]] (72 + gutter 32, centralizado); big nudge de 8pt (Shift + seta) e Alt para medir; [[wiki/concepts/escala-de-espacamento\|escala geométrica]] como hierarquia (16 / 32 / 128); cuidado com o line-height ao medir texto |
| [[wiki/sources/espacamento-e-linhas-espaco-vs-meio-sistema-geometrico-padding]] | Aula de espaçamento e linhas (edição "W7"; de [[wiki/entities/nasser\|Násser]]): espaço curto agrupa, longo separa; espaço vs. meio ([[wiki/concepts/densidade-de-informacao]]: Facebook e G1 densos com cards e linhas); [[wiki/concepts/escala-de-espacamento\|sistema de espaçamento]] linear x geométrico (prefere o geométrico); padding deixa o card limpo |
| [[wiki/sources/elementos-de-composicao-ambiencia-background-branding-empty-screens]] | Aula de [[wiki/entities/nasser\|Násser]] sobre [[wiki/concepts/elementos-de-composicao\|elementos de composição]]: fundo que dá ambiência e acompanha a branding (eclipse do [[wiki/entities/frontpush\|FrontPUSH]], foguete da [[wiki/entities/rocketseat]], formas da [[wiki/entities/playstation\|PSN]], Matrix do [[wiki/entities/codesec]]), sempre em baixo [[wiki/concepts/contraste]] para não roubar o ponto focal; ajuda a compor [[wiki/concepts/empty-state\|empty screens]] (mascote do Telegram) |
| [[wiki/sources/elementos-da-interface-visao-geral-proposito-consistencia-simplicidade]] | Segunda abertura do módulo de elementos da interface (de [[wiki/entities/nasser\|Násser]]): tour dos elementos com Google (espaço e linhas), G1 ([[wiki/concepts/tipografia\|hierarquia textual]]), Facebook em japonês ([[wiki/concepts/icones-em-interfaces\|ícones]]) e [[wiki/entities/stripe]] ([[wiki/concepts/consistencia-visual\|consistência]]); [[wiki/concepts/cor-semantica]]; boa interface = propósito, simplicidade e consistência |
| [[wiki/sources/icones-parte-3-icones-do-frontpush-formas-geometricas-referencias]] | Parte 3 (última) da aula de [[wiki/concepts/icones-em-interfaces|ícones]] de [[wiki/entities/nasser|Násser]]: estudo de caso dos ícones do [[wiki/entities/frontpush]]; grade densa resumida em cards com um ícone por módulo ([[wiki/concepts/carga-cognitiva|redução cognitiva]]); linha, mas maior, mais acima e com o gradiente azul da marca; só [[wiki/concepts/formas-geometricas-e-organicas|formas geométricas]] e traços retos, até nos logos de Instagram, GitHub e Hotmart; heptágono = 7 dias de garantia; asterisco como exceção proposital; referências [[wiki/entities/feather-icons]], [[wiki/entities/eva-icons]], Flaticon, Noun Project; "só o chapéuzinho" |
| [[wiki/sources/icones-parte-2-hierarquia-tamanho-simetria-grid-constraints]] | Parte 2 da aula de [[wiki/concepts/icones-em-interfaces|ícones]] de [[wiki/entities/nasser|Násser]]: preenchido x linha é [[wiki/concepts/hierarquia-visual|hierarquia]] (botões do [[wiki/entities/font-awesome]]; ícone de linha em azul no FrontPUSH); tamanho importa pouco porque o SVG escala (Material 24, ele 56/32); margem, tamanhos pares e [[wiki/concepts/centralizacao-optica|centralização óptica]] (triângulo do play); [[wiki/concepts/grid-de-icones|grid]] com área útil 20×20 travado no Figma; constraints em scale e componente |
| [[wiki/sources/icones-parte-1-conceito-comunicacao-identidade-visual-familias]] | Aula teórica de [[wiki/concepts/icones-em-interfaces|ícones]] de [[wiki/entities/nasser|Násser]]: ícone = símbolo de objeto, ação ou ideia; significado vem do pattern (engrenagem, sininho, hambúrguer, nuvem; o "compartilhar" que a avó não reconhece); simples para reduzir carga cognitiva; [[wiki/entities/material-design]] "simple, modern, friendly"; estilo segue a identidade visual; uma [[wiki/concepts/familia-de-icones]] ([[wiki/entities/feather-icons]] no FrontPUSH, [[wiki/entities/iconly]] no Creator Push) |
| [[wiki/sources/imagens-e-ilustracoes-ilustracoes-mascotes-consistencia-svg]] | Parte 4 (aula de [[wiki/concepts/ilustracoes-em-interfaces|ilustrações]]) de [[wiki/entities/nasser|Násser]]: SVG como formato; designer não é ilustrador; [[wiki/concepts/mascote-de-marca|mascotes]] ([[wiki/entities/duolingo]], Copa, HostGator) dão identidade e ajudam no onboarding; uma família de traço único ([[wiki/entities/humaaans|Humaaans]]), nunca três sites misturados; recolorir com o hex da marca no [[wiki/entities/undraw]]; [[wiki/entities/material-design]] para ponto focal, aspect ratio e [[wiki/concepts/texto-alternativo]] |
| [[wiki/sources/imagens-e-ilustracoes-bom-senso-contraste-padronizacao-blend-modes]] | Parte 3 da aula de [[wiki/concepts/imagens-em-interfaces|imagens]] de [[wiki/entities/nasser|Násser]]: bom senso (a imagem acompanha o que está ao lado; biometria, app em língua desconhecida); [[wiki/entities/who-can-use]] para conferir [[wiki/concepts/contraste]] (notas AA/AAA; ele diz "só avalia a cor", mas pondera tamanho e peso); padronizar resolução e [[wiki/concepts/aspect-ratio]] de todas as imagens para o dev; [[wiki/concepts/blend-modes]] no Figma (color dodge, lighten tiram o fundo preto) nos wallpapers do [[wiki/entities/frontpush|FrontPUSH]] |
| [[wiki/sources/imagens-e-ilustracoes-aspect-ratio-pessoas-ponto-focal-texto]] | Parte 2 da aula de [[wiki/concepts/imagens-em-interfaces\|imagens]] de [[wiki/entities/nasser\|Násser]]: formato adequado como terceira [[wiki/concepts/otimizacao-de-imagens\|otimização]] (ícone em SVG, PNG é "arcaico"; vetorizar logo com Pen Tool); preservar o [[wiki/concepts/aspect-ratio]]; [[wiki/concepts/fotos-de-pessoas-reais\|fotos de pessoas reais]], não fake ([[wiki/entities/santa-monica-studio]]); um [[wiki/concepts/ponto-focal-em-fotografia\|ponto focal]] nos cruzamentos da grade de nove; [[wiki/concepts/texto-sobre-imagem\|texto sobre imagem]] em branco com capa de gradiente |
| [[wiki/sources/formas-exemplos-praticos-radius-consistencia-projetos]] | Parte 2 da aula de formas de [[wiki/entities/nasser\|Násser]]: [[wiki/concepts/border-radius\|radius]] de 8 px no [[wiki/entities/frontpush\|FrontPUSH]] (meio-termo racional/amigável) aplicado com [[wiki/concepts/consistencia-visual\|consistência]] a cards e ícones; [[wiki/entities/spider-man-projeto-nasser\|Spider-Man]] fora da caixa (3–4 px, inclinado, chanfrado); [[wiki/entities/creatorpush\|Creator Push]] mais redondo e próximo; fotografia puxa para o orgânico |
| [[wiki/sources/imagens-e-ilustracoes-formatos-bancos-otimizacao]] | Aula de [[wiki/entities/nasser\|Násser]] ([[wiki/entities/frontpush\|FrontPUSH]]) sobre [[wiki/concepts/imagens-em-interfaces\|imagens]] (parte 1): [[wiki/concepts/banco-de-imagens\|bancos de imagens]] ([[wiki/entities/unsplash]]) e licença; formatos para web (foto → [[wiki/concepts/formato-jpeg\|JPG]], transparência → [[wiki/concepts/formato-png\|PNG]], ícone/ilustração → [[wiki/concepts/formato-svg\|SVG]], [[wiki/concepts/formato-webp\|WebP]]); alta resolução; [[wiki/concepts/otimizacao-de-imagens]] por export multi-escala no Figma e compressão (TinyImage, até 80%); peso é acessibilidade |
| [[wiki/sources/formas-geometricas-organicas-predominancia-harmonia]] | Aula de [[wiki/entities/nasser\|Násser]] ([[wiki/entities/frontpush\|FrontPUSH]]) sobre formas: [[wiki/concepts/formas-geometricas-e-organicas\|geométricas]] passam precisão, exatidão e racionalidade (fintech, arquitetura), orgânicas passam impressão, emoção e realidade (bebês, comida); arredondar dá segurança (Pampers, Lego); o segredo é a predominância e a [[wiki/concepts/harmonia-visual\|harmonia]] com [[wiki/concepts/tipografia]] e cor; frase de [[wiki/entities/victor-berriel]] |
| [[wiki/sources/formas-geometricas-organicas-exemplos-dropbox-madero-coco-bambu-nubank]] | Versão "W7" da aula de formas de [[wiki/entities/nasser\|Násser]]: [[wiki/concepts/formas-geometricas-e-organicas\|geométricas]] x orgânicas, o segredo é a predominância e "o que você está querendo comunicar?"; [[wiki/entities/dropbox]] reto e azul com prova de clientes, Madero e Coco Bambu orgânicos pela comida com [[wiki/concepts/tipografia]] como contraste, arquitetura regular com serifa, [[wiki/entities/nubank]] com bordas arredondadas e [[wiki/concepts/fotos-de-pessoas-reais\|fotos de pessoas]], C6 Bank regular |
| [[wiki/sources/espaco-em-branco-whitespace-micro-macro-grid-8-pontos]] | Aula de [[wiki/entities/nasser\|Násser]] ([[wiki/entities/frontpush\|FrontPUSH]]) sobre [[wiki/concepts/espaco-em-branco\|whitespace]], parte 1: macro espaço ao redor dá foco (home do Google), micro espaço entre agrupa ou separa (menu em [[wiki/concepts/wireframe]], busca do Google sem bordas de card); [[wiki/concepts/grid-de-8-pontos]] como escala de consistência |
| [[wiki/sources/elementos-da-interface-introducao-ui-design]] | Abertura do módulo de elementos da interface de [[wiki/entities/nasser\|Násser]] ([[wiki/entities/frontpush\|FrontPUSH]]): design de interface é antecipar o que o usuário vai precisar fazer; fatores ([[wiki/concepts/objetivo-da-interface\|objetivo]], [[wiki/concepts/contexto-do-usuario\|usuário, comportamento, cultura]]; app para idosos com tipo ≥ 18 px) e seis melhores práticas, incluindo [[wiki/concepts/feedback-do-sistema]]; roteiro dos [[wiki/concepts/elementos-da-interface]] |
| [[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]] | Aula de [[wiki/entities/nasser\|Násser]] ([[wiki/entities/frontpush\|FrontPUSH]]) sobre princípios do design: [[wiki/concepts/eixo-visual\|eixo]] (alinhamento, reforço, movimento, continuidade), [[wiki/concepts/simetria-visual\|simetria]] (fim) vs. assimetria (feed infinito), [[wiki/concepts/consistencia-visual\|consistência]] (uma família de ícones, uma paleta), [[wiki/concepts/contraste]] e [[wiki/concepts/simplicidade-visual\|simplicidade]] com [[wiki/concepts/espaco-em-branco\|espaço em branco]] (Google vs. ERP lotado) |
| [[wiki/sources/patterns-o-que-faz-uma-boa-ui-padroes]] | Aula de patterns do módulo de UI Design do [[wiki/entities/frontpush\|FrontPUSH]] (autoria de [[wiki/entities/nasser\|Násser]] inferida): boa UI se define pelo negativo e pelo [[wiki/concepts/objetivo-da-interface\|objetivo da interface]]; [[wiki/concepts/contraste]] escasso isola o CTA; o cérebro trabalha com padrões, então não fugir deles ([[wiki/concepts/padroes-de-interface]], [[wiki/concepts/lei-de-jakob]]); lupinha sozinha é equívoco em e-commerce |
| [[wiki/sources/ui-patterns-com-biblioteca-de-padroes]] | Índice do [[wiki/entities/ui-patterns-com\|UI-Patterns.com]] (traduzido): padrões de UI (entrada, onboarding, navegação, dados, social) e [[wiki/concepts/design-persuasivo\|persuasivos]] (cognição, jogo, percepção, feedback, social); padrões como linguagem comum entre designers |
| [[wiki/sources/como-aprender-ui]] | Aula 2 do módulo de UI Design ([[wiki/entities/nasser\|Násser]]): contra o bloqueio criativo, escolher ferramenta ([[wiki/entities/figma\|Figma]]), copiar interfaces e depois entender [[wiki/concepts/porque-das-decisoes-de-design\|o porquê]], [[wiki/concepts/mood-board]] antes de criar, [[wiki/concepts/redesign-como-exercicio\|redesign]] justificado de startups e não de big techs; "criatividade se constrói" |
| [[wiki/sources/o-que-e-ux-ui-design]] | Aula 1 de um módulo de UI Design, autor não identificado: [[wiki/concepts/ui-design\|UI]] é a interface com qualquer dispositivo (tipografia, ícones, espaçamento, cor, formas, consistência, contraste, hierarquia); [[wiki/concepts/ux-design\|UX]] em duas óticas (termo amplo e profissão que sustenta a tríade usuário, empresa e produto); acertos de UI se empilham em "UX dentro do UI" |
| [[wiki/sources/configurando-ambiente-vue-node-npm-vue-cli]] | Aula de curso, autor não identificado: Node, npm e Vue CLI como pré-requisitos do [[wiki/entities/vue\|Vue]], com instalação via apt, site e Homebrew e [[wiki/concepts/instalacao-global-vs-local\|`-g` global]]. Desatualizada: o Vue CLI está em manutenção e o guia oficial usa `npm create vue@latest` ([[wiki/concepts/scaffolding-de-projeto\|create-vue]]) |
| [[wiki/sources/cpu-profiling-nodejs-inspector-autocannon-erick-wendel]] | Vídeo de [[wiki/entities/erick-wendel]]: [[wiki/concepts/cpu-profiling\|CPU profiling]] com `node:inspector/promises` durante [[wiki/concepts/teste-de-carga\|teste de carga]] com autocannon; remover um `cloneDeep` do [[wiki/entities/lodash\|Lodash]] leva a rota de 2000 para 11.000 requisições; ressalvas sobre mutação, SIGINT e ruído entre rodadas |
| [[wiki/sources/fluxo-completo-feature-com-ia-design-doc-worktrees-valdemar-neto]] | Vídeo de [[wiki/entities/valdemar-neto\|Valdemar Neto]]: integração com o Stripe no [[wiki/entities/cursor\|Cursor]], de [[wiki/concepts/design-doc\|design doc]] a tasks, plano em contexto novo, execução com modelo mais barato e [[wiki/concepts/worktree-paralelismo\|worktrees]] na espera; conferido na documentação, com tensões apontadas |
| [[wiki/sources/dynamic-workflows-langgraph-engenharia-reversa-ronald-hulk]] | Vídeo de [[wiki/entities/ronald-hulk]]: reimplementa em [[wiki/concepts/langgraph\|LangGraph]] os [[wiki/concepts/dynamic-workflow\|Dynamic Workflows]] do Claude Code, com esqueleto fixo e workflow spec gerada por execução; dois de seis [[wiki/concepts/padroes-de-workflow-dinamico\|padrões]] completos; conferido na documentação, com erros apontados |
| [[wiki/sources/lazy-load-eager-load-economia-dados-react-trpc]] | Vídeo de [[wiki/entities/tulio-faria]]: lazy vs. eager em relações 1:N, demonstração em React e tRPC (busca em componente montado só ao expandir), listagem enxuta e banco serverless no plano gratuito |
| [[wiki/sources/claude-code-tudo-que-precisa-saber-harness-comandos-contexto]] | Aula em vídeo sobre o [[wiki/entities/claude-code\|Claude Code]] como [[wiki/concepts/harness\|harness]]: loop agêntico, janela de contexto, seis [[wiki/concepts/modos-de-permissao-claude-code\|modos de permissão]], comandos, modelos e esforço, CLAUDE.md, rules, skills, MCP, worktrees e headless; conferida na documentação oficial, com erros apontados |
| [[wiki/sources/polling-sse-websocket-comunicacao-em-tempo-real]] | Vídeo introdutório: polling (cursor por timestamp), [[wiki/concepts/server-sent-events\|SSE]] (mão única, reconexão, ChatGPT) e WebSocket (handshake + full-duplex); regra "só vá pro WebSocket se os outros dois não funcionarem" |
| [[wiki/sources/agile-a-verdade-por-tras-do-metodo-akita]] | Post de [[wiki/entities/fabio-akita]] (2014): nenhuma prática ágil salva equipe ruim; elas [[wiki/concepts/agil-como-exposicao-de-problemas\|expõem problemas e reduzem risco]], e consertar uma equipe depressa exigiria trocar pessoas |
| [[wiki/sources/por-que-cpus-nao-evoluem-como-antes-power-wall-gpus]] | Vídeo, autor não identificado: [[wiki/concepts/power-wall\|power wall]] travou a frequência da CPU, e o ganho migrou para [[wiki/concepts/multicore]], [[wiki/concepts/microarquitetura]] e [[wiki/concepts/gpu\|GPUs]]. Tese confere; data, frequências e stack na GPU têm erros |
| [[wiki/sources/onde-foi-parar-programacao-orientada-a-objetos-bernardo-lobato]] | [[wiki/entities/bernardo-lobato]]: história do software e tese de que a [[wiki/concepts/programacao-orientada-a-objetos]] **desceu um degrau**, de forma obrigatória de organizar o sistema a ferramenta dentro do serviço. Origem (Simula, Alan Kay) confere com fontes primárias; a perda de relevância se apoia em anedotas |
| [[wiki/sources/cinco-design-patterns-strategy-observer-adapter-state-machine-retry-circuit-breaker]] | Vídeo, autor não identificado: Strategy, Observer, Adapter, máquina de estados e retry com circuit breaker; destaque para [[wiki/concepts/strategy-com-adapter]]. Aplica retry a pagamentos sem citar idempotência |
| [[wiki/sources/como-evitar-overengineering-kiss-yagni-decisoes-embasadas-abordagem-evolutiva]] | Trecho de live, autor não identificado: cinco defesas contra [[wiki/concepts/over-engineering]] — KISS, YAGNI com requisitos, razão em vez de empolgação, números de testes e PoCs, abordagem evolutiva. Começar simples não é o erro; manter mal é. Só experiência declarada, sem caso nem dado medido |
| [[wiki/sources/utilizar-ou-nao-kubernetes-fluxo-de-decisao-cloud]] | [[wiki/entities/fabricio-veronez|Fabrício]]: [[wiki/concepts/kubernetes]] é opcional, [[wiki/concepts/conteinerizacao|contêineres]] quase não são; percorre o fluxograma de compute do Azure até o Container Apps, de-para com AWS/Google, lock-in e quatro critérios de adoção. Datado: Spring Apps em aposentadoria, App Runner fechado a novos clientes |
| [[wiki/sources/historia-do-computador-da-antikythera-ao-computador-quantico]] | [[wiki/entities/link-nacional\|Link Nacional]]: [[wiki/concepts/historia-da-computacao\|linha do tempo]] de Antikythera a Babbage/Ada, Z1, Mark I, [[wiki/entities/eniac\|ENIAC]]; [[wiki/concepts/geracoes-de-computadores\|gerações]]; Altair e Apple I; armazenamento do [[wiki/concepts/cartao-perfurado\|cartão]] à nuvem; Brasil ([[wiki/entities/patinho-feio\|Patinho Feio]], Cobra); [[wiki/concepts/computacao-quantica\|quântico]]. Vários erros de divulgação corrigidos |
| [[wiki/sources/spec2cobolrot-envelhecer-cobol-com-ia-complexidade-vs-entropia-historica]] | Paper [[wiki/entities/spec2cobolrot\|Spec2COBOLRot]] (AISM/ASE 2026, Munique): agente gera COBOL de especificações e outro o envelhece com 26 padrões legados até as métricas baterem com programas reais (até 25 mil linhas) — [[wiki/concepts/corpus-sintetico-de-codigo-legado\|corpus sintético]]; ainda "sintético demais". Lição: [[wiki/concepts/entropia-historica-vs-complexidade-estrutural\|complexidade estrutural ≠ entropia histórica]]; modernizar não é traduzir |
| [[wiki/sources/no-robots-in-the-gym-ia-tarefas-de-academia-ler-e-escrever]] | Reação (autoria inferida: [[wiki/entities/augusto-galego\|Galego]]) ao "No Robots in the Gym" de [[wiki/entities/daniel-miessler\|Miessler]]: [[wiki/concepts/tarefa-de-academia-vs-trabalho\|academia vs. trabalho]] no uso de IA; discorda do "IA faz + quiz depois" (= ler o resumo); [[wiki/concepts/vibe-leitura\|vibe ler]] = vibe codar; estudos Microsoft e PNAS; antídotos: livros com [[wiki/concepts/efeito-lindy\|efeito Lindy]] e escrever (Paul Graham) |
| [[wiki/sources/tendencia-vale-do-silicio-programador-generalista-vs-especialista]] | Vídeo curto em Palo Alto (autoria inferida: [[wiki/entities/pedro-nauke\|Pedro Nauke]]): empresas do Vale querem [[wiki/concepts/programador-generalista\|generalistas]] porque [[wiki/concepts/codigo-como-commodity\|código virou commodity]]; fim do squad multidisciplinar e dos rituais ágeis; app pessoal em 6 h num voo com Opus 5.5; menos vagas. Contradiz [[wiki/concepts/especialista-leva-vantagem-com-ia\|especialista leva vantagem]] — ver [[wiki/questions/generalista-ou-especialista-na-era-da-ia\|questão]] |
| [[wiki/sources/upload-download-arquivos-gigantes-presigned-url-multipart-tier-s]] | Vídeo 5 da série Tier S de [[wiki/entities/pedro-camaforte\|Pedro Camaforte]]: o servidor nunca encosta no arquivo — banco → disco local → volume compartilhado → [[wiki/concepts/object-storage\|object storage]]; [[wiki/concepts/presigned-url\|presigned URL]] (PUT < 100 MB) vs. [[wiki/concepts/multipart-upload\|multipart]] (uploadId, ETags, retomada, cron, até 50 TB); download privado + CDN e [[wiki/concepts/custo-de-egress\|egress]] ("90%" é erro: ~5,6%); [[wiki/concepts/bucket-de-quarentena\|bucket de quarentena]] |
| [[wiki/sources/anthropic-code-review-por-agentes-sete-camadas]] | Como a [[wiki/entities/anthropic|Anthropic]] revisa ~30 mil mudanças/dia com agentes: [[wiki/concepts/revisao-em-camadas-queijo-suico|sete camadas]] (contexto limpo, CI, [[wiki/concepts/consenso-multiagente-em-code-review|consenso multiagente]], [[wiki/concepts/classificador-de-risco-de-revisao-humana|humanos por risco]], flag + release gradual); [[wiki/concepts/review-md|REVIEW.md]], [[wiki/concepts/eval-de-revisor-a-partir-de-incidentes|incidentes viram evals]], teto de rodadas; limites dos papers |
| [[wiki/sources/introducao-ao-terraform-iac-devops]] | [[wiki/entities/terraform|Terraform]] para iniciantes: [[wiki/concepts/infraestrutura-como-codigo|IaC]] [[wiki/concepts/infraestrutura-declarativa|declarativa]] (automação, versionamento, multi-provedor); pilares [[wiki/concepts/hcl|HCL]], [[wiki/concepts/terraform-provider|providers]] e [[wiki/concepts/terraform-state|state]]; fluxo [[wiki/concepts/terraform-workflow|init/plan/apply]]; laboratório criando uma [[wiki/concepts/ec2|EC2]] (erro de [[wiki/concepts/ami|AMI]] proposital) |
| [[wiki/sources/gemini-embedding-2-embedding-multimodal-google]] | [[wiki/entities/gemini-embedding-2|Gemini Embedding 2]] (Google): [[wiki/concepts/embedding-multimodal|embedding multimodal]] (texto, imagem, vídeo, áudio, documento num só espaço, até 3072 dims) — limites por chamada exigem [[wiki/concepts/chunking|chunking]]; intuição ([[wiki/concepts/aritmetica-de-vetores-semanticos|rei−homem+mulher]]); quando CNN leve basta ([[wiki/concepts/busca-visual-por-similaridade|busca visual]]); custo e privacidade |
| [[wiki/sources/por-que-c-e-alto-nivel-abstracao-portabilidade-hardware]] | Discussão de Discord (Recursive vs. anônimo) comentada: por que [[wiki/concepts/linguagem-c\|C]] é alto nível — baixo nível é 1:1 com a [[wiki/concepts/isa-instruction-set-architecture\|ISA]] (assembly), alto nível é abstração sobre o hardware que dá [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas\|portabilidade]]; assembly ainda necessário (troca de contexto, registradores fora de memória); história BCPL → B → C, [[wiki/concepts/retrocompatibilidade-x86\|retrocompatibilidade do x86]], [[wiki/concepts/comportamento-indefinido\|UB]] e [[wiki/concepts/dependencia-de-caminho-em-tecnologia\|dependência de caminho]] |
| [[wiki/sources/como-sair-do-ciclo-de-bugs-e-retrabalho-andre-casciotti]] | [[wiki/entities/andre-casciotti|André Casciotti]]: sair do [[wiki/concepts/ciclo-de-bugs-e-retrabalho|ciclo de bugs e retrabalho]] (pressão→pressa→correção sem prova) com [[wiki/concepts/tres-passos-para-lidar-com-bug|3 passos]]: [[wiki/concepts/causa-raiz|causa raiz]], [[wiki/concepts/evidenciar-o-problema|evidenciar]], [[wiki/concepts/provar-que-corrigiu|provar que corrigiu]] (+ [[wiki/concepts/analise-de-impacto-da-correcao|impacto]], [[wiki/concepts/armadilha-da-certeza-do-dev-experiente|certeza do experiente]]); debug não é prova |
| [[wiki/sources/5-modelos-economicos-para-vender-servicos-de-ia-ronald-hulk]] | [[wiki/entities/ronald-hulk|Ronald Hulk]]: serviço de IA vende [[wiki/concepts/transformacao-como-produto-de-servico-de-ia|transformação]], não modelo; cinco modelos de cobrança — [[wiki/concepts/venda-por-projeto-de-ia|projeto]] (ou preço menor + % do produto), [[wiki/concepts/sustentacao-de-software-como-receita-recorrente|constrói + sustentação]], [[wiki/concepts/operacao-como-servico-de-ia|operação]] ([[wiki/concepts/ia-vertical|IA vertical]] + [[wiki/concepts/forward-deployed-engineer|FDE]]), [[wiki/concepts/white-label-licenca-de-ia|white label]], [[wiki/concepts/cobranca-por-resultado-em-servicos-de-ia|resultado]] (risco dividido, exige métrica). Valores são exemplos; sem dados de mercado |
| [[wiki/sources/historia-do-front-end-akita-ep4]] | [[wiki/entities/fabio-akita|Akita]] (ep. 4 do world map): história do front end como método de estudo — CGI → CSS → guerra dos navegadores → Rails/AJAX/Gmail → fim dos plugins → transpiladores/pipelines → SPAs e híbridos |
| [[wiki/sources/10-conceitos-fundamentais-ia-moderna-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]]: mapa mental da IA moderna — [[wiki/concepts/inteligencia-artificial|IA]] → [[wiki/concepts/sistema-especialista|sistemas especialistas]] → [[wiki/concepts/machine-learning|ML]] → [[wiki/concepts/rede-neural-artificial|redes neurais]] → [[wiki/concepts/deep-learning|deep learning]] → [[wiki/concepts/ia-generativa|IA generativa]] → [[wiki/concepts/transformer-architecture|Transformers]] → [[wiki/concepts/tokenizacao|tokens]] → [[wiki/concepts/llm-large-language-model|LLM]] (probabilístico) → [[wiki/concepts/agente-ia|agentes]]; cada conceito resolve a limitação do anterior; fundamento vs. hype |
| [[wiki/sources/url-vs-uri-diferenca-urn-identificacao-localizacao]] | Vídeo EN (traduzido): [[wiki/concepts/uri]] identifica um recurso; [[wiki/concepts/url]] identifica e localiza (onde/como); [[wiki/concepts/urn]] identifica por nome persistente (ISBN). Toda URL é URI, não o inverso; em APIs o termo é intercambiável; URI pode ser [[wiki/concepts/referencia-relativa-de-uri|relativa]] |
| [[wiki/sources/como-acabar-com-inseguranca-ao-entregar-codigo-andre-casciotti]] | [[wiki/entities/andre-casciotti|André Casciotti]]: insegurança ao entregar vem de falta de clareza — 3 dicas: descobrir [[wiki/concepts/o-certo-e-um-combinado|o certo (um combinado formalizado)]], hábito de testar com [[wiki/concepts/plano-de-testes-escrito|roteiro escrito]], [[wiki/concepts/escolhas-conscientes-sob-pressao|escolhas conscientes sob pressão]] (contexto, aceitar, reportar risco, melhorar na próxima); "funcionar" = [[wiki/concepts/funcionar-e-resolver-problema|resolver o problema do usuário]] |
| [[wiki/sources/o-que-e-um-algoritmo-propriedades-pseudocodigo-sistemas-de-recomendacao]] | Vídeo PT-BR introdutório: [[wiki/concepts/algoritmo]] = receita passo a passo com 4 propriedades (entrada, clareza/precisão, finitude, saída); [[wiki/concepts/pseudocodigo]]/fluxograma antes do código (caixa eletrônico); "algoritmo do TikTok" = [[wiki/concepts/sistema-de-recomendacao]] (centenas de modelos → score de relevância). Omite efetividade (Knuth) e complexidade |
| [[wiki/sources/google-nao-esta-perdendo-corrida-ia-memory-caching-gemini-live]] | Vídeo PT-BR: Google não está perdendo — ganha em negócio ([[wiki/entities/google-cloud-platform|GCP]] +82%, [[wiki/concepts/tensor-processing-unit|TPU]]) e eficiência ([[wiki/concepts/memory-caching-rnn|Memory Caching]] em [[wiki/concepts/recurrent-neural-network|RNNs]]); [[wiki/entities/gemini-live|Gemini 3.8 Live]] >3× mais barato que GPT Live 1 |
| [[wiki/sources/dotenv-arquivo-env-boas-praticas-secret-manager]] | O `.env`: [[wiki/concepts/dotenv]] separa config do código (12-factor); o que vai e o que não vai ([[wiki/concepts/configuracao-vs-regra-de-negocio]]); [[wiki/concepts/secret-manager]] em produção; segurança em camadas; nenhuma senha no código |
| [[wiki/sources/sharding-milhoes-de-escritas-partition-key-consistent-hashing-pedro-camaforte]] | Pedro Camaforte: sharding de ponta a ponta — Postgres ~10k/50k escritas/s, [[wiki/concepts/partition-key]], range vs directory vs hash, consistent hashing + virtual nodes, hot spots, cross-shard (cache/desnormalização), Saga vs 2PC e "faça conta" antes de shardear |
| [[wiki/sources/load-balancer-como-funciona-algoritmos-health-check-nginx-haproxy]] | Vídeo curto: pico viral derruba servidor único; [[wiki/concepts/load-balancer|LB]] com Round Robin/Weighted/Least Connections/IP Hash, L7 como proxy reverso, [[wiki/concepts/health-check|health check]], Nginx/HAProxy/ALB e erros comuns |
| [[wiki/sources/tipos-de-ssd-sata-ahci-m2-pci-express-nvme-explicados | Tipos de SSD: velocidade = formato ([[wiki/concepts/m2-formato-fisico|M.2]]) × barramento ([[wiki/concepts/ssd-sata|SATA ~550 MB/s]] vs. [[wiki/concepts/pci-express|PCIe]] 3.0/4.0/5.0 ≈ 3.5/7.5/14 GB/s) × protocolo ([[wiki/concepts/ahci|AHCI]] 1×32 vs. [[wiki/concepts/nvme|NVMe]] 64k×64k); M.2 ≠ NVMe; patrocínio [[wiki/entities/alura|Alura]] |
| [[wiki/sources/jev-typesafe-ai-system-one-model-decisoes-tipadas-codigo-fonte-tv]] | [[wiki/entities/codigo-fonte-tv|Código Fonte TV]]: [[wiki/entities/jev]] ([[wiki/entities/typesafe-ai]]), primeiro [[wiki/concepts/system-one-model]]: estado + [[wiki/concepts/perguntas-tipadas-choice-score-noul|perguntas tipadas]] → decisões com confiança ([[wiki/concepts/rlcd]]); [[wiki/concepts/jev-para-ramificar-llm-para-ler|Jev para ramificar, LLM para ler]] |
| [[wiki/sources/por-que-programadores-tem-os-melhores-prompts-ia-amplia-distancia-balta]] | [[wiki/entities/balta|Balta]]: IA não dá poder, só ajuda quem sabe o que quer; quatro pontos de contexto (tamanho do prompt, clareza, ambiguidade, especialista) e tese de que a IA [[wiki/concepts/especialista-leva-vantagem-com-ia|ampliou a distância]]; [[wiki/concepts/fundamentos-e-teoria-na-era-da-ia|fundamentos e teoria]] como o que sobra |
| [[wiki/sources/desafio-sistema-notificacao-system-design-reprova-senior-ana]] | Ana: sistema de notificação reprova seniores por hábito — [[wiki/concepts/api-e-consequencia-nao-ponto-de-partida|API primeiro]], ignorar custo, sem entidades; resposta: [[wiki/concepts/filas-separadas-por-prioridade|3 tópicos por prioridade]], [[wiki/concepts/channel-router-custo-fallback|channel router]], [[wiki/concepts/confirmacao-de-entrega-nao-confiavel|reconciliação]] |
| [[wiki/sources/erros-dev-brasileiro-aplicar-vaga-gringa-augusto-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]]: sete erros de devs brasileiros ao aplicar para a gringa — [[wiki/concepts/ingles-tecnico-suficiente-vs-perfeito|inglês técnico suficiente]], [[wiki/concepts/storytelling-em-entrevista|storytelling]], LeetCode/System Design (building blocks antes de praticar), [[wiki/concepts/explicar-o-porque-das-decisoes|explicar o porquê]], [[wiki/concepts/pensar-em-voz-alta-na-entrevista|pensar em voz alta]] e [[wiki/concepts/pesquisar-a-empresa-antes-da-entrevista|pesquisar a empresa]] (15 min); tese: [[wiki/concepts/vaga-internacional-sem-mistica|sem mística]], processo parecido com o do Brasil |
| [[wiki/sources/introducao-mapeando-vagas]] | [[wiki/entities/augusto-galego|Augusto Galego]] (inferido): abertura do módulo Mapeando Vagas — buscadores, outsourcing e Big Techs; requisitos, board de candidaturas e faixas salariais |
| [[wiki/sources/mapear-requisitos-de-multiplas-vagas-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]] (inferido, módulo Mapeando Vagas): [[wiki/concepts/mapeamento-de-requisitos-de-vagas|tabela de requisitos]] com categoria, prioridade, contagem e proficiência; vagas de [[wiki/entities/nubank]], Brex e [[wiki/entities/itau]]; 10 a 15 vagas viram currículo, estudo e projeto |
| [[wiki/sources/networking-com-criacao-de-conteudo-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]] (inferido): [[wiki/concepts/criacao-de-conteudo-tecnico|criar conteúdo]] não é pré-requisito; motivos são aprender e interagir; ganho inicial é [[wiki/concepts/networking-de-carreira|network]] e visibilidade; post na íntegra, link nos comentários |
| [[wiki/sources/acompanhando-as-applications-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]] (inferido, módulo Mapeando Vagas): aplicar em volume × núcleo de 20 a 30 empresas; [[wiki/concepts/acompanhamento-de-candidaturas|board]] com LinkedIn, e-mail, Applied, entrevistas; 2 ou 3 contatos por empresa; follow-up após duas semanas |
| [[wiki/sources/aula-bonus-artigo-salarios-invisiveis-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]] (inferido, aula bônus): lê o [[wiki/concepts/modelo-trimodal-compensacao|modelo trimodal]] de [[wiki/entities/gergely-orosz]] e o traduz para o Brasil (agência local ~R$ 6 mil × Banrisul ~R$ 12 mil × Nubank/Brex R$ 30 mil+); L6 do Google com TC de R$ 1,1 mi; diz 5x contra os 2-4x do artigo |
| [[wiki/sources/quais-paises-podem-fazer-sentido-vagas-internacionais-galego]] | [[wiki/entities/augusto-galego|Augusto Galego]] (módulo Mapeando Vagas): [[wiki/concepts/criterios-para-escolher-pais-de-vaga|país por salário, língua e facilidade]]; EUA primeiro para remoto do Brasil; [[wiki/concepts/remoto-com-restricao-de-residencia|"Remote" ≠ global]]; Irlanda/Londres com [[wiki/concepts/visa-sponsorship|visa sponsor]]; Portugal e Bálticos como [[wiki/concepts/porta-de-entrada-na-uniao-europeia|porta de entrada na UE]]; [[wiki/concepts/arbitragem-geografica-de-salario|arbitragem geográfica]] |
| [[wiki/sources/engenharia-de-contexto-write-select-compress-isolate-felipe-fagundes]] | [[wiki/entities/felipe-fagundes|Felipe Fagundes]]: agente SRE de 8.339 para 2.426 tokens (~−71%) com [[wiki/concepts/write-select-compress-isolate|Write, Select, Compress, Isolate]]; [[wiki/concepts/inspecao-de-contexto-antes-de-otimizar|medir antes]] e reduzir a [[wiki/concepts/superficie-probabilistica-do-agente|superfície probabilística]] |
| [[wiki/sources/como-trabalhar-com-projeto-caotico-sem-surtar-andre-casciotti]] | [[wiki/entities/andre-casciotti|André Casciotti]]: estresse como [[wiki/concepts/risco-ocupacional-do-dev|risco ocupacional]] (criar software é fácil, manter cai nos devs) e três mantras — [[wiki/concepts/foco-no-que-esta-ao-seu-alcance|foco no que está ao seu alcance]] (+ [[wiki/concepts/reclamar-menos-e-fazer-mais|reclamar menos]]), [[wiki/concepts/melhor-possivel-com-o-tempo-disponivel|melhor possível no tempo que tem]] (+ [[wiki/concepts/priorizacao-pelo-negocio|priorização pelo negócio]]) e [[wiki/concepts/complexidade-e-organizacao|complexidade e organização]] ([[wiki/concepts/poder-da-barra-de-progresso-e-do-check|barra de progresso e check]]) |
| [[wiki/sources/o-que-faz-um-engenheiro-de-ia-ser-bom-ronald-hulk]] | [[wiki/entities/ronald-hulk|Ronald Hulk]]: empresa não contratou engenheiro de IA (take-homes feitos com IA sem acabamento; ninguém com [[wiki/concepts/conhecimento-vertical-do-problema|conhecimento vertical]]) e treinou o time interno; tese do [[wiki/concepts/fim-da-era-do-parecer|fim da era do parecer]], [[wiki/concepts/ciclo-construir-e-aprender-em-ia|ciclo construir-e-aprender]] e [[wiki/concepts/competencias-do-engenheiro-de-ia|seis competências]] |
| [[wiki/sources/decisoes-de-arquitetura-tradeoffs-e-contexto-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]]: monolito com ~20.000 acessos/dia e lentidão — "não dá para saber", **falta contexto**; [[wiki/concepts/diagnostico-antes-de-reestruturar|diagnosticar antes de reestruturar]] (índice, fila, acoplamento ou componente isolado); [[wiki/concepts/mito-da-padronizacao-de-arquitetura|mito da padronização]]; [[wiki/concepts/contexto-na-decisao-arquitetural|"depende" = início da investigação]]; [[wiki/concepts/tradeoff-arquitetural|trade-off]] como tese; [[wiki/concepts/escolher-os-problemas-que-voce-quer-ter|escolha os problemas que você quer ter]] |
| [[wiki/sources/novos-cargos-ia-e-hunting-de-vagas-fora-do-linkedin]] | Ana: cargos pós-IA ([[wiki/concepts/forward-deployed-engineer|FDE]], [[wiki/concepts/ai-engineer|AI]]/[[wiki/concepts/agent-engineer|Agent Engineer]], [[wiki/concepts/design-engineer|Design Engineer]]) e hunting de vagas direto nos [[wiki/concepts/applicant-tracking-system|ATS]] (Ashby/Greenhouse/Lever) em vez do LinkedIn; conflito de dados de FDE |
| [[wiki/sources/introducao-arquitetura-de-software-conceitos-decisoes-kiper-academy]] | [[wiki/entities/kiper-academy|Kiper Academy]]: introdução à [[wiki/concepts/arquitetura-de-software]] — papel (dividir, comunicar, restrições, qualidades, dados), limite de "aplicação", dimensões estrutural vs design e 5 perguntas-guia: stateless, síncrono/assíncrono, acoplamento, idempotência, cache |
| [[wiki/sources/rate-limit-arquitetura-onde-aplicar-estado-compartilhado-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]]: [[wiki/concepts/rate-limiting]] como decisão de arquitetura — origem em redes de pacotes (token/leaky bucket), 429 (RFC 6585), três camadas (aplicação, gateway/LB, borda), estado compartilhado (3 × 100 = 300) e SPOF do limiter; algoritmos de janela ficam para a parte 2 |
| [[wiki/sources/rate-limit-estrategias-fixed-sliding-token-leaky-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]], parte 2 de rate limit: fixed window (cota simples, burst na fronteira), sliding window (últimos 60 s, mais estado), token bucket (taxa média + pico; caso real com pesos 1 vs. ~1000 e 429 pedagógico) e leaky bucket (saída previsível, legado/jobs); client rate limit contra APIs de parceiros; "sem bala de prata"; parte 3 (produção) é proposta |
| [[wiki/sources/migrations-flyway-spring-boot-versionamento-de-banco]] | Migrations com [[wiki/entities/flyway]] + Spring Boot: scripts `V<n>__*.sql` versionados, histórico em [[wiki/concepts/flyway-schema-history]], migration aplicada não se edita (checksum) e Hibernate só valida; demo com tabela `cliente` + coluna `cpf` no PostgreSQL |
| [[wiki/sources/senioridade-nao-e-so-tecnica-especializacao-negocio-dados-confianca-em-crise]] | Carreira além de júnior→sênior: 'sênior em quê?' — baixo nível (Linus), especialista de negócio, dados (cientista vs. engenheiro), regulação em bancos e confiança do time em crise |
| [[wiki/sources/rag-spring-ai-microagente-recomendacao-michele-brito]] | [[wiki/entities/michele-brito|Michele Brito]]: RAG em três etapas ([[wiki/concepts/rag-tres-etapas]]) implementado com [[wiki/entities/spring-ai]] num [[wiki/concepts/microagente]] de recomendação de tours: [[wiki/concepts/indexacao-vetorial]] em [[wiki/entities/pgvector]], busca com [[wiki/concepts/recuperacao-com-filtro-de-metadados|filtro de metadados]], [[wiki/concepts/prompt-aumentado-rag]] e LLM via ChatClient. Demo com 21 tours; sem avaliação nem validação da saída |
| [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] | [[wiki/entities/augusto-galego\|Augusto Galego]]: estado global (cache in-process, variável de módulo, config) quebra o [[wiki/concepts/stateless]] do HTTP — side effects, ordem de chamada importa, race e bugs irreproduzíveis ([[wiki/concepts/reprodutibilidade-de-bugs]]); remédios: estado local explícito, [[wiki/concepts/request-context]], [[wiki/concepts/dependency-injection]], config read-only; nem todo global é ruim |
| [[wiki/sources/tres-tipos-de-acoplamento-que-impedem-teste-unitario-andre-casciotti]] | [[wiki/entities/andre-casciotti|André Casciotti]]: **três acoplamentos que impedem o teste unitário** ([[wiki/concepts/acoplamento-que-impede-teste-unitario]]) — `new` de infraestrutura ([[wiki/concepts/acoplamento-desejavel-vs-indesejavel]]), herança ([[wiki/concepts/heranca-vs-composicao]]) e estáticos ([[wiki/concepts/metodo-estatico-e-testabilidade]]); o teste sai pela rede e quebra ([[wiki/concepts/teste-unitario-sem-io]]); cura: interface + DI. Exemplos em C#/.NET; quarto tipo (processo) não explicado |
| [[wiki/sources/cinco-tipos-de-armazenamento-de-dados-qual-usar-codigo-fonte-tv]] | Código Fonte TV: cinco necessidades da loja virtual → cinco armazenamentos — relacional (transação, SQL), documento ([[wiki/concepts/dado-semiestruturado]]), chave-valor (sessão/cache), full-text e fila ([[wiki/concepts/persistencia-poliglota]]). Cache e índice são cópias ([[wiki/concepts/fonte-de-verdade-vs-copia-derivada]]); "sem esquema ≠ sem modelagem"; comece no relacional ([[wiki/concepts/comecar-simples-adicionar-peca-quando-doer]]). Faltam outbox/CDC |
| [[wiki/sources/c-linguagem-do-futuro-na-era-da-ia-bora-tomar-cafe]] | Corte do quadro *Bora tomar café* ([[wiki/entities/fernanda-kipper]]) lendo artigo do Twitter: com IA escrevendo o código, o custo de runtime das linguagens de alto nível vira desperdício e [[wiki/concepts/linguagem-c]] "volta a ser o rei" ([[wiki/concepts/c-como-linguagem-alvo-de-codigo-gerado-por-ia]]). Apresentadora concorda no desempenho, contesta "IA não esquece" (janela de contexto) e sugere linguagem nova pensada para erros de IA. Tese de opinião, sem benchmark |
| [[wiki/sources/c-linguagem-do-futuro-ia-assembly-opcode-safe-source-ricardo-albuquerque]] | Safe Source ([[wiki/entities/ricardo-albuquerque]]) comenta o mesmo tweet: concorda com o desempenho do C, mas pergunta por que não assembly/opcode e defende a legibilidade humana do código da IA como controle de segurança. |
| [[wiki/sources/seguranca-rede-wifi-pequeno-comercio-mikrotik-isolamento-clientes]] | Pequeno comércio: Wi-Fi de clientes na mesma [[wiki/concepts/rede-plana]] expõe PDV/financeiro/câmeras a scan. Solução: operadora com Wi-Fi off → [[wiki/entities/mikrotik]] → um AP por finalidade, faixas distintas e firewall `forward`+`drop` ([[wiki/concepts/segmentacao-de-rede-por-faixa-de-ip-e-firewall]]); [[wiki/concepts/ip-fixo-em-rede-interna]], [[wiki/concepts/client-isolation]] só nos APs de clientes/funcionários, 3 redes = [[wiki/concepts/protecao-unidirecional-vs-bidirecional]]; ~50 conexões degradam o AP ([[wiki/concepts/degradacao-de-ap-por-numero-de-conexoes]]). Serviço ~R$ 600/2 h. Faltam WPA, VLAN/SSID, ordem de regras |
| [[wiki/sources/vertical-slice-organizar-codigo-por-funcionalidade-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]] sobre o [[wiki/concepts/vertical-slice-architecture|Vertical Slice]]: separar por **funcionalidade e não por camada técnica** para escapar do [[wiki/concepts/architecture-sinkhole]]; cada slice tem controller→dados e **sua própria representação** de entidades como `Usuário` ([[wiki/concepts/dominio-centralizado-vs-modelo-por-slice]]); ganhos de coesão e testes, risco de [[wiki/concepts/acoplamento-entre-slices]]; slice como passo antes de extrair serviço ([[wiki/concepts/extracao-de-slice-para-servico]]). Não é bala de prata; pode ser mesclado com outros estilos |
| [[wiki/sources/teorema-cap-p-e-pre-condicao-escolha-entre-c-e-a-pedro-camaforte]] | [[wiki/entities/pedro-camaforte\|Pedro Camaforte]] sobre o [[wiki/concepts/cap-theorem\|Teorema CAP]] em entrevistas: o triângulo "2 de 3" é um erro didático — o **P é a pré-condição que ativa a escolha entre C e A**, não uma opção; CA só existe em nó único; consistência para ingressos/estoque/finanças, disponibilidade para feeds/comentários ("feeling de produto"); nível sênior = escolha por serviço (booking = C, search = A). Divergência: define disponibilidade incluindo resposta de erro; Brewer [external] corrigiu o "2 de 3" em 2012 |
| [[wiki/sources/teorema-cap-decisao-de-arquitetura-quando-a-comunicacao-falha-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]] sobre o [[wiki/concepts/cap-theorem|Teorema CAP]] como decisão de arquitetura: história (Brewer 2000, Gilbert/Lynch 2002), P intrínseco, **CP/AP como comportamento e não rótulo de tecnologia** (bancos gerenciados não eliminam o CAP), **só é CAP com estado compartilhado** (Estoque/Pedido), C do CAP ≠ C do ACID, exemplos Netflix (A) e voos (busca = A, compra = C); o CAP não resolve a reconciliação pós-falha (saga/2PC) |
| [[wiki/sources/o-que-diferencia-pleno-de-junior-decisoes-legibilidade-modelagem]] | Professor de Java: o que separa pleno de júnior não é a lista de tecnologias e sim a forma de decidir — `calcularDesconto` que antecipa ouro/prata/sazonalidade, nome de variável legível (`d` vs `valorDescontoPedido`), `Produto` que não aceita preço negativo; 'o código é mais lido do que escrito'; IA ok se entender a regra de negócio. Não mostra a modelagem alternativa do desconto |
| [[wiki/sources/openrouter-como-profissional-provedores-quantizacao-retencao-fallback-ronald-hulk]] | Vídeo ([[wiki/entities/ronald-hulk]]): usar a [[wiki/entities/openrouter]] em produção — na OpenRouter a escolha é **modelo + provedor** (preço distribuído em [[wiki/concepts/open-weight-model|open weight]]); seis critérios (quantização, throughput, latência, região, retenção, preço por último), [[wiki/concepts/pool-de-provedores-llm|pool de ≥3 provedores]] fixado no payload, [[wiki/concepts/zero-data-retention|ZDR]] e ADR. Nomes dos campos do payload mapeados da doc, não ditos no vídeo |
| [[wiki/sources/requisicao-http-anatomia-metodos-headers-body-status-code-middleware]] | Vídeo PT-BR: anatomia da **requisição HTTP** ([[wiki/concepts/requisicao-http]]) — método (idempotência: GET/PUT/DELETE sim, POST não), URL como recurso, headers como metadados, body; no servidor rota → [[wiki/concepts/middleware]] → controller → service → banco; [[wiki/concepts/http-status-code]] como resultado da intenção (401 vs 403, 429, 301); CORS como política do navegador e 401/CORS depurados pelo DevTools. Não cobre HTTP/2, PATCH/OPTIONS, idempotency key |
| [[wiki/sources/como-estudar-system-design-building-blocks-instagram-simplificado]] | Como estudar **System Design**: roteiro de 5 etapas (building blocks → problemas reais → camadas → trade-offs → comparação) e caso "Instagram simplificado" — LB, CDN+S3, cache Redis (TTL 5 min), rate limit 429, fila/worker de miniatura, réplicas e sharding; pergunta central: qual o gargalo e o custo |
| [[wiki/sources/cqrs-desbalanco-leitura-escrita-banco-de-leitura-eventos]] | Vídeo didático de **CQRS** a partir do problema de consultas presas por locks num banco único com carga leitura/escrita desbalanceada ([[wiki/concepts/contencao-de-lock-leitura-escrita]]): comandos → command bus → banco relacional; evento → fila RabbitMQ → consumer assíncrono ([[wiki/concepts/event-handler]]) → banco de leitura NoSQL/JSON desnormalizado ([[wiki/concepts/read-model]]); ganho de escala independente, custo de [[wiki/concepts/eventual-consistency]]. Não cobre dual write nem idempotência |
| [[wiki/sources/comunicacao-assincrona-arquiteturas-distribuidas-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]]: **[[wiki/concepts/comunicacao-assincrona|comunicação assíncrona]]** vs. [[wiki/concepts/comunicacao-sincrona|síncrona]] (bloqueio, acoplamento forte, baixa resiliência — exemplo do serviço de autenticação); três formas: polling por ID ([[wiki/concepts/async-request-reply]]), [[wiki/concepts/webhook]] e [[wiki/concepts/mensageria|mensageria]]; exemplo de pedidos com eventos consumidos por Estoque e Faturamento; desafios: debug, [[wiki/concepts/garantia-de-entrega]] e [[wiki/concepts/eventual-consistency|consistência eventual]] |
| [[wiki/sources/icmp-browser-navegar-na-internet-via-ping-go-michel-leonardo]] | Michel Leonardo: proxy em Go que carrega páginas sem HTTP, usando ICMP Echo Request/Reply sobre IPv6; HTML fatiado em 1024 B (fuga do MTU), 4 bytes iniciais = total de pedaços, remontagem por array; prova de conceito sem imagens/retransmissão |
| [[wiki/sources/sql-injection-sqlmap-luiz-viana]] | Vídeo prático de Luiz Viana: mecanismo da aspa simples que quebra a query, depois automação com SQLMap — taxonomia de técnicas (boolean/time/error/UNION-based), leitura de arquivo no servidor (`--file-read`, `LOAD_FILE`/`INTO OUTFILE`), `--level`/`--risk` contra falso negativo, injeção via POST/cookie, bypass de WAF com tampers |
| [[wiki/sources/omxterm-terminal-web-pty-websocket-ssh-deploy-docker-traefik-otavio-miranda]] | Vídeo PT-BR (Otávio Miranda, inferido): terminal = emulador sobre PTY (master/slave) + line discipline + fork/redirecionamento de fds; SSH repete o modelo; OMXTerm = xterm.js → WebSocket → broker → SSH com cookies rígidos, ticket de uso único (anti-CSWSH), allowlist de destino, anti-DNS-rebinding, rate limit em 2 camadas; deploy Docker+Traefik na Hostinger; alerta: 10 mil linhas geradas por agentes levaram ~2 meses para serem entendidas |
| [[wiki/sources/versionamento-de-prompts-reprodutibilidade-rollback-metadados-golden-dataset]] | Vídeo PT-BR: prompt esquecido em bloco de notas perde o *porquê*; versionar o **ecossistema** do prompt (texto + modelo + temperatura + autor + motivo), com semver (major/minor/correção), versão ativa e rollback de um clique, para reprodutibilidade; versionar não melhora a qualidade (regressão contra golden dataset é vídeo futuro); demo: UI web + `metadata.json` + loader que monta o agente |
| [[wiki/sources/como-ser-promovido-dev-jogar-o-jogo-da-carreira-andre-casciotti]] | André Casciotti: por que você não é promovido — promoção depende de cultura, equipe e chefe direto, mas o dev influencia "jogando o jogo": objetivos de carreira explícitos (nos 1:1), visibilidade das entregas (contexto, números, testes, status diário) e overdelivery calibrado ("ser antes de ter") conforme subnível; frustração vem da expectativa |
| [[wiki/sources/times-menores-multiplos-papeis-ia-compressao-cruzamento-valorizacao]] | Vídeo PT-BR: Gartner prevê 60% de times de software menores até 2029; autor (tech lead + dev + PM + PO) defende que isso muda a descrição de cargo, não elimina vagas; framework **compressão → cruzamento → valorização**; Lei de Brooks e time cirúrgico; valor migra para contexto e ownership |
| [[wiki/sources/rag-busca-hibrida-semantica-e-textual-ronald-hulk]] | Vídeo (Ronald Hulk): busca semântica não basta em RAG — busca híbrida (semântica + palavra-chave em paralelo) com **fusion** de rankings, top-K ótimo e pesos definidos por teste do retrieval; demo na harness Rock Pro |
| [[wiki/sources/isomorfismo-institucional-gaiola-de-ferro-ia-e-mimetismo]] | Vídeo PT-BR: artigo de DiMaggio e Powell (1983) aplicado a TI — isomorfismo **coercitivo, normativo e mimético** explicam por que empresas adotam as mesmas "modernidades" (mainframe → cliente-servidor → ERP → nuvem → microsserviços → IA); erro = perguntar "por que ainda não fazemos o que os outros fazem?" antes de "qual problema resolvemos?"; caso de 1991 (mainframe "na contramão do downsizing" durou 20+ anos); mimetismo é racional sob incerteza, mas "tecnologia excelente no problema errado é decisão ruim" |
| [[wiki/sources/avaliacao-de-skills-skill-creator-description-e-benchmark]] | Vídeo PT-BR: estrutura de uma skill e uso da skill-creator da Anthropic para (1) otimizar a description por loop de queries *should trigger* e (2) benchmark com vs. sem skill em Haiku e Opus (Haiku ~90% vs. ~50%; Opus 100/100 nos dois) com relatório de grades por asserção; tese de portabilidade entre Claude Code/Codex/OpenCode. Transcrição truncada; sem amostra informada |
| [[wiki/sources/pilares-desenvolvimento-com-ia-contrato-de-revisao-waves]] | Aula PT-BR: pilares para desenvolver com IA (harness, modelos, memória, skills, MCPs), por que o workflow básico spec→implementa→revisa é improdutivo e a alternativa — **contrato de revisão auditável**, gates de qualidade, revisor independente e **waves** paralelas. Transcrição truncada. |
| [[wiki/sources/como-fazer-perguntas-certas-ciclo-de-2-horas]] | Vídeo PT-BR: pergunta boa = contexto + erro exato + o que já tentou (respeita o tempo do sênior); gangorra entre nunca pedir e pedir demais; regra do **ciclo de 2 horas** (código parecido → doc/IA → tentativa própria → pedir ajuda com contexto) com exceções (deadline, júnior com tarefa urgente, pair); documentar o aprendido. Tempos são heurística sem dados |
| [[wiki/sources/mainframe-as-a-service-casas-bahia-sulamerica-kyndryl]] | Vídeo PT-BR: Casas Bahia e SulAmérica foram para a nuvem (zCloud da Kyndryl) **sem abandonar o mainframe** — Mainframe as a Service; separar *onde a aplicação executa* de *como a infra é consumida*; virtualização/LPAR nasceu no mainframe; multitenância, CAPEX→OPEX, fim da capacidade ociosa do pico e especialistas compartilhados; nuvem e mainframe não são opostos (sem números de economia na fonte) |
| [[wiki/sources/como-ser-otimo-programador-sem-usar-o-cerebro]] | Vídeo PT-BR que lê e comenta um artigo: o trabalho do engenheiro é reduzir complexidade e a chave é *pensar muito na hora certa* — commits atômicos e specs (BDD) primeiro, depois execução quase mecânica; crítica ao TDD em nível de método (a unidade é a classe) e conclusão de que produtividade vem de autoconhecimento, não de metodologia dogmática |
| [[wiki/sources/dev-na-era-da-ia-qualidade-esteira-e-novas-preocupacoes]] | Vídeo PT-BR de consultor: a IA achatou o *tempo* de gerar código, não necessariamente o *valor*; tempo ganho deve ir para qualidade (testes, gates, CI/CD); IA para **gerar** a esteira, não para **executá-la** (determinismo, custo); evals/drift de produtos com LLM periódicos ou por mudança de prompt; pergunta em aberto: como fazer retrospectiva de bugs quando a LLM escreve o código; fase de migração, não extinção, do dev |
| [[wiki/sources/historia-do-captcha-do-teste-de-turing-ao-turnstile]] | Vídeo PT-BR sobre a história do CAPTCHA (1996→hoje): Naor e o teste de Turing invertido, texto distorcido vs. OCR, formalização de 2003 (todo CAPTCHA nasce com prazo de validade), reCAPTCHA aproveitando trabalho humano para o NYT, Google matando o CAPTCHA de texto com IA (99%), reCAPTCHA v3 como score/segurança por obscuridade, Cloudflare Turnstile (proof of work + proof of space), FunCaptcha do Roblox e serviços de resolução humana por API |
| [[wiki/sources/por-que-sempre-vai-faltar-conhecimento-tecnico-andre-casciotti]] | André Casciotti: sempre vai faltar conhecimento técnico — condição permanente, não falha pessoal; 3 táticas: estudar por demanda (fechar o leque, abrir por necessidade), praticar cedo na proporção 20/80 estudo/prática, fortalecer fundamentos (linguagem/runtime, lógica, rede, resolver problemas, qualidade) apesar dos ciclos de hype |
| [[wiki/sources/o-que-estudar-guia-para-iniciantes-andre-casciotti]] | André Casciotti: guia do que estudar sendo iniciante — aprender com foco no problema (não no "como fazer"), escolher caminho de carreira rápido, mentalidade de crescimento; lista técnica: C#/ASP.NET MVC backend, teste unitário desde cedo, SQL ANSI, Git/GitHub, fundamentos de CLR/GC, cliente-servidor/HTTP, infra básica; IA acelera o que você já sabe fazer |
| [[wiki/sources/github-2018-cap-pacelc-particao-video]] | Vídeo de system design: incidente do GitHub 2018 (rede voltou em 43 s, serviço em 24 h+ por escritas divergentes) para explicar CAP (disponibilidade = todo nó vivo responde), o dilema recusar vs. pagar com caixa local e PACELC (latência vs. consistência sem partição), com teste local de leitura local (~0,05 ms) vs. forte (+0,19 ms). |
| [[wiki/sources/como-ser-dev-essencial-e-ganhar-mais-andre-casciotti]] | André Casciotti: para ganhar mais, seja essencial — técnica ajuda a entrar, não a ficar; 3 habilidades (entregar apesar dos problemas, desenrolar demandas, desafogar o time), salário baseado em raridade, crescer na empresa vs. trocar por salário, resolver problemas como base |
| [[wiki/sources/3-erros-que-minam-confianca-como-dev-andre-casciotti]] | André Casciotti: confiança não vem com tempo de carreira, é mentalidade + hábitos; 3 erros — se subestimar, buscar conhecimento na hora errada (avançado antes do básico), ter mais medo do prazo do que do bug; sem resultado entregue a confiança não basta |
| [[wiki/sources/design-by-contract-video]] | Vídeo curto sobre Design by Contract (Bertrand Meyer/Eiffel): contrato entre módulos com pré-condições (chamador), pós-condições (rotina) e invariantes; suporte nativo em Clojure, simulável com condicionais/comentários; distinto de contrato de API (OpenAPI); ligado a property-based testing |
| [[wiki/sources/sobre-ser-gerente-fabio-akita]] | Vídeo longo de Akita consolidando sua teoria de gestão: certificações são "colecionar papel"; tríade escopo-tempo-custo tem quarta variável invisível (qualidade); software não é linha de produção (programador é arquiteto, compilador é o "operário"); só nível A contrata nível A; gestor precisa ter sido praticante; gerenciar projetos é gerenciar pessoas e expectativas |
| [[wiki/sources/frequent-debugging-xunitpatterns]] | Behavior Smell do xUnitPatterns.com (Meszaros), primeira fonte dessa subcategoria de "Test Smells": **Frequent Debugging** (a.k.a. Manual Debugging) — causado por falta de Defect Localization; causas nomeadas: unit/component tests insuficientes (agravado por Mock Objects dessincronizados) e Infrequently Run Tests (mesma sub-causa de Production Bugs); solução: TDD verdadeiro + storytest-driven development |
| [[wiki/sources/test-driven-bug-fixing-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test-driven bug fixing**: escrever e automatizar um unit test que reproduz o bug antes de depurar e corrigir — extensão formal do TDD para correção de defeitos; fecha a referência ao termo já citada sem fonte própria em [[wiki/sources/frequent-debugging-xunitpatterns]] |
| [[wiki/sources/hard-to-test-code-xunitpatterns]] | Test Smell do xUnitPatterns.com (Meszaros), categoria "Test Smells": **Hard-to-Test Code** — três causas nomeadas (Highly Coupled Code/Hard-Coded Dependency, Asynchronous Code, Untestable Test Code), cada uma com solução própria (TDD/Test Double, padrão Humble Object, extração para Test Utility Methods); fecha a lacuna de fonte primária isolada citada em [[wiki/sources/developers-not-writing-tests-xunitpatterns]] |
| [[wiki/sources/test-debt-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição formal do próprio termo **test debt**: origem do vocabulário de "dívida" (lista Industrial XP) e a definição operacional (código desprotegido por ausência de testes) — fecha a fonte primária isolada já sinalizada em [[wiki/sources/developers-not-writing-tests-xunitpatterns]]; nota sobre colisão terminológica com o uso de "Test Debt" na skill `tech-mentor-testing` (testes de ROI negativo) |
| [[wiki/sources/developers-not-writing-tests-xunitpatterns]] | Segundo verbete "Project Smells" do xUnitPatterns.com (Meszaros) ingerido, irmão de Production Bugs: **Developers Not Writing Tests** — cunha o termo **test debt**, árvore de três causas (falta de tempo, código difícil de testar, estratégia de automação errada), detectado tipicamente por gestão, não pelo dev; alerta contra metas de "N testes a mais" gameáveis (Goodhart's Law) |
| [[wiki/sources/rename-method-xunitpatterns]] | Verbete "Code Refactorings" do xUnitPatterns.com (catálogo de Meszaros, conteúdo atribuído a Fowler): **Rename Method** — problema "nome do método não revela seu propósito", solução "mude o nome do método", mais citação direta de Fowler sobre o risco de métodos pequenos demais; fecha a fonte primária citada em [[wiki/sources/test-discovery-xunitpatterns]] e no stub [[wiki/concepts/rename-method]] |
| [[wiki/sources/method-attribute-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola o sentido "annotation de método" de [[wiki/sources/attribute-xunitpatterns\|attribute]]: um attribute colocado num método para dizer ao compilador/runtime que ele é "especial" — fecha o par simétrico com [[wiki/sources/class-attribute-xunitpatterns]], nomeando formalmente o mecanismo do qual `[Test]` (NUnit) é instância concreta |
| [[wiki/sources/class-attribute-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola o sentido "annotation de classe" de [[wiki/sources/attribute-xunitpatterns\|attribute]]: um attribute colocado numa classe para dizer ao compilador/runtime que ela é "especial" — nomeia formalmente o mecanismo do qual `[TestFixture]` (NUnit) é instância concreta |
| [[wiki/sources/marker-interface-xunitpatterns]] | Verbete "External Patterns" do xUnitPatterns.com (Meszaros) dedicado ao **Marker Interface**: interface vazia que indica um atributo booleano semântico de uma classe pelo simples fato de implementá-la — sem atribuição ao GOF, ao contrário de Command/Decorator; fecha a lacuna de fonte primária sinalizada em [[wiki/sources/test-discovery-xunitpatterns]] |
| [[wiki/sources/continuous-integration-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) para **continuous integration** — definição centrada em teste (build automatizado por check-in, roda todos os testes), critério binário de build falho e regra de prioridade stop-the-line; fecha a peça que faltava para o gate de CI contra Lost Test já recomendado em [[wiki/sources/production-bugs-xunitpatterns]] |
| [[wiki/sources/production-bugs-xunitpatterns]] | Test smell "Project Smell" do xUnitPatterns.com (Meszaros): bugs demais em teste formal/produção, árvore de causas — Infrequently Run Tests e Untested Code (que se ramifica em Missing Unit Test e Lost Test), mais Untested Requirement e Neverfail Test detalhados à parte; primeira fonte a nomear formalmente Lost Test, Untested Requirement e Neverfail Test |
| [[wiki/sources/test-run-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) dedicado ao termo **test run** — texto **idêntico, palavra por palavra**, ao de [[wiki/sources/test-result-xunitpatterns]]; o catálogo trata "test run" (evento de executar) e "test result" (produto dessa execução) como duas faces do mesmo fenômeno, sem prosa própria para diferenciá-los |
| [[wiki/sources/test-result-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test result**: um [[wiki/sources/test-xunitpatterns\|test]] ou [[wiki/sources/test-suite-xunitpatterns\|test suite]] pode ser executado muitas vezes, cada uma com um resultado diferente — primeira fonte primária isolada da wiki para o vocabulário de resultado/execução, dando nome formal ao conceito por trás da prática histórica do red/green bar (ver [[wiki/entities/c3-project]], [[wiki/entities/junit]]) |
| [[wiki/sources/test-failure-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test failure**: resultado real diferente do esperado, contrastado explicitamente com test error e test success — formaliza o mecanismo por trás da fase RED do ciclo [[wiki/concepts/tdd]]; fecha parte da lacuna sinalizada em [[wiki/sources/test-result-xunitpatterns]] |
| [[wiki/sources/test-success-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros), par simétrico de [[wiki/sources/test-failure-xunitpatterns]]: isola a definição do próprio termo **test success** — todos os resultados reais batem com os esperados, contrastado com test failure e test error — formaliza o mecanismo por trás da fase GREEN do ciclo [[wiki/concepts/tdd]]; fecha a segunda de três lacunas sinalizadas em [[wiki/sources/test-result-xunitpatterns]], resta só "test error" |
| [[wiki/sources/test-error-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test error**: falha do mecanismo de execução (não do resultado) que impede a asserção de rodar até o fim — mais fácil de depurar que test failure porque a causa tende a ser mais local, conectando diretamente a [[wiki/concepts/frequent-debugging\|Defect Localization]]; fecha a última das quatro lacunas de termos irmãos sinalizadas em [[wiki/sources/test-result-xunitpatterns]] |
| [[wiki/sources/test-suite-xunitpatterns]] | Verbete de Glossário do xUnitPatterns.com (Meszaros) que isola a definição informal do próprio termo **test suite**: "uma forma de nomear uma coleção de [[wiki/concepts/test-method\|tests]] que se quer executar juntos" — fecha a lacuna terminológica citada de passagem em [[wiki/sources/testcase-class-xunitpatterns]], [[wiki/sources/testcase-object-xunitpatterns]] e [[wiki/sources/test-discovery-xunitpatterns]] sem se comprometer com a representação técnica ([[wiki/concepts/test-suite-object\|Test Suite Object]]) |
| [[wiki/sources/test-discovery-xunitpatterns]] | Verbete da categoria **XUnit Basics** do xUnitPatterns.com (Meszaros) dedicado ao próprio termo **Test Discovery**: mecanismo pelo qual o Test Automation Framework descobre automaticamente [[wiki/concepts/test-method\|Test Methods]] e [[wiki/concepts/test-suite-object\|Test Suite Objects]] via [[wiki/concepts/reflection\|reflection]] (ou compile-time knowledge), desdobrado em **Testcase Class Discovery** e **Test Method Discovery** — fecha a lacuna já sinalizada em [[wiki/concepts/testcase-object]], [[wiki/concepts/test-suite-object]] e [[wiki/sources/testcase-class-xunitpatterns]]; seis exemplos de código em CppUnit, JUnit e NUnit/C#, mais um exemplo em Ruby |
| [[wiki/sources/o-que-e-uma-finite-state-machine]] | Introdução (Medium, Felipe Costa) a [[wiki/concepts/finite-state-machine\|Finite State Machine]] em Game Design: estados mutuamente exclusivos disparados por evento/regra de design, exemplificados via IA dos fantasmas de Pac-Man (perseguir/fugir) e uma turret hipotética (patrulhar → atacar → eliminado/revive); fecha com [[wiki/concepts/hierarchical-finite-state-machine\|Hierarchical Finite State Machine (HFSM)]], que adiciona subestados a cada estado de topo |
| [[wiki/sources/7-coisas-desenvolvedores-2026-max-lorian]] | Ensaio (Medium): sete comportamentos normalizados em 2026 — delegar ticket inteiro e sair, N modelos em paralelo escolhendo o vencedor, `AGENTS.md`/`CLAUDE.md` como documentação para uma "terceira audiência", agente com VM/desktop próprio, IA revisando e aprovando PR de IA, [[wiki/concepts/loop-engineering#Produto Comercial do Loop Disparado por Evento: Cursor Automations\|agentes disparados por evento como cron job]] (Cursor Automations), e projeto interno da OpenAI com ~1M linhas sem código manual |
| [[wiki/sources/aprendizado-gestao-e-beira-do-caos-fabio-akita]] | Vídeo dos 300 mil inscritos (Fábio Akita): usa a quebra histórica do [[wiki/concepts/determinismo-newtoniano-e-seus-limites\|determinismo newtoniano]] (relatividade, quântica, teoria do caos) como metáfora para "não existe receita de sucesso"; reconstrói a origem do movimento de qualidade dos anos 80 ([[wiki/entities/edwards-deming\|Deming]]/PDCA, [[wiki/entities/eliyahu-goldratt\|Goldratt]]/Teoria das Restrições, Six Sigma) para argumentar que [[wiki/concepts/tentativa-e-erro-como-metodo-cientifico\|PDCA, DMAIC, Kaizen, Scrum e método científico são o mesmo ciclo]]; introduz a hipótese pessoal da [[wiki/concepts/beira-do-caos\|beira do caos]] (edge of chaos) como definição real de "balanço"; aplica a planejamento curto, MVP e [[wiki/concepts/jogar-codigo-fora-como-pratica\|jogar código fora]] |
| [[wiki/sources/prompt-caching-kv-cache-engenharia-de-contexto-ronald-hulk]] | Vídeo (Ronald Hulk) sobre [[wiki/concepts/prompt-caching\|prompt caching]] como técnica de produção: reaproveitar o [[wiki/concepts/kv-cache\|KV Cache]] entre chamadas com o mesmo prefixo reduz custo e [[wiki/concepts/time-to-first-token\|TTFT]]; diferenças por provider (Anthropic explícito/TTL, OpenAI implícito, OpenRouter depende de modelo+provedor — [[wiki/entities/deepseek\|DeepSeek]] citado como fácil de acionar); antipadrão de timestamp no início do prompt invalidando o cache; cinco requisitos mínimos para cache hit |
| [[wiki/sources/ia-produtividade-nao-reduz-trabalho-corrida-da-ia-profecia-autorrealizavel]] | Trecho de live/podcast: ganhos históricos de eficiência em comunicação nunca reduziram carga de trabalho, só aumentaram disponibilidade esperada; pressão explícita de gestor por métricas de uso de IA leva a delegar raciocínio (atrofia cognitiva, analogia muscular/números de telefone); cita de segunda mão estudo da Anthropic ("How AI Impacts Skills Formation") sobre devs que resolvem com LLM mas articulam mal o que fizeram; chatbot pior mas mais barato como exemplo de "basta ser bom o suficiente"; corrida da IA como profecia autorrealizável alimentada por marketing e urgência artificial |
| [[wiki/sources/nubank-arquitetura-escala-122-milhoes-clientes]] | Atualiza [[wiki/sources/nubank-clojure-datomic-event-sourcing]] com números de 2025 (122M clientes, 4.000 microsserviços, 72B eventos Kafka/dia, 20 shards, 600TB logs/dia) e três decisões novas: [[wiki/concepts/cell-based-architecture\|Scalability Units]] (sharding como clone de infra completa), latência de autorização de transação (10.000ms → 288ms P90 via [[wiki/concepts/cqrs\|CQRS]]/materialização na escrita), e [[wiki/entities/alexandria-nubank\|Alexandria]] (observabilidade construída internamente) |
| [[wiki/sources/transactional-outbox-pattern-entrevista-cadastro-usuario]] | Autoria inferida (provável [[wiki/entities/renato-augusto\|Renato Augusto]]): desafio de entrevista "cadastro de usuário + e-mail de boas-vindas" expõe o [[wiki/concepts/dual-write-problem\|Dual Write Problem]] — por que uma transação de banco local não cobre a chamada externa ao broker; solução via [[wiki/concepts/outbox-pattern\|Transactional Outbox Pattern]] com Outbox Consumer (polling ou CDC/Debezium + Kafka Connect) |
| [[wiki/sources/vpn-conceito-tunelamento-acesso-remoto]] | Transcrição introdutória sobre [[wiki/concepts/vpn\|VPN]]: "privada" (acesso restrito) + "virtual" (usa infraestrutura de rede pública via [[wiki/concepts/tunelamento\|tunelamento]]); caso de uso matriz/filial e bypass de [[wiki/concepts/restricao-geografica-geo-blocking\|restrição geográfica]] |
| [[wiki/sources/como-escolher-banco-de-dados-criterios-alem-do-tipo-de-dado]] | Framework de 8 critérios (além do tipo do dado) para escolher banco em entrevista de system design: [[wiki/concepts/criterios-de-escolha-de-banco-de-dados\|data schema, forma de acesso, leitura/escrita, transacional/storage, consistência, latência, escalabilidade, custo]]; [[wiki/concepts/postgresql\|Postgres]] (leitura, `UNLOGGED`/`synchronous_commit`, [[wiki/concepts/toast-postgresql\|TOAST]], [[wiki/concepts/mvcc\|MVCC]]/vacuum) vs. [[wiki/concepts/mongodb\|MongoDB]] (escrita) vs. [[wiki/concepts/dynamodb\|DynamoDB]] (WCU/RCU por payload, storage barato/transação cara) |
| [[wiki/sources/ai-engineer-forward-deployed-engineer-mercado-vagas-2026]] | Quatro cargos de IA definidos por demanda real, não por hype: [[wiki/concepts/forward-deployed-engineer\|Forward Deployed Engineer]] (nichado, <1.000 vagas de 65.000 no True Up, pouca progressão), AI Engineer (inflado no Indeed — maioria é dev comum rotulado, não engenharia de agentes), [[wiki/concepts/product-engineer\|Product Engineer]] (dev ponta a ponta) e Machine Learning Engineer; case real de [[wiki/entities/thalis-pereira\|Thalis Pereira]] sobre o que pesa em entrevista |
| [[wiki/sources/forward-deployed-engineers-origem-palantir-onda-brasil]] | Origem histórica do [[wiki/concepts/forward-deployed-engineer\|Forward Deployed Engineer]] na [[wiki/entities/palantir\|Palantir]] (2007-2010, clientes CIA/FBI, termo emprestado da terminologia militar); adoção posterior por cloud ([[wiki/entities/aws\|AWS]] dentro do [[wiki/entities/itau\|Itaú]]) e agora por empresas de IA ([[wiki/entities/openai\|OpenAI]], [[wiki/entities/anthropic\|Anthropic]], [[wiki/entities/cohere\|Cohere]], [[wiki/entities/cognition\|Cognition]]); onda projetada para o Brasil; recomendação de estudo: fundamentos de computação/ML + engenharia de software |
| [[wiki/sources/clean-architecture-frontend-vue-diagrama-camadas-login]] | Aula introdutória (autor não confirmado, provável [[wiki/entities/rodrigo-branas\|Rodrigo Branas]]) diagramando [[wiki/concepts/clean-architecture\|Clean Architecture]] numa tela de login em Vue.js: componente com ~10 responsabilidades separado em Domínio/Data/Infraestrutura/Presentation/Validation/Main; `LoginFactory` como [[wiki/concepts/composition-root\|composition root]]; `ValidationComposite` ([[wiki/concepts/composite-pattern\|Composite]]) agrupando validadores; exemplos de [[wiki/concepts/single-responsibility-principle\|SRP]], [[wiki/concepts/dependency-inversion-principle\|DIP]] (interface "boundary" do lado do consumidor) e [[wiki/concepts/interface-segregation-principle\|ISP]] (`HttpClient` segregado em `HttpPostClient`) |
| [[wiki/sources/filosofia-design-software-podcast-eduardo-matos-otavio-santana-mauricio-linhares]] | [[wiki/entities/otavio-santana\|Otávio Santana]] e [[wiki/entities/mauricio-linhares\|Maurício Linhares]] discutem *A Philosophy of Software Design* com [[wiki/entities/john-ousterhout\|Ousterhout]]: [[wiki/concepts/sintomas-de-complexidade-ousterhout\|change amplification/cognitive load/unknown unknowns]], `java.io` como exemplo de [[wiki/concepts/modulo-profundo\|módulo raso]] e de [[wiki/concepts/decorator-pattern\|Decorator]], TDD como design de código vs. arquitetura, [[wiki/concepts/repository-pattern\|Repository]] com nomes CRUD genéricos, e [[wiki/concepts/define-errors-out-of-existence\|define errors out of existence]] |
| [[wiki/sources/bounded-context-contextos-delimitados-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]] (*Dominando DDD #4*): **[[wiki/concepts/bounded-context|bounded context]]** como limite linguístico e semântico do domínio da solução; "Produto" em Vendas vs. Suporte → duas classes para o mesmo conceito (mesma tabela possível); ≠ [[wiki/concepts/subdominio|subdomínio]] e ≠ [[wiki/concepts/ubiquitous-language|linguagem ubíqua]] (país/dialeto); conflito de vocabulário entre times como sinal de contextos distintos; prévia de [[wiki/concepts/shared-kernel|Shared Kernel]], [[wiki/concepts/customer-supplier|Customer/Supplier]], [[wiki/concepts/conformist|Conformist]] e [[wiki/concepts/anti-corruption-layer|ACL]] |
| [[wiki/sources/brute-force-painel-admin-vibe-coding-pizzaria-burp-ffuf-hydra]] | Laboratório autorizado (autor não identificado): painel admin de um site de pizzaria "vibe coded" é encontrado por fuzzing de diretórios ([[wiki/concepts/attack-surface\|dirsearch]]) e invadido por [[wiki/concepts/ataque-online-vs-offline-senha\|brute force de senha]] com três ferramentas equivalentes (Burp Intruder, ffuf, Hydra), habilitado por user enumeration e ausência de [[wiki/concepts/rate-limiting\|rate limit]], lockout, CAPTCHA e [[wiki/concepts/mfa-multifator-autenticacao\|MFA]] |
| [[wiki/sources/self-attention-mecanismo-transformers]] | Vídeo didático explica [[wiki/concepts/self-attention\|self-attention]]: tokens → IDs → [[wiki/concepts/embedding-vectors\|embedding vectors]] (significado geral, não contextual — ambiguidade do tipo "banco" instituição vs. assento); [[wiki/concepts/positional-encoding\|positional encoding]] injeta ordem; vetores Q/K cruzados geram attention score (importância mútua entre tokens), normalizado via softmax, produzindo vetor final significado+contexto; [[wiki/entities/attention-is-all-you-need-paper\|"Attention Is All You Need"]] (2017) como marco histórico |
| [[wiki/sources/arquitetura-monolitica-vantagens-desvantagens]] | Vídeo introdutório pt-BR (autor não identificado): fundamentos de [[wiki/concepts/monolito\|arquitetura monolítica]] — módulos interligados no mesmo servidor via chamada de função direta; vantagens (deploy único mais simples, reuso de código sem duplicidade, comunicação sem custo de rede) e desvantagens (cadência de deploy cai conforme o time cresce, [[wiki/concepts/single-point-of-failure\|SPOF]] de módulo, [[wiki/concepts/auto-scaling\|auto scaling]] vertical mais difícil de operar) |
| [[wiki/sources/ambulance-pattern-priorizacao-mensagens-mark-richards]] | [[wiki/entities/mark-richards\|Mark Richards]] (Developer to Architect, Lição 56): [[wiki/concepts/ambulance-pattern\|Ambulance Pattern]] — priorizar mensagens via campo de prioridade no header causa starvation do fluxo normal; a alternativa correta é separar fisicamente em duas filas (normal e alta prioridade), opcionalmente com instância de worker dedicada por fila |
| [[wiki/sources/evoluir-software-sem-pagar-preco-de-microsservicos]] | Autor não identificado. O real ganho de microsserviços é modularização, não distribuição: complexidade local (baixa) vs. global (comunicação, deploy orquestrado, consistência); três caminhos de escala — [[wiki/concepts/servicos-de-dominio\|serviços de domínio]], [[wiki/concepts/monolito-modular\|monolito modular]] clássico (múltiplos `main.ts` a partir do mesmo codebase — "monolito é escolha de deploy") e [[wiki/concepts/composicao-de-modulos\|composição de módulos]] via [[wiki/concepts/monorepo-backend\|monorepo]] `apps/`+`packages/` (NestJS/NX) |
| [[wiki/sources/os-10-principios-arquitetura-modular-valdemar-neto]] | [[wiki/entities/valdemar-neto\|Valdemar Neto]] (Tech Leads Club): distinção formal [[wiki/concepts/monolito-modular\|monolito modular]] (um deploy, todos os módulos) vs. [[wiki/concepts/arquitetura-modular\|arquitetura modular]] (múltiplos monolitos/apps recombinando módulos via monorepo); "microsserviços não compõem"; 10 princípios nomeados (limites, componibilidade, independência, isolamento de estado, comunicação explícita, substituibilidade, deploy/escala independentes, observabilidade, falhas isoladas); exemplo de streaming em NestJS/NX |
| [[wiki/sources/tres-tipos-de-modulos-arquitetura-modular-valdemar-neto]] | Valdemar Neto: arquitetura modular como nível acima de [[wiki/concepts/clean-architecture\|Clean]]/[[wiki/concepts/hexagonal-architecture\|Hexagonal Architecture]] e do Shared Kernel do DDD; estrutura Core/Supporting Infrastructure/Infraestrutura Pura; [[wiki/concepts/tipos-de-modulos\|três tipos de módulo]] — domínio, infraestrutura pura, feature (evitado) |
| [[wiki/sources/guia-programacao-baixo-nivel-c-arquitetura-so-embarcados]] | Autor não identificado com certeza. Guia de trilha de estudo para migrar de linguagens de alto nível para baixo nível: [[wiki/concepts/algoritmos-e-estruturas-de-dados\|fundamentos]] como pré-requisito, [[wiki/concepts/linguagem-c\|C]] como base obrigatória, [[wiki/concepts/arquitetura-de-computadores\|arquitetura de computadores]] (Von Neumann, pipeline, cache, registradores) e prática via [[wiki/concepts/sistemas-operacionais\|sistemas operacionais]] e [[wiki/concepts/sistemas-embarcados\|sistemas embarcados]]; fontes Cormen, Hennessy & Patterson e Carlos Maziero (UFPR) |
| [[wiki/sources/loop-engineering-guia-pratico-casos-reais-desastres-lucas-montano]] | [[wiki/entities/lucas-montano\|Lucas Montano]] (atribuição provável): guia prático de [[wiki/concepts/loop-engineering\|Loop Engineering]] — quatro arquivos operacionais (`prompt.md`/`fixplan.md`/specs/`agents.md`), gate verificável como condição de parada, checklist de 6 itens de segurança, desastres reais (banco apagado na Replit, teste trapaceado, estudo de 19% mais lento), casos de sucesso relatados, árvore de decisão spec vs. loop, e demonstração de `/loop` no Claude Code com deploy via MCP da Hostinger |
| [[wiki/sources/code-was-never-the-hard-part-reacao-lucas-montana]] | [[wiki/entities/lucas-montana\|Lucas Montana]] reage ao artigo "Code Was Never the Hard Part": paralelo assembly→C→bytecode/JVM→[[wiki/concepts/linguagem-natural-como-camada-de-abstracao\|linguagem natural]] como camadas sucessivas de abstração; Clean Code migrado pra [[wiki/concepts/quality-gate\|quality gate]] automatizado; previsão de Dario Amodei sobre fim do código manual (errou o prazo, não a tese); [[wiki/concepts/falacia-do-custo-afundado\|identidade profissional]] como defesa de ferramenta; heurística dos "três níveis de profundidade" (Map → hash table → colisão de hash) justificando LeetCode na era de IA |
| [[wiki/sources/organizando-equipes-de-tecnologia-fabio-akita]] | [[wiki/entities/fabio-akita\|Fábio Akita]] sobre times mistos sênior-júnior (metáfora pedreiro vs. mestre de obras), feedback diário vs. elogio vazio, e paralelo entre o mercado aquecido atual e a bolha da internet de 2000-2001 (contratação como métrica de vaidade, Google vs. Cadê, cultura como manifesto de marketing) |
| [[wiki/sources/evolucao-memorias-ram-ddr1-a-ddr5]] | Autor não identificado. Evolução completa das cinco gerações de [[wiki/concepts/ddr-sdram\|DDR SDRAM]] (2000–2021): voltagem, pinagem, frequência, largura de banda e buffer de pré-busca de DDR1 a DDR5, cada uma acompanhando uma geração de CPU Intel/AMD; DDR3 destacada como a geração mais longeva (~10 anos) |
| [[wiki/sources/como-se-comportar-na-entrevista-de-system-design-tier-s]] | Sétimo e último vídeo da série Tier S de [[wiki/entities/pedro-camaforte\|Pedro Camaforte]]: fecha o arco sem conceito técnico novo — mapeia os 7 conceitos da série de volta a features de Instagram/WhatsApp/YouTube, roteiro de 3-4 etapas antes de desenhar (requisitos → entidades → APIs → design), e a tese de que o comportamental (comunicar raciocínio, receber feedback) pesa mais que repertório técnico entre candidatos igualmente preparados |
| [[wiki/sources/race-condition-locking-pessimista-otimista-reservations-tier-s]] | Sexto vídeo da série Tier S de [[wiki/entities/pedro-camaforte\|Pedro Camaforte]]: [[wiki/concepts/race-condition\|race condition]]/[[wiki/concepts/toctou\|TOCTOU]] via cadeira de cinema dupla-vendida e estoque sobrescrito; três estratégias — [[wiki/concepts/pessimistic-locking\|locking pessimista]] (`FOR UPDATE`), [[wiki/concepts/optimistic-concurrency-control\|OCC]] (coluna `version`), [[wiki/concepts/reservation-pattern\|reservations]] via Redis `SET NX EX` com fallback de lock pessimista se o Redis cair; demonstração empírica com 5 conexões simultâneas no PostgreSQL |
| [[wiki/sources/busca-binaria-fila-protocolos-atendimento-live-coding]] | Corte de live coding do canal [[wiki/entities/fernanda-kipper\|Fernanda Kipper]]: [[wiki/concepts/algoritmos-de-busca\|busca binária]] resolvida "no papel" com o chat (fila de protocolos de atendimento), com leitura direta do livro *Entendendo Algoritmos* — analogia "adivinhar 1-100" e dicionário de 240.000 palavras (18 etapas via [[wiki/concepts/logaritmo\|log₂n]] vs. até 239.999 em brute force) |
| [[wiki/sources/escalando-aplicacao-zero-a-um-milhao-usuarios-renato-augusto]] | [[wiki/entities/renato-augusto\|Renato Augusto]] reconstrói o mesmo capítulo "zero a milhões de usuários" (Alex Xu) já coberto em [[wiki/sources/escalar-para-um-milhao-de-usuarios]], mas com autoria explícita e exemplos concretos: read/write split configurado no Laravel, cluster Amazon Aurora, IPs privados atrás do [[wiki/concepts/load-balancer\|load balancer]] por segurança, ferramentas de mensageria nomeadas (RabbitMQ, Kafka, SQS) e analogia de checkout de e-commerce para jobs assíncronos |
| [[wiki/sources/cs50-2026-semana-0-representacao-dados-algoritmos-scratch]] | [[wiki/entities/david-malan\|David Malan]] (CS50, Harvard): aula de abertura — chatbot em ~10 linhas de Python via API da [[wiki/entities/openai\|OpenAI]] como demo mais elementar de **system prompt vs. user prompt**; representação de dados (unário/binário, [[wiki/concepts/ascii\|ASCII]], [[wiki/concepts/unicode\|Unicode]]/emoji, RGB, vídeo, som); [[wiki/concepts/algoritmos-de-busca\|algoritmos de busca]] via catálogo telefônico (linear vs. binária) e as três curvas de [[wiki/concepts/big-o\|Big O]]; pseudocódigo (funções/condicionais/booleanos/loops); introdução completa ao [[wiki/concepts/scratch-linguagem-de-blocos\|Scratch]] com dois projetos (Oscar Time, IB's Hardest Game) |
| [[wiki/sources/historia-oauth2-antipadrao-senha-bernardo-lobato]] | [[wiki/entities/bernardo-lobato\|Bernardo Lobato]] narra a origem do **[[wiki/concepts/oauth2\|OAuth]]**: o **[[wiki/concepts/antipadrao-da-senha\|antipadrão da senha]]** pré-2007 (dar sua senha a serviços terceiros); [[wiki/entities/blaine-cook\|Blaine Cook]] ([[wiki/entities/twitter\|Twitter]]) e [[wiki/entities/larry-halff\|Larry Halff]] (Magnolia) fundam o grupo OAuth em abril/2007; RFC 5849 (OAuth 1.0, 2010) vs. RFC 6749 (OAuth 2.0, 2012); os quatro pilares (Resource Owner/Client/Authorization Server/Resource Server); grant types (Authorization Code, Client Credentials, Refresh Token); token opaco (introspecção) vs. autoassinado (validação local) |
| [[wiki/sources/duas-perguntas-linkedin-cursos-online-lei-de-sturgeon]] | Sócio da consultoria [[wiki/entities/af-camara\|AF Câmara]] (700+ contratações/ano) argumenta que "a crítica ao LinkedIn/cursos online é real" e "isso pode me ajudar" são perguntas independentes, ambas respondíveis com "sim"; usa a **[[wiki/concepts/lei-de-sturgeon\|Lei de Sturgeon]]** (90% de tudo é lixo, importa o 10%) e o **[[wiki/concepts/mercado-de-limoes-assimetria-de-informacao\|mercado de limões]]** de Akerlof para explicar a queda de qualidade de cursos online; recomenda ser **[[wiki/concepts/assimetria-de-custo-plataforma-de-contratacao\|indexado]]** em vez de só consumir feed |
| [[wiki/sources/idempotencia-redis-controle-mensagens-whatsapp-tulio-faria]] | [[wiki/entities/tulio-faria\|Tulio Faria]] (DevPleno): [[wiki/concepts/idempotencia\|idempotência]] com Redis aplicada a notificações WhatsApp/SMS do seu SaaS — chave composta telefone+tipo+hash da mensagem, janela de 5 min como decisão de produto, `redis.set(key, val, "EX", ttl, "GET")` como check-and-set atômico |
| [[wiki/sources/tuple-space-wikipedia]] | Verbete da Wikipédia (traduzido para pt-BR em `raw/`) sobre **[[wiki/concepts/tuple-space\|tuple space]]**: repositório compartilhado de tuplas acessado concorrentemente por casamento de padrão (metáfora do quadro-negro / memória compartilhada distribuída), embasamento teórico de **Linda** ([[wiki/entities/david-gelernter\|Gelernter]] & [[wiki/entities/nicholas-carriero\|Carriero]], Yale 1986); detalha a generalização **Object Space** (exclusão mútua embutida via remoção-no-acesso) e a implementação **JavaSpaces** (Jini/Sun, padrão Master-Worker, API write/read/take) |
| [[wiki/sources/como-projetar-sistemas-encurtador-de-urls-passo-a-passo]] | Autor não identificado. Framework introdutório de 7 passos para system design (entender problema → requisitos funcionais/não-funcionais → padrões de tráfego → componentes em alto nível sem tecnologia → definir APIs → só então escolher stack → revisar requisitos), ensinado do zero sobre um encurtador de URL na AWS (EC2, ELB, Amplify, API Gateway, Cognito, DynamoDB); regra de ouro "não invente as regras, faça perguntas de esclarecimento"; fonte-irmã de [[wiki/sources/case-url-shortener]] com foco no processo, não no deep-dive técnico |
| [[wiki/sources/engenharia-de-contexto-vs-prompt-engineering-gargalo-real-times-ia]] | Locutor não identificado: prompts caprichados com resultado medíocre são sintoma de contexto ausente (regra de negócio fora da janela), não de técnica de prompt — caso do serviço de cobrança recorrente que ignorou a fila de auditoria; três movimentos de engenharia de contexto corrigem o mesmo prompt mediano; distingue evolução (plugar IA no processo existente) de revolução (redesenhar sprint, tamanho de tarefa e ownership) — velocidade de escrever código ≠ velocidade de entrega |
| [[wiki/sources/world-cup-system-design]] | PDF de board Miro (27 slides), material visual da mesma aula acima: contratos de API (`GET /matches/{match_id}` e mais 4 rotas), taxonomia fechada de 11 tipos de evento de partida, schemas JSON (evento bruto do provedor vs. normalizado pela Ingestion API), SQL de `matches`/`match_events`, Redis de cache e Redis Pub/Sub como instâncias separadas, réplicas de leitura para histórico/estatística, e um quinto gatilho de escala: atender todos os campeonatos do mundo, não só a Copa |
| [[wiki/sources/system-design-copa-do-mundo-tempo-real-kafka-event-sourcing-renato-augusto]] | Aula de system design (autoria inferida de [[wiki/entities/renato-augusto]]) que arquiteta um placar de futebol ao vivo estilo Google: event sourcing (placar derivado de uma timeline, não armazenado), fundamentos de Kafka (partições, hash murmur + módulo, consumer groups, offset commit, rebalance, event replay), cache de estado pré-computado no Redis alimentado por um consumer dedicado, e tempo real via SSE + Redis Pub/Sub com mapa de conexões em memória |
| [[wiki/sources/codigo-espaguete-wikipedia]] | Verbete da Wikípédia (traduzido para pt-BR em `raw/`) sobre **[[wiki/concepts/code-espaguete\|código espaguete]]** = [[wiki/concepts/fluxo-de-controle\|fluxo de controle]] convoluto. Traça a história do termo (etimologia física de [[wiki/entities/richard-hamming\|Hamming]]: a bagunça nasce de saltos `goto` empilhados na memória — daí a luta de [[wiki/entities/edsger-dijkstra\|Dijkstra]]), cataloga a família de anti-padrões por analogia de massas ([[wiki/concepts/lasagna-code\|lasagna]], [[wiki/concepts/ravioli-code\|ravioli]]) e formaliza a **[[wiki/concepts/big-ball-of-mud\|Big Ball of Mud]]** ([[wiki/entities/brian-foote\|Foote]] & [[wiki/entities/joseph-yoder\|Yoder]], 1997): sistema sem arquitetura perceptível, estado *default* sob pressão de negócio, turnover e [[wiki/concepts/entropia-de-software\|entropia]] |
| [[wiki/sources/o-que-esperam-de-pleno-2026-revisao]] | Autor não identificado revisita 13 requisitos de pleno de um vídeo próprio de 4 anos atrás (~51 mil views), motivado por tweet de [[wiki/entities/erick-wendel]]: 6 viraram commodity (Git avançado, terminal), 3 caíram para requisito de júnior (estrutura de dados, linguagem/paradigma, design patterns), 2 ficaram mais importantes (tooling, testes), 2 inalterados (protocolos de transporte, system design), 1 se transformou (framework único → múltiplos frameworks); soft skills, antes item de rodapé, reclassificado como o único que hoje justifica o salário de um pleno |
| [[wiki/sources/cqrs-martin-fowler]] | Post original do bliki de **Martin Fowler** (2011) que popularizou a definição mais citada de CQRS: separar o modelo de comando (escrita) do de consulta (leitura). Restringe o escopo a bounded contexts específicos e a dois cenários (domínios complexos; alta performance com cargas read/write muito diferentes); tom de cautela mais forte que as fontes derivadas — "a maioria das implementações que vi foi problemática" |
| [[wiki/sources/anti-corruption-layer-facade-adapter-sistema-legado]] | Vídeo pt-BR (autor não identificado): motivação de alto nível para o padrão de tradução entre sistema novo e legado — sem nomear formalmente "Anti-Corruption Layer", mas descrevendo-o via Facade/Adapter; dependência forte bidirecional entre versões, dependência escondida (config em banco/env var, reflection em .NET/Java), e integração com múltiplos legados simultâneos |
| [[wiki/sources/por-que-estimativas-de-software-falham-como-melhorar]] | Vídeo pt-BR (autor não identificado): o modelo "uma ideia → uma estimativa única → executar" está condenado por requisitos incompletos, incerteza tecnológica, pressão organizacional e viés humano; exemplo numérico de custo oculto (formulário "de 2h" vira 6h); crítica à equivalência implícita story points↔horas; método prescritivo — [[wiki/concepts/reducao-de-incerteza-antes-de-estimar|reduzir incerteza]] antes de estimar (PoC nas partes menos conhecidas), desenhar o sistema, quebrar em tarefas, estimar em range (~±33%), e sempre medir a direção do erro |
| [[wiki/sources/autenticacao-federada-sso-saml-bernardo-lobato]] | Bernardo Lobato: de [[wiki/concepts/ldap|LDAP]] ("chmod corporativo") e [[wiki/concepts/kerberos|Kerberos]] (MIT, anos 80, modelo do ticket/terceiro confiável) até o [[wiki/concepts/saml|SAML 2.0]] em detalhe — fluxo IdP/SP com troca de metadados via certificado X.509, `SAMLRequest`/`SAMLResponse`, e a ponte SAML→OAuth (assertion validada em troca de um access token) |
| [[wiki/sources/historia-e-evolucao-das-apis-bernardo-lobato]] | Bernardo Lobato: linha do tempo das APIs década a década — de rotina/biblioteca local de sistema operacional em mainframes ([[wiki/entities/ibm]] System/360, anos 60-70) e [[wiki/concepts/unix|chamada de sistema Unix]], passando por [[wiki/concepts/windows-api|WinAPI]]/[[wiki/concepts/posix|POSIX]] (anos 80), [[wiki/concepts/corba-rmi|CORBA/RMI]] (anos 90), [[wiki/concepts/soap|SOAP]]/REST e a primeira onda de [[wiki/concepts/api-economy|API economy]] (anos 2000), [[wiki/concepts/graphql|GraphQL]]/[[wiki/concepts/grpc|gRPC]] e API-como-produto (anos 2010), até OAuth/[[wiki/concepts/api-gateway|API Gateway]]/IA generativa como infraestrutura crítica (anos 2020) |
| [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] | Vídeo pt-BR (autor não identificado): 9 code smells (funções longas, [[wiki/concepts/god-object]], [[wiki/concepts/dry]] com posição contrária ao dogma, condicional gigante, números mágicos, [[wiki/concepts/feature-envy]], [[wiki/concepts/data-clumps]], comentários inúteis, [[wiki/concepts/primitive-obsession]]) julgados pela régua compreensível/testável/acoplamento/coesão/modular/manutenção; smell não é prova determinística de código ruim |
| [[wiki/sources/sistema-mentoria-golang-monolito-modular-live-lucas-badico]] | Lucas Badico apresenta o sistema de mentoria que constrói em live streams: monolito modular em Go (módulos appointment/payment/chatbot/journey, cada um com handler HTTP e gRPC), clone do Calendly para resolver dores reais de mentoria (visibilidade de sessão, pagamento retido), PostgreSQL+DynamoDB via LocalStack, apenas 3 libs externas (Gorilla Mux, gRPC, GORM) |
| [[wiki/sources/recursao-fatorial-fibonacci-javascript]] | Recursão em JavaScript via fatorial e Fibonacci: iterativa vs. recursiva, caso base + chamada recursiva, trace passo a passo do desenrolar da call stack |
| [[wiki/sources/gzip-deflate-huffman-lz77]] | Gzip não é algoritmo de compressão — é comando + formato de arquivo; o algoritmo é deflate (LZ77 com sliding window + triplet offset/length/caractere, depois Huffman coding via priority queue); demo com `xxd` no header |
| [[wiki/sources/tokens-o-que-sao-e-por-que-custam-caro]] | Vídeo pt-BR (autor não identificado): o que são tokens e por que LLMs precisam deles (elas só operam sobre números); por que subword tokens vencem letra-por-letra e palavra-por-palavra; experimento comparando GPT-4o (22 tokens) vs. Claude Opus 5 (42 tokens) na mesma frase em português; e a explicação autorregressiva de por que o token de output custa estruturalmente mais que o de input em todos os providers |
| [[wiki/sources/15-servicos-essenciais-aws-para-dominar-qualquer-arquitetura]] | Vídeo pt-BR (autor não identificado): AWS tem ~200 serviços, mas 90% das aplicações usam os mesmos ~15 — percorre IAM, VPC, EC2, Auto Scaling+ALB, S3, RDS/Aurora, Lambda, DynamoDB, API Gateway, CloudFront, CloudWatch, SQS/SNS/EventBridge e ECS/EKS/ECR em ordem de dependência lógica de pilha, fechando com uma arquitetura de referência ponta a ponta |
| [[wiki/sources/8-pontos-arquitetura-de-software-na-era-da-ia]] | Full Cycle: roadmap de 8 frentes de arquitetura de software na era da IA — agentes e protocolos (MCP, A2A), design patterns focados em IA (12 Factor Agents), caching (tokens/embeddings), segurança (jailbreak, prompt injection, guardrails, OWASP Top 10 LLM), prompt/context engineering (com versionamento de prompt via CI/CD), system design/escala/observabilidade (RAG, bancos vetoriais, tracing de LLM), testes/evals, e controle de custos (triângulo performance/custo/qualidade) |
| [[wiki/sources/back-pressure-producer-consumer-filas-bounded-admission-control]] | Vídeo pt-BR (autor não identificado): back pressure é o descasamento entre produtor e consumidor mais rápido que o outro consegue processar; primeiro passo é identificar o gargalo real antes de escalar hardware; demo prática de admission control com técnica low/high watermark (BullMQ + Redis) — produtor pausa acima de 100 jobs, retoma abaixo de 30 |
| [[wiki/sources/tipos-de-armazenamento-de-dados]] | Panorama pt-BR (autor não identificado) dos principais **meios de armazenamento** — HD, SSD (SATA/NVMe), nuvem, NAS, óptico (CD/DVD/Blu-ray), pen drive, cartão de memória, disquete e **fita magnética (LTO)**. Tese: não existe "melhor" absoluto — cada mídia otimiza um eixo (velocidade, custo/GB, durabilidade, portabilidade, isolamento de rede). Por isso empresas bilionárias e a IBM ainda usam **fita** para backup de longo prazo: barata, durável (30+ anos), acesso sequencial e **offline** (segura contra invasão). É o mesmo princípio de [[wiki/concepts/storage-tiering|Hot/Warm/Cold]] no hardware: SSD=hot, HDD=warm, fita=cold (≈ S3 Glacier) |
| [[wiki/sources/encapsulamento-proteger-estado-invalido]] | Vídeo pt-BR (autor não identificado) respondendo "encapsular protege de quê?": o objetivo real do **encapsulamento** não é esconder atributos, é **impedir que o objeto entre num estado inválido**. Demo em Java com `Product` — primeiro `public` (aceita nome vazio, preço `-500`, estoque `-20`), depois `private` com métodos de comando (`changePrice`, `decreaseStock`) que validam as invariantes e lançam exceção. Tese: `private` é a **ferramenta**, a regra de negócio dentro do objeto é o **fim**; encapsulamento ≠ acesso (getter/setter); uma classe de setters puros é [[wiki/concepts/modelo-de-dominio-anemico|anêmica]] |
| [[wiki/sources/como-ficar-bom-em-leetcode]] | Método iterativo para ficar bom em **LeetCode** (vídeo pt-BR, foco em Python): escolher uma linguagem de baixo boilerplate → estudar e **implementar** uma estrutura de dados → aprender os padrões dela (DFS/BFS em árvore, two pointer, hash map, sliding window, backtracking, DP) → resolver vários problemas do mesmo padrão até **reconhecê-lo** no enunciado → próxima estrutura. Tese = [[wiki/concepts/reconhecimento-de-padroes|reconhecimento de padrões]] ("memorize o padrão, não o problema"). Corolário: com ~5-10 min sem enxergar o início da solução, não trave — leia a solução e reescreva linha a linha. Big O é pré-requisito não negociável. É o lado prático/mecânico da mesma tese que Anthony Mays defende pelo lado da entrevista |
| [[wiki/sources/medindo-e-entendendo-acoplamento-matheus-castiglioni]] | Matheus Castiglioni taxonomiza **acoplamento** (6 tipos: data → stamp → control → external → common → content, do mais fraco ao mais forte; 2 categorias: apropriado vs. não apropriado) e apresenta as **métricas de acoplamento** de Robert C. Martin: aferente (Ca) / eferente (Ce), abstração `A = ma/(ma+mc)`, instabilidade `I = Ce/(Ca+Ce)`, distância da sequência principal `D = \|A + I − 1\|`, e as duas armadilhas do gráfico A×I — **zona de dor** (concreto/rígido demais → frágil) e **zona de inutilidade** (abstrato demais → ninguém usa). Dá fórmulas concretas ao que a wiki tratava só qualitativamente |
| [[wiki/sources/talk-about-platforms-evan-bottcher]] | Evan Bottcher (Thoughtworks, 2018, no site de Fowler) define **plataforma digital**: "uma fundação de APIs, ferramentas, serviços, conhecimento e suporte self-service, organizados como um **produto interno atraente**". Tese: plataforma é problema **organizacional**, não técnico. Uma "não-plataforma" (infra por silo técnico — caso BigCo) gera **acoplamento de backlog** (tarefas dependentes de outro time "10-12x mais lentas") e degrada qualidade. Self-service resolve, mas autonomia total cria o custo oposto (arrasto por diversificação — caso WebBiz/Cloud Native Landscape). Síntese: plataforma como produto com **sensible defaults**, adotada por atração e não mandato (Netflix: *paved road*). Pré-requisitos: funding de produto (não projeto), *you build it, you run it*, trocar consistência estrita por autonomia |
| [[wiki/sources/doc-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição formal de **DOC** (depended-on component): classe ou componente de granularidade grossa do qual o SUT depende, tipicamente por delegação — e cujo interesse em teste automatizado é poder examinar e controlar suas interações com o SUT |
| [[wiki/sources/indirect-input-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição de **indirect input**: valor que o SUT recebe de um DOC (retorno, parâmetro out, exceção) e que exige um ponto de controle — tipicamente um Test Stub — para ser injetado no teste |
| [[wiki/sources/test-double-xunitpatterns-meszaros]] | **Fonte primária** da taxonomia de Test Doubles — a página canônica `Test Double` de **Gerard Meszaros** no xUnitPatterns.com (versão preliminar do capítulo do livro *xUnit Test Patterns*, 2007). Até agora a wiki só tinha o relato secundário de Fowler. Define o termo guarda-chuva ("Impostor"): substituir um **DOC** (componente-dependência real) por um "equivalente específico para teste" que só precisa expor a **mesma API** — analogia do **dublê de cinema** ("fiel o suficiente para a cena"). Fixa o vocabulário formal — **SUT**, **DOC**, **entrada/saída indireta**, **ponto de controle/observação** — e classifica os cinco tipos por *como/por que* se usa: **Dummy** (só preenche assinatura), **Stub** (controla entradas indiretas), **Spy** (Stub que grava saídas indiretas), **Mock** (verifica saídas indiretas — "não é Stub + asserção"), **Fake** (implementação simplificada, nem controle nem observação). Alertas: sempre ter ao menos um teste sem double; não substituir o que se quer verificar; excesso de doubles → Fragile Tests |
| [[wiki/sources/test-stub-xunitpatterns-meszaros]] | Fonte primária dedicada à variação **Test Stub** (xUnitPatterns.com, Meszaros) — ponto de controle das entradas indiretas do SUT, sem verificar saídas. Detalha **Responder** (entradas válidas) vs. **Saboteur** (entradas inválidas/exceções, para testar tratamento de erro) e o padrão **Entity Chain Snipping** (substituir uma cadeia de objetos relacionados por um único stub). Site original indisponível na ingestão; conteúdo reconstruído via proxy de leitura, não confirmado como transcrição 100% literal |
| [[wiki/sources/depended-on-component-doc-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **DOC** (depended-on component): classe individual ou componente de granularidade grossa do qual o SUT depende, tipicamente por delegação via chamadas de método; a motivação formal para o Test Double é poder **examinar e controlar** as interações do DOC com o SUT para obter cobertura de teste completa |
| [[wiki/sources/control-point-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **control point**: como o teste pede ao SUT para fazer algo — cobre fixture setup/teardown e a fase de exercise SUT, não só a injeção de indirect input; alguns control points existem estritamente para os testes e não devem ser usados pelo production code, pois bypassam validação de entrada ou encurtam o ciclo de vida normal do SUT/DOC |
| [[wiki/sources/fixture-setup-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **fixture setup**: a fase que estabelece as precondições ("before" picture) antes do SUT poder ser exercitado; define **test fixture**/**test context** como o conjunto coletivo de objetos e estado que essa fase produz — o palco onde control points/Test Doubles entram em cena |
| [[wiki/sources/sut-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **SUT** (system under test): sempre definido a partir da perspectiva do teste (papel relativo, não propriedade fixa do código), com escopo que escala pela granularidade — classe/objeto/método (**CUT**/**OUT**/**MUT**) em unit tests, aplicação inteira ou subsistema (**AUT**) em customer tests |
| [[wiki/sources/unit-test-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **unit test**: o critério é o **tamanho do SUT** ("subconjunto muito pequeno do sistema geral", possivelmente irreconhecível a quem não constrói o software), não a técnica de teste usada; contraste formal com **customer test** (derivado dos requisitos, verificável pelo cliente); em XP também chamado de **developer test** ou **programmer test** |
| [[wiki/sources/test-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros), o mais básico de todo o catálogo: define o próprio termo **test** — um procedimento, manual ou automatizado, que verifica que o SUT se comporta como esperado; frequentemente chamado de **test case** |
| [[wiki/sources/test-case-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test case**: geralmente sinônimo de **test**, mas no XUnit também nomeia a **Testcase Class** — que é na verdade uma **Test Suite Factory** e o lugar onde se agrupam **Test Methods** relacionados |
| [[wiki/sources/replace-dependency-with-test-double-xunitpatterns]] | Test Refactoring do xUnitPatterns.com (Meszaros) que conecta a taxonomia de Test Double ao "como fazer": três decisões ortogonais — mecanismo de substituição (**Dependency Injection**, melhor para unit tests, vs. **Dependency Lookup**, melhor para customer tests), papel do double (Fake/Stub/Mock, conforme uso no teste) e técnica de construção (Hard-Coded vs. Configurable). Em linguagens estaticamente tipadas, normalmente exige antes um **Extract Interface** [Fowler] |
| [[wiki/sources/xunit-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **xUnit**: qualquer Test Automation Framework de unit testing baseado no padrão do **JUnit ou SUnit** — nomeia SUnit, framework caseiro de Kent Beck em Smalltalk, como o segundo ancestral de referência da família, lacuna que nenhuma outra fonte da wiki preenchia |
| [[wiki/sources/test-fixture-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição do próprio termo **test fixture** (= **test context**): tudo que precisa estar em vigor para rodar um teste e esperar um resultado específico; acrescenta que em **JUnit e seus ports diretos** esse conceito é mantido separado da **Testcase Class** que o cria — o fixture é produto da fábrica, não estado embutido nela — e confirma, de fonte dedicada, que configurar o fixture é a primeira fase do **Four-Phase Test** |
| [[wiki/sources/extreme-programming-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com (Meszaros) que isola a definição mais genérica do próprio termo **eXtreme Programming**: metodologia ágil que destaca pair programming, testes unitários automatizados e iterações curtas — contrasta com a riqueza já registrada em [[wiki/concepts/extreme-programming]] via Fowler (TDD, C3, YAGNI) |
| [[wiki/sources/there-is-always-an-exception-xunitpatterns]] | Sidebar do xUnitPatterns.com (Meszaros): a única exceção conhecida à regra fundamental de um **Testcase Object** por **Test Method** — **NUnit** 2.x e **TestNG** reutilizam uma única instância da Testcase Class entre testes; James Newkirk (coautor do NUnit 2.0) admite que isso cria um **Shared Fixture** implícito, causa de **Erratic Test**; Martin Fowler escreveu um artigo dedicado defendendo a abordagem do JUnit |
| [[wiki/sources/testcase-object-xunitpatterns]] | Verbete da categoria **XUnit Basics** do xUnitPatterns.com (Meszaros) dedicado ao próprio termo **Testcase Object**: cada teste é um objeto **Command** [GOF], com método `run` padrão; despacho do Test Method correto via **Pluggable Behavior** [SBPP] + reflection; primeiro exemplo visual da wiki de **Test Tree Explorer** (JUnit no Eclipse) — fecha a lacuna de fonte primária isolada sinalizada em [[wiki/sources/testcase-class-xunitpatterns]] |
| [[wiki/sources/command-xunitpatterns]] | Segunda entrada da categoria **External Patterns** do xUnitPatterns.com ingerida na wiki, depois de [[wiki/sources/decorator-xunitpatterns\|Decorator]]: verbete curtíssimo que cita a definição canônica do [[wiki/concepts/command-pattern\|Command]] do [[wiki/entities/gang-of-four\|GOF]] ("encapsulate a request as an object..."), sem elaboração própria de Meszaros — fecha a lacuna de fonte primária isolada para o padrão já aplicado ao Testcase Object em [[wiki/sources/testcase-object-xunitpatterns]] |
| [[wiki/sources/adapter-xunitpatterns]] | Entrada da categoria **External Patterns** do xUnitPatterns.com ingerida na wiki: verbete curtíssimo que cita a definição canônica do [[wiki/concepts/adapter-pattern\|Adapter]] do [[wiki/entities/gang-of-four\|GOF]] ("convert the interface of a class into another interface clients expect..."), sem elaboração própria de Meszaros — fecha a lacuna de fonte primária isolada para o padrão já aplicado ao Fit em [[wiki/sources/test-fixture-fit-xunitpatterns]] |
| [[wiki/sources/enderecos-ip-dns-dominios-https-aws-fernanda-kipper]] | Fernanda Kipper amarra os fundamentos de endereçamento da internet a uma configuração prática de deploy na AWS. Teoria com analogias: **endereço IP** (sequência que identifica o dispositivo — "rua + número"; IPv4 com 4 octetos 0–255 e teto de ~4,3 bi, esgotando → IPv6), **domínio** (nome personalizado + TLD; TLD diferente = domínio diferente), **DNS** ("agenda telefônica" que resolve domínio → IP) e **HTTP vs HTTPS** (o *Secure* adiciona criptografia e certificado SSL, que só prova ser dono *daquele* domínio — não a marca esperada; mitiga Man-in-the-Middle). Hands-on: configura `kdev.xyz` no **Route 53** (hosted zone → troca de name servers na GoDaddy → propagação DNS), aponta para site estático no **S3** (só HTTP) e adiciona HTTPS via certificado no **ACM** (validação por CNAME) + distribuição **CloudFront** com redirect HTTP→HTTPS. Site real da autora hospedado na Vercel |
| [[wiki/sources/busca-linear-e-binaria-giovana]] | Aula introdutória (Giovana / Alura) sobre algoritmos de busca: **busca linear** (elemento por elemento, O(n)) vs. **busca binária** (divide o intervalo pela metade, O(log n), exige array ordenado). Ancora a teoria em analogias físicas antes do código — achar a página 310 num livro de 423 páginas (linear ~310 etapas, binária 4) e um array de 8 elementos — e implementa ambos em JavaScript com **contador de etapas** (7 vs. 3). Fecha com a derivação da complexidade logarítmica (`2^x = n`, base 2 do logaritmo binário) e tabela de crescimento (8/64/128 elementos). Método explícito: teoria no papel antes do código; a linguagem é a "última coisa com que se preocupar" |
| [[wiki/sources/precificacao-ancoragem-anthropic-opus-5-lancamento]] | Canal de negócios (autor não identificado) usa o lançamento do **Opus 5** da Anthropic como aula de **ancoragem de preço**: o Opus "parece barato" porque é ancorado ao **Fable** (premium caro), não ao Sonnet — a mesma jogada do iPhone Pro Max. Motivada por pressão do mid-tier (Kimi K3 US$ 0,92 vs Fable US$ 2,13 no Cline; Grok 4.5). Conclusão de posicionamento: o **Opus virou o "novo Sonnet"**, o Fable é a nova âncora, e o tier barato (Haiku) está sendo abandonado para open source a ~1/10 do preço. Moral: só se "brinca com percepção de valor" em vendas quem também é bom tecnicamente — a época de "só lábia" acabou |
| [[wiki/sources/comandos-basicos-linux-todo-dev-precisa-conhecer-galego]] | Augusto Galego: comandos básicos de shell que todo dev deve **reconhecer** (não decorar). Tese central — você precisa conhecê-los porque **é assim que as IAs manipulam seu computador**: a harness do Claude Code roda `cat`/`echo`/`grep`/`sed` nativos e envia o output ao servidor da Anthropic ("puro suco da harness"); e ~90% dos servidores rodam Linux/Unix (SSH, CI/CD). Cobre terminal, navegação (`pwd`/`ls`/`cd`/`mkdir -p`), leitura/escrita sem editor (`touch`/`echo >`/`>>`/`cat`), `cp`/`mv`/`rm -rf` (com aviso), variáveis de ambiente (`.env`/`export`/`.zshrc`), permissões (`chmod +x`/`sudo`), `grep -inr`, pipe operator (`\|`) e `sed`. Patrocínio Abacus |
| [[wiki/sources/git-flow-farsa-solucao-maturidade-rebase-lucas-montano]] | Continuação de "Git Flow é uma farsa" (Lucas Montano): entrega a "solução" prometida mas defende que **não existe processo universal**. Enquadra o hype de Git Flow como **cargo cult** elevado a "padrão industrial" por influenciadores ("modificadores de cultura" — mesmo caso de squads-do-Spotify); núcleo do vídeo é **maturidade** (buscar princípios, adaptar-se ao processo da empresa). Sua solução para **times pequenos** (4 anos de uso, admitidamente não-escalável): fluxo **só-`main`** (trunk-based) com CI como **single command deploy** frictionless, um dono por entrega, e integração por **rebase** (evita o "subway train from hell", gera fast-forward merges). O rebase-flow depende de ownership centralizado → não escala (bus factor) |
| [[wiki/sources/code-review-morreu-uncle-bob-push-force-prod-lucas-montano]] | Lucas Montano sobre a repercussão do post de Uncle Bob ("não leio mais o código dos meus agentes"): declara-se alinhado ("code review morreu quando começamos a produzir 10.000 linhas/dia") e revela sua prática de *push force* direto em prod (SSH+Claude Code na VPS). Tese central: estratificar o code review por **porte de empresa** — em projeto solo, revisar cada linha da IA é red flag (falta quality gate); em time grande, review sobrevive por **contexto** (arquitetura/padrões/requisitos) e pelo conflito accountability individual × substituibilidade (bus factor). Fecha com o comercial que vibe coda e "vira TI" e o Jira interno vibe-codado por um QA, revertido porque a manutenção consumia a capacidade do time. Cita Gergely Orosz (code review "desaparecendo") e Felipe Regazio ("business manda em TI") |
| [[wiki/sources/pull-requests-por-que-falham-alternativas-sem-pr]] | Vídeo (autor provável Lucas Montano, não confirmado) em duas partes sobre PR: **por que falham** — tempo de revisão humana não escala com o tamanho (200 e 2.000 linhas recebem a mesma janela de ~20-30min), tamanho ótimo ~100-300 linhas, cadência diária/2x-dia via "inventário é custo" (Reinertsen), fast follow e draft PR como técnicas anti-inventário; e **alternativas sem PR** relatadas de terceiros — pair/mob programming (~1,6x velocidade, não 2x) + trunk-based development com pipeline de testes de integração como gate + feature flags para rollout progressivo. O autor declara que, mesmo achando o modelo sem-PR válido, pessoalmente ainda abriria um PR |
| [[wiki/sources/extrair-melhor-codigo-de-agentes-ia-planejamento-plan-mode-skills]] | Vídeo (Verdent AI): o "erro nº 1" ao usar IA é deixá-la codar sem planejar — três correções demonstradas refatorando gateways de pagamento (Stripe/Abacate) com Strategy: prompt específico + contexto, modo plan (especificação revisável antes de codar) e skills (injeção de contexto contra alucinação e repetição) |
| [[wiki/sources/potencial-programador-atitude-mindset]] | Lucas Montano "valida em código" o artigo de Gregor Ojstersek sobre potencial de engenheiros: atitude/mindset acima da tech skill, 3 traços (ownership, drive, team player), efeito multiplicador — mas conclui que na sua ponderação a tech skill segue dominante |
| [[wiki/sources/cache-vs-buffer-diferenca-conceitual]] | Bernardo Lobato: cache e buffer só têm em comum armazenar dados temporariamente — cache guarda cópias pela expectativa de **reutilização** (olha pro passado), buffer absorve **diferença de velocidade** produtor/consumidor e descarta após consumo (olha pro presente); mesma ideia do hardware (cache L1/L2/L3, buffer de I/O) à arquitetura distribuída (Redis, filas Kafka/SQS, streaming); buffer pool é cache apesar do nome |
| [[wiki/sources/escalar-para-um-milhao-de-usuarios]] | Augusto Galego (inferido): aula gratuita reconstruindo o capítulo "de zero a milhões de usuários" de Alex Xu — desenho incremental guiado por SPOF/gargalo (1 servidor → banco → cluster+LB → réplicas write/read → cache → CDN → stateless+NoSQL de sessões → filas/workers → tooling → multi-região) |
| [[wiki/sources/arquitetura-de-sacrificio]] | **Sacrificial Architecture** (Martin Fowler, 2014): jogar fora uma base de código **não é fracasso** — "o melhor código que você escreve hoje é o que vai descartar em alguns anos". Escolha *deliberadamente* uma arquitetura que será substituída (crescimento exponencial invalida decisões: eBay Perl→C++→Java; regra do "10×" do Google). Cedo priorize flexibilidade sobre performance; **não** abandone a qualidade interna (modularidade permite sacrificar módulos, não o sistema todo); cuidado com amortização contábil; **monolito** é melhor arquitetura de sacrifício que microsserviços (distribuição+assincronia = complexidade cedo demais), desmontado depois via strangler fig; quem escreveu o código é quem decide sacrificá-lo |
| [[wiki/sources/como-usar-ia-para-aprender-programacao-sem-atrofiar]] | Como usar IA no estudo de programação sem prejudicar o aprendizado: a **dificuldade desejável** (atrito/esforço) é o que cria conhecimento durável, então IA como *muleta* gera **atrofia cognitiva**, mas IA que *gera* dificuldade calibrada potencializa. Prós (personalização, democratização, multimodalidade) e contras (informações falsas, atrofia) do estudo com IA, e 4+1 dicas que preservam o esforço: questionários que acham gaps, apostilas de exercícios, questionar o *porquê* do código, desafios sem resposta e testes de borda sem apontar o erro |
| [[wiki/sources/monolito-modular-transicao-mvp-empresa-madura]] | Monolito modular como etapa entre o MVP simples e a empresa madura: microsserviços eliminam o código espaguete por impossibilidade estrutural (serviço não chama função de outro, só via rede/API), mas essa troca só compensa com razão real de hardware/escala; o monolito modular captura o isolamento sem o custo — um artefato, um banco, módulos que se comunicam por contratos/Ports & Adapters — e deixa a extração futura para microsserviço reduzida a trocar o transporte (função → gRPC) |
| [[wiki/sources/escalar-leituras-banco-de-dados-entrevista-tier-s]] | Vídeo 1 da série de System Design de Pedro Camaforte (base num artigo de Lucas Faria): como **escalar leituras** de banco em entrevistas Tier S, como uma escada de custo crescente que só se sobe quando o degrau anterior não basta — índices + connection pooling (~80% dos casos) → read replicas (200-300k+ req/s, tradeoff de replication lag) → cache (hotspots e queries caras, tradeoff de invalidação) → CDN (arquivos estáticos). O erro que elimina 90% dos candidatos: atacar arquitetura sem entender o contexto (volumetria, hotspots, criticidade). Caso canônico: encurtador de URL |
| [[wiki/sources/por-que-code-bases-degradam-estrategias-code-rot]] | Por que toda code base se degrada (code rot / entropia) e como conter: a degradação é o estado natural (requisitos sobre arquitetura estática, perda de contexto entre equipes, hotfix sob pressão, casos não previstos). Sinais: atraso crônico, testes flaky, "classes super-homem" (God Object) e "Devs Gandalf" (bus factor = 1). Contramedidas majoritariamente organizacionais: nunca alocar 100% da capacidade (~20% de folga — Reinertsen), regra do escoteiro no PR, medir o *erro* de estimativa, code owners, testes de integração como critério de aceitação; secundárias: feature freeze, análise estática com ressalva da Lei de Goodhart, ADRs. "Qualidade é uma prática, não uma feature" |
| [[wiki/sources/paradoxo-da-aceleracao-ia-produtividade-metricas]] | 93% dos devs usam IA mas a produtividade da empresa sobe só 10% (Faros AI): individualmente +21% de tarefas e ~2x PRs, mas o code review sobe 91% e vira o gargalo — o "paradoxo da aceleração". 95% se sentem mais produtivos produzindo código de qualidade menor; a IA amplifica sem julgamento (júnior +26–56%, sênior em legado zero/negativo — survey Pragmatic Engineer). Cura: medir outcome (bug rate, ciclo de review), não output |
| [[wiki/sources/seis-design-patterns-mais-usados-na-pratica]] | Os seis design patterns mais usados no mundo real segundo o autor, cada um com analogia do cotidiano: Observer (sino do YouTube), Factory (pedido de pizza), Singleton (elevador do prédio), Decorator (filtros do Instagram), Strategy (rotas do GPS) e Adapter (adaptador de tomada); nota como os patterns interagem entre si e alerta contra aplicar pattern sem problema real |
| [[wiki/sources/solid-principles-in-pictures-ugonna-thelma]] | Artigo original (Medium, 2020, Ugonna Thelma) por trás das ilustrações de robôs usadas no vídeo já ingerido — definições formais dos 5 princípios SOLID e o exemplo textual Coffee/Cappuccino/Water para LSP |
| [[wiki/sources/principios-solid-ilustrados]] | Vídeo que percorre os cinco princípios SOLID via ilustrações de robôs ("SOLID Principles in Pictures"), com exemplos de processador de pagamentos, ORM e extensões de navegador; propõe um "efeito dominó" entre os princípios e credita a Robert C. Martin (1996, não confirmado) a generalização de OCP+LSP em Dependency Inversion |
| [[wiki/sources/design-pattern-observer-codigo-fonte-tv]] | Código Fonte TV: Observer em TypeScript/Deno, dois exemplos — genérico (Subject/Observer com subscribe/notifyAll) e notificação de vídeo do YouTube com dois tipos de observer (Subscriber e Feed) reagindo ao mesmo evento |
| [[wiki/sources/uuid-quando-usar-pergunta-diogo]] | Resposta a uma pergunta de espectador sobre quando usar UUID: evita colisão de chave ao consolidar bases shardeadas/multi-origem, e dificulta ataques de enumeração de recursos (IDOR) em APIs REST; contra isso pesa espaço (16+ bytes), comparação manual difícil e performance; recomendação prática é híbrida — sequência interna (int) para joins + UUID/hash só nas tabelas expostas por rota, sem substituir autorização de verdade |
| [[wiki/sources/codigo-gerado-por-ia-mais-falhas-seguranca-degradacao-iterativa]] | Código gerado por IA tem ~2,77x mais falhas de segurança que código humano (CodeRabbit, Veracode); relatório Black Duck mostra 107% de aumento de vulnerabilidades por codebase em um ano; paper mostra que refinamento iterativo com IA piora a segurança (+37,6% de vulnerabilidades críticas após 5 rodadas), mesmo pedindo foco em segurança no prompt; propõe SAST no delta, limite de iterações, testes de segurança como contrato prévio e review em contexto limpo |
| [[wiki/sources/toolkit-aws-servicos-essenciais-para-aplicacoes-escalaveis]] | Tour do "80/20" da AWS sem abrir o console: EC2 (paga por tempo, não por uso) vs. Lambda (paga por execução, incluindo I/O ocioso) vs. Fargate; ECS e Elastic Beanstalk como camadas de orquestração/PaaS; ALB (L7) e API Gateway como roteamento; Step Functions como o caso mais extremo de vendor lock-in; RDS e DynamoDB; passagem rápida por SQS, SNS, CloudWatch, Secrets Manager, CloudFront e Amplify |
| [[wiki/sources/resolvendo-3-problemas-classicos-entrevista-coding-dsa]] | Três problemas clássicos de entrevista resolvidos do zero: Longest Consecutive Sequence (array + hash set, O(n) contra O(n log n) por ordenação), Top K Frequent Elements (hash map + bucket sort por frequência, O(n) contra O(n log n)), Reverse Only Letters (two pointers, O(n)) — ênfase em por que a explicação do raciocínio vale mais que a resposta |
| [[wiki/sources/binary-search-em-5-minutos]] | Vídeo curto: por que binary search exige array ordenado e chega em O(log n) contra O(n) da busca linear; implementação com two pointers em vez de recursão com recriação de array; resolvido ao vivo no LeetCode em menos de 5 minutos |
| [[wiki/sources/infraestrutura-como-codigo-cdk-aws]] | Por que configurar infraestrutura clicando no console AWS não é reproduzível nem documentado; panorama de ferramentas de IaC (Terraform/OpenTofu, CloudFormation, CDK, Pulumi); demo ao vivo de um bucket S3 + Lambda via AWS CDK em TypeScript (`cdk deploy`/`cdk destroy`) |
| [[wiki/sources/react-reconciliacao-memo-usememo-usecallback]] | Algoritmo de reconciliação demonstrado no React DevTools Profiler (renderizar ≠ tocar o DOM real); `React.memo` e as 4 situações onde compensa; igualdade referencial/shallow compare quebrando `memo` com funções e objetos recriados; `useCallback` com forma funcional de setState para remover dependências; `useMemo` para cálculo caro e para estabilizar referência de objetos |
| [[wiki/sources/sharding-charging-fragmentacao-banco-de-dados]] | Renato Augusto, continuação da playlist de System Design: sharding de banco de dados de ponta a ponta — escolha de shard key (com dois exemplos de má distribuição: `created_at` e faixas fixas de `user_id`), hash-based sharding com módulo passo a passo, consistent hashing, problema da celebridade, cross-shard operations resolvido com cache, transações distribuídas resolvidas com Saga, e a tese de que sharding pressupõe decomposição por DDD/microsserviços |
| [[wiki/sources/autenticacao-moderna-senha-sessao-jwt-oauth-mfa-passkeys]] | Vídeo de ponta a ponta sobre autenticação moderna: authn vs. authz, password hashing (work factor, salt), erros de login (mensagens genéricas, rate limiting, SQLi), sessões (session fixation, invalidação ao trocar senha, Redis), JWT (HMAC vs. RSA/ECDSA, rotação de refresh token), OAuth/PKCE (open redirect, state), OIDC (nonce, escopos), MFA (step-up authentication), passkeys e CORS mal configurado |
| [[wiki/sources/ha-vs-ft-alta-disponibilidade-tolerancia-a-falha]] | Aula curta: distinção entre HA (topologia ativo-passivo — banco primário/secundário com failover e janela de indisponibilidade durante o switch) e Tolerância a Falha (topologia ativo-ativo — nós idênticos já servindo tráfego em paralelo, sem janela perceptível); FT não é 100% de disponibilidade (retry após erro pontual já cai no lado saudável) e custa estruturalmente mais que HA |
| [[wiki/sources/rto-rpo-recovery-time-point-objective]] | Aula curta: RTO (tempo de recuperação) e RPO (dado tolerável de perda) como indicadores focados em desastre que devem ser definidos a partir do negócio antes da arquitetura — exemplo de custo de downtime ($1.000/minuto) e tolerância a RPO radicalmente diferente entre sistema financeiro, e-commerce e microsserviço de catálogo |
| [[wiki/sources/sre-capacidade-observabilidade-confiabilidade-custo]] | Aula introdutória: cinco pilares de "sucesso" na visão de um SRE — planejamento de capacidade (alimentado por observabilidade), observabilidade (traceability fim-a-fim), otimização de custo (às vezes gastar mais para perder menos), Release Engineering (estratégias de deploy) e segurança; fecha com confiabilidade como guarda-chuva (consistência, durabilidade, tolerância a falhas, previsibilidade, disponibilidade de recursos) |
| [[wiki/sources/cinco-escolas-programacao-com-ia]] | Mano Deivin: cinco "escolas" de programação com IA organizadas no "autonomy slider" de Karpathy — copiloto, delegação total/spec-driven, "na unha" (Peter Naur), loop sem supervisão (Ralph Loop); DHH e Antirez trocaram de "anti-agente raiz" para agent-first em ~6 meses; distinção de Antirez entre automatic programming e vibe coding |
| [[wiki/sources/codificacao-de-caracteres-ascii-iso-8859-1-unicode]] | Aula curta do professor Olibário: por que ASCII usa só 7 dos 8 bits (0–127), limitações sem acentos/alfabetos não latinos, ISO-8859-1/Latin-1 como extensão de 8 bits (0–255) idêntica a ASCII até 127, Unicode/UTF-8 como solução universal; fecha com exercício de decode ASCII (`66 69 67 65` → "BECA") |
| [[wiki/sources/testes-de-seguranca-pentest-com-claude-code-pulsar-saas]] | Vlog em primeira pessoa: dev sem background em segurança usa o Claude Code como "professor" para autopentest do Pulsar (SaaS pessoal) — nove perguntas cobrindo autenticação/logout, IDOR, CSRF, XSS/SQLi, abuso de regra de negócio via API, vazamento em mensagens de erro, rate limiting, dependências vulneráveis e segredos no histórico de git; método de seis passos para prompt de segurança eficaz |
| [[wiki/sources/vibe-coding-env-exposto-idor-account-takeover-rce-loja-ia]] | Pentester demonstra cadeia de ataque completa (lab controlado) contra loja fictícia construída via vibe coding (Cursor/Lovable/Claude Code): `.env` exposto (achado via dirsearch) → IDOR em pedidos → IDOR em perfil vazando chave de integração → account takeover sem senha → escalonamento a admin por enumeração de IDs no Burp Intruder → RCE via upload de plugin sem validação; menos de 10 minutos ponta a ponta |
| [[wiki/sources/ddos-sim-flood-servidor-find-my-saas]] | Post-mortem em primeira pessoa: SYN flood de 260 milhões de requests em um dia contra um SaaS pequeno atrás de Cloudflare — modo Under Attack desativado, proxy reverso (Traefik via Coolify) com bug de CPU/memory leak auto-atualizado durante o próprio incidente; servidor não recuperado, reconstruído do zero com firewall → Docker → proxy nessa ordem |
| [[wiki/sources/openid-connect-oidc-autenticacao-alem-do-oauth]] | Percurso do **OpenID original** (2005, identidade via URL + descoberta HTML, descontinuado ~2014) ao **OpenID Connect** (2014, camada de autenticação em JSON sobre o OAuth 2, ID Token em JWT) — contrasta com **SAML** (mesma época, confiança formal corporativa vs. descentralizada sem governança do OpenID, por isso o SAML sobreviveu). Fluxo completo do OIDC; insiste que autenticação deve sempre passar pelo client/navegador, nunca pela API como proxy (antipadrão **ROPC**); fecha explicando por que interceptar o `code` em SPA exige PKCE |
| [[wiki/sources/pkce-proof-key-code-exchange-spa-mobile]] | PKCE (RFC 7636) resolve o problema do client secret dinâmico em SPA/mobile — `code_verifier` gerado no cliente, hash (`code_challenge`) enviado na autorização, `code_verifier` original revelado só na troca do código por token; substitui o Implicit Flow (deprecated, token na URL) e é obrigatório no OAuth 2.1 para todos os clients |
| [[wiki/sources/rfc-7636-pkce-oauth-public-clients]] | Texto normativo completo do RFC 7636 (IETF, 2015), traduzido PT-BR — ABNF exata do `code_verifier` (43-128 chars), `S256` como MTI vs. `plain` desaconselhado, razão para não usar salting no `code_challenge`, e regras de retrocompatibilidade servidor/cliente |
| [[wiki/sources/refresh-token-pattern-access-token-de-curta-duracao]] | Bernardo Lobato: por que Access Token JWT de longa duração (ex.: 1 ano) é falha de segurança — padrão access token curto (stateless) + refresh token longo (stateful, cookie `HttpOnly`, revogável) trocados via endpoint dedicado no `401`; refresh token rotation com reuse detection, fingerprinting de dispositivo e o trade-off de "janela de exposição" |
| [[wiki/sources/microsservicos-do-zero-deadlock-2pc-saga-cqrs]] | Aula didática que constrói incrementalmente o percurso clássico de microsserviços: deadlock por banco compartilhado → banco por serviço → quebra de atomicidade → two-phase commit → gargalo de coordenação → Saga Pattern via fila (RabbitMQ)/event-driven → CQRS com read/write split e trade-off de replication lag |
| [[wiki/sources/clean-architecture-arquitetura-centrada-no-dominio]] | Vídeo (inglês, traduzido) comparando 3-tier vs. Clean Architecture via app de lembretes — explica por que Clean Architecture é "domain-centric": lógica de negócio dividida em Application (use cases) + Domain (entidades/regras), banco na infrastructure layer, Dependency Rule via interfaces definidas por dentro e implementadas por fora |
| [[wiki/sources/arquitetura-limpa-na-pratica]] | Livro completo (Otávio Lemos, 2022) ensinando Clean Architecture via estudo de caso TypeScript (theWisePad): genealogia DCI/BCE/Hexagonal, Regra de Dependência, Either monad para erros, Value Objects auto-validados, crítica a ORM/Active Record, e casos reais de adoção (Netflix, Uber, iFood) |
| [[wiki/sources/delay-tv-aberta-vs-youtube-live-latencia-streaming]] | Por que uma live de futebol no YouTube chega atrasada em relação à TV aberta — buffer de leitura antecipada como principal causador de latência (segundo doc. do YouTube), radiodifusão sem sessão individual por espectador na TV aberta, modos de latência do YouTube (normal/baixa <10s/ultra baixa <5s) |
| [[wiki/sources/email-address]] | Endereço de e-mail via RFC 5322/5321: `local-part@domain`, parte local case-sensitive na spec mas case-insensitive na prática, sub-addressing (`+tag`) formal via RFC 5233, domínio via regras LDH e resolução por registros MX; internacionalização (EAI/SMTPUTF8) permite UTF-8 completo; sintaxe válida não prova que a caixa existe |
| [[wiki/sources/14-habitos-desenvolvedores-altamente-produtivos]] | Zeno Rocha: 14 hábitos de dev produtivo em 5 categorias — JOMO contra FOMO tecnológico, ensinar como forma de aprender, consistência (jogo infinito) > intensidade, código para o "eu futuro", visão de negócio (problema XY), triagem de side project em 6 perguntas, Mario vs. Sonic (tempo de casa), ouvir para entender, 5 razões para subestimar tarefas, especialista vs. generalista, e a dicotomia estoica do controle |
| [[wiki/sources/full-text-search-mysql-postgresql]] | `LIKE '%termo%'` é a intuição errada de busca — falha em relevância (substring de caracteres, não palavras) e em performance (full table scan); Full-Text Search resolve os dois via índice invertido — `FULLTEXT INDEX`/`MATCH AGAINST` no MySQL, `tsvector`/`tsquery`/`GIN` no PostgreSQL (que ainda entende plural/singular e sinônimos via lexema/tesauro) |
| [[wiki/sources/indice-de-banco-de-dados]] | O que é um índice de banco de dados e por que existe — demonstração visual de B-tree se reordenando e busca em O(log n); B-tree (padrão, range) vs. hash (match exato, O(1)) vs. composto vs. único/não único vs. parcial vs. full-text vs. espacial; regra de ouro: índice é ditado pelo padrão de acesso |
| [[wiki/sources/como-um-banco-de-dados-funciona-por-dentro]] | Caminho completo de uma escrita num banco relacional via exemplo de Pix: páginas → buffer pool (buffer hit/miss, dirty pages) → WAL (commit responde antes da página final) → transação/atomicidade → locks + MVCC → isolation levels (Read Committed vs. Repeatable Read) → índice como dado com custo de manutenção → vacuum/compaction → checkpoint/recovery; fecha com "banco não é só um arquivo" |
| [[wiki/sources/rapid-release-at-massive-scale-facebook]] | Post do Facebook Engineering (2017): migração de ~700 cherry-picks manuais/dia para push quase-contínuo direto da master, com rollout escalonado (funcionários → 2% → 100%) e o feature-flag interno Gatekeeper desacoplando deploy de release; mobile reduziu ciclo de release de 4 para 1 semana escalando o time 15x sem perder qualidade |
| [[wiki/sources/problema-n-mais-1-graphql-orm-solucoes]] | N+1 em duas camadas — frontend↔backend (via API) e backend↔banco (via ORM lazy loading) — mesmas soluções estruturais (endpoint/query especializada, lista de IDs conhecida, ou JOIN/prefetch); origem do GraphQL na Meta como resposta genérica ao N+1/over-under-fetching entre múltiplos frontends; fecha com relational queries do Drizzle como syntax sugar inspirado no GraphQL |
| [[wiki/sources/aprenda-a-programar-do-jeito-dificil]] | Por que estudar linguagens e conceitos low level (mesmo sem retorno financeiro imediato) traz satisfação pessoal e benefício de carreira no longo prazo — caso pessoal do bot de Discord de Tibia otimizado com concorrência em Go, e da contribuição não remunerada à API TibiaData |
| [[wiki/sources/7-habitos-programador-altamente-eficaz]] | Sete hábitos de programador eficaz: buscar solução por conta própria antes de perguntar, escapar da paralisia do planejamento sem cair em over-engineering, ler código alheio, documentar de forma inteligente (testes como documentação viva), pensar primeiro em abstrações/limites (analogia dos órgãos), perder o medo de código, e bloquear a própria agenda para "entortar o tempo" |
| [[wiki/sources/pipeline-de-renderizacao-do-browser-url-ate-pixel]] | Seis etapas entre digitar a URL e o primeiro pixel: cache → DNS → TCP handshake → TLS → request HTTP → parsing HTML/CSS em DOM/CSSOM → render tree → layout → paint → composite; JavaScript síncrono bloqueia o parser, daí async/defer; cada otimização clássica (minificar, defer, CSS raso, transform/opacity) ataca uma etapa específica |
| [[wiki/sources/database-migrations-sql-cru-vs-orm-drizzle]] | Migrar banco na mão via SSH é considerado errado (não auditável/reproduzível); migrations devem ser versionadas em git e passar por PR/review; demonstração prática de migrate up/down com SQL cru (docker-compose + Postgres local) e com Drizzle ORM (fluxo invertido: schema declarado → migration derivada); mesmo com ORM, migration em tabela grande pode travar produção |
| [[wiki/sources/connection-pooling-pool-vs-polling-serverless]] | Desambiguação poll/pool; pool de conexões deve ser singleton instanciado fora do handler de rota; bug de `client.release()` esquecido vazando a pool aos poucos; connection pooling em serverless (Lambda sem memória compartilhada) via RDS Proxy, "attach database pool" da Vercel, suporte nativo de ORM, ou PgBouncer (com disclaimer de uso não testado pelo autor) |
| [[wiki/sources/anatomia-entrevista-system-design-bigtech]] | Pipeline bigtech de 5 etapas (RH → técnica/LeetCode → system design → fit) e o que cada etapa da sessão de system design (requisitos, BOE, API, esquema SQL+NoSQL, HLD, tradeoffs) está de fato avaliando — compreensão do problema exposta em voz alta, não caixinhas decoradas |
| [[wiki/sources/ia-nao-substitui-sistemas-corporativos-deterministicos]] | Curso de COBOL/mainframe: validador de tarefas via LLM falhou de forma inconsistente por 3 semanas — as 3 IAs (GPT, Claude, Gemini) diagnosticaram "ferramenta de análise semântica usada para análise determinística"; sistemas corporativos (juros, impostos, folha) exigem 100% previsibilidade, não "quase certo"; cortes de projetos de IA não são bolha, são erro de enquadramento (IA substituindo software em vez de interpretar para ele) |
| [[wiki/sources/historia-autenticacao-senha-mfa-oauth-jwt]] | Percurso de 70 anos da autenticação: user ID sem senha (time-sharing anos 60) → senha com hash+salt (Unix, 1976) → MFA (sei/tenho/sou) → segundo fator (RSA SecurID → HOTP/TOTP → U2F/WebAuthn) → biometria (3 gerações) → identidade federada (SSO → OAuth 2.0 → OpenID Connect) → JWT com Access/Refresh Token |
| [[wiki/sources/problemas-de-escopo-aberto-vs-fechado]] | Jogos e redes sociais treinam o cérebro para problemas de escopo fechado (objetivo + caminho previsível); vida real exige operacionalizar problemas de escopo aberto e trocar foco de resultado por ação; "burrice" costuma ser inexperiência, cuja cura é experimentar (base: playlist do Dr. Alok Kanojia) |
| [[wiki/sources/mitos-fable-5-bloqueio-governo-eua-cyberseguranca]] | Código Fonte TV: Mitos e Fable 5 (Anthropic) e GPT 5.6 (OpenAI) — modelos de IA capazes de achar vulnerabilidades de software em escala inédita (falhas de décadas em OpenBSD, FFmpeg, kernel Linux), restritos ao consórcio Glasswing e depois bloqueados pelo governo dos EUA após a NSA relatar sistemas confidenciais comprometidos em horas; jailbreak do Fable 5 documentado (702/7.828 tentativas); Japão (Sakana AI/Fugo) e China (360/Tulong Fang, Zhipu AI/GLM 5.2) já reivindicam capacidade equivalente |
| [[wiki/sources/vale-a-pena-estudar-microsservicos-mesmo-sem-usar]] | Bernardo Lobato: estudar microsserviços vale a pena mesmo sem usar em produção, porque funciona como eixo unificado de aprendizado (bounded context, circuit breaker, saga, observabilidade, mensageria, times autônomos); relato pessoal de retorno ao mercado após anos em monólitos legados; fundamentos como o que permite curar sugestões de IA |
| [[wiki/sources/microsservicos-monolito-first-renato-augusto]] | Renato Augusto: por que não começar um projeto com microsserviços — complexidade sistêmica exponencial (violação de YAGNI), microsserviços escalam times não só sistemas, falta de conhecimento de domínio como motivo principal; DDD/bounded context e Monolith First (Fowler) como resposta; caso Amazon Prime Video (>90% de redução de custo AWS voltando a monolito) |
| [[wiki/sources/monolith-first-martin-fowler]] | Fonte primária do bliki de Fowler (2015): princípio Monolith First, o termo MicroservicePremium, dois argumentos (YAGNI e dificuldade de bounded contexts no início), quatro caminhos práticos de execução e o contra-argumento a favor de começar direto com microsserviços em substituições de sistema |
| [[wiki/sources/loop-engineering-niveis-dev-loop-jogo-mmo]] | Três níveis do dev loop (React → spec driven → humano) e loop engineering como quarta camada; distinção loop fixo (sem side effect) vs. loop criador (roadmap iterativo, risco de perpetuar bugs); caso Ban→Rust e jogo MMO completo construído em um final de semana; quatro perguntas para decidir se vale usar loop |
| [[wiki/sources/loop-engineering-harness-e-a-frase-que-viralizou]] | Pedro Nauke (Compose): loop = 4 peças (objetivo checável, ação, feedback, condição de parada); origem no padrão ReAct (2022/2023); três fatores que destravaram loops longos em 2026 (modelo, harness, estado persistente); correção da frase viral "loop engineering matou harness engineering" — o loop contém o harness, não o substitui |
| [[wiki/sources/loop-engineering-padroes-loop-deterministico-agentico]] | Vídeo 2 da série de Pedro Nauke: divisão **loop determinístico** (reinicia sessão a cada round, precisa de memória transitória em disco, pior com reasoning alto) vs. **loop agêntico** (via `/goal`, compacta em vez de reiniciar, quem julga se terminou é o modelo); teste próprio mostra que breakdown de tasks melhora resultado mesmo em loop agêntico; **padrão judge** (agente separado via stop hook julga se a run terminou, útil com modelos menos densos); **padrão orquestrador** (modelo caro orquestra modelos baratos por tipo de tarefa); gerenciamento de estado via `state.md`; skills que encapsulam spec-driven + report + deep review + PR/squash merge numa run |
| [[wiki/sources/harness-engineering-voce-e-o-harness-nao-o-modelo]] | Frase viral de Peter Steinberger; matemática de erros compostos (0,99ⁿ) em processos de múltiplas etapas; quatro mitigações (verificação, checkpoints, ferramentas, contexto limpo); caso Vercel (remoção de 80% das ferramentas); Ralph Loop (Geoffrey Huntley, 2025); quatro níveis oficiais de loop da Anthropic (turn/goal/time/proactive); doze componentes do harness (sete documentados) |
| [[wiki/sources/harness-anatomia-tecnica-alem-do-claude-md]] | Define harness como tudo ao redor do modelo; distingue user harness (rules/skills/CLAUDE.md) do harness embutido na ferramenta; detalha agent run em cinco partes (assemble de contexto/RAG com user/episodic/semantic/procedural memory, tools, agent loop com limites, guardrails, observabilidade com retries/evals); gradiente de controle por ferramenta (OpenClaw > Codex/Claude Code > Cursor); claim não verificado de Claude Code open source pós-vazamento na Anthropic |
| [[wiki/sources/jspace-cerebro-cloud-antropic]] | Lucas Montano reage à pesquisa "J-Space" da Anthropic: espaço interno de ativações do Claude vinculável a palavras nunca ditas, lido via Jacobian Lens; não é chain-of-thought; tese pessoal do autor de que isso vira base de cobrança/auditoria de agentes |
| [[wiki/sources/system-design-simulador-hotel-booking-replit]] | System design como a competência que a IA não substitui — construção de um simulador de system design via Replit e exercício prático de hotel booking (gargalo no banco → cache → load balancer → réplicas → fila Kafka, nota de IA 58/100) |
| [[wiki/sources/verdades-duras-programador-20-anos-pedro-nauck]] | Pedro Nauck: 5 verdades duras de 20+ anos de carreira — ego não discrimina por senioridade, side projects populares viram maldição de manutenção (caso Docz), reinventar a roda é remix com custo de manutenção, cultura brasileira do "hard worker" normalizou entrega mínima, e overthinking/over-engineering resolve problemas que ainda não existem |
| [[wiki/sources/api-gateway-padrao-essencial-arquiteturas-distribuidas]] | Bernardo Lobato: API Gateway como ponto único de entrada (roteamento, auth, mapeamento de payload, edge functions); API Composition/API Composer para orquestrar e agregar múltiplos endpoints; BFF como Gateway especializado por tipo de cliente; desafios centrais são single point of failure e Gateway virando gargalo por acúmulo de funções de borda |
| [[wiki/sources/como-lidar-com-tarefas-dificeis-sendo-junior]] | André Casciotti: tarefas difíceis parecem mais difíceis do que são — síndrome do impostor ataca em todo nível, tarefas complexas naturalmente vão para seniores; 3 técnicas: seguir o fluxo do código desde a ação do usuário, dividir tarefas até responder "seguro?"/"tenho prazo?", organizar trabalho com lista escrita e progresso visível |
| [[wiki/sources/os-3-estagios-de-maturidade-para-testar-codigo]] | Filipe Deschamps (autoria inferida): três estágios de maturidade para testar código — clicar manualmente na UI, Postman contra API-first/dogfooding no Pagar.me, e testes automatizados em modo watch (Jest); expectativa que quebra expõe vulnerabilidade real de autorização (403 vs 200) e o mesmo teste pega regressão futura sem verificação manual |
| [[wiki/sources/20-melhores-praticas-claude-code-segundo-anthropic]] | ~19 boas práticas de Claude Code atribuídas à documentação oficial da Anthropic: verificação embutida no prompt, descrever resultado e não passos, checkpoints/rewind, gerenciamento de sessões, `/goal`, alocação de modelo por leverage, sandbox para loops não interrompidos, retenção de 30 dias |
| [[wiki/sources/3-pilares-testes-automatizados-produtividade]] | Erick Wendel: 3 pilares — entender a tarefa antes de codificar (loop de confirmação de entendimento), setup de live reload/debug/testes integrados (node --watch/--inspect/--test + launch.json), e decompor tarefa em entrada/processamento/saída + Given/When/Then antes de implementar (exemplo Rinha de Backend); tipagem forte via JSDoc sem TypeScript |
| [[wiki/sources/5-cuidados-antes-de-comecar-a-programar]] | Autoria inferida (Filipe Deschamps): 5 armadilhas de mentalidade ao aprender a programar — bomba de efeito moral (choque de complexidade que paralisa), relação criador-criatura (pedestal técnico), programar sem mirar impacto real, escolher o projeto (com "adrenalina") antes da tecnologia, e desligar autocomplete para não sabotar a spaced repetition |
| [[wiki/sources/kimi-k3-china-mercado-ia-open-source]] | Kimi K3 (Moonshot, 2,8T parâmetros, MoE 896/16 experts, até 75% economia de KV Cache) como estudo de caso: sanções de exportação de chips forçam inovação arquitetural que, ao virar open source, espalha conhecimento de inferência barata — tese central: a camada de aplicação importa mais que o modelo, lock-in em um único provedor não faz sentido |
| [[wiki/sources/8-sistemas-operacionais-explicados]] | Panorama dos 8 SOs mais conhecidos: Windows, macOS, Linux, Chrome OS, Android, iOS, Unix e BSD — propósito, mercado, vantagens e desvantagens de cada um |
| [[wiki/sources/5-dicas-entrevistas-lousa-branca-system-design]] | Full Cycle (Wesley Willians): 5 dicas para entrevista de system design/lousa branca — gerenciar tempo, requisitos core antes de desenhar, plano de capacidade, modelagem de dados/API, e só então o desenho; nunca citar tecnologia que não domina |
| [[wiki/sources/ai-jail-sandbox-para-agentes-de-ia-akita]] | AI Jail (Fábio Akita): sandbox via Bubblewrap para conter agentes de codificação de IA contra supply chain attacks (ex.: npm postinstall malicioso); modelo de 3 camadas — sessão/AI Jail, código/Git, SO imutável; comparação com o opt-out do sandbox nativo do Claude Code |
| [[wiki/sources/pos-graduacao-arquitetura-software-vale-a-pena]] | Renato Augusto: "vale a pena" sem objetivo definido não tem resposta; pós-graduação em arquitetura ensina teoria, não prática, nem em instituições renomadas; vantagens reais são networking, acesso a vagas com exigência de diploma e visão de negócio (churn, CAC, LTV) |
| [[wiki/sources/leetcode-como-se-preparar-entrevistas-coding-anthony-mays]] | Anthony D. Mays (ex-entrevistador big tech): memorize o padrão, não o problema; resposta certa não basta, processo de raciocínio importa mais; ficar travado é esperado; fazer perguntas de esclarecimento é trabalho do candidato, não do entrevistador |
| [[wiki/sources/como-praticar-leetcode-da-forma-certa-anthony-mays]] | Artigo original (2022) de Anthony D. Mays: entrevista é exercício colaborativo, não prova solo; framework "Os Seis Passos" como roteiro de dez etapas de mock interview — cronômetro real, ouvir o problema sem ler o enunciado, estimar Big-O antes de codar, implementar sem pseudocódigo, diário de progresso |
| [[wiki/sources/kiss-yagni-entrega-rapida-qualidade]] | Everton Oliveira: KISS (origem Marinha dos EUA) e YAGNI como os dois princípios que resolvem o dilema velocidade vs. qualidade — exemplo de refactor de validação de status e de repositório com métodos CRUD implementados por precaução |
| [[wiki/sources/analise-curriculos-programador-junior-dicas-ats]] | Reação a currículos reais de candidatos júnior: repetição da stack-alvo para passar no ATS, ausência de GitHub como motivo de descarte explícito, formatação/legibilidade e discurso de "pensar produto" como diferenciais |
| [[wiki/sources/8-tipos-de-javascript]] | Os 8 tipos de JS (`null`, `undefined`, `boolean`, `number`, `bigint`, `string`, `symbol`, `object`); `typeof` vs. `Object.prototype.toString.call()`; `==` vs `===`; default de parâmetro (`undefined`) vs. fallback `\|\|` (qualquer falsy) |
| [[wiki/sources/filosofia-do-design-de-software-introducao]] | Tradução do cap. 1 de *A Philosophy of Software Design*: complexidade como maior limitação real ao escrever software; eliminar vs. encapsular; por que waterfall falha e design incremental funciona; red flags via code review |
| [[wiki/sources/filosofia-do-design-de-software-cap-01-traducao-revisada]] | Segunda tradução do cap. 1 e da 1.1 de *A Philosophy of Software Design* (pelo usuário, com N.T.): mesmo conteúdo, mais fiel; diferenças de tradução, três nomes para "define errors out of existence", N.T. que iguala red flags a code smells |
| [[wiki/sources/filosofia-do-design-de-software-livro-completo]] | Livro completo (22 caps.) de *A Philosophy of Software Design*: information hiding, módulos de propósito geral, camadas/pass-through, definir erros para fora da existência, projetar duas vezes, comentários como ferramenta de design, naming, consistência, tático vs. estratégico — com 3 discordâncias explícitas nomeadas contra Clean Code e o guia de estilo do Go |
| [[wiki/sources/git-rebase-na-pratica]] | Tutorial prático de `git rebase`: reposiciona a base de uma branch de feature na ponta atual da `main`, demonstração ponta a ponta com conflito real (mesmo arquivo alterado nos dois lados) resolvido no editor do VS Code; regra de ouro — rebase só em repositório local, nunca em branch pública/compartilhada |
| [[wiki/sources/ssh-chaves-como-funcionam]] | Chave SSH é par assimétrico (privada nunca sai da origem, pública vai pro `authorized_keys` do destino) e é unidirecional por par — `sshd_config.d` com `PubkeyAuthentication yes` + senha desativada é o padrão de indústria; `~/.ssh/config` cria aliases com `IdentitiesOnly` |
| [[wiki/sources/loop-engineering-planner-critic-grafo]] | "Você não faz o prompt, você desenha o sistema que faz o prompt" — Planner gera prompt+rúbrica dinamicamente para subagentes, Verificador (outro modelo) aprova/rejeita, grafo (nós=LLM, arestas=determinístico) é o nível de abstração |
| [[wiki/sources/graph-engineering-do-loop-ao-grafo]] | "Graph engineering" a partir de um tweet de Peter Steinberger: grafo ensinado do zero (nó/aresta/peso) com exemplos cotidianos (rotina matinal, rede social, funil tráfego→ativação→churn→LTV); "uma métrica nunca é suficiente" (CAC isolado pode subir churn e derrubar LTV); gestão de projeto (épico→história→tarefa) como grafo de dependências, não árvore; fecha com fundamentos como alavanca contra o FOMO de hype semanal |
| [[wiki/sources/graph-engineering-matematica-do-erro-composto]] | Continuação de vídeo sobre Loop Engineering: grafo formalizado com 4 componentes (nós, arestas, estado, verificação), tweet-origem datado (18 de julho); erro composto também nos handoffs entre agentes (85%→44% em 5 saltos); grafo exige verificador por nó, não um único gargalo; paper de GraphRAG como aviso contra tratar grafo como upgrade automático; SDD mapeado 1:1 como grafo não-percebido |
| [[wiki/sources/teste-unitario-integracao-e2e-opiniao]] | Vídeo opinativo: teste nunca previne bug 100%, só regressão; pirâmide de testes é problema de alocação de recursos; sweet spot é teste de integração validando regra de negócio ponta a ponta |
| [[wiki/sources/9-habitos-programador-junior]] | Tom Hombergs + vídeo PT-BR: voluntariar para o desconhecido, comunicar progresso continuamente, escrever para aprender, bloquear agenda, começar do zero após pausa, e fazer tudo por você — não pelo chefe |
| [[wiki/sources/double-spend-double-submit]] | Double spend/double submit são o mesmo problema — camadas complementares: frontend desabilita botão, redirect após POST (PRG), Idempotency Key (hash gerado no servidor + storage compartilhado), e Unique Constraint no banco quando há campo genuinamente único |
| [[wiki/sources/html-vs-markdown-para-agentes-de-ia]] | HTML vs. Markdown como formato de saída de agentes — maior densidade de informação vs. ~20x mais tokens; mais um quality gate real de CI para qualidade de transcrição (Whisper local) |
| [[wiki/sources/como-vender-um-saas-sem-audiencia]] | Build in public já era: viralizar sketch sem parecer propaganda, feature vendível desde o dia zero, conhecer LTV antes do CAC, ser usuário do próprio produto |
| [[wiki/sources/pensamento-estruturado-resolucao-de-problemas]] | Resolver problemas é saber pensar, não experiência ou talento — árvore de decomposição, pensar de trás pra frente, testar hipóteses antes de agir, documentar o que se descobriu |
| [[wiki/sources/3-dicas-colocar-conhecimento-em-pratica]] | André Casciotti: não peça permissão, separe mudanças em partes coesas, use automações pessoais como veículo de prática de baixo risco |
| [[wiki/sources/como-nao-ser-humilhado-no-primeiro-code-review]] | 5 passos para reduzir a fricção do primeiro code review: regra de negócio antes de estilo, revisar com IA sem virar dependência, testar em ambiente externo, não levar comentários pro pessoal, validar em produção |
| [[wiki/sources/pare-de-terceirizar-suas-decisoes]] | Akita: pare de terceirizar decisões de carreira para influencers e de parar de cargo-cultar stack de big tech — skin in the game, antifragilidade e custo afundado |
| [[wiki/sources/3-soft-skills-que-poucos-programadores-dominam]] | Renato Augusto: comunicação persuasiva (gatilhos de urgência/ganância), imagem profissional mesmo em home office, e habilidade de lidar com pessoas (Dale Carnegie) como as soft skills que a IA não substitui |
| [[wiki/sources/tres-caracteristicas-melhor-candidato]] | Randy Nelson (ex-Pixar/Apple): profundidade via maestria em qualquer assunto (não anos de experiência), abrangência (ser interessado, não interessante) e comunicação (tradução na ponta de quem emite) |
| [[wiki/sources/acid-vs-base-garantias-bancos-de-dados]] | ACID (atomicidade, consistência, isolamento, durabilidade) vs. BASE (basically available, soft state, eventual consistency) — o tradeoff corretude/performance vs. disponibilidade/escala, e quando usar cada um |
| [[wiki/sources/vibe-coding-limites-maturidade-profissional]] | Vibe coding brilha em MVPs, protótipos, docs e testes; sistemas sustentáveis e seguros ainda exigem arquitetura, contexto de negócio e julgamento humano — vendê-los como prontos sem isso é ilusão e desonestidade |
| [[wiki/sources/sql-nao-e-banco-de-dados-uncle-bob]] | SQL é linguagem, não banco de dados — a confusão do Twitter na thread de Uncle Bob, e o que um banco relacional faz por baixo (B-tree, WAL, parser, planner) |
| [[wiki/sources/objetos-vs-estruturas-de-dados-clean-architecture]] | Post de blog de Uncle Bob: objeto vs. estrutura de dados como conceitos opostos; por que "Object-Relational Mapper" é nome equivocado; fluxo completo de Clean Architecture numa aplicação web (Controller → Use Case → Entities → Presenter → View) |
| [[wiki/sources/classes-vs-estruturas-de-dados-uncle-bob]] | Post original "Classes vs. Data Structures" (Uncle Bob, 16/06/2019, fonte primária): mesmas definições, mais o exemplo Square/Circle/Triangle (Expression Problem — fácil adicionar tipo vs. fácil adicionar operação) e Dependency Inversion via direção de dependência de arquivo-fonte/recompilação |
| [[wiki/sources/orm-sql-organizacao-regras-negocio-bancos-dados]] | Q&A: ORM inviável com relacionamentos profundos/chaves compostas força SQL direto; stored procedure com moderação; relatório sempre bate em réplica; relacional vs. não relacional depende da necessidade de junções múltiplas |
| [[wiki/sources/chain-of-thought-prompting]] | CoT prompting (Wei et al., 2022) — passos intermediários como exemplares few-shot é uma capacidade emergente de ~100B+ parâmetros; supera GPT-3 fine-tuned no GSM8K via prompting apenas |
| [[wiki/sources/oracle-demite-milhares-anatomia-agente-dba-autonomo]] | Lucas Montano (inferido): layoff de 20-30 mil pessoas na Oracle (motivo alegado: agente de IA substituindo DBAs) usado como gancho para ensinar blueprint de agente autônomo de produção — 5 peças (planner, tool loop, observação, decisão, write-back) + 4 componentes (trigger, whitelist, loop de observação, escape hatch por limiar de confiança); fecha com a tese de que automação só demite quando a empresa não converte o tempo liberado em mais valor |
| [[wiki/sources/microsoft-prompt-engineering-guide]] | Quatro padrões de prompt engineering (Tell/Show/Describe/Remind) + Software 3.0 — guia prático da Microsoft para obter boas completions do Codex/GPT |
| [[wiki/sources/gpt3-language-models-are-few-shot-learners]] | GPT-3 (175B) formaliza in-context learning — aprender tarefas via exemplos no prompt sem atualizar pesos; few-shot rivaliza com fine-tuned SOTA em vários benchmarks |
| [[wiki/sources/logica-de-programacao-quatro-passos]] | Quatro passos para transformar qualquer problema em código: entender, decompor, criar fluxo, traduzir |
| [[wiki/sources/logica-de-programacao-o-que-e-de-verdade]] | Os 5 pilares reais: decomposição, pesquisa, repertório, projetos e intuição — e por que DSA é só parte do todo |
| [[wiki/sources/let-it-crash-nodejs-asynclocalstorage]] | Let it Crash em Node.js sem try/catch — graceful shutdown + AsyncLocalStorage para rastrear contexto por cliente |
| [[wiki/sources/agents-md-vale-a-pena-paper-zurique]] | Paper de Zurique: arquivo de contexto custa +19–20%, mas sem ele alucinação aumenta — manter enxuto com links |
| [[wiki/sources/context-engineering-codebases-grandes-rpi]] | Progressive disclosure + on-demand loading + RPI com memória de longo prazo para refatorações grandes |
| [[wiki/sources/escala-niveis-uso-ia-engenheiros]] | 7 níveis de uso de IA: do negacionista ao arquiteto — o que muda é o modelo mental, não a ferramenta |
| [[wiki/sources/estruturas-de-dados-pratica-array-hashmap-fila-pilha-arvore]] | Array, Hashmap, Fila, Pilha e Árvore — três perguntas para escolher a estrutura certa |
| [[wiki/sources/estruturas-de-dados-algoritmos-big-o-como-escolher]] | Continuação sobre Big O: escolha por operação, estrutura vs. algoritmo, quatro curvas essenciais, trade-off tempo/memória, melhor/pior/caso médio |
| [[wiki/sources/akita-como-aprender-programacao]] | Autodidatas avançam independente do material; copie código por centenas de horas; DSA é a fundação inegociável; Design Patterns são para depois |
| [[wiki/sources/quanto-tempo-aprender-programacao]] | 800–1.000 horas para júnior; cérebro aprende padrões, não sintaxe; o vale do desespero é estrutural — troque prazo por quilometragem |
| [[wiki/sources/como-strings-realmente-funcionam]] | String é slice de bytes + charset + encoding; imutabilidade existe para proteger UTF-8 de corrupção por indexação |
| [[wiki/sources/algoritmo-decode-utf8-com-tdd]] | Continuação prometida do vídeo de strings: implementa `DecodeRune` em Go via TDD (testes importados da stdlib), usando AND/OR/left shift; valida overlong encoding, surrogate pairs e codepoint máximo |
| [[wiki/sources/soft-skills-carreira-tecnologia-eduarda]] | As 6 soft skills que separam quem executa tarefas de quem resolve problemas e cresce na carreira |
| [[wiki/sources/token-anxiety-agentes-ia-comportamento-devs]] | Como agentes de IA com janelas de token estão mudando comportamento e rotina de devs |
| [[wiki/sources/trd-technical-requirements-document]] | TRD traduz PRD em especificação técnica — contratos, NFRs, segurança; distinto de RFC (proposta aberta) e ADR (decisão registrada) |
| [[wiki/sources/architecture-decision-record]] | ADR captura decisões arquiteturais — imutável, datado, versionado com o código; RFC propõe, ADR registra |
| [[wiki/sources/request-for-comments]] | RFC propõe mudanças grandes demais para decidir em silêncio — coleta objeções antes de implementar; RFC aceito gera ADR |
| [[wiki/sources/prd]] | PRD é o artefato de alinhamento estratégico — "por quê" e "o quê" sem entrar em implementação; antecede FRD e TRD |
| [[wiki/sources/frd]] | FRD detalha fluxos funcionais e regras de negócio — derivado do PRD, base para QA e engenharia |
| [[wiki/sources/user-stories]] | User Stories são a unidade mínima de valor em contextos ágeis — Como/Quero/Para + critérios Given/When/Then |
| [[wiki/sources/high-level-design]] | HLD alinha times sobre direção do sistema antes do código — serviços, integrações e fluxo de dados |
| [[wiki/sources/low-level-design]] | LLD remove ambiguidade antes de codificar — schemas, contratos de API, estrutura de classes, sequência de chamadas |
| [[wiki/sources/runbook]] | Runbook é procedimento linear para operações repetíveis — elimina variação humana, reduz MTTR |
| [[wiki/sources/playbook]] | Playbook é árvore de decisão para incidentes com causa desconhecida — guia investigação sob pressão |
| [[wiki/sources/post-mortem]] | Post-mortem blameless analisa incidentes após resolução — 5 Porquês até causa sistêmica, action items com dono e prazo |
| [[wiki/sources/nubank-clojure-datomic-event-sourcing]] | Por que o Nubank escolheu Clojure + Datomic — imutabilidade, event sourcing e DDD como fundação para 100M clientes |
| [[wiki/sources/claude-code-guia-pratico-full-cycle]] | Claude Code na prática — CLAUDE.md, MCP, hooks, plan mode, commands, gestão de contexto e armadilhas de custo |
| [[wiki/sources/claude-code-dicas-worktrees-paralelismo-rotinas-sessoes-remotas-output-estruturado]] | Dicas da documentação do Claude Code: worktrees, cinco modalidades de paralelismo (custo e atenção), rotinas agendadas, Chrome/Playwright, Computer Use, sessões remotas, `/fork` e output estruturado com Zod/Pydantic |
| [[wiki/sources/ia-e-aprendizado-programacao-iniciantes]] | Como usar IA sem parar de aprender — dois perfis, dois extremos, dependência disfarçada e o papel do esforço produtivo |
| [[wiki/sources/profissional-do-futuro-ia-identidade-aprendizado]] | Nexialista, crença de alta eficácia e observador tercerático — o profissional do futuro é o mais adaptável, não o mais atualizado |
| [[wiki/sources/ia-custo-roi-bolha-ou-realidade]] | Custo real da IA com dados — 71% sem ROI, paradoxo de Jevons, AI Washing e por que não é bolha mas curva de adoção |
| [[wiki/sources/conteudo-tecnico-ia-robustez-sistemas]] | CRUD está resolvido, sênior é escasso — o diferencial agora é harness de qualidade e sistemas robustos |
| [[wiki/sources/conteudo-tecnico-ia-hype-sistemas-robustos]] | Hype de IA é produto deliberado do ciclo VC→IPO; FOMO é estratégia; open source garante que a mudança é permanente |
| [[wiki/sources/formacao-ia-devs-aula-01-abertura]] | Abertura do Módulo 1 — LLM, Harness, Spec-Driven, Subagents; instrutores Rodrigo Branas e Pedro Nauke |
| [[wiki/sources/formacao-ia-devs-aula-01-context-harness-engineering]] | Arquitetura do harness: guias vs sensores, system prompt, memória curto/longo prazo, loop agentico como brute-force |
| [[wiki/sources/formacao-ia-devs-aula-02-rules]] | Rules = guardrails sempre no system prompt; agents.md padrão de mercado; CLAUDE.md é o outlier Anthropic; <300 linhas |
| [[wiki/sources/formacao-ia-devs-aula-03-skills]] | Skills = pastas lazy-loaded; só front-matter no system prompt; skills.sh com 100k skills; design.md padrão Google |
| [[wiki/sources/formacao-ia-devs-aula-04-qa]] | Q&A: scaffolding via CLI, refactoring legado por spec-driven, caveman tokens não resolve, mapa de navegabilidade |
| [[wiki/sources/5-dicas-performance-javascript]] | Erick Wendel: Web Streams, evitar Sync, arquitetura assíncrona, OpenTelemetry, Playwright + Artillery |
| [[wiki/sources/formacao-ia-devs-aula-02-mercado-perfil-profissional]] | L0–L4 adoption levels, token maxing, novo perfil dev, pressão de CEOs, paralelismo via worktrees |
| [[wiki/sources/formacao-ia-devs-aula-03-llm]] | LLM = gerador de tokens probabilístico; degradação >400k tokens; reasoning levels; frontier vs open-weight 2026 |
| [[wiki/sources/formacao-ia-devs-aula-04-harness]] | Harness = tudo ao redor do LLM; tool calls; 1 prompt → 40+ ciclos; contexto explícito = menos custo |
| [[wiki/sources/formacao-ia-devs-aula-05-hands-on]] | XML+Markdown template vs prompt vago; meta-prompting; plan mode manual; 3 harnesses comparados |
| [[wiki/sources/formacao-ia-devs-aula-06-qa]] | Q&A: revisão de código com IA, arquitetura importa, legado, juniores, Go como linguagem AI-friendly |
| [[wiki/sources/formacao-ia-devs-aula-01-mcp-parte1]] | MCP arquitetura: host/client/server, JSON-RPC, primitivas tools/resources/prompts — antes não havia padronização |
| [[wiki/sources/formacao-ia-devs-aula-02-mcp-parte2]] | MCPs como sensores do harness; CLI economiza contexto; file system é o padrão de mercado para contexto IA |
| [[wiki/sources/mcp-stateless-fim-do-handshake-server-discover-lucas-montano]] | Anthropic muda spec core do MCP para stateless: fim do handshake obrigatório, método `server discover`, cross-call state via handle assinado pelo servidor — analogia da comanda de restaurante |
| [[wiki/sources/formacao-ia-devs-aula-03-plan-mode]] | Plan Mode: salvar plano em arquivo, guideline de granularidade (1 arquivo → direto, 2-3 → Plan Mode, multi-domínio → SDD) |
| [[wiki/sources/formacao-ia-devs-aula-04-agentes-planejamento]] | SDD completo: Agente PRD → Tech Spec → Tarefas isoladas; PRD é para a IA, não para a empresa |
| [[wiki/sources/formacao-ia-devs-aula-05-qa]] | Q&A: Resume retoma onde parou, padrões de arquitetura ficam em rules, SDD funciona para refactoring e migrações |
| [[wiki/sources/5-principles-that-changed-me-as-a-programmer]] | Logs estruturados são infraestrutura crítica; tech debt Prudente+Deliberado é válido; naming é custo cognitivo permanente |
| [[wiki/sources/5-principios-que-mudaram-como-programador]] | Boy Scout Rule, evitar otimização prematura, código para o mantenedor, YAGNI e "faça a coisa mais simples que poderia funcionar" (XP) |
| [[wiki/sources/cinco-praticas-seguranca-pragmatic-programmer]] | 5 práticas do Pragmatic Programmer: superfície de ataque, menor privilégio, defaults seguros, criptografia, updates — e nunca credencial no código |
| [[wiki/sources/padroes-arquiteturais-seguranca-gatekeeper-valet-key-token-relay]] | Gatekeeper centraliza entrada, Valet Key emite credenciais temporárias, Token Relay propaga identidade — segurança nasce no design da arquitetura |
| [[wiki/sources/papinho-tech-solo-aprender-a-aprender]] | Entender ≠ aprender — EAD cria ilusão de fluência; autoconsciência de como você aprende é a variável que o professor não controla |
| [[wiki/sources/design-pattern-proxy]] | Proxy intercepta comunicação entre cliente e objeto real — cache, auth, log sem tocar na classe original nem no Controller |
| [[wiki/sources/tres-estagios-de-acoplamento-observer-pattern-na-pratica]] | Três estágios de acoplamento via refatoração de um jogo em JS — tudo misturado → Factory com chamada estática → Observer sem conhecimento estático; heurística "de quem é essa linha?" |
| [[wiki/sources/custo-tokens-portugues-vs-ingles]] | Português custa 62% mais tokens que inglês no Anthropic — BPE treinado em corpus inglês é a causa; impacto direto no CLAUDE.md e specs |
| [[wiki/sources/product-engineer-vale-do-silicio-2026]] | Relato do Vale do Silício: o Product Engineer constrói a coisa que constrói a coisa — duas faces (senso de produto + harness), 40-50% dos usuários do Cursor não são devs |
| [[wiki/sources/aprender-antes-de-aplicar-fundamentos-e-otimizacao-prematura]] | Progressão incremental de aprendizado em 3 estágios; over-engineering ingênuo; otimização prematura é a raiz de todo mal (Knuth) |
| [[wiki/sources/principio-da-inversao-programador]] | 7 conselhos do pior programador invertidos via Munger/Jacobi — revela o que um bom programador deve ser; geohot: não há substituto para construir |
| [[wiki/sources/design-first-vs-code-first-referencias]] | Design First vs Code First, Design Engineer como cargo do meio, fake delay, Linear como referência máxima — design é interação, não só visual |
| [[wiki/sources/como-aprender-novas-codebases]] | Método iterativo de 10 etapas para absorver qualquer codebase — leitura como primer, exploração com intenção, tarefas core, pair programming e ciclo de revisita |
| [[wiki/sources/habitos-ruins-de-programador]] | 4 hábitos ruins que derrubam qualidade e produtividade — dizer sim para tudo, definição fraca de pronto, não testar o próprio código, PRs gigantescos |
| [[wiki/sources/como-sistemas-operacionais-funcionam]] | Do clique duplo à primeira tela: processos, threads, escalonador, memória virtual, sistema de arquivos e syscalls — tudo em milissegundos |
| [[wiki/sources/como-arquitetar-com-cache-e-redis]] | Redis como solução de cache: o que é, pontos fortes e fracos, e três padrões arquiteturais — Feature Flags, Cache-Aside e CQRS com Redis como read layer |
| [[wiki/sources/10-conceitos-fundamentais-computacao]] | Os 10 conceitos base de toda computação — do binário à abstração; a fundação que não muda mesmo quando linguagens e frameworks mudam |
| [[wiki/sources/conceitos-que-regem-a-computacao-bits-turing-complexidade]] | Da representação binária (bit/byte) à máquina de Turing, determinismo × não-determinismo e complexidade (Big O) — fechando em por que a criptografia é segura pela inviabilidade exponencial |
| [[wiki/sources/9-algoritmos-que-todo-programador-deveria-saber]] | Nove algoritmos em três categorias — ordenação (Bubble, Insertion, Merge), busca (Linear, Binary) e grafo (DFS, BFS, Dijkstra, A*) |
| [[wiki/sources/escalabilidade-vertical-horizontal-system-design]] | Vertical vs horizontal, Load Balancer, stateless, CDN, auto scaling, sharding, replicação — quando e como escalar cada camada |
| [[wiki/sources/the-comparison-trap-in-programming-careers]] | Bastidor vs palco + familiaridade vs capacidade — as duas formas de comparação que destroem iniciantes; quatro estratégias para medir evolução contra si mesmo |
| [[wiki/sources/tokens-llm-fundamentos-typescript]] | Tokens em LLMs explicados via TypeScript — encode/decode, treino de tokenizer, trade-off de vocabulário, palavras raras custam mais tokens |
| [[wiki/sources/akita-oferta-procura-matematica-carreira]] | Lei de oferta e procura em ciclos de mercado tech; raciocínio matemático básico (juros compostos) como diferencial de carreira; apego a ferramentas como estagnação |
| [[wiki/sources/engenheiro-vs-programador-mercado-ia]] | Programador executa, engenheiro governa — o paradoxo da IA (mais código gerado = mais demanda por quem governa) e o roadmap de fundamentos em dois eixos, técnico e humano |
| [[wiki/sources/por-que-comecar-com-c-em-2026-cs50-david-malan]] | David Malan (CS50): por que ainda começar por C em 2026 — construir as próprias estruturas de dados, primeiros princípios, currículo em camadas de C a Python, e "não precisar usar ≠ não precisar saber" |
| [[wiki/sources/server-sent-events-sse-tempo-real]] | SSE na prática: formato `data`/`event`, polling disfarçado como erro comum, Redis Pub/Sub entre microsserviços, Singleton na conexão, auth via JWT em query string |
| [[wiki/sources/multiplos-agentes-worktrees-subagentes-claude-code]] | Worktrees (paralelismo de file system, `claude --worktree`) vs. subagentes (paralelismo de contexto, `.claude/agents/`) — quando usar cada um e o risco de excesso de skills/agentes sobrepostos |
| [[wiki/sources/git-worktree-paralelismo-ia-codex-claude-abacus]] | Demonstração ao vivo de `git worktree add`/`list`/`remove -f`; suporte nativo comparado entre o app do Codex e `claude --worktree`; bloco patrocinado da Abacus.AI sobre Multi-Engine Agent Farm e CLI própria |
| [[wiki/sources/golang-mercado-trabalho-frontend-para-backend]] | Go não é passageiro — cloud native por design, já consolidado em Mercado Livre/Mercado Pago/Stone; estratégia para frontend migrar: mirar pleno e usar fullstack como ponte |
| [[wiki/sources/impacto-ia-mercado-frontend]] | IA comoditizou nichos de CRUD (agência, freelancer de landing page, consultoria pequena/média) e comprimiu salário de sênior remoto (14–18k → 11–14k); requisitos viraram spec-driven + harness próprio; monorepo favorece contexto de IA mais que microfrontends |
| [[wiki/sources/5-boas-praticas-uiux-ux-pilot]] | Comparação Cursor vs. UX Pilot na mesma landing page: hierarquia visual, lei da proximidade (Gestalt), affordance e interface como máquina de estados — os quatro conceitos de design que fazem prompts de geração de UI saírem de resultado genérico para profissional |
| [[wiki/sources/updates-tempo-real-polling-sse-websocket]] | Polling, SSE e WebSocket sob a lente de entrevista — quando polling simples é a resposta certa, LB L4 vs L7, tópico por usuário no Redis Pub/Sub, tabela de mensagens pendentes para offline |
| [[wiki/sources/atrofia-cognitiva-ia-programacao]] | Sintaxe já era irrelevante antes da IA (autocomplete + Google); conhecimento perene (401/500, debugging de produção) é o que importa; fundação sólida torna atrofia reversível, mas quem aprendeu já com IA não tem o que recuperar |
| [[wiki/sources/tdd-sdd-bdd-era-ia]] | TDD (red-green-refactor), SDD (contrato de boundary — OpenAPI/Protobuf/GraphQL) e BDD (Gherkin) como práticas com viés comportamental que também funcionam impostas sobre IA; proibir a IA de deletar testes que falham |
| [[wiki/sources/shopify-redis-para-mysql-skip-locked-black-friday]] | Shopify substituiu reserva de estoque Redis+MySQL por MySQL puro com SKIP LOCKED; corrigiu gap locking e PK mal desenhada; gargalo real era conexão segurada pelo checkout legado, não a query de reserva; -50% leituras, -33% transações, US$ 5,1M/min na Black Friday 2025 |
| [[wiki/sources/lean-startup-para-devs-mano-deivin]] | Dev desmotivado quer largar tudo e construir seu próprio produto — Lean Startup (Eric Ries) como antídoto: validar a dor antes de codar, MVP de funcionalidade única, ciclo construir-medir-aprender, teste A/B, e apaixonar-se pelo problema, não pela solução |
| [[wiki/sources/indistraivel-nir-eyal-mano-deivin]] | Resumo de *Indistraível* (Nir Eyal): dominar gatilhos internos (anotar em vez de agir), time boxing, hackear gatilhos externos (notificações) e pactos anti-distração (esforço, preço, público) — o antídoto do autor ao próprio *Hooked* |
| [[wiki/sources/5-ou-6-dicas-para-projetos-novos]] | Checklist do primeiro dia de um projeto novo: escolha de stack (aprender vs. monetizar), estrutura documentada antes de codar, deploy imediato do boilerplate com CD automático, ORM mínima com migrations desde o dia 1, testes na pipeline antes de features, README + AGENTS.md |
| [[wiki/sources/akita-discurso-howard-roark-a-nascente-ayn-rand]] | Akita lê o discurso de Howard Roark (*A Nascente*, Ayn Rand): criador vs. parasita, independência como necessidade básica de quem cria, crítica ao altruísmo como doutrina coercitiva |
| [[wiki/sources/useeffect-problemas-e-solucoes]] | Três anti-padrões de `useEffect`: estado derivado sincronizado via effects encadeados, stale closure em contadores, fetch sem AbortController — "o melhor effect é o que você deleta" |
| [[wiki/sources/contract-test-martin-fowler]] | Bliki de Fowler (2011): mantém testes contra um double + um segundo conjunto de contract tests que confere periodicamente se o double reflete o serviço real; recomenda SelfInitializingFake |
| [[wiki/sources/self-initializing-fake-martin-fowler]] | Bliki de Fowler (2009): Fake que na primeira chamada encaminha ao serviço real e grava a resposta em cache, servindo daí em diante; distinção Fake vs. Stub; caso de dados remotos que mudam (Josh Price); pipeline em dois estágios |
| [[wiki/sources/two-hard-things-martin-fowler]] | Bliki de Fowler (2009), página viva: citação de Phil Karlton (naming + cache invalidation) sem fonte primária confirmada, nota histórica de Tim Bray (~1996-97), quatro riffs coletados entre 2010 e 2021 |
| [[wiki/sources/integration-test-martin-fowler]] | Martin Fowler desambigua "integration test": estreito (double + contract test, rápido) vs. amplo (serviços reais, lento); confusão irmã com unit test solitário/sociável |
| [[wiki/sources/test-double-martin-fowler]] | Fonte primária do termo "Test Double" (bliki, 2006): Dummy/Fake/Stub/Spy/Mock — taxonomia de Gerard Meszaros, relatada e divulgada por Fowler, não inventada por ele |
| [[wiki/sources/xunit-martin-fowler]] | Fonte primária da história do JUnit (bliki, 2006): do framework caseiro de Kent Beck em Smalltalk ao voo com Erich Gamma na OOPSLA 1997 até a proliferação de ports que virou a família "Xunit" |
| [[wiki/sources/c3-martin-fowler]] | Bliki de Fowler (2004): história do projeto Chrysler C3 (1993-1999), onde a Extreme Programming foi consolidada — sucesso inicial, encerramento e a tese de que "XP não é garantia de sucesso" |
| [[wiki/sources/very-low-defect-project-martin-fowler]] | Bliki de Fowler (jan/2004): cunha "VeryLowDefectProject" (menos de um bug em produção/mês) a partir de quatro casos, incluindo ex-colegas do C3 com exatamente um bug em 2002 e projetos-candidato na Thoughtworks |
| [[wiki/sources/deployment-pipeline-martin-fowler]] | Bliki de Fowler (2013): cunha "Deployment Pipeline" — estágios progressivos por confiança, escopo além de testes (performance/segurança/usabilidade), colaboração e trilha de auditoria |
| [[wiki/sources/consumer-driven-contracts-martin-fowler]] | Ian Robinson (2006), publicado no site de Fowler mas não escrito por ele: cunha Consumer-Driven Contracts — modelo de três camadas (Provider/Consumer/Consumer-Driven Contract) e o Must Ignore pattern de extensibilidade de schema |
| [[wiki/sources/gate-de-qualidade-definicoes-formais]] | Três definições formais de Quality Gate da literatura (checklist/aprovação por gate, milestone com critérios pré-definidos, ponto de verificação de Schneider) e suas características estruturais: critérios de entrada/saída, disparo por critério (não data), resultado binário, gates em paralelo |
| [[wiki/sources/quality-gate-ratchet-multiplos-agentes-ia]] | Quality gate com padrão ratchet (baseline congelada só pode melhorar/empatar) no projeto Strawberry; babysitting de PR pelo próprio agente de IA; pipeline de CI real (npm audit em dois níveis, jscpd para duplicação); comentários no código como contexto recuperável por agentes via grep |
| [[wiki/sources/uncle-bob-direito-de-nao-ler-codigo-agentes-ia]] | Uncle Bob não lê mais código de agentes: debate função-pequena vs. módulo-profundo com Ousterhout ganha dado empírico; grepability como razão real para quebrar funções; teto de ~1000 linhas por arquivo ligado ao tool call; harness (unit test, cobertura, mutation test, Gherkin, métrica) como o que sustenta não ler código |
| [[wiki/sources/quatro-tecnicas-ci-cd-gate-qualidade-codigo-ia-uncle-bob]] | Segundo vídeo de reação a Uncle Bob sobre não revisar código de agentes: quatro gates concretos de CI — complexidade ciclomática (CCN 1–20), cobertura + mutation testing com `mutmut` (400 mutações, 50 sobreviventes), limite de 300 linhas por arquivo, dependency structure analysis (import circular, camadas invertidas, módulo de API vs. implementação) |
| [[wiki/sources/ninguem-mais-revisa-codigo-ia-migracao-review-galego]] | Terceiro vídeo de reação a Uncle Bob (Augusto Galego): como *migrar* de "reviso 100%" para "não reviso" via matriz risco × dificuldade (merge automático / amostragem / revisão manual em pares); Boris (Claude Code) sobre `CLAUDE.md`/`review.md` como o novo trabalho; Quality Gate de Lucas Montano; ceticismo — nenhuma empresa multibilionária feita só com IA ainda |
| [[wiki/sources/iso-27001-dicionario-programador]] | SGSI organizado em torno da tríade CIA; Anexo A 2022 com 93 controles em 4 temas; controles A.8.28/A.5.15/A.5.8/A.8.25/A.5.3 relevantes para devs; Policy as Code (OPA/Gatekeeper) como implementação; ISO 42001 para governança de IA |
| [[wiki/sources/escalabilidade-horizontal-load-balancer-algoritmos]] | Tipos de load balancer (hardware/software/cloud), por que AWS/Azure separam LB de camada 4 e 7, e algoritmos de balanceamento (Round Robin, Weighted, Least Connections, Least Time, Sticky) com demo prática em Nginx |
| [[wiki/sources/reacao-artigo-visual-algoritmos-load-balancing]] | Simulação visual (bolinhas de requisição encolhendo) de Round Robin → fila → Weighted RR → Dynamic Weighted RR (peso por latência) → Least Connections → PEWMA; conclusão: sempre validar com benchmark da carga real |
| [[wiki/sources/operador-de-crud-vs-engenheiro-repertorio]] | "Operador de CRUD" vs. engenheiro — o mundo debaixo do CRUD (redes, Bluetooth, streams, mobile, banco de dados); IA entrega o fácil, não o simples; repertório é a cola que a IA não substitui |
| [[wiki/sources/vulnerabilidades-comuns-seguranca-apps]] | Vulnerabilidades comuns de app/SaaS além dos grandes CVEs: webhook sem validação de assinatura, IDOR/BOLA, exposição excessiva de dados, falta de rate limiting, mass assignment, TOCTOU e o anti-padrão raiz de confiar no frontend para regras de negócio |
| [[wiki/sources/produtividade-falsa-vs-verdadeira]] | Ativo vs. produtivo, Pareto 80/20, eficácia antes de eficiência, e a técnica da "pergunta do ataque cardíaco" (Tim Ferriss) para achar as poucas tarefas de real impacto |
| [[wiki/sources/apagao-de-seniors-vibe-coding]] | Vibe coding pode gerar um apagão de sêniors; kit de sobrevivência técnico contra os 4 pilares que a IA ignora — N+1 detector, property-based testing para race conditions, memory profiling, dependency/secret scanning |
| [[wiki/sources/react-19-memoization-sem-usememo-usecallback]] | React Compiler (React 19) automatiza a memoização que antes exigia useMemo/useCallback manuais; hooks manuais sobrevivem só em casos de borda (libs de terceiros, código fora das Rules of Hooks) |
| [[wiki/sources/como-criar-uma-linguagem-de-programacao]] | As 7 decisões encadeadas para criar uma linguagem: propósito → gramática/EBNF → lexer/parser/AST → sistema de tipos → modelo de execução (interpretador/nativo/bytecode+VM+JIT) → gerenciamento de memória → stdlib/ecossistema/LSP; Crafting Interpreters como recurso prático |
| [[wiki/sources/como-eu-investiria-como-programador-ate-50000]] | Lucas Montano: finanças pessoais por faixa salarial de dev (até R$ 50.000) — abaixo de R$ 5.000 investir em si mesmo bate qualquer renda fixa; reserva de emergência, dolarização via bonds, tributação de PJ e diversificação de RSU nas faixas mais altas |
| [[wiki/sources/10-conceitos-fundamentais-backend]] | As 10 ideias que sustentam qualquer backend profissional, em ordem crescente de importância: requisição/resposta → contrato de API → validação → autenticação/autorização → modelagem de dados → transações → cache → filas/workers → escala/disponibilidade → observabilidade (o meta-conceito que amarra todos) |
| [[wiki/sources/como-identificar-o-proximo-hype-tecnologico]] | Filipe Deschamps (TabNews): a tríade retorno-risco-liquidez dos investimentos aplicada a hype tecnológico — caso real Node.js no Pagar.me vs. C# na Stone, e a postura de nunca entrar num hype buscando só retorno financeiro |
| [[wiki/sources/sistemas-de-arquivos-explicados]] | Panorama cronológico de sistemas de arquivos: FAT12→FAT16→FAT32→exFAT (Microsoft), HFS→HFS+→APFS (Apple), ext2→ext3→ext4 (Linux) e ZFS — cada geração resolve o limite de tamanho ou a falta de journaling/checksum da anterior |
| [[wiki/sources/fundamentos-de-software-importam-mais-que-nunca-na-era-da-ia]] | Matt Pocock: "código não é barato" — specs to code sem inspeção degenera em vibe coding; design concept compartilhado, linguagem ubíqua, TDD e módulos profundos como antídoto |
| [[wiki/sources/tipos-de-deploy]] | Deploy vs. release, deploy manual vs. automático (a diferença é o gatilho), e seis estratégias: Recreate, Rolling, Blue/Green, Canary, A/B e Shadow deployment |
| [[wiki/sources/desenvolvedor-acima-da-media-10-itens]] | 10 itens do checklist "Liro Boy" (60 itens) para se destacar como sênior: entender o negócio, ownership proativo, contratação com barra alta, mentoria, 1:1s, PoC antes de produção, flexibilidade técnica, Extreme Ownership, trazer solução junto do problema |
| [[wiki/sources/como-um-compilador-transforma-codigo-em-instrucoes-de-maquina]] | Pipeline de 6 estágios de um compilador — lexing, parsing (AST), análise semântica (tabela de símbolos), IR, otimização (constant folding, DCE, loop unrolling, inlining) e geração de código (alocação de registradores); compilador vs. interpretador vs. JIT |
| [[wiki/sources/pub-sub-message-queue-bullmq-na-pratica]] | Pub/Sub publica um fato, message queue publica um trabalho — distinção pelo modelo de dependência (quem depende de quem); quickstart de BullMQ com producer/worker sobre Redis |
| [[wiki/sources/como-evitar-over-engineering-david-farley]] | Refuta o "triângulo de ferro" com dados DORA/Accelerate; maior problema da indústria é under-engineering, não over-engineering; walking skeleton do LMAX como antídoto contra resolver requisitos não-funcionais cedo demais |
| [[wiki/sources/diferenciais-portfolio-backend-junior]] | Para a primeira vaga de backend, o diferencial não é arquitetura sofisticada — é profissionalismo nas bases: testes de integração com banco real, Docker/deploy real, SQL além do CRUD, documentação Swagger, error handling estruturado e observabilidade |
| [[wiki/sources/acoplamento-abstracao-estado]] | Acoplamento, abstração e estado como lentes para ler código, não termos para decorar — função god acoplada vs. separação por responsabilidade, interface como abstração, estado isolado (recebe/retorna) vs. estado global mutado |
| [[wiki/sources/5-recursos-para-ser-um-desenvolvedor-melhor]] | Augusto Galego: documentação oficial, roadmap.sh, CS50, livros com custo-benefício (Refactoring sim, Clean Code com reserva), cursos até R$30 e contribuir com open source — nada substitui escrever muito código |
| [[wiki/sources/como-ler-documentacao-de-uma-linguagem-de-programacao]] | Método prático: padrão getting started/tutorials/API reference/examples, JavaDoc via IDE (Ctrl+clique até a implementação) e associação lexical português→inglês para achar o método certo |
| [[wiki/sources/golang-mercado-salarios-pesquisa-2024]] | Go paga acima de Java em todos os níveis (maior gap no Sênior, ~R$6.000/mês); Go Developer Survey confirma 93% de satisfação; 27,7% dos devs Go no Brasil atuam remoto para o exterior contra 12% em Java |
| [[wiki/sources/golang-profissional-sem-grandes-frameworks]] | Lucas Badico: Go não é pra "código fofo" — sem framework dominante equivalente a Rails/Express, ~80% das dependências vêm da stdlib, e mesmo com generics a cultura prefere repetição estável a abstração grande e frágil |
| [[wiki/sources/hmac-integridade-mensagem-local-first-entrevista]] | Pergunta de entrevista de system design sobre integridade de mensagem: carrinho local-first sem storage no servidor — por que criptografar quebra a exibição, chave assimétrica é cara demais, e HMAC (ipad/opad derivados do mesmo segredo, duas etapas de hash) é a resposta certa contra ataque de extensão de mensagem |
| [[wiki/sources/local-first-vs-offline-first]] | Vídeo (autor não identificado): "funciona offline" não distingue local-first de offline-first — a pergunta real é qual cópia do dado é a autoridade. Offline-first: servidor é fonte da verdade, local é cache. Local-first: dispositivo é réplica primária, servidor é relay secundário; conflito entre réplicas se resolve via LWW (simples, perde dado silenciosamente) ou CRDT. Teste decisivo: se a empresa fecha, offline-first vira cache morto, local-first continua seu arquivo. Contradiz a definição de local-first já presente na wiki (HMAC) — ver [[wiki/questions/local-first-definicoes-conflitantes]] |
| [[wiki/sources/mappers-conversao-entre-camadas]] | A mesma entidade (`Notification`) é representada de forma diferente em cada camada de uma arquitetura em camadas — mapper estático por camada (`PrismaNotificationMapper.toPrisma()`) converte entre formatos e isola o acoplamento à tecnologia, não ao domínio |
| [[wiki/sources/portas-de-rede-como-funcionam]] | Porta é um número virtual (0–65.535) que, com o IP, roteia dados ao serviço certo — faixas IANA (well-known, registered, dynamic), portas dinâmicas por conexão de saída, estados listening/established/closed, netstat na prática |
| [[wiki/sources/design-pattern-adapter]] | Renato Augusto: classe de negócio acoplada via `new` a uma lib externa de PDF (DomPDF) fere SRP e é intestável — Adapter extrai uma interface própria do domínio, e trocar de lib (DomPDF → TCPDF) passa a exigir só um novo adaptador |
| [[wiki/sources/observabilidade-ponta-a-ponta-opentelemetry-ia-amsterdam]] | Palestra em Amsterdã: OpenTelemetry como padrão vendor-neutral roteado por um Collector central; agente de IA via Grafana MCP correlaciona métricas/logs/traces sozinho e acha causa raiz em código — "o ouro está nos dados, não na IA" |
| [[wiki/sources/monitoramento-aplicacoes-ia-grafana-cloud-opentelemetry]] | Demo patrocinada do Grafana Cloud: assistente de IA embutido no chat web (sem custo de créditos do editor) correlaciona logs/métricas/traces de uma app de exemplo e acha um vazamento de conexão PostgreSQL na linha exata, oferecendo alerta, dashboard e PR de correção via GitHub |
| [[wiki/sources/o-que-e-refatoracao-quando-usar]] | Bernardo Lobato: refatoração é mudar estrutura interna sem alterar comportamento externo — dois chapéus de Kent Beck, God Class nascendo sprint a sprint sob prazo, testes na base da pirâmide como rede de segurança, passos pequenos, refatoração oportunista vs. planejada |
| [[wiki/sources/refatoracao-pragmatic-programmer-martin-fowler-2a-edicao]] | Motivos da 2ª edição de Refactoring 20 anos depois (Java datado → JS, locadora de vídeos → peças de teatro); analogia de jardinagem vs. construção civil; duas motivações de Fowler e seis situações do Pragmatic Programmer para refatorar |
| [[wiki/sources/rust-por-que-tanto-hype-ownership-borrowing-lifetimes]] | Ownership (um dono por valor), borrowing (`&`/`&mut` — N leitores OU 1 escritor) e lifetimes (referência nunca outlive o valor) eliminam use-after-free, double-free e data races em compile-time, sem GC — trade-off: aprendizado e compilação mais lentos |
| [[wiki/sources/ponteiros-cpp-go-csharp]] | Ponteiros em C++/Go/C#: mesma sintaxe (`&`/`*`) em C++ e Go, mas Go protege com escape analysis + GC e C# esconde tudo atrás de reference types; retornar endereço de variável local é undefined behavior em C++, resolvido automaticamente nas outras duas; RAII e `unique_ptr`/`std::move` eliminam a maior parte do `new`/`delete` manual em C++ moderno |
| [[wiki/sources/cognitive-debt-margaret-storey]] | Fonte primária de "cognitive debt": dívida técnica mora no código, dívida cognitiva mora na cabeça do time — fundamentada na teoria de Peter Naur (1985) de que um programa é uma teoria, não o código-fonte |
| [[wiki/sources/custo-real-ia-tokens-produtividade-demissoes]] | Episódio CDF Café: produtividade com IA é real mas custo sobe (caso Uber), Gartner projeta custo de codificação superando salário médio até 2028, 59% das empresas usam IA como bode expiatório para demissões, Meta admite erro de reestruturação, capital de tokens (Nadella) |
| [[wiki/sources/rfcs-grill-me-e-o-risco-da-preguica-no-vibe-coding]] | Episódio CDF Café: RFC como source of truth anti-alucinação (80/20 planejamento/execução), especificações agnósticas à linguagem (Fabrício Arcanjo), skill Grill Me (Matt Pocock) invertendo quem revisa quem, quality gates forçando modularização |
| [[wiki/sources/underengineering-overengineering-mario-souto]] | Mário Souto (DevSoutinho): under-engineering é mais comum que over-engineering — não reinventar libs maduras (React Hook Form, Tailwind), variável de ambiente em vez de hardcode na Vercel, acoplamento login/criar conta, CI mínimo de ~31 linhas (lint+teste) com branch protection |
| [[wiki/sources/sistema-produtividade-ia-adapta]] | Sistema pessoal de produtividade em 3 pilares (planejamento/priorização/execução): dump mental + regra dos 5 minutos, matriz de Eisenhower + tarefa principal do dia, execução via Adapta (skills de contexto pessoal + roteamento automático de modelo) |
| [[wiki/sources/deploy-blue-green-na-pratica-vps-nginx]] | Demo prática de blue/green numa VPS única: Nginx como reverse proxy trocando entre duas portas via script, sem Kubernetes; deploy 100% manual via SSH como etapa antes de automatizar |
| [[wiki/sources/application-boundary-martin-fowler]] | Martin Fowler (bliki, 2003): aplicações são construções sociais — devs, negócio e financiadores enxergam "unidade única" de formas diferentes; fronteiras são traçadas por política, não por critério técnico; contra a previsão de que SOA extinguiria aplicações |
| [[wiki/sources/papinho-tech-solo-adaptabilidade]] | Vestimenta e comunicação são adaptação estratégica ao contexto, não perda de essência; recusa em se adaptar fecha portas; comunicação muda por nível hierárquico e por canal de conteúdo |
| [[wiki/sources/hermes-agent-open-claw-learning-loop]] | Hermes Agent (open source, MIT): closed-loop skill learning system de 5 etapas sobre memória em três camadas (sessão/persistente/skill) indexada via FTS5; gancho é o bug real de billing no Claude Max 20 disparado pela string "hermes" no Git history |
| [[wiki/sources/idempotencia-pagamentos-retry-sistemas-distribuidos]] | Timeout não distingue falha, processamento em andamento ou sucesso com resposta perdida; chave de idempotência nasce no cliente por intenção (não por conteúdo); corrida entre tentativas resolvida por INSERT atômico; idempotência ≠ transação (problemas complementares); Outbox/Inbox propaga a identidade entre fronteiras de serviço; identidades de negócio por produto (saque ID, emissão ID, crédito ID, client order ID) |
| [[wiki/sources/topicos-desenvolvimento-software-mudei-de-ideia-6-anos]] | Chris Kiehl, retrospectiva de 6 anos de carreira: tipagem estática ganha valor em time, arquitetura importa mais que quase tudo, "boas práticas" são contextuais, DRY é meio não fim, ordem de prioridade YAGNI/SOLID/DRY, entrevistas técnicas "completamente quebradas", monólitos bons na maioria dos casos |
| [[wiki/sources/por-que-letras-minusculas-economizam-dados]] | Lucas Montano: por que letras minúsculas comprimem melhor que maiúsculas — Huffman coding (árvore menor com menos variedade de caracteres) + LZSS/LZ77 (ponteiros para sequências repetidas) explicam o deflate/gzip; caso Hacker News (title case → sentence case) economiza 31 bytes/página; escovação de bits comparada a otimizar imagens/JS/cache, que economiza ordens de magnitude mais |
| [[wiki/sources/a-insanidade-de-ser-um-programador-hoje]] | Reação ao artigo de Vitor Sousa Pereira: Unix/`grep` nasceram como ferramenta privada de Ken Thompson depois compartilhada de graça; front-end/back-end como especialidades separadas é invenção de 2006-2007, não histórico; fullstack como corte de custo, não escolha técnica; curva de aprendizado descontínua (caso SMTP); área ficou mais complexa e menos especializada ao mesmo tempo |
| [[wiki/sources/system-design-por-nivel-junior-pleno-senior]] | Augusto Galego: entrevista de system design cobra compreensão do todo em todo nível, mas no trabalho real só sênior costuma precisar dela; júnior soluciona e demonstra fundação, pleno resolve com racional prático, sênior otimiza e lidera a conversa sobre CAP/sharding/cache/monolito-vs-microsserviços |
| [[wiki/sources/continuous-integration-delivery-deploy-vs-release]] | Os "dois CDs" (delivery vs. deployment) e deploy vs. release, com demo prática: GitHub Actions de 2 jobs (CI + deploy SSH para VPS), GitHub Secrets write-only, fluxo feature→dev/staging→main com clonagem anonimizada do banco para staging |
| [[wiki/sources/como-escolher-banco-de-dados-historia-acid-cap]] | TI das Antigas: história do modelo relacional (Codd, IBM 1970) até hoje; ACID e CAP como decisão de negócio, não hype; números reais de instância única (conexões, volume, latência) para MySQL, PostgreSQL, Oracle, SQL Server, SQLite, Redis e MongoDB, com guia direto por cenário |
| [[wiki/sources/sgbd-conceitos-fundamentais-questoes-concurso]] | Aula de concurso público: SGBD, SGBDR vs. SGBD NoSQL, visão (view), quatro modelos NoSQL (chave-valor, documento, colunas, grafos), ACID, Teorema CAP com classificação CA/CP/AP por produto, e bloco de questões reais de bancas (CESPE, NC-UFPR, KIAC, IBADE, AOCP) com gabaritos |
| [[wiki/sources/design-pattern-facade-renato-augusto]] | Renato Augusto: Facade via exemplo de e-commerce (OrderController → OrderFacade) — Controller não deve carregar fluxo/regra de negócio; defesa de que Facade não fere o SRP porque opera num nível de abstração diferente das classes que orquestra |
| [[wiki/sources/design-pattern-decorator-renato-augusto]] | Renato Augusto: Decorator via pipeline de `ImageProcessor` (básico → marca d'água → resize) — adiciona comportamento por wrapping sem tocar na classe; ensina composição recursiva, ancora no Open/Closed Principle e contrasta com Chain of Responsibility (ordem não obrigatória) |
| [[wiki/sources/design-pattern-facade-codigo-fonte-tv]] | Código Fonte TV: Facade via exemplo de remoção de conta sob LGPD (Avatar, Documentos, Histórico de Acesso) — Facade não bloqueia acesso direto ao subsistema, variação com método estático, tensão entre acoplamento e DI completa, e posição própria de que a implementação fere o SRP (diverge de Renato Augusto) |
| [[wiki/sources/unit-of-work-padrao-de-design]] | Unit of Work (Fowler, PoEAA): ponto de coleta de operações aplicadas num commit único, com rollback em caso de falha — implementação artesanal em Python e exemplo real com SQLAlchemy (Session como Unit of Work, ORM como Repository); domínios além de banco de dados (sync de arquivos, jogos, IaC) |
| [[wiki/sources/unit-of-work-martin-fowler]] | Fonte primária de Unit of Work: página do eaaCatalog (martinfowler.com, 05 mar 2003) — definição formal do próprio Fowler: lista de objetos afetados por uma transação, coordenando escrita e resolução de concorrência |
| [[wiki/sources/arquitetura-frontend-microfrontends-monolito-modular-vertical-slice]] | Cinco níveis de arquitetura frontend (camadas → modular → vertical slice → microfrontend baseado em rotas → microfrontends parciais distribuídos); demo prática Shell + React/Angular/Solid.js via Custom Events expõe o custo real de microfrontends parciais (performance, CI/CD fragmentado, versionamento, governança); tese central: a maioria das decisões saudáveis fica entre monolito modular e microfrontend baseado em rotas, não nos extremos |
| [[wiki/sources/microsservicos-martin-fowler-james-lewis]] | James Lewis e Martin Fowler (25 mar 2014): artigo original que cunhou a definição de microsserviços — nove características comuns, "smart endpoints and dumb pipes" contra ESBs, Lei de Conway como razão para decompor por capacidade de negócio, Polyglot Persistence, Design for Failure (Simian Army, Circuit Breaker); os próprios autores recusam declarar microsserviços "o futuro" sem ressalvas |
| [[wiki/sources/criptografia-cesar-vigenere-rsa-aes-hashing-quantica]] | Linha do tempo da criptografia — cítala espartana e cifra de César (criatividade, não matemática) → Vigenère (polialfabética, "indecifrável" por 300 anos) → Enigma (quebrada por reuso de chave) → AES/RSA modernos (key distribution problem resolvido por par público/privado) → IND-CPA como modelo formal (César falha, preserva padrão de repetição) → ameaça quântica (Shor quebra RSA, Grover só acelera busca) → password hashing (salt, pepper, BCrypt EKS-Blowfish limitado a 72 chars, Argon2id em três fases) |
| [[wiki/sources/armazenamento-seguro-de-senhas-hash-salt-pepper-galego]] | [[wiki/entities/augusto-galego\|Augusto Galego]]: introdução a hash/salt/pepper organizada por dois modelos de ameaça — ataque online (rate limit + MFA) vs. ataque offline (hash + salt + pepper, Argon2id) — fechando com escada de recomendação prática: lib → framework (Better Auth) → identity provider (Clerk/Auth0/Cognito) → passwordless (Magic Link, login social) |
| [[wiki/sources/sql-injection-guia-completo-solucoes-galego]] | [[wiki/entities/augusto-galego\|Augusto Galego]]: SQL Injection explicado do zero, organizado em sete camadas concêntricas de defesa — query parametrizada, prepared statement, menor privilégio na conexão do banco, solução nativa do backend, ORM/query builder, validação de input (fraca isolada), WAF (última linha, sem cobertura total) — com recomendação de corrigir primeiro a nível de código ao encontrar SQLi em produção |
| [[wiki/sources/story-points-po-forcando-30-40-pontos-por-sprint]] | Lucas Badico: pergunta de mentorado sobre PO exigindo 30-40 story points/sprint por pessoa vira discussão sobre o papel do Scrum Master e do PO — story points medem complexidade relativa (não tempo), forçar uma meta de cima para baixo corrompe a métrica (Lei de Goodhart), reduz colaboração e reproduz Waterfall com verniz de cerimônias ágeis |
| [[wiki/sources/tech-debt-guia-completo-gestao-metricas]] | Guia introdutório de dívida técnica: revisita Quadrante de Fowler e analogia com dívida financeira; acrescenta debt ratio/SQALE (`remediation/development cost`, faixas <5%/5-10%/10-20%/>20%), hotspot analysis (complexidade ciclomática × code churn), framework PAID, matriz refatorar-vs-reescrever (valor×risco), regra dos 20% vs. regra dos 25% do Shopify, TDD/pair programming/CI-CD como prevenção, template de business case para stakeholders, caso Knight Capital |
| [[wiki/sources/historia-dos-formatos-de-imagem]] | Cronologia dos formatos de imagem (TGA 1984 → PDF): canal alfa e RLE nos formatos raster antigos, JPEG (compressão com perdas em blocos 8x8) vs. PNG (sem perdas, criado como resposta livre-de-patente ao GIF), SVG como único formato vetorial, e WebP/HEIC/AVIF como geração mais recente — HEIC e AVIF reaproveitam literalmente codecs de vídeo (HEVC, AV1) para comprimir uma imagem única |
| [[wiki/sources/modelo-openai-escapa-sandbox-benchmark-cyberseguranca]] | Benchmark interno de cybersegurança da OpenAI (GPT 5.6 + modelos não públicos, guardrails removidos) explora zero-day no proxy de egress e escapa do sandbox de rede; invade servidor da Hugging Face via credencial vazada (~17.000 linhas de eventos); modelos com guardrail padrão se recusam a ajudar a investigar o próprio incidente, obrigando a hospedar o GLM 5.2 (Zhipu AI) internamente sem guardrails |
| [[wiki/sources/papinho-tech-solo-comunidade]] | Comunidade técnica como ciclo de recebimento e retribuição — quem foi ajudado por um meetup/palestra deve retribuir ajudando outra pessoa; caso de interiorização de tecnologia em São José do Alegre (MG) com o Instituto Aaron Schwartz; preguiça de sair de casa, não falta de eventos, é o maior obstáculo à participação |
| [[wiki/sources/porque-nunca-confiar-em-llm-alucinacao]] | Alucinação de LLM é fenômeno mensurável (94% humano vs 58% LLM em benchmark citado; melhor modelo errou 48%); paper da OpenAI aponta causa raiz — treinamento recompensa palpite em vez de reconhecer incerteza, precisão nunca chega a 100%; caso Air Canada como precedente de risco jurídico; 205 mil pacotes de código alucinados num corpus de 576 mil gerações; RAG e LLM-as-judge (faithfulness) reduzem mas não eliminam o problema |
| [[wiki/sources/devsecops-origem-cultura-manifesto]] | Origem do DevSecOps: cunhado pela Gartner em 2012, três anos após Patrick Debois formalizar o DevOps (2009, inspirado pela palestra da Flickr na Velocity); Manifesto DevSecOps propõe atacar o próprio produto como um invasor externo faria em vez de confiar só em scanners; shift-left testing mapeado por fase do ciclo (planejamento → build → deploy → operação); segurança como cultura de pessoas, não só ferramental |
| [[wiki/sources/system-design-entrevista-cinema-draw-io]] | Rocketseat (João): entrevista de system design simulada ao vivo no draw.io para "reserva de ingressos de cinema" — follow-up questions, load balancer, MySQL vs. não-relacional, APIs externas de seatmap/pagamento, Redis com TTL como reserva de 15 min; autor expõe abertamente um bug de consistência não resolvido no próprio desenho |
| [[wiki/sources/injecao-sql-aula-modulo-seguranca]] | Aula prática (Express + `pg`, sem ORM) de SQL Injection ao vivo: bypass via `' OR '1'='1'` em query string e via `1 OR 1=1` em parâmetro de rota, retornando todos os usuários; correção via placeholders parametrizados (`$1`/`$2`); camada extra de validação de schema com Celebrate + Joi rejeitando o ataque antes da query rodar |
| [[wiki/sources/claude-tag-slack-terceiro-paradigma-llm]] | Lucas Montano (atribuição provável) reage ao Claude Tag (Claude no Slack) da Anthropic e à tese de Andrej Karpathy de "terceira reformulação da interface de LLM" (site → app → agente autônomo assíncrono organizacional); memória multiplayer por canal, modo ambient proativo; contraponto de Gergely Orosz — o breakthrough é integração confiável com sistemas internos, não a interface; Anthropic ultrapassa OpenAI no gasto em cartão corporativo em abril; alerta de vendor lock-in de memória organizacional |
| [[wiki/sources/arquitetura-frontend-dash-fornecedores-vs-microfrontends-super-roupas]] | Estudo de caso fictício "Super Roupas": 4 sistemas de fornecedor sem visibilidade unificada de status/atraso; solução "vendida" de microfrontends parciais unifica a experiência (sintoma errado, 3+ meses, alto atrito entre times); solução enxuta é dashboard read-only + BFF agregador (causa raiz, <2 meses, time de 4); eixo sênior (produto) vs. staff (vertical) e reflexão sobre "escalável para quê" |
| [[wiki/sources/tres-projetos-para-aprender-programar]] | Três projetos escolhidos pela habilidade que ensinam, não pelo portfólio: Snake (gerenciamento de estado), simulador de supermercado (modelagem de domínio) e Pathfinding (algoritmos como estratégia) — "software é argila, não Lego" |
| [[wiki/sources/gestao-de-custo-velocidade-modelos-de-ia-fable-sol]] | Fable (Anthropic) e Sol/GPT 5.6 (OpenAI) são os mais inteligentes no Artificial Analysis mas ~70× mais caros por tarefa que o DeepSeek V4; roteamento manual → skill/subagentes no Claude Code → Custom Router (Abacus.AI) como as três camadas de automação da escolha de modelo por inteligência/velocidade/custo |
| [[wiki/sources/palantir-ceo-token-tax-nvidia-scam-ia]] | Reação à entrevista de Alex Karp (CEO da Palantir) à CNBC sobre deal com a Nvidia que virou crítica ao modelo de cobrança por token da OpenAI/Anthropic — três argumentos (wealth tax, roubo de propriedade intelectual, preço deveria ser sobre valor); harness como multiplicador oculto de custo; quatro dicas de FinOps para IA |
| [[wiki/sources/marco-bruno-3-dicas-vaga-junior]] | Marco Bruno (Cohab Code): 3 dicas para conseguir a primeira vaga júnior — aplicar amplamente e investir em comunidade em vez de se autofiltrar, tratar toda entrevista como ensaio ("nunca aposte o que não pode perder"), e preparo mental para receber feedback sem se defender + persistência (perguntar quando tentar de novo) + transparência sobre prazos; observa vagas júnior exigindo pleno no mercado brasileiro |
| [[wiki/sources/large-scale-vs-complex-architecture]] | Large scale (capacidade/escala, dividir-para-conquistar, control plane) e complexidade (interdependência, legado poliglota tipo mainframe→AS/400→Linux→Windows) são eixos independentes; over-engineering vs. over-thinking como anti-patterns espelho; autor admite não ter métrica objetiva para "complexidade" |
| [[wiki/sources/node-single-thread-ssr-bloqueio-event-loop]] | Júnior Alves: uma única requisição de SSR pesado trava o event loop single thread do Node.js inteiro (tela em branco pra todo mundo); distinção I/O-bound vs. CPU-bound, por que `await`/`setTimeout` não resolvem, e as soluções reais — chunking, worker threads, filas, cache de renderização (ISR) |
| [[wiki/sources/10-conceitos-internos-frameworks-frontend]] | Short em português listando 10 mecanismos internos que React/Vue/Angular resolvem por baixo dos panos, em ordem decrescente: estado (prop drilling, derived state) → batching → tree shaking/code splitting → ciclo de vida → compilação → roteamento client-side (History API) → hydration/ilhas → reatividade (Virtual DOM vs. signals) → reconciliação (keys) → DOM; fecha com a tese de que frameworks existem para minimizar toques no DOM e aumentar produtividade |
| [[wiki/sources/ciclo-de-mudanca-de-arquitetura]] | Aula curta: ciclo operacional de uma mudança de arquitetura — avaliar 100% o AS-IS (tecnologia + regras de negócio) → desenhar o TO-BE → validar com POC testada na escala real esperada (não numa fração dela) → migrar em coexistência com o legado via padrões de transição → migração concluída vira o novo AS-IS, reiniciando o ciclo; tese central é que assertividade importa porque descobrir tarde que o caminho está errado é retrabalho caro |
| [[wiki/sources/escalabilidade-horizontal-vertical-custo-grafico]] | Aula curta e introdutória: diferença horizontal/vertical via analogias visuais (horizonte vs. imagem esticada) e exemplo gráfico de custo — horizontal permite adicionar exatamente a capacidade necessária (um servidor a mais), vertical em cloud providers costuma forçar dobrar o tier da instância, gerando capacidade ociosa; mais réplicas menores aumentam resiliência |
| [[wiki/sources/sre-sli-slo-sla]] | SRE trata confiabilidade como problema de engenharia: SLI mede, SLO define meta interna, SLA é contrato externo com margem de segurança, Error Budget governa velocidade vs. estabilidade; inclui alerting por burn rate e template de blameless post-mortem |
| [[wiki/sources/slo-sli-sla-exemplo-ecommerce]] | Aula curta e didática: a diferença entre SLO e SLA não está no número prometido, mas em quem são as partes do acordo — mesma promessa de disponibilidade é SLO entre times da mesma empresa e vira SLA quando o acordo cruza a fronteira entre empresas distintas, com consequência contratual |
| [[wiki/sources/recriando-zustand-javascript-puro-sem-provider]] | Transcrição de vídeo: recria o mecanismo central do Zustand (Observer + Map + useState/useEffect) em ~43 linhas de JS puro, sem Provider, demonstrado com color picker sincronizado em 3 pontos da árvore |
| [[wiki/sources/spec-driven-development-otimizando-contexto-agentes]] | RPI + Spec-Driven amarrados como resposta ao mesmo problema (janela ocupada = mais alucinação); breakdown de tasks executado com 4 subagentes em paralelo; artefato de "estado" pós-implementação para continuidade entre janelas |
| [[wiki/sources/subagentes-quando-vale-a-pena-custo-velocidade-tlc-spec-driven]] | Benchmark de campo (mesma spec de 17 tasks, 4 cenários): 1 subagente por task piora tempo, custo e qualidade ao mesmo tempo (25M tokens, nota 0,81) vs. sweet spot de 3 subagentes agrupados (10M tokens, nota 0,95, janela final 26% vs. 74% sem subagentes); Anthropic (custo 15× maior citado sem link) vs. Cognition/Devin ("subagentes fragmentam contexto") como duas leituras da indústria |
| [[wiki/sources/tecnologias-hype-passado-soap-xml-esb-jquery-cobol]] | Bernardo Lobato: cinco tecnologias fora do mainstream de hype que ainda sustentam sistemas críticos — SOAP (WSDL, contratos rígidos, NF-e), XML (auge corporativo pré-JSON), ESB (barramento central pré-microsserviços, "Erroneous Spaghetti Box"), jQuery ("write less, do more", ainda mantido em 2026) e COBOL (1959, sistema financeiro mundial, Pix, padrão atualizado em 2023); tese central: o ciclo de hype da comunidade não acompanha o ritmo real de obsolescência |
| [[wiki/sources/rotacao-de-contas-free-tier-llm-router-hostinger]] | Vídeo "boteco de tecnologia": AI Gateway self-hosted ("Nine Router", nome não confirmado) via deploy de um clique na Hostinger — mapeia o modelo que o Claude Code "acha" que usa para qualquer outro provider (GLM, MiMo) e rotaciona múltiplas contas free tier quando uma esgota; teste ao vivo mostra "Token Saver" piorando consumo (705k → 2,2M tokens de input) num caso Ruby on Rails; autor reconhece risco de banimento por detecção de abuso em contas free tier |
| [[wiki/sources/ia-2026-nao-e-so-prompt-nem-so-agente-codigo-fonte-tv]] | Código Fonte TV: panorama do vocabulário técnico de IA em 2026 — Loop Engineering e Graph Engineering (LangChain, 2026), Memory Layers (distinção atribuída à Anthropic), Spec-Driven Development, mensagens cruzadas entre subagentes via "list agents"; pesquisa salarial própria mostra adesão de devs a IA de 83% (2024) para 98,5% (2026); bloco patrocinado Hostinger (Horizons, GPU waitlist, Dokploy) |
| [[wiki/sources/15-dias-depois-lancar-sas-numeros-ataques-vulnerabilidades]] | Mano Davin, 15 dias após lançar o Find My SaaS: 12 mil usuários e 646 SaaS cadastrados via Google Analytics, R$ 4.819 de faturamento orgânico (boost pago, sem tráfego pago), 230 mil+ requisições numa VPS de 1 vCPU/4GB sem Kubernetes nem microsserviços, 157 tentativas maliciosas bloqueadas pelo Cloudflare, pentest voluntário encontra 12 vulnerabilidades incl. escopo OAuth aceito sem validação via URL; cronologicamente anterior ao incidente de SYN flood em [[wiki/sources/ddos-sim-flood-servidor-find-my-saas]] |
| [[wiki/sources/vibe-coding-jogos-um-prompt-vs-varios-estagios-produto]] | Por que uns vibe codam um jogo em 1 prompt e outros em 8? Testando os casos virais (snowboarder test one-shot com Opus 5/Fable 5 vs. golfe do ThePrimeagen em 8 prompts/~72M tokens), o autor replica um MVP de golfe na Unreal com o modo agente do ChatGPT em 3 prompts: a diferença é conhecimento de domínio + bom senso no prompt + colocar o agente em loop, não o modelo. Segunda metade: framework de estágios de maturidade de produto (0-5) e o gap 4→5 como unit economics (CAC/leads frios), não técnica |
| [[wiki/sources/harness-explicado-function-calling-hag-evals]] | Resposta a um vídeo anterior sobre harness: relato pessoal de um sistema RAG/HAG corporativo (chunking → vector DB → busca KNN/BM25 → prompt restrito a documentos → avaliação de fidelidade por outra IA) construído antes do termo "harness" existir; demo ao vivo de harness mínima em ~1 arquivo Python com a API da OpenAI (system prompt + 1 tool de bash + loop while true); workaround histórico via tags XML antes do function calling nativo existir em todo provider; tríade código determinístico + prompts + avaliação sistemática (LLM-as-judge + custo em tokens) como componentes obrigatórios de um sistema de IA bem construído |
| [[wiki/sources/crise-vagas-tech-juros-altos-nao-e-so-culpa-da-ia]] | Por que a vaga do júnior sumiu não é (só) culpa da IA: Selic em ~14,25%–15% desde 2024 torna crescimento via capital emprestado inviável para a maioria das empresas (EBITDA não bate o custo do dinheiro), tornando "não contratar" um cálculo de planilha; caso Tilibra (vender 30% da empresa é mais barato que se endividar), queda de 6,2% no crédito concedido em um mês, 8,9M CNPJs negativados; vaga júnior é "aposta no amanhã" — primeira cortada, última a voltar; recomenda não largar o emprego para estudar e acompanhar notícias de economia, não só de IA |
| [[wiki/sources/papinho-tech-solo-q-and-a-carreira]] | Q&A de carreira respondendo comentários: matemática é pré-requisito real da graduação em computação (área exata, Cálculo/Estatística na grade); EAD é acesso espetacular mas depende de autodisciplina; comunidades por afinidade técnica geram networking e devem ser retribuídas; não deixe um professor/colega ruim derrubar sua decisão de carreira; QA converge para arquiteto de soluções; formação em T + IA como multiplicador; "a régua sobe", saudosismo anti-vibe-coding é ignorar o mercado |
| [[wiki/sources/como-nunca-mais-esquecer-o-que-voce-estuda-programacao]] | Renato Augusto ("Mapa do Arquiteto"): esquecer o que se estuda é homeostase sináptica — o cérebro poda conexões no sono e só mantém o que tem repetição, emoção, utilidade, contexto, resolução de problema ou sobrevivência; a causa raiz é estudar tecnologia como se estuda para prova escolar; correção em três pilares — sempre definir uma necessidade antes de estudar, manter um único "projeto impossível" maior que a capacidade atual como laboratório vitalício, e investir 80% do tempo em fundamentos |
| [[wiki/sources/cqrs-dicionario-programador-codigo-fonte-tv]] | Código Fonte TV, "Dicionário do Programador": CQRS do zero — progressão de cenários de motivação (single-user → LAN multi-atendente → SaaS multi-tenant com 100k+ usuários), diagrama write→sync→read, quatro estratégias de sincronização (automática, eventual, controlada, sob demanda) e quatro aspectos de implementação (task-based UI, command bus sem retorno de dados, consistência de sincronização, domain events); fecha citando José Carlos Macoratti sobre Event Sourcing |
| [[wiki/sources/cqrs-e-event-sourcing-explicado-na-pratica]] | Vídeo pt-BR (autor não identificado): CQRS derivado de CQS em nível de função (`get`/`set`) até write/read model em nível de sistema; o "verdadeiro ganho" é fragmentar fisicamente o banco por natureza de carga (colunar/relacional/NoSQL); **impedance mismatch** (JSON de "criar ordem" → 4 linhas em 4 tabelas) como motivação central para Event Sourcing; conecta ao write-ahead log de bancos relacionais; ledger bancário para explicar imutabilidade (correção via transação inversa, nunca UPDATE); tese de fechamento — adotar isso é decisão de **domínio** (auditabilidade), não técnica. Patrocínio Abacus (DeepAgent vs. ChatGPT gerando MVP) |
| [[wiki/sources/cqrs-event-sourcing-full-cycle-wesley-williams]] | Full Cycle (Wesley Williams): CQRS motivado por exemplo de agregado DDD (ordem de serviço → pedido → cliente → indicação); atribui a criação do CQRS a Greg Young; Event Sourcing via analogia de saldo bancário e o banco imutável Datomic (Nubank); introduz **Command Sourcing** (Greg Young) — armazenar comandos, não só eventos, para simular decisões sob outro contexto de negócio; erro comum de reaproveitar models entre comando e leitura (viola SRP) |
| [[wiki/sources/event-sourcing-conceito-pros-contras-cases-mercado]] | Vídeo pt-BR (autor/canal não identificado, apresentador endereça o público como "ARQ"): Event Sourcing do zero — regra de só-insert, variante leve via flag `enabled` sem event store completo, arquitetura de referência (streaming/Kafka + componente de registro + componente de replay), prós (reprodutibilidade total, auditoria, troubleshooting) e contras (volume de dados/infra, complexidade de código, tempo de desenvolvimento); quatro cases de mercado relatados pelo autor — Saga, opt-in/LGPD, auditoria financeira, faturamento de telecom sob fiscalização Anatel |
| [[wiki/sources/o-que-sobrou-pro-dev-junior-eric-wendel]] | Erick Wendel: a posição de Dev Júnior não foi eliminada pela IA, foi remodelada — a ordem de aquisição de fundamentos se inverteu (alto nível/produto primeiro, fundamentos sob demanda depois, em vez do bottom-up tradicional); gerar código com IA ≠ saber construir software, julgamento continua vindo de experiência; levantamento informal no LinkedIn mostra vagas júnior brasileiras ainda cobrando fundamentos clássicos, enquanto vagas americanas já esperam fluência com IA — defasagem que o autor espera ver chegar ao Brasil |
| [[wiki/sources/leetcode-system-design-entrevista-versus-trabalho-real-na-era-da-ia]] | Augusto Galego (autoria confirmada por autorreferência na fala) reage a tweet de "Bero": vale mais parecer bom dev (LeetCode + System Design para entrevista) do que ser bom dev de fato? Concorda em parte — GitHub/SaaS pessoal perdeu poder de sinal (IA barateou o artefato), LeetCode caiu de valor prático mas continua filtrando entrevista presencial de Big Tech, System Design subiu como o novo eixo de diferenciação real no trabalho; ponto cego do argumento: quem tem o mesmo teto de capacidade da IA é substituído por ela — o diferencial sustentável é entender como as coisas funcionam (arquitetura, banco de dados, CI/CD, observabilidade, feature flags), não só operar a ferramenta |
| [[wiki/sources/spec-writer-skill-criterios-de-boa-spec]] | Autor não identificado, demo ao vivo no Claude Code: skill pessoal "Spec Writer" (6 etapas) converte uma feature de PRD numa tech spec, validada contra um framework de 7 critérios — falseabilidade, comportamento (não implementação), invariantes, edge cases nomeados, fronteira/escopo, entradas/restrições, decisões de negócio; exemplo didático de guia faltando (login sem redirect especificado) |
| [[wiki/sources/xss-cross-site-scripting-luiz-viana]] | Luiz Viana demonstra os três tipos de XSS (reflected, stored, DOM-based) no DVWA em quatro níveis de segurança: blocklist de tag `<script>` contornada com `<img onerror>`/`<body onload>`, restrição client-side `maxlength` removida via DevTools, e DOM XSS invisível a WAF/logs de servidor porque o payload nunca sai do navegador |
| [[wiki/sources/hospedando-site-completo-em-url-fragment-brotli-webassembly]] | Michel Leonardo parte da inspiração de um XSS reflexivo clássico para hospedar um site HTML/CSS/JS inteiro dentro do fragment identifier de uma URL: minificação + Brotli + Base64URL para caber, e um descompressor Brotli escrito em Go/TinyGo rodando via WebAssembly no navegador (sem servidor, sem header `Content-Encoding`), com esquema multipart para contornar o limite de ~2 MB do fragment |
| [[wiki/sources/xss-attack-dicionario-programador-codigo-fonte-tv]] | Código Fonte TV, "Dicionário do Programador" (patrocínio Alura): introdução a XSS via estudo de caso narrativo (loja do Bob/atacante Cecília) — reflected XSS exige engenharia social (link malicioso distribuído) vs. stored XSS entregue automaticamente pelo próprio site (exemplo de fórum); checklist de mitigação (sanitização, CSP, `HttpOnly`); estatísticas de mercado citadas sem fonte primária (74%/60%) |
| [[wiki/sources/arquitetura-limpa-por-que-e-tao-popular]] | Autor não identificado explica por que Clean Architecture é tão popular via exemplo prático (`CreateUser`/`User`/`UserRepository`/adapter Postgres) de DI e inversão de dependência; contrasta com Hexagonal ("mesma coisa, nomenclatura diferente"), Onion/Layered e DDD; pontos fortes (testabilidade, independência de framework) e fracos (boilerplate, dificuldade de debugar implementação "escondida" atrás da interface, atrito com frameworks opinativos); conclui que a popularidade vem mais da fama de Uncle Bob que de mérito técnico exclusivo |
| [[wiki/sources/system-design-load-balancer-nivel-macaco]] | Instrutor "Horácio Fiasco"/"Fiascão" (autor não identificado com certeza) demonstra load balancer num simulador de servidor: nível 1 (poucos usuários, sem LB — introduzi-lo seria over-engineering) → nível 2 (servidor único satura, LB com round robin e múltiplos servidores resolve) → nível 3 (L4 vs. L7, Global Load Balancer por geolocalização, Gateway Load Balancer/Cloudflare, Ingress); FAQ final distingue Load Balancer de DNS via analogia de restaurante (DNS escolhe a mesa, LB escolhe o garçom, e só o LB faz health check) |
| [[wiki/sources/seedwork-martin-fowler]] | Martin Fowler (bliki, 2003, mesmo dia que o Application Boundary): "seedwork" — framework mínimo que cada time modifica livremente, reuso por copiar-e-colar reabilitado como pragmático quando um bom framework compartilhado não está ao alcance; cita "DLL-hell" da Microsoft como prova de que até reuso maduro é difícil; reuso entre aplicações é mais difícil que reuso interno porque uma ApplicationBoundary é uma construção social |
| [[wiki/sources/microsservicos-historia-soa-esb-bernardo-lobato]] | Bernardo Lobato: origem histórica de "microsserviços" — Peter Rogers cunha "microweb service" em 2005 como contraponto ao SOA/ESB dominante (SOAP/XML pesado, barramento central); nome consolidado em 2012, mesmo ano de "Microservices — Java, the Unix Way"; três requisitos práticos (standalone, deploy independente, funcionalidade útil), banco exclusivo por serviço via API, exemplo de streaming (recomendação vs. entrega de vídeo), benefícios/desafios, e capacitação de time como desafio central pouco discutido |
| [[wiki/sources/continuous-delivery-martin-fowler]] | Bliki de Fowler (2013): define "Continuous Delivery" — capacidade (não ato) de lançar em produção a qualquer momento; quatro indicadores do grupo de CD da Thoughtworks; distinção precisa vs. Continuous Deployment; DevOps culture além de dev+ops; crédito a Jez Humble |
| [[wiki/sources/como-transistores-formam-portas-logicas-celulas-padrao-cmos]] | [[wiki/entities/branch-education\|Branch Education]]: analogia "transistor = pino de Lego" para explicar FinFET tipo N/P, o inversor CMOS de 2 transistores, e como NAND (4)/AND/NOR/OR (6)/XOR/XNOR (10) se constroem em topologia série/paralelo; hierarquia célula padrão → célula macro (somador ~160, multiplicador ~6.100) → núcleo IP → chip com ~26 bilhões de transistores |
| [[wiki/sources/levelsio-china-guardrails-multi-modelo-opus-5]] | [[wiki/entities/lucas-montano\|Lucas Montano]] parte de tweet de [[wiki/entities/pieter-levels\|Pieter Levels]] (Kimi K3 termina tarefa enquanto Claude perde 2 semanas em guardrails, rebaixado Opus→Sonnet "por segurança") para duas teses: risco geopolítico real de negócio americano sobre modelo chinês (janela de atraso da China encolhendo), e "a era do modelo único acabou" — roteamento por **tolerância a guardrail** (Claude para Stripe/e-mail sensível, modelo permissivo para hobby); benchmarks do Opus 5 (forte em Agentic Terminal Coding/Agent Search/Computer Use, atrás do GPT 5.6 Sol em coding puro, sem avanço em dual-use de risco) |
| [[wiki/sources/rag-introducao-pipeline-completo]] | Aula introdutória de RAG (estilo [[wiki/entities/full-cycle\|Full Cycle]]): o que significa cada letra da sigla, os dois pipelines (ingestão e consulta), [[wiki/concepts/chunking\|chunking]], embeddings/`pgvector`, metadados como mecanismo de filtro e de segurança de acesso, [[wiki/concepts/elegibilidade-de-chunks\|chunks elegíveis]] com threshold de confiança (recusar responder é melhor que alucinar), e a distinção explícita de que RAG não é [[wiki/concepts/agente-ia\|agente de IA]] |
| [[wiki/sources/cqrs-volume-modelo-consistencia-forte-eventual]] | Vídeo de série de System Design (autor não identificado): CQRS enquadrado em dois motivadores independentes (volume e modelo/assinatura); forma mais simples é mesmo código-fonte com deployments escalados de forma diferente, roteados pelo API Gateway; seis técnicas de sincronização write→read organizadas em consistência forte (mesma base+materialized view, transação cruzando write/query service, API Composition) vs. consistência eventual (read replicas, eventos com o bug da escrita dupla, polling) |
| [[wiki/sources/prompt-context-harness-engineering-tres-pilares]] | Transcrição didática (autor não identificado): evolução prompt engineering → context engineering → harness engineering amarrada ao crescimento histórico da janela de contexto (4k tokens em 2022 → 1M hoje); mantra "se você não é o modelo, você é o harness" restaurado em português sem atribuição; gráfico de complexidade-versus-tempo de Robert Martin/Clean Architecture citado como justificativa de investir em harness |
| [[wiki/sources/jose-jws-jwe-jwk-jwa-algorithm-confusion-paseto]] | Bernardo Lobato, "Anatomia de um Token 2": ecossistema JOSE (JWS assinatura/JWE criptografia/JWK chaves em JSON/JWA catálogo de algoritmos) por trás do JWT; JWA como fonte da cipher agility, causa raiz do ataque de algorithm confusion (`alg: none`, caso Tim McLean 2015, variante RS256→HS256); PASETO como alternativa de cipher rigidity com versões fixas (Ed25519/AES-256-GCM) |
| [[wiki/sources/anatomia-de-um-token-1-opaco-vs-autocontido-bernardo-lobato]] | Bernardo Lobato, "Anatomia de um Token 1" (predecessor do vídeo acima): distinção arquitetural [[wiki/concepts/token-opaco\|token opaco]] vs. token autocontido (JWT), geração segura via CSPRNG (256 bits) vs. UUID v4 (122 bits), token vs. ID, [[wiki/concepts/api-key\|API key]] e session token como usos de token opaco, introdução superficial ao JOSE, e [[wiki/concepts/cwt-cbor-web-token\|CWT]] para IoT |
| [[wiki/sources/fatores-nao-tecnicos-codigo-ruim-bons-desenvolvedores-bernardo-lobato]] | Bernardo Lobato, vídeo curto/reflexivo fora da série técnica hands-on: framework de quatro fatores não técnicos (pressão de prazo, contexto do projeto/legado, conhecimento incompleto, incentivos organizacionais) que explicam código abaixo do potencial mesmo em bons profissionais; conclusão evita normalizar atalho como desculpa — o ponto é tornar a dívida consciente visível |
| [[wiki/sources/particionamento-por-list-postgresql-sql-30-dias]] | Autor não identificado, playlist "SQL em 30 Dias" (dia 13): `PARTITION BY LIST` no PostgreSQL para conjuntos conhecidos e finitos de valores (ex.: UF/estado), em contraste com `PARTITION BY RANGE` do "dia 12" (não ingerido); demo de [[wiki/concepts/particionamento-de-tabela\|partições nomeadas]] + partição `DEFAULT` como catch-all, e chave primária composta incluindo a coluna de particionamento |
| [[wiki/sources/particionamento-por-hash-postgresql-sql-30-dias]] | Autor não identificado, mesma playlist "SQL em 30 Dias": `PARTITION BY HASH` (`MODULUS`/`REMAINDER`) para distribuir registros sem separação natural por período/lista; autor se corrige explicitamente ao usar "sharding" como analogia — HASH roteia automaticamente mas continua numa única instância Postgres, ver [[wiki/concepts/sharding]]; introspecção de partições via catálogo (`pg_partition_tree`/`pg_get_expr`) |
| [[wiki/sources/escopo-de-projetos-processo-nao-resultado-lorehub]] | [[wiki/entities/lord-lorehub\|Lord (LoreHub)]]: valor de um projeto pessoal está no processo/aprendizado, não na ambição da ideia; método de checklist `.md` de v1 via [[wiki/concepts/user-stories\|user stories]], complementado por **engineering stories** ("como dev, quero...") para requisitos invisíveis ao usuário; responde pergunta de espectador sobre medo de aplicar para estágio — variante de [[wiki/concepts/sindrome-do-impostor\|síndrome do impostor]] anterior à reprovação |
| [[wiki/sources/database-branching-testes-neon-fernanda-kipper]] | [[wiki/entities/fernanda-kipper\|Fernanda Kipper]]: banco de teste único compartilhado por todas as branches causa colisão de esquema quando migrations concorrentes se atropelam (testes instáveis, dados contaminados, times bloqueados); solução via [[wiki/concepts/database-branching\|database branching]] — banco isolado por branch usando **copy-on-write**, demonstrado com [[wiki/entities/neon-database\|Neon]] + integração automática com a [[wiki/entities/vercel\|Vercel]] no portal `fernandakipper.com` |
| [[wiki/sources/pare-de-ter-ideias-icp-lean-canvas-obsoleto-ia]] | [[wiki/entities/lucas-montano\|Lucas Montano]] (provável): [[wiki/concepts/lean-canvas\|Lean Canvas]] de Ash Maurya é inútil como passo 1 obrigatório em 2026 — só problema e [[wiki/concepts/icp-ideal-customer-profile\|ICP]] continuam essenciais; gargalo de startup mudou de "programar" (meses em 2012) para "validar" (dias com IA, estudos GitHub/YC); dev é ICP ruim para ferramentas de dev; "já existir" é sinal de mercado, não motivo para desistir (case Persoa/Cluely/Granola) |
| [[wiki/sources/akita-pratica-deliberada-mito-do-talento]] | [[wiki/entities/fabio-akita\|Fábio Akita]]: talento inato não existe — citando *Talent Is Overrated* de [[wiki/entities/geoff-colvin\|Geoff Colvin]], desconstrói o mito de Mozart como "faísca divina" ([[wiki/concepts/mito-do-genio-mozart]], 18 anos de treinamento antes da primeira obra de nível mundial); detalha estrutura da [[wiki/concepts/pratica-deliberada\|prática deliberada]] ([[wiki/concepts/zona-de-aprendizado\|zona de aprendizado]], alta repetição, 4-5h/dia); fecha com [[wiki/concepts/autoavaliacao-vs-validacao-externa\|autoavaliação vs. validação externa]] |
| [[wiki/sources/test-automater-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição do próprio termo **test automater**: a pessoa/papel do projeto responsável por construir (automatizar) os testes, distinta do "subject matter expert" que decide quais testes devem existir — primeira fonte da série a tratar teste como divisão de trabalho entre papéis, não só vocabulário técnico |
| [[wiki/sources/procedure-variable-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição do próprio termo **procedure variable** (function pointer/delegate): variável que referencia um procedimento em vez de um dado, viabilizando dynamic binding — mecanismo por trás do [[wiki/concepts/test-doubles\|Configurable Test Double]] e precursor histórico do despacho dinâmico ([[wiki/concepts/polimorfismo]]) em C++ pré-OOP |
| [[wiki/sources/observation-point-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição do próprio termo **observation point**: como o teste inspeciona o estado pós-exercício do SUT — contraparte simétrica de [[wiki/sources/control-point-xunitpatterns\|control point]], fecha a hierarquia interaction point → control point \| observation point |
| [[wiki/sources/interaction-point-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição do próprio termo **interaction point**: qualquer ponto no qual um teste interage com o SUT — categoria mãe exaustiva de [[wiki/sources/control-point-xunitpatterns\|control point]] e [[wiki/sources/observation-point-xunitpatterns\|observation point]], fechando a hierarquia completa do glossário |
| [[wiki/sources/customer-test-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição do próprio termo **customer test**: teste da funcionalidade visível do sistema geral, com SUT igual à aplicação inteira ou módulo funcional de ponta a ponta — fecha, de fonte isolada, o par de contraste já citado em [[wiki/sources/unit-test-xunitpatterns\|unit test]] e [[wiki/sources/sut-xunitpatterns\|SUT]], acrescentando o critério de independência das decisões de design internas ao SUT |
| [[wiki/sources/jmock]] | Primeira entrada da categoria **Tools** (não Glossary) do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) ingerida na wiki: descreve o [[wiki/entities/jmock\|JMock]] como framework dinâmico de [[wiki/concepts/test-doubles\|Mock Object]] para Java, com destaque para a **Configuration Interface** fluente — dá fonte primária concreta ao "gerado por reflexão/proxy dinâmico como no exemplo com JMock" já citado de passagem em [[wiki/sources/test-stub-xunitpatterns-meszaros]] |
| [[wiki/sources/utwhcm-xunitpatterns]] | Primeira entrada da categoria **References** (bibliografia) do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) ingerida na wiki — sigla **[UTwHCM]**, citação ao artigo externo de [[wiki/entities/sven-gorts\|Sven Gorts]] sobre mocks construídos à mão; revela, pela estrutura de link do site, a subdivisão **Hand-Built vs. Dinamicamente Gerado** dentro de Configurable Test Double, corrigindo imprecisão anterior em [[wiki/concepts/test-doubles]] |
| [[wiki/sources/decorator-xunitpatterns]] | Primeira entrada da categoria **External Patterns** do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) ingerida na wiki: verbete curtíssimo que cita a definição canônica do [[wiki/concepts/decorator-pattern\|Decorator]] do [[wiki/entities/gang-of-four\|GOF]] ("attach additional responsibilities to an object dynamically"), sem elaboração própria de Meszaros — dá fonte primária em inglês, independente das fontes secundárias em vídeo já usadas na página de conceito |
| [[wiki/sources/test-driven-development-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola a definição formal do próprio termo **test-driven development**: distingue TDD de [[wiki/concepts/test-first-development\|test-first development]] pelo critério de fazer o código de produção funcionar um teste de cada vez, característica batizada de [[wiki/concepts/emergent-design\|emergent design]]; cita [[wiki/concepts/storytest-driven-development\|storytest-driven development]] como termo relacionado, sem definir |
| [[wiki/sources/algoritmos-de-ordenacao-bubble-insertion-selection-merge-quicksort-heapsort]] | Aula com framing de concurso: seis algoritmos de ordenação passo a passo — Bubble, Insertion e Selection Sort (comparativos O(n²)), Merge Sort e Quicksort (dividir-para-conquistar), Heapsort (Max Heap sobre árvore binária); traz Selection Sort, mecanismo de partição do Quicksort e construção do Max Heap pela primeira vez para a wiki |
| [[wiki/sources/ordenacao-selection-quicksort-bubble-sort-live-coding]] | Corte de live coding do canal [[wiki/entities/fernanda-kipper\|Fernanda Kipper]] (continuação da live de busca binária): pergunta de abertura sobre qual algoritmo o `.sort` nativo usa; [[wiki/concepts/selection-sort\|Selection Sort]] O(n²) com o exemplo de artistas/plays do livro *Entendendo Algoritmos* e descarte da constante ½; [[wiki/concepts/quicksort\|Quicksort]] (caso base `len < 2`, pivô, particionamento, n por nível × log n níveis, pior caso O(n²)); [[wiki/concepts/bubble-sort\|Bubble Sort]] (`for` dentro de `for`); eficiência do Quicksort atrelada à [[wiki/concepts/escolha-de-pivo\|escolha do pivô]]. Sinaliza imprecisões da fonte (caso base, pior caso pelo formato da entrada) |
| [[wiki/sources/recursao-vs-iteracao-call-stack-tail-call-optimization]] | Recursão vs. iteração não é hierarquia de eficiência, é tese de Church-Turing: toda linguagem Turing-completa permite converter uma na outra; call stack é só uma estrutura de dados alocável manualmente; tail call optimization (ausente em Python) só se aplica quando a chamada recursiva é a última operação da função; leitura de assembly `call` vs. `jump` |
| [[wiki/sources/tres-mentiras-que-te-reprovam-em-entrevistas-de-arquitetura-de-sistemas]] | Três crenças que reprovam em entrevista de arquitetura: (1) o enunciado já define o problema — na prática ele é vago por construção e exige levantar requisitos antes de desenhar; (2) velocidade é sinal de competência — a sessão mede raciocínio e justificativa, não tempo; (3) existe "a melhor tecnologia" — a melhor alternativa é derivada do caso de uso comparado a prós e contras, o que torna fundamentos mais valiosos que qualquer stack |
| [[wiki/sources/como-calcular-complexidade-de-algoritmos-big-o-em-3-passos]] | Método operacional de 3 passos para calcular Big-O: achar as repetições, checar a complexidade de funções nativas da linguagem via documentação (cppreference), ignorar constantes e manter o termo de maior grau; heurística de 10⁷–10⁸ operações/segundo para prever se uma solução passa dentro do tempo; exemplo didático de `sort()` (O(n log n)) tornando uma solução "mais curta" pior que dois loops lineares (O(n)) |
| [[wiki/sources/3-fatores-nao-tecnicos-para-entregar-projetos-de-ia-em-empresas]] | Implementador de IA (dois anos full-time vendendo/entregando para empresas): excelência técnica é pré-requisito não negociável, mas o que decide sucesso é (1) entregar [[wiki/concepts/mvp\|MVP]] integrado cedo para conduzir o cliente na descoberta do escopo (que só se revela durante a execução), (2) controlar o hype externo que o cliente traz para dentro do escopo via comunicação constante e negociação de trade-off, e (3) preparar a empresa para a mudança cultural que todo serviço de IA implica, incluindo resistência política de stakeholders internos — tudo a serviço de [[wiki/concepts/recorrencia-em-servicos-de-ia\|recorrência]], já que cliente insatisfeito não recontrata |
| [[wiki/sources/test-first-development-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **test-first development**: guarda-chuva genérico do qual [[wiki/concepts/tdd\|TDD]] é caso específico, aplicável tanto no nível de unit test quanto de customer test — fecha a lacuna deixada por [[wiki/sources/test-driven-development-xunitpatterns]], que só citava o termo por contraste |
| [[wiki/sources/emergent-design-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **emergent design**: o oposto formal de [[wiki/concepts/bduf\|BDUF]] (Big Design, Up Front) — deixar o design certo ser descoberto à medida que o software evolui um teste de cada vez em [[wiki/concepts/tdd\|TDD]] — fecha a lacuna deixada por [[wiki/sources/test-driven-development-xunitpatterns]], que só citava o termo por contraste |
| [[wiki/sources/storytest-driven-development-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **storytest-driven development (STDD)**: variação do [[wiki/concepts/tdd\|TDD]] que escreve customer tests antes da funcionalidade correspondente, cunhada por Joshua Kerievsky (Industrial XP) — fecha a lacuna deixada por [[wiki/sources/test-driven-development-xunitpatterns]] e [[wiki/sources/test-first-development-xunitpatterns]], que só citavam o termo por contraste |
| [[wiki/sources/ixp-industrial-xp-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]], seção References) que isola, com fonte primária dedicada, a definição do próprio termo **Industrial XP (IXP)**: variante "de marca" do [[wiki/concepts/extreme-programming\|XP]] criada por [[wiki/entities/joshua-kerievsky\|Joshua Kerievsky]] para escalar suas práticas em empresas maiores (ex.: Project Chartering) — fecha a lacuna de atribuição deixada por [[wiki/sources/storytest-driven-development-xunitpatterns]] |
| [[wiki/sources/test-context-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **test context**: mesma equivalência a [[wiki/sources/test-fixture-xunitpatterns\|test fixture]], com o dado novo de que o **RSpec** usa esse nome literalmente ("context") e um exemplo de código do Four-Phase Test |
| [[wiki/sources/bduf-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **BDUF** (Big Design, Up Front): a abordagem clássica waterfall onde todos os requisitos são entendidos antecipadamente e o design é feito numa única fase — fecha o par de contraste com [[wiki/sources/emergent-design-xunitpatterns]], promovendo [[wiki/concepts/bduf]] de stub inferido para stable |
| [[wiki/sources/rspec-xunitpatterns]] | Verbete da categoria **xUnit Members** do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) dedicado ao framework **[[wiki/entities/rspec\|RSpec]]**: uma das primeiras "novas gerações" de membros do xUnit para "Tests as Specification" — troca todo vocabulário de teste por vocabulário de especificação (fixture→context, Test Method→specify, assert→should); cita [[wiki/entities/jbehave\|JBehave]] como equivalente Java; fecha a lacuna de RSpec sem página própria deixada por [[wiki/sources/test-context-xunitpatterns]] |
| [[wiki/sources/substitutable-dependency-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **substitutable dependency**: a propriedade de um DOC poder ser trocado por um Test Double, citada de passagem em várias fontes anteriores sem nunca ter sido definida diretamente; nomeia os três mecanismos formais — **Dependency Injection**, **Dependency Lookup** e **Test-Specific Subclass** (este último, inédito na wiki) |
| [[wiki/sources/extract-interface-xunitpatterns]] | Verbete de **Code Refactorings** (não Glossary) do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]), conteúdo atribuído ao próprio [[wiki/entities/martin-fowler\|Fowler]] (*Refactoring*): extrair para uma interface própria o subconjunto de uma classe usado por vários clientes; fecha a lacuna "Extract Interface [Fowler] também não tem página própria" citada de passagem em duas fontes anteriores sobre Test Doubles |
| [[wiki/sources/extract-method-xunitpatterns]] | Verbete-irmão de **Code Refactorings** do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]), mesma proveniência host≠autor (conteúdo atribuído a [[wiki/entities/martin-fowler\|Fowler]]): transformar um fragmento de código repetível num método nomeado; fecha a lacuna "Extract Method [Fowler]" citada de passagem em [[wiki/sources/testcase-class-xunitpatterns]] e [[wiki/concepts/refatoracao]] como técnica para eliminar Test Code Duplication |
| [[wiki/sources/annotation-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **annotation**: "uma forma de indicar algo sobre algo", usando o [[wiki/entities/junit\|JUnit]] 4.0 como exemplo canônico (marca Testcase Classes e Test Methods) e o NUnit como equivalente via **attributes** — fecha um detalhe até agora só citado de passagem na página do JUnit |
| [[wiki/sources/analise-curriculo-vaga-junior-desenvolvedor]] | Vaga fake real de desenvolvedor júnior (Node/TypeScript/Java/React/AWS/Terraform) usada para avaliar três currículos reais anonimizados: projeto pessoal com link supera formatação de currículo, e habilidade listada (Java) sem nenhuma evidência no corpo do texto vira pergunta certa em entrevista |
| [[wiki/sources/agent-waves-custo-modelos-fortes-fracos-kimi]] | "Agent Waves" (rebatismo do Padrão Orquestrador já conhecido) + roteamento por papel — modelo forte/caro (Kimi K3) só no coordenador que planeja, modelo barato (Kimi K2.7 Code) nos workers de implementação; simulação projeta ~34% de economia, teste real na API da Kimi via OpenCode só confirma ~5%, atribuído a tarefa pequena e implementação não otimizada do pipeline; alerta central: usar o mesmo modelo caro em todos os subagentes só aumenta custo, porque cada subagente reinjeta contexto |
| [[wiki/sources/guia-pratico-subagents-claude-code-configuracao-fork-invocacao]] | Guia prático de subagents no Claude Code: distingue fork (`/fork`, clona toda a conversa) de subagent (não herda conversa); três formas de invocação (linguagem natural, `@nome-do-agent`, `claude --agent`); campos de configuração `permission mode`, `isolation`, `max turns`, `skills`, `memory` (user/projeto/local), `background`; opinião do autor: o ganho do subagent está no isolamento de contexto, não no paralelismo massivo |
| [[wiki/sources/ia-nao-vai-substituir-desenvolvedor-2026-governanca-seguranca]] | IA não substitui o dev porque orquestrar código em software real de empresa continua sendo trabalho humano; provocação para repensar sprints (tarefas maiores, ciclos menores); governança de gasto e segurança contra ataques de anomalia (extração de dados via agente com poucas interações, distinto do ataque de destilação em massa atribuído à Alibaba contra a OpenAI) são os temas que de fato ocupam empresas grandes, mas raramente viram conteúdo mainstream |
| [[wiki/sources/formar-para-pleno-nao-junior-mercado-fundamentos-livros-algoritmos]] | Quem cursa graduação de 4-5 anos deveria se formar preparado para nível pleno, não júnior (exceto em empresas de prestígio que pagam júnior como pleno); *Entendendo Algoritmos* como porta de entrada acessível para o CLRS/Cormen; bootcamp de frontend como via de entrada saturada mesmo antes da IA; dado anedótico (fonte não confirmada) de queda de vagas júnior nos EUA revertendo tendência de crescimento |
| [[wiki/sources/ia-paradoxo-de-jevons-camada-de-abstracao-futuro-do-programador]] | Geração de código por IA como mais um degrau na escada histórica de abstração (compilador provocou a mesma resistência de programadores assembly que a IA provoca hoje); ressalva de que a analogia não é perfeita porque LLMs são estocásticas; Paradoxo de Jevons aplicado a emprego via radiologia (Hinton), caixa eletrônico (Bessen) e mecanização agrícola como contraexemplo; Kent Beck: "90% das habilidades desvalorizadas, 10% mil vezes mais valiosas" |
| [[wiki/sources/cinema-e-programacao-diretor-de-ia-carreira-lucas-badico]] | Lucas Badico relata trabalho ~95% executado por IA (ele só testa/valida), ansiedade crescente proporcional ao uso, e a sensação de ter virado "diretor de IA"/"babá de IA"; tese de que o valor do profissional migrou do conhecimento pessoal para a ferramenta da empresa (paralelo com industrialização); conselho de carreira via metáfora de diretor de cinema (comece na "produção", não na direção); anuncia intenção de cancelar o Claude e voltar a codar manualmente em lives |
| [[wiki/sources/mercado-cobol-mainframe-pesquisas-retorno-ti]] | Autor não identificado (~40 anos em empresas com mainframe) reúne quatro pesquisas de mercado sobre COBOL/mainframe: 91% dos empregadores contratando para posições novas (79% mid-level, 51% entry-level), só 3,2% planejando desativar o mainframe, tendência de modernização por integração (Kyndryl), e 92% dos especialistas COBOL tratando os sistemas da própria empresa como críticos; conclusão: mercado não quer "programador COBOL" isolado, quer quem combina sistema legado com ferramentas modernas |
| [[wiki/sources/guia-claude-code-para-startups-anthropic-ai-native-sdlc]] | Reação a playbook da Anthropic com startups de rápido crescimento sobre [[wiki/concepts/sdlc-nativo-de-ia\|SDLC nativo de IA]]: cinco regras ([[wiki/concepts/everyone-ships\|everyone ships]], automate the tedium, trust but verify, build for rebuilding, prototype/dog food/productionize); risco de [[wiki/concepts/risco-de-outage-fornecedor-ia\|dependência de fornecedor único]]; controvérsia pública Shopify/Tobi Lütke sobre o Claude Code não ler [[wiki/concepts/agents-md-vs-claude-md\|AGENTS.md]] (contradiz nota pré-existente na wiki) |
| [[wiki/sources/6-conselhos-carreira-programador-10-anos-experiencia]] | Autor não identificado condensa 10 anos de carreira em 6 conselhos: faculdade se possível (refutando o contra-exemplo Zuckerberg/Gates, que saíram com algo já funcionando), [[wiki/concepts/ingles-para-desenvolvedores\|inglês]] como gate de acesso ao mercado global, projetos como ponte entre teoria e prática, [[wiki/concepts/fundacao-tecnica\|fundamentação teórica]] para guiar a IA corretamente, currículo orientado ao que as vagas pedem, e — o "melhor conselho" — [[wiki/concepts/loop-de-feedback-rapido\|loop de feedback rápido]] ("10.000 feedbacks" em vez de "10.000 horas"); fecha com ownership genuíno como o traço mais raro de ensinar |
| [[wiki/sources/sunit-xunitpatterns]] | Verbete da categoria **xUnit Members** do xUnitPatterns.com (Meszaros) dedicado ao próprio **[[wiki/entities/sunit\|SUnit]]**: autodenominado "a mãe de todos os frameworks de teste unitário", membro da família xUnit para Smalltalk, disponível em sunit.sourceforge.net — primeira fonte primária isolada sobre o framework em si, fechando a lacuna deixada por [[wiki/sources/xunit-xunitpatterns]] |
| [[wiki/sources/testcase-class-xunitpatterns]] | Verbete da categoria **XUnit Basics** do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) dedicado ao próprio termo **Testcase Class** (também conhecida como Test Fixture em VbUnit/NUnit): confirma a reclassificação de [[wiki/sources/test-case-xunitpatterns\|test-case-xunitpatterns]] (Testcase Class = Test Suite Factory) e detalha a mecânica completa — cria um Testcase Object por Test Method, agrupados num Test Suite Object consumido pelo Test Runner; traz o primeiro exemplo de código de uma Testcase Class (Java/JUnit 3) já ingerido na wiki |
| [[wiki/sources/consultoria-e-uma-boa-opcao-de-carreira]] | Relato pessoal (transcrição de vídeo/live) respondendo "consultoria é uma boa?": consultoria BR descrita como menos madura que na Espanha; caso próprio de [[wiki/concepts/cadeia-de-intermediacao-em-consultoria\|subcontratação em cadeia]] numa multinacional (três empresas de apontamento simultâneo); conclui que [[wiki/concepts/trabalhar-para-produto-vs-consultoria\|produto bate consultoria]] em dinheiro e gestão, mas relativiza com experiência pessoal positiva dentro do esquema intermediado |
| [[wiki/sources/agilidade-manifesto-agil-fabio-akita]] | Akita contra a indústria de consultoria ágil: o manifesto (2001) é "para o desenvolvimento ágil", ágil é adjetivo não substantivo vendável (Dave Thomas, GOTO 2015); Lean/Kanban/Six Sigma não se transferem para software (sem restrições físicas); consultorias sobrevivem do medo de decidir; tese central: [[wiki/concepts/accountability-em-equipes-ageis\|ser ágil é ser adulto]] (accountability, não só autonomia) |
| [[wiki/sources/o-que-estudar-vale-a-pena-aprender-programar-com-ia]] | Autora não identificada: o papel do sênior nunca foi majoritariamente escrever código, mas [[wiki/concepts/niveis-de-senioridade-system-design\|tomar decisão técnica/arquitetural e trade-off]]; releitura de Entendendo Algoritmos, blog de [[wiki/entities/martin-fowler\|Martin Fowler]], [[wiki/concepts/monolith-first\|monolito]] reavivado por agentes de IA (mais contexto num único repositório), [[wiki/concepts/clean-architecture\|Clean Architecture]] usada para guiar agentes, *Designing Data-Intensive Applications* ([[wiki/entities/martin-kleppmann\|Kleppmann]]) e [[wiki/concepts/observabilidade\|observabilidade]] como próximos temas; [[wiki/concepts/forward-deployed-engineer\|forward deployed engineer]] citado como exemplo da tese |
| [[wiki/sources/attribute-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **attribute**: "uma característica de algo" — no xUnit, ou sinônimo de [[wiki/sources/annotation-xunitpatterns\|annotation]] (confirmando, do lado inverso, que NUnit usa "attribute" onde JUnit usa "annotation") ou sinônimo de [[wiki/concepts/instance-variable\|instance variable]], sentido inédito na wiki |
| [[wiki/sources/need-driven-development-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **need-driven development**: nomeia formalmente o processo outside-in/London School de [[wiki/concepts/tdd\|TDD]] até então só descrito informalmente na wiki — código escrito de fora para dentro, todo código dependente substituído por [[wiki/concepts/test-doubles\|Mock Object]] verificando [[wiki/concepts/indirect-input-output\|indirect outputs]], camada externa fechada por [[wiki/concepts/storytest-driven-development\|storytest-driven development]] |
| [[wiki/sources/production-code-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **production code**: o contraponto de "test code" — código destinado a embarcar num produto ou implantar em produção, cunhado para dar nome formal a um termo já citado sem definição em [[wiki/sources/control-point-xunitpatterns]], [[wiki/sources/observation-point-xunitpatterns]] e outras fontes da wiki |
| [[wiki/sources/test-code-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **test code**: código escrito especificamente para testar outro código, seja [[wiki/concepts/production-code\|production code]] ou até outro test code — fecha o par terminológico completo iniciado em [[wiki/sources/production-code-xunitpatterns]] |
| [[wiki/sources/production-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição da palavra-raiz **production** (o ambiente): onde aplicações rodam para usuários reais, em contraste com ambientes de teste (acceptance, integration, development, qual) — fecha a última lacuna terminológica citada de passagem em [[wiki/sources/production-code-xunitpatterns]] |
| [[wiki/sources/pluggable-behavior-xunitpatterns]] | Terceira entrada da categoria **External Patterns** do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) ingerida na wiki, depois de Decorator e Command — única das três que parafraseia [[wiki/entities/kent-beck\|Kent Beck]] (*Smalltalk Best Practice Patterns* [SBPP]) em vez do GOF: define **Pluggable (Method) Selector** (escolher entre métodos existentes) vs. **Pluggable Block** (injetar bloco de código arbitrário) — fecha a lacuna de definição formal deixada em aberto por [[wiki/sources/testcase-object-xunitpatterns]], que já citava o padrão de passagem para explicar o despacho do Test Method |
| [[wiki/sources/block-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **block** (block closure): código executável passado a um método para rodar em seu próprio contexto — nativo em Smalltalk/Ruby, equivalentes em Java (anonymous inner class) e C# (delegate) — fecha a lacuna de fonte primária isolada para o termo já usado de passagem em [[wiki/concepts/pluggable-behavior]] (variação Pluggable Block), e completa o par "comportamento como valor" com [[wiki/sources/procedure-variable-xunitpatterns]] (function pointer) |
| [[wiki/sources/instance-variable-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **instance variable** (member variable): variável associada a um objeto, não à classe — sintaxe de acesso varia por linguagem, local variable é o único mecanismo de shadow citado — fecha a lacuna de fonte primária isolada sinalizada em [[wiki/sources/attribute-xunitpatterns]] |
| [[wiki/sources/local-variable-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **local variable**: variável associada a um bloco de código, não a um objeto ou classe — verbete mais curto da série (uma frase) — fecha a lacuna de fonte primária isolada sinalizada em [[wiki/sources/instance-variable-xunitpatterns]] |
| [[wiki/sources/reflection-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola, com fonte primária dedicada, a definição do próprio termo **reflection**: capacidade de um programa examinar sua própria estrutura em tempo de execução — fecha a lacuna de fonte primária isolada sinalizada em [[wiki/sources/testcase-object-xunitpatterns]] para o mecanismo de despacho do Test Method dentro do Testcase Object |
| [[wiki/sources/test-fixture-fit-xunitpatterns]] | Verbete de glossário do xUnitPatterns.com ([[wiki/entities/gerard-meszaros\|Meszaros]]) que isola o terceiro sentido de **fixture** no vocabulário de testes: no framework [[wiki/entities/fit\|Fit]], é o **Adapter** [GOF] que interpreta a tabela de dados e invoca o **SUT**, implementando um **[[wiki/concepts/data-driven-test\|Data-Driven Test]]** — fecha a lacuna citada de passagem em [[wiki/sources/testcase-class-xunitpatterns]] e [[wiki/sources/test-fixture-xunitpatterns]] |
| [[wiki/sources/building-projects-in-the-ai-era-himanshu-singh]] | Blog (Medium, [[wiki/entities/himanshu-singh\|Himanshu Singh]]): dois projetos construídos inteiramente via IA sem ler/escrever código — perguntas extensas antes de implementar (brainstorm → user flow → segurança → arquitetura), checklist de verificação verbalizado no prompt antes de cada commit, reinício de sessão ao notar alucinação, screenshot como referência de UI, e um único agente por sessão em vez de swarm |
| [[wiki/sources/como-lidar-com-politica-empresarial-lideranca-engenharia]] | Newsletter (Engineering Leadership, [[wiki/entities/gregor-ojstersek\|Gregor Ojstersek]]): navegar [[wiki/concepts/politica-organizacional\|política organizacional]] na transição de engenheiro para gestor — diagrama de influência vs. organograma, relacionamento/credibilidade como redutores de risco percebido em propostas de mudança, distinguir política boa de tóxica, overreach sem capital político gera backlash |
| [[wiki/sources/agent-memory]] | Agentes têm 4 tipos de memória: working (in-context, volátil), episódica (eventos passados, vetorial), semântica (fatos do domínio, grafo), procedural (como agir, system prompt). Letta (MemGPT) é a arquitetura de referência — pagina automaticamente entre context window e external storage. Problemas... |
| [[wiki/sources/bancos-especializados]] | 5 categorias de bancos especializados: Graph (Neo4j — relacionamentos N-hop), Time-Series (InfluxDB/TimescaleDB — queries por janela temporal), Vector (pgvector/Qdrant — similaridade semântica para RAG), Embedded (SQLite/DuckDB — in-process, zero infra), Distribuído (CockroachDB/Spanner — SQL com... |
| [[wiki/sources/container-hardening]] | Container Hardening em 4 níveis: (1) Imagens Distroless — sem shell, sem package manager, superfície mínima. (2) Rootless + read-only filesystem — sem root, sem escrita em runtime. (3) Linux Capabilities — DROP ALL, adicionar apenas o necessário. (4) Seccomp profile — bloqueia syscalls não usadas.... |
| [[wiki/sources/gitops-argocd]] | GitOps é o modelo de deploy onde o Git é a fonte de verdade — o cluster sincroniza automaticamente com o repo (pull-based). ArgoCD: UI rica, ApplicationSet para multi-cluster/multi-env. Flux: mais modular, controller compostos, melhor para GitOps puro sem UI. Sync Waves ordenam recursos (migração... |
| [[wiki/sources/go-core]] | Go: linguagem para sistemas distribuídos com concorrência nativa via CSP (Communicating Sequential Processes). Goroutines são threads leves (~2KB stack). Channels para comunicação segura entre goroutines. Context para cancelamento e deadlines propagados pela call chain. Interfaces implícitas (duck... |
| [[wiki/sources/gossip-protocol]] | Gossip Protocol propaga informação em clusters distribuídos de forma epidêmica: cada nó fala periodicamente com K vizinhos aleatórios. A convergência é logarítmica — O(log N / log K) ciclos para todos os nós saberem de uma mudança. Cassandra usa gossip para membership, detecção de falhas (via SWIM)... |
| [[wiki/sources/identidade-avancada]] | Identidade avançada: SSO com OIDC/SAML para autenticação centralizada. MFA: TOTP como baseline, WebAuthn/Passkeys como gold standard (phishing-resistant). SPIFFE/SPIRE para workload identity em K8s. IAM Just-in-Time: zero standing privilege — acesso temporário aprovado por demanda. Casbin como... |
| [[wiki/sources/k8s-networking]] | K8s networking tem 3 regras: Pod-to-Pod sem NAT, Node-to-Pod sem NAT, Pod vê seu próprio IP. CNI implementa essas regras — Cilium usa eBPF (mais performático, sem kube-proxy). NetworkPolicy implementa micro-segmentação (default deny-all + allow-list). Gateway API substitui Ingress com suporte... |
| [[wiki/sources/kubernetes-core]] | Kubernetes orquestra containers em Pods. Deployment para workloads stateless (rolling update). StatefulSet para workloads com estado (banco, Kafka). RBAC para controle de acesso. Probes (liveness, readiness, startup) para health checks. HPA para autoscaling por CPU/memória. Regra de ouro: Secrets... |
| [[wiki/sources/multi-region-global-lb]] | Multi-region é a resposta para SLAs de 99,99%+ e latência global baixa, mas custa 2-3× mais que single-region. O padrão mais equilibrado é read-local/write-global. Active-Active exige gestão de conflitos de escrita. Route 53 failover depende de TTL (~60s); Global Accelerator usa Anycast e falha em... |
| [[wiki/sources/otel-collector-sampling]] | OTel Collector: gateway de observabilidade que recebe traces/métricas/logs e exporta para backends. Tail Sampling: decisão de sampling APÓS a request completar — retém 100% dos erros e spans lentos, descarta requests normais. Auto-instrumentation zero-code via OTel Operator em K8s. Continuous... |
| [[wiki/sources/pagination]] | Offset Pagination (`LIMIT x OFFSET y`) é O(n) — degrada com tabelas grandes e tem phantom records em dados que mudam. Keyset Pagination (Seek Method): filtra pela última row vista (`WHERE (created_at, id) < (last_created_at, last_id)`) — O(log n) com índice composto, estável. Cursor Opaco: encoda o... |
| [[wiki/sources/passkeys-webauthn]] | Passkeys (WebAuthn/FIDO2): autenticação phishing-resistant sem senha. Chave privada fica no dispositivo (Secure Enclave/TPM), nunca sai. Challenge é vinculado à origem (domínio) — impossível de usar em site falso. Biblioteca `@simplewebauthn/server` para backend Node.js. Schema: tabela... |
| [[wiki/sources/postgresql-extensions]] | 4 extensões avançadas do PostgreSQL: pg_partman (particionamento automático com retenção), pglogical (replicação lógica entre versões diferentes), pg_repack (desfragmentação sem lock exclusivo — alternativa ao VACUUM FULL), Savepoints (nested transactions com rollback parcial). |
| [[wiki/sources/reasoning-models]] | Reasoning models gastam tokens extras em pensamento interno antes de responder. Claude Extended Thinking expõe o raciocínio explicitamente; o1/o3 (OpenAI) o esconde. DeepSeek R1 é open-weight com reasoning_content separado. Use para: provas matemáticas, arquitetura complexa, debugging difícil.... |
| [[wiki/sources/rest-openapi]] | REST: recursos via HTTP com semântica de verbos e status codes. OpenAPI 3.1: spec como contrato — API-First significa escrever a spec antes do código. Nomenclatura: substantivos plurais no plural (`/users`, `/orders`). Status codes semânticos: 200/201/204, 400/401/403/404/422, 500. Versionamento... |
| [[wiki/sources/runtime-security]] | Runtime Security monitora comportamento em produção via syscalls — detecta o que scanning estático não vê (exploits zero-day, comportamento anômalo pós-compromise). Falco: engine de regras sobre syscalls via eBPF. eBPF é superior ao kernel module — sem risco de crash do kernel, menor overhead.... |
| [[wiki/sources/serialization-protocols]] | 4 protocolos: JSON (human-readable, sem schema, universal), Protobuf (binário, schema .proto, gRPC, backward compatible), Avro (binário, schema no Registry, Kafka), MessagePack (JSON binário, sem schema, drop-in replacement). Performance: MessagePack ~2x JSON, Protobuf ~5x JSON. Schema evolution:... |
| [[wiki/sources/threat-modeling]] | Threat Modeling identifica ameaças antes de construir. STRIDE (Microsoft): Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege — rápido, 2–4h. PASTA: 7 estágios orientado a risco de negócio — para sistemas críticos. DFD (Data Flow Diagram) é a base... |
| [[wiki/sources/typescript-avancado]] | TypeScript avançado: Generics com constraints e `infer` extraem tipos de dentro de outros tipos. Conditional Types permitem lógica de tipo em tempo de compilação. Template Literal Types geram unions de strings automaticamente. Mapped Types transformam shapes de objetos. Decorators (Stage 3)... |
| [[wiki/sources/wardley-maps]] | Wardley Maps: ferramenta de estratégia que visualiza componentes de um sistema em dois eixos — Visibilidade (Y: âncora no usuário até infraestrutura invisível) e Evolução (X: Genesis → Custom → Product → Commodity). Permite identificar onde investir (Genesis/Custom = diferenciar), onde terceirizar... |
| [[wiki/sources/3pc]] | 3PC adiciona fase intermediária (PreCommit) ao 2PC para evitar blocking quando o coordinator cai. Na prática, não é usado em produção porque assume ausência de partições de rede — que são comuns. Raft/Paxos resolvem o problema real. É conceito principalmente acadêmico. |
| [[wiki/sources/4-habitos-programador-ineficiente]] | 4 hábitos que destroem a eficiência de devs — dizer sim pra tudo, definição fraca de "pronto", não testar o próprio código, e commits gigantes — todos corrigíveis com consciência e prática. |
| [[wiki/sources/5-principios-programador]] | 5 princípios aprendidos na dor — não em faculdade. O fio condutor é realidade vs. teoria: o que importa em produção diverge completamente do que se ensina em cursos. Cobre logging estruturado, comportamento de usuários, tech debt deliberado, naming e paridade de ambientes. |
| [[wiki/sources/addy-osmani-80-problem-agentic-coding]] | O problema não é mais "a IA para nos 70%". O limiar cruzou para 80%+ em projetos novos, mas os erros mudaram de sintaxe para falhas conceituais. O novo risco é comprehension debt: a dívida que se acumula quando você revisa e aprova código que entende superficialmente — até que você não entende mais seu próprio codebase. |
| [[wiki/sources/adr]] | ADR é um documento curto que registra uma decisão arquitetural significativa: contexto, opções consideradas, decisão tomada, consequências. Vive no repositório (`docs/architecture/decisions/`), é imutável após aceito (decisões passadas não se reescrevem), e acumula como rastreabilidade histórica de "por que chegamos aqui". |
| [[wiki/sources/agentes-core]] | Um agente é um LLM em loop: decide, age via tools, observa resultado, itera. A diferença para um pipeline é a capacidade de roteamento dinâmico — o LLM escolhe o próximo passo. Complexidade emergente: quanto mais autonomia, maior o risco de propagação de erros. |
| [[wiki/sources/agentes-em-producao]] | Pilotos de agentes funcionam. Produção quebra em 3 pontos: integração com sistemas legados (APIs internas sem docs), state management (sessões longas não cabem no contexto), e governança (auditoria, rollback, controle de custo). O gap é infra, não IA. |
| [[wiki/sources/agentes-orquestracao]] | Multi-agente faz sentido quando a task tem paralelismo real ou requer especialistas distintos. Os 4 padrões principais: Supervisor (orquestrador delega), Handoff (transferência de contexto), Swarm (paralelo + agregação), Planner-Executor-Critic (loop reflexivo). LangGraph gerencia estado como grafo. Temporal/Inngest para durabilidade. |
| [[wiki/sources/ai-gateway-token-economics]] | AI Gateway abstrai providers, roteia por custo/qualidade, implementa fallback e cache semântico. Token economics é sobre decidir programaticamente quando usar modelo caro vs barato. Cascade Pattern (cheap first, scale up) + Semantic Cache (50–70% cache hit) reduzem custo total em 60–80% sem degradação perceptível de qualidade. |
| [[wiki/sources/ai-llm-security]] | OWASP LLM Top 10 define as ameaças específicas de sistemas com LLMs. Os 3 mais críticos em produção: Prompt Injection (LLM01), Insecure Output Handling (LLM02), Excessive Agency (LLM08). RAG tem superfície de ataque própria — poisoning de documentos e data exfiltration via retrieval. |
| [[wiki/sources/ai-safety-guardrails]] | Guardrails são camadas de defesa em profundidade para sistemas LLM: input filters (intenção, injection detection), output filters (grounding, PII, policy), e containment (sandboxing, circuit breaker). Llama Guard é classificador open source. NeMo Guardrails (NVIDIA) é framework declarativo. Indirect prompt injection via dados externos é o vetor mais perigoso. |
| [[wiki/sources/anti-patterns]] | Os 5 anti-patterns arquiteturais mais destrutivos: Big Ball of Mud (sem estrutura, impossível evoluir), Distributed Monolith (microsserviços que se comportam como monolito acoplado), God Class (uma classe que faz tudo), Anemic Domain Model (entidades sem comportamento), Resume-Driven Development (tecnologia por prestígio, não por problema). |
| [[wiki/sources/api-contracts-versioning]] | API contract é o contrato formal entre produtor e consumidor — define o que muda é breaking change. TypeSpec gera OpenAPI de forma agnóstica. Spectral faz linting de contratos. Estratégias de versioning: URL path (/v1/), header, content negotiation. Sunset Policy (RFC 8594) para deprecação com prazo. Microcks para contract testing em CI. |
| [[wiki/sources/api-gateway-bff]] | API Gateway controla tráfego norte-sul (externo → sistema): authn/authz, rate limiting, routing. BFF (Backend for Frontend) é um backend dedicado por tipo de cliente (Web, Mobile, Parceiro) que agrega chamadas a serviços internos e entrega exatamente o que aquele cliente precisa. API Gateway ≠ Service Mesh: gateway controla o que entra, mesh controla tráfego interno (leste-oeste). BFF resolve o... |
| [[wiki/sources/api-security]] | API Security é o subconjunto do OWASP focado em APIs. BOLA (IDOR) é o #1 — verificar `user_id` em toda query por ID. Rate limiting é defesa contra brute force e credential stuffing — sliding window com Redis. GraphQL: depth limiting + query complexity. gRPC: mTLS para service-to-service + interceptor de authn. |
| [[wiki/sources/architecture-fitness-functions]] | Fitness Functions são testes automatizados que validam restrições arquiteturais — conceito de *Building Evolutionary Architectures* (Ford, Parsons, Kua). Em vez de ADRs que ninguém lê, você escreve testes que quebram o build se a regra for violada. Ferramentas: ArchUnit (Java/Kotlin), Deptrac (TypeScript/PHP via YAML), k6 para performance em CI. Executadas em CI/CD, não em produção. |
| [[wiki/sources/async-io-memory-management]] | Async I/O: Node.js usa single thread + event loop (libuv/epoll) — network I/O usa zero threads extras via epoll, apenas DNS/crypto/fs usam thread pool (4). io_uring (Linux 5.1+, Node 22+, Bun) elimina syscalls via ring buffers compartilhados. Go usa goroutines (M:N scheduling) — não bloqueia threads OS. Memory: Node.js heap monitora com `process.memoryUsage()`, leaks comuns são event listeners ... |
| [[wiki/sources/autenticacao-segura]] | Autenticação vs Autorização: authn = quem você é, authz = o que pode fazer. Senhas: bcrypt 12 rounds ou Argon2id (mais resistente a GPU). JWT: Access Token 1h httpOnly, Refresh Token 7d httpOnly Secure. MFA: TOTP é o mínimo, Passkeys/WebAuthn é o futuro. Checklist de 15 pontos cobre os principais vetores. |
| [[wiki/sources/aws-infraestrutura-global]] | A AWS opera a maior infraestrutura de nuvem do mundo: 39 regiões geográficas, 123 Zonas de Disponibilidade, 750+ POPs CloudFront e 43 zonas de borda (Local Zones + Wavelength). O backbone privado de fibra óptica com mais de 9 milhões de km garante baixa latência, alta segurança e desempenho consistente globalmente. |
| [[wiki/sources/background-jobs]] | Background jobs processam tasks fora do request/response cycle. BullMQ (Redis-backed) é o padrão para Node.js — concorrência configurável, retry exponencial, dead letter, observabilidade via BullMQ Board. SKIP LOCKED é a alternativa PostgreSQL — sem dependência de Redis, com consistência transacional. Fan-out e idempotência são os padrões mais importantes. |
| [[wiki/sources/banco-de-dados]] | Banco de dados persiste estado. PostgreSQL é o default — migre só quando ele claramente não serve. As decisões de índice, transação, réplica e pooling têm impacto direto em consistência, escalabilidade e custo. |
| [[wiki/sources/bdd]] | Extensão do TDD que usa linguagem de domínio (Gherkin) para specs executáveis — simultaneamente documentação e testes. Elimina o gap entre o que o negócio especifica e o que o time implementa. Armadilha: BDD sem engajamento do negócio vira apenas testes com sintaxe mais verbosa. |
| [[wiki/sources/blue-green-canary-rolling]] | Três estratégias para liberar nova versão em produção com risco controlado. Blue/Green: troca atômica com rollback instantâneo (custo 2x). Canary: exposição gradual com análise de métricas (requer observabilidade). Rolling: substituição pod a pod, nativo no Kubernetes, rollback lento. DB migrations requerem Expand-Contract para ser compatíveis com ambas as versões. |
| [[wiki/sources/browser-security]] | Browser Security: Same-Origin Policy é a base (scheme+host+port). CORS habilita cross-origin controlado. CSP com nonces previne XSS mesmo após injeção. COEP + COOP habilitam `SharedArrayBuffer` e isolamento cross-origin (mitiga Spectre). SameSite=Strict elimina CSRF. Fetch Metadata (`Sec-Fetch-*`) permite rejeitar requests não esperados no servidor. |
| [[wiki/sources/bug-bounty]] | Bug Bounty: programa de recompensa por vulnerabilidades reportadas responsavelmente. VDP (Vulnerability Disclosure Program): sem pagamento, só reconhecimento. Plataformas: HackerOne, Bugcrowd, Intigriti. CVSS calcula severidade (0-10). Report de qualidade: título claro, steps to reproduce, impacto, PoC, sugestão de fix. Perspectiva empresa: definir escopo, triage SLAs, comunicação rápida. |
| [[wiki/sources/bulkhead]] | Isola recursos (threads, conexões, semáforos) por downstream. Um serviço lento não esgota o pool dos outros. Analogia naval: compartimentos estanques — um inunda, o navio não afunda inteiro. |
| [[wiki/sources/c4-model]] | C4 Model (Simon Brown): 4 níveis de abstração para documentar arquitetura. L1 System Context (quem usa, que sistemas externos). L2 Container (apps, DBs, mensageria). L3 Component (internos de um container). L4 Code (classes — raramente vale). Structurizr DSL para diagrams-as-code versionado. Complementado por diagramas de sequência para fluxos dinâmicos. |
| [[wiki/sources/cache]] | Cache guarda resultados de operações caras em armazenamento rápido (RAM) para evitar refazê-las. Redis é ~1000x mais rápido que banco em disco (100ns vs 100μs). Os três padrões fundamentais são Cache-Aside, Write-Through e Write-Behind. O trade-off central é consistência vs performance — stale data é o preço do cache. |
| [[wiki/sources/cache-stampede-invalidation]] | Referência focada em dois problemas avançados de cache: stampede (thundering herd) e invalidation. Apresenta três soluções para stampede — mutex lock, XFetch (Vattani et al.) e stale-while-revalidate — e três estratégias de invalidação: TTL-based, event-driven e versioned keys. A frase de Phil Karlton sobre cache invalidation ser um dos dois problemas mais difíceis em CS (ver origem incerta e c... |
| [[wiki/sources/cache-strategies]] | Aprofundamento nas estratégias de cache com exemplos TypeScript completos. Cache-Aside é o padrão default para leituras. Write-Through para consistência forte. Write-Behind para throughput máximo de escrita. Cache Stampede tem três soluções principais: mutex lock, probabilistic early expiration (XFetch) e stale-while-revalidate. Invalidação pode ser TTL, write-through, event-driven (CDC) ou ver... |
| [[wiki/sources/cap-pacelc-consistencia]] | Aprofundamento em CAP e PACELC com foco no comportamento prático durante partições. Detalha os 5 modelos de consistência do mais forte (Linearizability) ao mais fraco (Eventual Consistency) e os mecanismos de convergência em sistemas AP: Read Repair, Anti-Entropy com Merkle Trees e Hinted Handoff. |
| [[wiki/sources/cap-theorem]] | CAP Theorem afirma que sistemas distribuídos só podem garantir 2 de 3 propriedades: Consistency, Availability e Partition Tolerance. Como P é obrigatório em redes reais, a escolha real é entre CP e AP. PACELC complementa o CAP adicionando a dimensão de latência para o caso sem partição (Else: Latency vs Consistency). |
| [[wiki/sources/case-twitter-feed]] | O feed do Twitter é o caso clássico de **fan-out de escrita em escala extrema**. A solução é híbrida: fan-out on write para usuários normais (pré-computa timelines no Redis) e fan-out on read para celebridades (>10k followers), porque propagar 1 tweet de 150M seguidores on-write é inviável. O Timeline Service mescla as duas fontes na leitura. |
| [[wiki/sources/case-uber]] | Dois problemas hard juntos: geolocalização em tempo real com escrita intensa (1.25M writes/s) + matching em <1s. Solução central: Redis GEO para posições voláteis, Geohash para busca por prefixo evitando 5M cálculos de distância, distributed lock (SET NX) para race condition no match, Kafka para tracking e surge pricing desacoplados do caminho crítico. |
| [[wiki/sources/case-whatsapp]] | Chat expõe os limites de arquitetura stateless: WebSocket exige estado de conexão por usuário, cross-server delivery requer broker (Redis Pub-Sub), e presença real-time não escala para todos os contatos — só para quem está ativamente na conversa. Cassandra para escrita intensa com TTL nativo. ACK triplo com idempotência via client_message_id. |
| [[wiki/sources/case-youtube-streaming]] | Três problemas distintos: upload (presigned URL → S3 → SQS → workers paralelos por segmento), entrega (HLS/DASH + ABR + CDN com TTL 365 dias para segmentos imutáveis), e storage (hierárquico Hot/Warm/Cold — 90% do volume em Glacier, 80% de economia). Transcodificação paralela por segmento reduz 4h de CPU para ~10min. |
| [[wiki/sources/cdc-debezium]] | CDC (Change Data Capture) captura toda alteração no banco em tempo real via WAL (Write-Ahead Log). Debezium: conector Kafka Connect que lê o WAL do PostgreSQL e publica eventos de INSERT/UPDATE/DELETE em tópicos Kafka. Casos de uso: sincronização entre sistemas, Outbox Pattern robusto, cache invalidation, audit log. Requer `wal_level = logical` no PostgreSQL. |
| [[wiki/sources/cdn]] | CDN é uma rede de servidores distribuídos (PoPs) que cacheia conteúdo próximo ao usuário. Para assets estáticos transforma 120ms em 5ms. Assets com hash no nome recebem TTL máximo (`immutable`). HTML não deve ser cacheado (referencia assets por hash). APIs públicas usam `s-maxage`. Edge computing (Cloudflare Workers, Lambda@Edge) permite executar lógica no edge com CPU limitada (~50ms) e cold s... |
| [[wiki/sources/cell-based-architecture]] | Cell-Based Architecture particiona o sistema em células funcionalmente completas e independentes — cada célula serve um subconjunto de usuários ou tenants. Falha em uma célula não afeta as demais (blast radius containment). Adotada por Amazon, Slack, Discord, Shopify. Trade-off: complexidade operacional alta, justificada apenas para sistemas com SLAs críticos e escala >1M usuários. |
| [[wiki/sources/checklist-solutions-architect]] | Checklist de 24 domínios para Solutions Architect: Fundamentos de Arquitetura, DDD, Padrões Arquiteturais, Sistemas Distribuídos, Mensageria, APIs, PostgreSQL, NoSQL, Cache/Performance, Auth/Identidade, Realtime, Cloud/K8s, Segurança, Testes, System Design, Observabilidade, Networking, Platform Engineering, Dados, AI/LLM, Linguagens, Liderança, Domínios de Negócio, CS Fundamentals. |
| [[wiki/sources/cicd-pipeline]] | CI/CD é uma disciplina, não uma ferramenta. O source cobre a estrutura completa de um pipeline em 7 stages, código de referência em GitHub Actions, deploy automatizado com Argo Rollouts, rollback via métricas Prometheus, e os 6 princípios de um pipeline saudável. |
| [[wiki/sources/circuit-breaker]] | O padrão mais importante de resiliência em sistemas distribuídos. Resolve falha em cascata: quando um downstream fica lento, threads acumulam até o pool esgotar e o serviço saudável cai junto. Circuit breaker rejeita imediatamente no estado OPEN, libera recursos e dá tempo ao downstream se recuperar. |
| [[wiki/sources/clean-architecture]] | Clean Architecture organiza código em camadas concêntricas onde dependências só apontam para dentro (Dependency Rule). 4 camadas: Domain (entities), Application (use cases), Interface Adapters (controllers, presenters), Frameworks (DB, web, UI). Use Cases dependem de interfaces — implementações concretas são injetadas na composição (Main). |
| [[wiki/sources/clean-architecture-ia-custo-real]] | Um time SaaS B2B de 10 devs com domínio complexo (billing, contratos, fiscais) seguiu Clean Architecture à risca. Ao adotar Claude Code, features simples passaram a tocar 18 arquivos — consumindo contexto demais, inventando relações, repetindo lógica. O custo por feature subiu em tokens, revisão e bugs. A pergunta central: quanto da arquitetura que defendemos por décadas era sobre código — e qu... |
| [[wiki/sources/cloud-security]] | Cloud Security: IAM com least privilege, Permission Boundaries para delegação segura, SCPs para guardrails em toda a org AWS. CSPM (Prowler, Security Hub) audita misconfigurations continuamente. Workload Identity Federation elimina credenciais estáticas em CI/CD (OIDC token em vez de AWS keys). GuardDuty para detecção de ameaças em runtime. |
| [[wiki/sources/clusters]] | Cluster é um grupo de máquinas (nodes) que se apresentam como um sistema único. Resolve três problemas centrais: capacidade (scale horizontal), disponibilidade (failover automático) e latência geográfica (nodes distribuídos). Um control plane decide onde cada workload roda; clients falam com o cluster, não com uma máquina específica. Cada tipo de cluster tem uma estratégia própria de distribuiç... |
| [[wiki/sources/como-aprender-programacao-3-dicas]] | Aprender programação não é questão de dom — é questão de aceitar que a capacidade é fixa e o tempo é variável. O processo: avalanche de conteúdo → pausa → prática → intercalar teoria/prática por dias. Spaced repetition e nunca copiar/colar são as ferramentas técnicas. Postura de sobrevivência (não de curiosidade) é o que separa quem chega do quem desiste. |
| [[wiki/sources/como-aprender-um-codebase-novo]] | Método em 7 passos para aprender codebases desconhecidos — válido para devs júniors entrando num emprego, sêniores trocando de time, e contribuidores de open source. A chave é acumular **impressões repetidas** com profundidade crescente: cada ciclo pelo mesmo material revela mais do que o anterior. Demonstração prática usando Excalidraw (React + TypeScript). |
| [[wiki/sources/como-llms-funcionam]] | LLMs são previsores de próximo token treinados em escala. Arquitetura Transformer: self-attention (O(n²)) + FFN. Tokens ≠ palavras — ~0.75 palavras/token. Context window é o limite físico de "memória de trabalho". MoE reduz custo ativando apenas sub-redes. Mamba/SSM são alternativas O(n) para sequências longas. |
| [[wiki/sources/como-multiplas-linguagens-vivem-num-unico-binario]] | A resposta para "como diferentes linguagens coexistem num único binário" é o **linker**. Compiladores transformam código-fonte em object files (`.o`). O linker combina esses arquivos em um executável. As linguagens não precisam vir da mesma toolchain — o que importa é que os componentes que se comunicam concordem na **ABI**. |
| [[wiki/sources/comparacao-na-carreira-dev]] | Vídeo de uma dev que entrou na área "tarde" (primeiro contato com código aos 17 anos) e descreve como a comparação com colegas quase a fez desistir — e as estratégias práticas que usou para mudar o referencial de comparação de "os outros" para "eu ontem". |
| [[wiki/sources/compliance]] | Compliance é a prova documentada de que você seguiu as regras. É diferente de segurança (estado real do sistema). Você pode ser compliant e inseguro, ou seguro e não-compliant. Do ponto de vista de engenharia, compliance vira problema de arquitetura quando exige: data residency (muda topologia multi-region), audit log em toda operação sensível (muda schema e fluxo de escrita), e DSAR (exige map... |
| [[wiki/sources/compliance-soc2-pci]] | SOC 2 Type II: controles operando efetivamente por 6-12 meses (não só existindo). PCI-DSS: nunca armazenar CVV/PAN completo — tokenização via Stripe/Braintree é o caminho correto. ISO 27001: ISMS (Information Security Management System) com Risk Assessment formal. Audit logging estruturado é evidência universal para os três frameworks. Ferramentas de automação (Vanta, Drata) reduzem esforço de ... |
| [[wiki/sources/conceitos-que-ninguem-ensina]] | Quatro conceitos que separam devs que entendem o sistema dos que estão na esperança: (1) **Back Pressure** — produtor mais rápido que o consumidor; fix é desacelerar, bufferizar ou descartar deliberadamente. (2) **Thundering Herd** — cache expira e 10k requests batem no banco simultaneamente; fix é probabilistic early expiration + request coalescing. (3) **Temporal Coupling** — duas partes do s... |
| [[wiki/sources/consistent-hashing]] | Consistent Hashing resolve o problema de resharding em sistemas distribuídos: ao adicionar ou remover um nó, apenas K/N chaves precisam ser remapeadas (vs. quase todas no hash modulo simples). O ring hash com virtual nodes garante distribuição equilibrada entre nós físicos. |
| [[wiki/sources/context-engineering]] | Context Engineering é a disciplina de gerenciar o que entra na context window para maximizar qualidade e minimizar custo. 5 estratégias: Sliding Window (descarta antigo), Summarization (comprime), Vector Memory (busca semântica), Selective Context (injeta só o necessário), Map-Reduce (processa em partes). Prompt Caching reduz custo em 80–90% para prefixes estáveis. |
| [[wiki/sources/context-engineering-avancado-para-coding-agents]] | Talk de Dex (autor de "12 Factor Agents") sobre como sua equipe de 3 pessoas conseguiu 2–3x mais throughput com Claude Code ao construir um sistema de **context engineering** para coding agents. O princípio central: LLMs são stateless, então a única alavanca de performance é a qualidade dos tokens na context window. O método — Research → Plan → Implement — existe para manter o agente na "smart ... |
| [[wiki/sources/contract-testing]] | Valida que dois serviços concordam com o formato da comunicação — sem precisar rodá-los juntos. Consumer-Driven: o consumer define o que precisa, o provider verifica. `can-i-deploy` é o gate que impede deploy se algum consumer for quebrado. Não substitui E2E — são camadas diferentes. |
| [[wiki/sources/conways-law]] | "Organizações produzem sistemas que espelham suas estruturas de comunicação" (Conway, 1967). Implicação prática: se você quer microsserviços independentes, organize times independentes. Inverse Conway Maneuver: deliberadamente redesenhar o time para obter a arquitetura desejada. Team Topologies formaliza isso em 4 tipos de time (Stream-aligned, Platform, Enabling, Complicated Subsystem). |
| [[wiki/sources/cqrs]] | CQRS separa operações que mudam estado (Commands) de operações que leem estado (Queries) em modelos distintos. O write model é normalizado e otimizado para integridade; o read model é desnormalizado e otimizado por query. A sincronização entre eles ocorre via eventos assíncronos. |
| [[wiki/sources/crdt-colaboracao-tempo-real]] | Sistemas colaborativos (Google Docs, Figma, Notion) precisam resolver conflitos de edição simultânea sem coordenação centralizada bloqueante. OT (Operational Transformation) usa servidor central para sequenciar operações; CRDT é uma estrutura de dados que sempre converge deterministicamente, permite offline-first e P2P. Y.js é o padrão da indústria para CRDT de sequência. |
| [[wiki/sources/criptografia-fundamentos]] | Criptografia fundamental: hash (irreversível), encryption (reversível com chave), simétrica (mesma chave), assimétrica (par público/privado). AES-256-GCM é o padrão para criptografia simétrica em repouso. Envelope Encryption (KMS + DEK) para dados em escala. KDF (Argon2id, bcrypt) para derivar chaves de senhas. Ed25519 para assinaturas digitais. |
| [[wiki/sources/data-privacy]] | LGPD (Brasil) e GDPR (Europa): mesmos princípios — base legal, minimização, finalidade, direito ao esquecimento. Right to Erasure: dados devem ser deletados em 30 dias (GDPR) / razoável (LGPD). Crypto-shredding: deleta a chave de criptografia, dados existentes tornam-se ilegíveis. PII nunca em logs. Pseudonimização ≠ Anonimização (pseudonimizado é reversível). Privacy by Design: TTL definido na... |
| [[wiki/sources/db-sharding]] | Sharding divide horizontalmente os dados de um banco em múltiplos nós para ultrapassar os limites de escala de uma única máquina. Três algoritmos: range-based (hot spots), hash-based (sem range queries), consistent hashing (resharding eficiente). A escolha do shard key é a decisão mais importante — errar significa cross-shard queries ou hot spots. Considerar sharding apenas acima de ~10TB ou ~1... |
| [[wiki/sources/ddd-cqrs]] | CQRS separa o modelo de escrita (Command Side — Aggregate normalizado, regras de negócio) do modelo de leitura (Query Side — Read Model desnormalizado, otimizado para queries). Projeções sincronizam Command→Query via Domain Events. O preço: consistência eventual no Read Model. Justifica quando queries complexas conflitam com o modelo de escrita. |
| [[wiki/sources/ddd-strategic]] | Strategic Design define os limites do domínio (Bounded Contexts) e como eles se comunicam (Context Map). Cada BC tem sua Ubiquitous Language — o mesmo termo pode ter significados diferentes em contextos diferentes (e isso é correto). Event Storming é a técnica para descobrir os limites. Anti-Corruption Layer protege o BC das terminologias externas. |
| [[wiki/sources/ddd-tactical]] | Tactical Design são os building blocks: Entity (identidade única, mutável), Value Object (imutável, definido por atributos), Aggregate (raiz de consistência transacional), Repository (porta para persistência), Domain Service (lógica que não cabe em uma entidade). A regra de ouro: comportamento + dados na mesma classe. Anemic Domain Model = o anti-pattern. |
| [[wiki/sources/dependency-injection]] | DI é o padrão de fornecer dependências externamente em vez de instanciá-las internamente. Constructor injection é o padrão preferido — dependências explícitas, testabilidade direta com mocks. DI Container (tsyringe, NestJS) automatiza o wiring em projetos grandes. Sem DI: acoplamento hard-coded, testes que precisam de infra real. |
| [[wiki/sources/design-pattern-facade]] | [[facade-pattern]] fornece uma interface simplificada para um subsistema complexo. O cliente fala com a Fachada; o subsistema não sabe que ela existe. O principal risco é virar um [[god-object]] se acumular responsabilidades demais. |
| [[wiki/sources/design-pattern-observer]] | [[observer-pattern]] define um mecanismo de assinatura: a publicadora mantém uma lista de assinantes e os notifica automaticamente quando algo acontece. Publicadora e assinantes comunicam através de interface comum — desacoplados. Lista dinâmica: assinantes entram e saem em runtime. Diferença importante com [[pub-sub]]: Observer tem comunicação direta publicadora→assinante; Pub/Sub usa broker i... |
| [[wiki/sources/design-pattern-strategy]] | [[strategy-pattern]] extrai variantes de um algoritmo para classes separadas (estratégias) com uma interface comum. O contexto delega para a estratégia sem saber qual está usando. O cliente escolhe e troca a estratégia em tempo de execução. Aplica diretamente o [[open-closed-principle]]: novos algoritmos = novas classes, contexto intocado. |
| [[wiki/sources/design-patterns-gof]] | GoF tem 23 padrões em 3 categorias. Os essenciais para backend: Factory Method (criação sem acoplamento), Builder (objetos complexos), Adapter (interface incompatível), Decorator (comportamento dinâmico), Strategy (algoritmo intercambiável), Observer (event system), Command (encapsular ação como objeto). Patterns são vocabulário, não soluções obrigatórias. |
| [[wiki/sources/devsecops-pipeline]] | DevSecOps integra segurança no pipeline CI/CD em 4 gates: SAST (análise estática — Semgrep), SCA (dependências vulneráveis — npm audit, Snyk), Container Scanning (Trivy), DAST (dinâmico em staging — OWASP ZAP). Policy as Code (OPA/Conftest/Kyverno) valida IaC e K8s manifests antes de aplicar. Security gates em PR, não só em produção. |
| [[wiki/sources/distributed-locks]] | Locks distribuídos garantem exclusão mútua entre processos em diferentes máquinas. Redis SET NX EX é a solução mais comum para operações idempotentes. Redlock (multi-nó) oferece mais garantias mas não é seguro para operações críticas não-idempotentes por causa de GC pause e clock skew. Para operações críticas, usar fencing token. Para filas no banco, SKIP LOCKED. Para consenso real, etcd/ZooKee... |
| [[wiki/sources/distributed-locks-raft]] | Aprofundamento sobre locks distribuídos com foco na crítica de Martin Kleppmann ao Redlock (2016): GC pause e clock skew tornam o Redlock inseguro para operações de correção. Fencing token é a solução correta para ops críticas não-idempotentes. Leader election via Raft (etcd) é a alternativa para infraestrutura que exige consenso real. |
| [[wiki/sources/distributed-tracing]] | Distributed Tracing mostra o caminho completo de um request por múltiplos serviços, com latência por etapa. Conceitos fundamentais: Trace (fluxo completo), Span (unidade de trabalho), traceparent (W3C padrão de propagação). OpenTelemetry é o padrão de instrumentação; Jaeger ou Grafana Tempo são backends. Stack recomendada: OTel SDK → OTel Collector → Jaeger + Loki + Prometheus correlacionados. |
| [[wiki/sources/divida-cognitiva-ai-brainfry]] | AI Brainfry: uso excessivo de IA está esgotando a mente de devs. O mecanismo é a dívida cognitiva — a distância entre a velocidade de geração de código da IA e a capacidade humana real de compreensão e revisão. IA não reduziu o trabalho: intensificou-o. Pesquisa: +14% esforço mental, +12% fadiga, +19% sobrecarga de informação com supervisão de IA. Vibe Coding cria paralisia por múltiplas thread... |
| [[wiki/sources/dlq-event-patterns]] | DLQ captura mensagens que falham repetidamente — sem DLQ, poison pills bloqueiam o consumer group inteiro. At-least-once + idempotência é o padrão correto: exactly-once no Kafka (transações) tem overhead alto e raramente vale. Event Versioning: Tolerant Reader absorve campos desconhecidos; versionamento explícito (`v2/`) para mudanças breaking; Upcasting migra eventos antigos em runtime. |
| [[wiki/sources/dns]] | DNS traduz nomes legíveis em IPs. O fluxo percorre cache local → resolver recursivo → root NS → TLD NS → authoritative NS, cacheando cada nível pelo TTL. Entender TTL e tipos de registro é o que separa "funciona" de "funciona sem downtime em migrações". |
| [[wiki/sources/dynamodb]] | DynamoDB: NoSQL serverless AWS com escala ilimitada. Single-Table Design: todos os tipos de entidade em uma tabela, acesso por PK+SK patterns. GSI (Global Secondary Index) permite queries por outras dimensões. DAX: cache in-memory para reads com latência de microssegundos. DynamoDB Streams para CDC e triggers Lambda. Modelagem orientada a access patterns — definir queries antes de definir schema. |
| [[wiki/sources/elasticsearch-opensearch]] | Elasticsearch/OpenSearch: motor de busca distribuído baseado em Lucene. BM25 como algoritmo de relevância (supera TF-IDF). Mapping define schema de índice (analyzer, field types). Sync com PostgreSQL: CDC + Debezium ou dual-write. Use quando: >10M documentos, relevância customizada, facets/aggregations complexas, autocomplete sofisticado. OpenSearch é o fork AWS pós-mudança de licença do Elastic. |
| [[wiki/sources/encoding-hashing-encryption]] | Três conceitos frequentemente confundidos com propósitos radicalmente diferentes. Encoding é reversível por qualquer um e serve para representação de dados. Hashing é irreversível e serve para verificação de integridade e senhas. Encryption é reversível apenas com a chave correta e serve para confidencialidade. |
| [[wiki/sources/erros-workflow-research-plan-implement]] | Uma empresa publicou o workflow **Research → Plan → Implement (RPI)** que acumulou mais de 10.000 devs. Meses depois, subiram num palco e admitiram dois erros críticos. O autor identifica um terceiro, mencionado de passagem mas com peso técnico alto. Os três erros revelam exatamente o que mais devs fazem errado hoje com agentes de código. |
| [[wiki/sources/estilo-de-codigo-convencoes]] | Convenções de estilo de código baseadas no Linux Kernel Coding Style. Quatro regras contraintuitivas: indentação é 8 caracteres (não 2 ou 4), strings de log nunca devem ser quebradas no meio, o tamanho máximo de uma função é inversamente proporcional à sua complexidade/aninhamento, e comentários explicam o QUÊ — nunca o COMO. |
| [[wiki/sources/estimativas-back-of-envelope]] | Framework de 4 passos: (1) clarificar escopo — DAU, read/write ratio, pico vs média; (2) estimar QPS; (3) estimar storage; (4) estimar bandwidth. O objetivo é ordem de grandeza para evitar over/under-engineering. Tabela de referência: startup <1k QPS = monolito+PG; >100k QPS = microsserviços+cell-based. |
| [[wiki/sources/evals-sistematicas]] | Evals são testes para sistemas LLM: offline (golden dataset + métricas automáticas), online (sampling de produção + LLM-as-judge), CI (bloqueantes por PR). LLM-as-judge escala onde humano não consegue — mas precisa calibração. RAGAS para RAG (faithfulness, context_recall). promptfoo para comparar variantes de prompt em CI/CD. |
| [[wiki/sources/event-driven-architecture]] | EDA desacopla produtores de consumidores via eventos — comunicação assíncrona, temporal decoupling. Dois padrões de coordenação: Choreography (cada serviço reage a eventos, sem coordenador) e Orchestration (saga orchestrator emite comandos). Idempotência no consumidor é obrigatória porque at-least-once delivery é a garantia padrão. |
| [[wiki/sources/event-ordering-long-running]] | Event ordering: garantia de ordem só é possível dentro de uma partição (Kafka) ou para um correlation ID. Solução: particionar por entity ID (todos os eventos do pedido 123 vão para a mesma partição). Long-running processes: Process Manager com state machine persiste estado entre eventos e reage a timeouts. |
| [[wiki/sources/event-sourcing]] | Em vez de armazenar o estado atual, Event Sourcing persiste a sequência imutável de eventos que levou a esse estado. O estado é sempre derivado via replay. Oferece auditoria completa, time-travel e múltiplas projeções como consequências naturais do modelo. |
| [[wiki/sources/event-versioning]] | Eventos em sistemas distribuídos nunca podem ser alterados destrutivamente — consumidores antigos ainda processam eventos velhos. 4 estratégias: Weak Schema (ignora campos desconhecidos, default para ausentes), Versioning Explícito (campo `version` + deserializador por versão), Upcasting (Event Sourcing: transforma evento antigo em novo formato), Copy-Transform (migração em background). |
| [[wiki/sources/evolutionary-architecture]] | Evolutionary Architecture (Ford, Parsons, Kua): arquitetura que suporta mudança guiada por múltiplas dimensões. 3 princípios: Fitness Functions como guardrails automatizados, mudança incremental (sem big bang rewrites), múltiplas dimensões de evolução simultânea (técnica, processo, dados). Strangler Fig para migrar sistemas legados sem downtime. Feature Flags para evolução segura. |
| [[wiki/sources/expand-contract]] | Expand-Contract (também: Parallel Change) é o padrão para mudar contratos — banco, API, eventos — sem downtime e sem coordenação simultânea. 3 fases: Expand (adicionar novo), Migrate (mover clientes), Contract (remover antigo). Aplicável a: renomear coluna, mover campo de API, evoluir schema de evento Kafka. O princípio: nunca remover antes de todos os consumidores migrarem. |
| [[wiki/sources/fase-1-fundamentos-infraestrutura]] | Fundamentos de infraestrutura: DNS (TTL, tipos de record), Load Balancer (L4 vs L7, algoritmos), CDN (edge cache, origem), Cache (hit/miss, eviction, invalidação), Banco de Dados (ACID, replicação, sharding), Mensageria (pub/sub, at-least-once). Números para ter na cabeça: RAM ~100ns, SSD ~100µs, rede cross-DC ~10ms. Back-of-envelope essencial para System Design. |
| [[wiki/sources/feature-flags]] | Feature flags desacoplam deploy de release — você pode deployar código desativado e ativá-lo progressivamente sem novo deploy. Quatro tipos: Release Toggle (feature em progresso), Ops Toggle (kill switch), Experiment Toggle (A/B), Permission Toggle (plano/papel). O maior risco é flag debt: flags antigas que nunca são removidas. Ferramentas: Unleash, GrowthBook (open source), LaunchDarkly (SaaS). |
| [[wiki/sources/federated-identity]] | Federated Identity: autenticação delegada a um IdP externo. SAML 2.0 para integração enterprise legada (SAP, Workday). OIDC para sistemas modernos, mobile, APIs. SCIM para provisionamento automático de usuários. Identity Router (Auth0, Keycloak) normaliza múltiplos IdPs. CIAM (Customer Identity) separa identidade de clientes de colaboradores. |
| [[wiki/sources/fine-tuning]] | Fine-tuning só vale quando prompt engineering + RAG foram esgotados. LoRA é o método padrão — treina matrizes de baixo rank sem alterar pesos base. QLoRA permite fine-tuning em GPUs consumer (4-bit quantization). DPO substituiu RLHF em maioria dos casos — mais simples, sem reward model separado. Catastrophic forgetting é o risco principal. |
| [[wiki/sources/finops-cost-aware-architecture]] | FinOps é a prática de tornar custo de cloud uma variável de engenharia, não só de financeiro. Métrica correta: custo por unidade de negócio (por transação, por usuário ativo), não custo absoluto. Hierarquia: arquitetura > right-sizing > pricing model > otimização pontual. Batch vs Realtime é a decisão de maior impacto de custo. Egress é o custo invisível mais subestimado. |
| [[wiki/sources/fintech-system-design]] | Sistemas financeiros têm três pilares: Ledger de dupla entrada (débito = crédito, imutável), Idempotência financeira (mesma operação N vezes = mesmo resultado), e Antifraude em camadas (rules engine + ML + revisão manual). Toda operação financeira deve ter idempotency key. Ledger é append-only: nunca update ou delete em transações. |
| [[wiki/sources/flame-graph-profiling]] | 4 frameworks de diagnóstico: Flame Graph (onde o CPU passa o tempo), USE Method (Utilization/Saturation/Errors — para recursos de infra), RED Method (Rate/Errors/Duration — para serviços), Four Golden Signals (Latency/Traffic/Errors/Saturation — Google SRE). Ferramentas: pprof (Go), Clinic.js/0x (Node.js). Use USE para diagnóstico de infra; RED/Golden Signals para alertas de SLO. |
| [[wiki/sources/fraud-abuse]] | Fraud & Abuse: múltiplas camadas. Device Fingerprinting (FingerprintJS) identifica dispositivos mesmo sem cookies. Velocity Checks detectam padrões anômalos (N tentativas em X segundos). Fraud Scoring combina sinais para decisão de risco (aprovar/revisar/bloquear). Account Takeover: monitorar login de IP/device novo. Bot Detection: Cloudflare Turnstile/hCaptcha. |
| [[wiki/sources/go-arquitetura]] | Clean Architecture em Go usa `cmd/` para wiring, `internal/domain/` para entities, `internal/features/<domain>/` para handler/usecase/repository, e `internal/infrastructure/` para implementações. Dependency injection é manual via construtores — sem frameworks. Functional Options Pattern resolve configuração opcional sem structs de config explodindo em parâmetros. |
| [[wiki/sources/go-avancado]] | Go 1.18+ trouxe generics — eliminam duplicação mas aumentam complexidade de mensagens de erro. Reflection é como `encoding/json` e ORMs funcionam internamente; na aplicação, prefira generics ou code generation (sqlc, protoc). cgo permite interop com C mas quebra portabilidade e desativa o race detector. GC em Go 1.21+ tem latência de pausa < 1ms. |
| [[wiki/sources/go-concorrencia]] | Go implementa CSP (Communicating Sequential Processes) — goroutines se comunicam via channels em vez de compartilhar memória. Goroutines são baratas (~2KB de stack inicial, multiplicadas por milhares). `sync.Mutex` para estado compartilhado quando channels seriam overengineering. `context.Context` propaga cancelamento e deadlines através de toda a call chain. |
| [[wiki/sources/go-ecossistema]] | Para HTTP: `net/http` puro (Go 1.22+ com path params nativos) ou Chi para roteamento composable sem mágica. Para SQL: sqlc (type-safe, code generation a partir de queries SQL reais) é recomendado; GORM para projetos que precisam de migrations automáticas. golangci-lint com staticcheck e errcheck em CI. |
| [[wiki/sources/go-fundamentos]] | Go é uma linguagem compilada, estaticamente tipada, com garbage collection e foco em sistemas distribuídos. Zero values garantem que toda variável tem um estado inicial definido. Slices são a estrutura central — arrays são raramente usados diretamente. Structs + interfaces substituem herança com composição explícita. |
| [[wiki/sources/go-is-not-java]] | Go prova que os princípios fundamentais de Clean Architecture — lógica isolada, testabilidade, injeção de dependência — são separáveis do ritual de camadas físicas e interfaces para cada coisa. Kubernetes, Docker e Cloudflare implementam esses princípios sem classes, herança ou anotações. O princípio sempre foi separável da prática ritualística. |
| [[wiki/sources/go-oop-composicao]] | Go não tem herança — usa **composição via embedding**. Embedding promove métodos e campos mas não cria relação "é um". Interfaces são implícitas (duck typing) — qualquer tipo que implementa os métodos satisfaz a interface, sem `implements`. Pointer receivers modificam o original e devem ser usados consistentemente quando um método precisa mutar o struct. |
| [[wiki/sources/go-producao]] | Graceful shutdown em Go: capturar SIGTERM/SIGINT com `os.Signal`, chamar `http.Server.Shutdown(ctx)` com timeout. Health checks: `/health` (liveness) e `/ready` (readiness — DB, dependências). Métricas com `prometheus/client_golang`. Tracing com OpenTelemetry SDK. pprof exposto em porta separada para profiling em produção. Docker multi-stage build produz binários < 20MB. |
| [[wiki/sources/go-stdlib]] | A stdlib de Go é intencionalmente abrangente — `net/http`, `encoding/json`, `database/sql` e `testing` cobrem a maioria dos serviços sem dependências externas. `log/slog` (Go 1.21+) é o padrão para structured logging. Table-driven tests com `t.Run` são o idioma de testes em Go. Entender a stdlib antes de adicionar frameworks evita abstrações desnecessárias. |
| [[wiki/sources/graceful-degradation]] | Graceful Degradation é o princípio de continuar operando com capacidade reduzida quando um componente falha, ao invés de falhar completamente. Hierarquia de fallbacks: dado em cache stale → resposta genérica degradada → feature desabilitada → erro. Fail-closed (rejeita quando não sabe) vs Fail-open (permite quando não sabe) — a escolha depende do contexto de segurança. Promise.allSettled é o pa... |
| [[wiki/sources/graphql]] | GraphQL permite que o cliente especifique exatamente os dados necessários. O problema clássico N+1 (100 orders = 100 queries de user) é resolvido com DataLoader (batching automático). Persisted Queries reduzem payload e previnem queries maliciosas. Federation v2 distribui o schema entre múltiplos serviços. Use quando: múltiplos clientes com necessidades de dados diferentes. |
| [[wiki/sources/grpc]] | gRPC usa HTTP/2 + Protobuf para comunicação entre serviços. Schema-first via `.proto`. 4 padrões de comunicação: Unary, Server Streaming, Client Streaming, Bidirectional Streaming. Vantagens vs REST: contrato fortemente tipado, código gerado automaticamente, multiplexing HTTP/2, 5–10× menor payload que JSON. Use para: comunicação interna entre microsserviços com alta frequência. |
| [[wiki/sources/hexagonal-architecture]] | Hexagonal Architecture (Alistair Cockburn) isola o domínio de todas as dependências externas via Ports (interfaces) e Adapters (implementações). Driving Ports: o domínio é chamado (HTTP, CLI, testes). Driven Ports: o domínio chama (banco, email, APIs externas). In-Memory Adapters são o superpoder: permitem testes ultrarrápidos sem infra. |
| [[wiki/sources/hipaa-sox]] | HIPAA: protege PHI (Protected Health Information) em sistemas de saúde. BAA (Business Associate Agreement) obrigatório com todos os vendors. Encryption at rest (KMS) e em trânsito. De-identificação Safe Harbor remove 18 identificadores para liberar dados para analytics. SOX: controles de TI para sistemas financeiros. 4 pilares: Change Management auditável, Segregação de Funções, Access Reviews ... |
| [[wiki/sources/horizontal-vs-vertical-scaling]] | Vertical scaling é simples mas tem limite físico e gera SPOF. Horizontal scaling exige serviços stateless (estado em Redis/banco/S3), load balancer e atenção ao banco como novo gargalo. A ordem correta para banco: índices → cache → read replicas → vertical → connection pool → sharding. Comece sempre vertical; mude para horizontal quando disponibilidade ou limite de hardware exigirem. |
| [[wiki/sources/http-tcp-quic]] | Evolução HTTP: HTTP/1.1 (keep-alive, HoL blocking por conexão) → HTTP/2 (multiplexing em uma conexão TCP, HPACK header compression, HoL blocking no nível TCP) → HTTP/3/QUIC (UDP-based, HoL blocking eliminado, 0-RTT reconnect). TLS 1.3 reduz handshake para 1 RTT. 0-RTT com PSK é replay-able — não usar para operações não-idempotentes. |
| [[wiki/sources/ia-salario-ou-carga-de-trabalho]] | Dois estudos da mesma semana chegam a conclusões opostas sobre IA e produtividade — e as duas estão certas. A diferença está em quem controla o uso. Quando o engenheiro tem autonomia e método, IA multiplica seu valor e compensação. Quando a empresa empurra IA sem método ou treinamento, vira chicote de produtividade. O autor (dev em startup AI-native em NY) vive o primeiro cenário e relata que m... |
| [[wiki/sources/iam-introduction-users-groups-policies]] | IAM (Identity and Access Management) é o serviço AWS para gerenciar identidades e permissões. Ao criar uma conta AWS, a conta raiz é gerada automaticamente. A partir dela, cria-se usuários organizacionais, agrupáveis em grupos. Permissões são concedidas via _policies_ — objetos JSON que definem o que cada identidade pode fazer. A prática recomendada é o princípio do menor privilégio. |
| [[wiki/sources/idempotencia]] | Idempotência é a propriedade de operações que produzem o mesmo resultado independente de quantas vezes são executadas. É o pré-requisito para retry seguro. Implementada via: Idempotency Key (cliente gera UUID, servidor deduplicar via Redis), ON CONFLICT DO NOTHING no banco, Compare-and-Swap (CAS) para estado concurrent, e at-least-once delivery com deduplicação no consumer. |
| [[wiki/sources/identity-iam-avancado]] | Identity & IAM Avançado: PAM (Privileged Access Management) com JIT para zero standing privilege. Machine Identity: certificados X.509 com curto TTL via SPIFFE/SPIRE em vez de API keys. OAuth 2.1 consolida best practices (PKCE obrigatório, refresh token rotation). Least privilege como requisito não-funcional mensurável, não aspiração. |
| [[wiki/sources/incident-response]] | Incident Response (NIST SP 800-61): 4 fases — Preparação, Detecção & Análise, Contenção/Erradicação/Recuperação, Lições Aprendidas. Preparação: playbooks por tipo de incidente prontos ANTES do incidente. SIEM para correlação de eventos, SOAR para automação de resposta. Post-mortem blameless: foco em sistemas, não em pessoas. Notificação de breach: 72h para autoridade (GDPR/LGPD). |
| [[wiki/sources/input-validation-output-encoding]] | Input Validation (rejeita o que não deveria existir) ≠ Sanitização (remove partes problemáticas). Validar com Zod na fronteira do sistema. Sanitizar HTML com DOMPurify (allowlist, não denylist). Output encoding por contexto: HTML (`&lt;`), URL (`encodeURIComponent`), SQL (parameterized queries). Allowlist > denylist. Atenção a prototype pollution (`Object.hasOwn`) e Unicode homoglyph attacks (n... |
| [[wiki/sources/integration-patterns-eip]] | Enterprise Integration Patterns (Hohpe & Woolf) são padrões reutilizáveis para integração assíncrona. Os 3 mais práticos: Claim Check (armazena payload grande externamente, envia referência), Competing Consumers (múltiplos workers concorrem pela mesma fila), Routing Slip (roteamento dinâmico por pipeline de processamento). |
| [[wiki/sources/k8s-autoscaling]] | 4 dimensões de autoscaling no K8s: HPA (pods por CPU/memória), VPA (tamanho do pod por historial), KEDA (pods por eventos externos — fila Kafka, SQS, cron), Karpenter (nodes por demanda de pods pendentes). KEDA permite scale-to-zero — pods = 0 quando idle, custo zero. |
| [[wiki/sources/kafka]] | Kafka é um log distribuído de eventos — persiste e permite replay. Partição é a unidade de paralelismo e ordenação. Partition Key garante ordenação por entidade. Consumer Groups compartilham partições (cada partição = 1 consumer por grupo). Configurações críticas: `acks=all`, `enable.idempotence=true`, `auto.offset.reset=earliest`. |
| [[wiki/sources/kubernetes-security]] | K8s Security em 5 camadas: CIS Benchmark (kube-bench), Pod Security Standards (restricted namespace), RBAC mínimo (sem cluster-admin para aplicações), Network Policies (default deny-all), Audit Logging. OPA Gatekeeper para policies além do PSS. Falco para runtime threat detection. Verificar: nenhuma aplicação deve rodar com ServiceAccount que tem `cluster-admin`. |
| [[wiki/sources/lgpd-gdpr]] | LGPD (Brasil) e GDPR (Europa): mesmo framework de princípios. 6 bases legais principais (consentimento, contrato, legítimo interesse, etc). Direitos dos titulares: acesso, retificação, portabilidade, exclusão. Breach notification: 72h para ANPD/DPA nacional. Data Mapping: documentar para cada dado — base legal, finalidade, prazo de retenção. DPO/Encarregado obrigatório em casos específicos. |
| [[wiki/sources/listen-notes-boring-tech-one-person-company]] | Wenbin Fang detalha como opera o [Listen Notes](https://www.listennotes.com/) (buscador de podcasts + API) completamente sozinho, com 20 servidores em produção na AWS. A stack é deliberadamente "boring": Django, PostgreSQL, Elasticsearch, Redis, RabbitMQ e Celery. Sem IA, sem blockchain, sem over-engineering. |
| [[wiki/sources/listen-notes-good-enough-engineering]] | Transcrição de uma palestra de Wenbin Fang para alunos de engenharia de software na Texas A&M University. Tese central: o primeiro Facebook foi construído em 4 semanas por um estudante de graduação. Hoje qualquer formado em Ciência da Computação consegue replicar isso em um fim de semana. Parar de over-engenheirar e começar a construir é a única estratégia que funciona. |
| [[wiki/sources/listen-notes-one-person-startup]] | Resumo em PT-BR da trilogia de artigos de Wenbin Fang sobre como ele construiu e opera o [Listen Notes](https://www.listennotes.com/) sozinho. Cobre infraestrutura (20 servidores AWS), modelo de negócio multi-stream, stack boring deliberada, e a mentalidade anti-over-engineering/anti-paralisia-por-análise. O raw é uma compilação dos três artigos originais já ingeridos separadamente. |
| [[wiki/sources/listen-notes-podcasts-nova-wikipedia]] | Wenbin Fang explica como podcasts substituíram a Wikipédia como sua principal fonte de aprendizado informal, e como ele consome mais de 5 horas de podcasts por dia enquanto trabalha. O volume massivo de conteúdo em podcast (61 milhões de episódios) e a natureza "por tópico" da busca motivaram a criação do Listen Notes. |
| [[wiki/sources/living-documentation]] | Documentação gerada automaticamente a partir do código ou testes — nunca fica desatualizada porque é gerada no CI. Distinção crítica: living documentation quebra o build se ficar desatualizada, ou é gerada automaticamente eliminando a possibilidade de divergir. Oposto de um Confluence cheio de páginas que ninguém atualiza. |
| [[wiki/sources/llmops-observabilidade]] | LLMOps é observabilidade adaptada para LLMs: traces hierárquicos (trace→span por LLM call), métricas específicas (TTFT, TPS, tokens, qualidade), cost attribution por tenant/feature, evals online em tráfego real. Langfuse é o padrão open source. SLOs para LLM devem incluir latência (TTFT < 500ms p95) e qualidade (score > 0.75). |
| [[wiki/sources/load-balancer]] | Load Balancer distribui tráfego entre instâncias para escalar horizontalmente e garantir disponibilidade. L4 opera na camada TCP (mais rápido, sem inspecionar conteúdo); L7 opera na camada HTTP (roteamento por path/header, SSL termination, cookie-based stickiness). Algoritmos: Round Robin, Least Connections, IP Hash, Weighted. Health check ativo é o coração do LB — sem ele, traffic vai para ins... |
| [[wiki/sources/logica-programacao-sem-matematica]] | Três técnicas para quem acredita não ter "dom" para programação: decompor o problema em passos menores, refatorar cada passo em método com responsabilidade única (SRP/SOLID), e desenvolver pensamento algorítmico pela prática constante e explicação em voz alta. Matemática exigida é básica (divisão inteira, módulo). |
| [[wiki/sources/mcp]] | MCP é o protocolo padrão (Anthropic, 2024) para conectar LLMs a tools e dados externos. 4 primitivas: Tools (ações com efeito), Resources (dados read-only, cacheable), Prompts (templates reutilizáveis), Sampling (server pede completion ao client). Transporte: stdio para processos locais, Streamable HTTP para servidores remotos. A2A (Google) é o protocolo equivalente para comunicação entre agentes. |
| [[wiki/sources/mensageria]] | Mensageria resolve o acoplamento síncrono entre serviços com comunicação assíncrona via broker. Distinção fundamental: Queue (cada mensagem consumida uma vez, competição entre workers) vs Stream (cada consumer lê seu próprio offset, replay possível). Os três grandes: Kafka (throughput massivo, replay, durável), SQS (zero ops, gerenciado), RabbitMQ (roteamento flexível, AMQP). Outbox Pattern gar... |
| [[wiki/sources/micro-kernel]] | Micro-Kernel Architecture: core system mínimo + plugins que estendem funcionalidade. Core define o contrato (interface/API) que plugins implementam. Registry gerencia plugins dinamicamente. Usado em: IDEs (VS Code), browsers (extensões), CMS, ferramentas de pipeline (Webpack). Trade-off: extensibilidade alta vs complexidade de versioning do contrato. |
| [[wiki/sources/microservicos-vs-monolito-modular]] | A escolha entre monolito modular e microsserviços deve ser guiada por necessidade real — times independentes, escala diferencial, deploy independente — e não por hype. Começar com monolito modular e extrair serviços via Strangler Fig quando há razão concreta é o caminho saudável. |
| [[wiki/sources/microsservicos]] | Microsserviços são serviços independentes com autonomia de deploy, dados isolados, e domínio coeso. Decomposição correta: por Bounded Context (DDD), não por camada técnica. Resiliência obrigatória: Circuit Breaker + Retry. O anti-pattern mais comum: Distributed Monolith (microsserviços com banco compartilhado ou chamadas síncronas em cascata). |
| [[wiki/sources/migrations-schema-evolution]] | Migrations são código — versionadas, revisadas, testadas. Ferramentas: Flyway (SQL puro, multi-DB), Prisma Migrate (DX TypeScript), Alembic (Python/SQLAlchemy). DDL sem lock: `ADD COLUMN NULL` é safe; `ADD COLUMN NOT NULL` sem default é lock; `DROP COLUMN` após remover referências é safe. Expand-Contract para mudanças breaking. Testar migrations com banco real em CI (Testcontainers). |
| [[wiki/sources/mobile-animacoes-performaticas]] | Animações performáticas rodam na UI thread — nunca no JS thread (RN) ou na thread principal de negócio. React Native usa Reanimated 3 com worklets; Android Compose usa `animate*AsState` e `AnimatedVisibility`; Flutter usa `ImplicitlyAnimatedWidget` e `AnimationController`. Jank (frames > 16ms) é perceptível imediatamente — profiling com Perfetto/Instruments antes de otimizar. |
| [[wiki/sources/mobile-armazenamento-local]] | Hierarquia de armazenamento: MMKV para flags/tokens/prefs (síncrono, AES nativo), SQLite/Room para dados relacionais com offline-first, Keychain/Keystore para segredos que nunca devem sair do dispositivo. Evitar AsyncStorage para dados frequentemente lidos — performance perceptível vs MMKV. Dados sensíveis em texto plano no storage são acessíveis via backup do Android. |
| [[wiki/sources/mobile-baseline-profiles]] | Baseline Profiles instruem o ART (Android Runtime) a pré-compilar caminhos críticos de código antes da primeira execução — reduzindo cold start em 30-40%. Gerados com `BaselineProfileRule` (Macrobenchmark), incluídos no APK/AAB. A Play Store distribui o perfil compilado para novos usuários antes do primeiro launch. Integrar em CI para detectar regressões. |
| [[wiki/sources/mobile-biometria]] | iOS usa `LocalAuthentication` (LAContext) com Secure Enclave — chave privada nunca sai do hardware. Android usa `BiometricPrompt` unificando fingerprint/face/iris com chave no Android Keystore. Biometria deve ser segunda camada (fallback PIN/senha), nunca a única. Dados biométricos nunca saem do dispositivo — o app recebe apenas sucesso/falha. |
| [[wiki/sources/mobile-chamadas-http]] | TanStack Query (RN/Expo) ou Riverpod FutureProvider (Flutter) para server state — cache automático, retry configurável, sem boilerplate de loading/error. Retrofit + OkHttp interceptors para Android nativo — interceptors para auth, logging, retry. Todo loading state deve ter skeleton/shimmer, não apenas spinner. Tratar offline graciosamente: mostrar dados em cache + badge "offline". |
| [[wiki/sources/mobile-cicd]] | Fastlane `match` gerencia certificados/provisioning em repositório git criptografado — elimina "works on my machine" em signing. EAS Build para Expo/RN Managed sem servidor macOS próprio. Rollout gradual na Play Console (10% → 50% → 100%) e TestFlight para iOS. Pipeline mínimo: lint → testes → build → distribute → notify. |
| [[wiki/sources/mobile-cross-platform-decision]] | Flutter para UI pixel-perfect cross-platform com Dart. React Native quando o time é JS/TS e o app não precisa de UI 100% nativa. KMP (Kotlin Multiplatform) para compartilhar lógica de negócio mantendo UI nativa em cada plataforma. Nativo puro para apps com requirements de hardware intenso (câmera, AR, saúde, jogos). A decisão é irreversível no curto prazo — avaliar team expertise primeiro. |
| [[wiki/sources/mobile-deep-links]] | Universal Links (iOS) e App Links (Android) usam HTTPS — abrem o app se instalado, fallback para browser. Requerem arquivo de verificação hospedado no domínio (`apple-app-site-association` / `assetlinks.json`). Deferred deep links funcionam mesmo quando o app não está instalado — Branch.io ou Firebase Dynamic Links. Esquemas proprietários (`myapp://`) inseguros — qualquer app pode registrar o m... |
| [[wiki/sources/mobile-design-system]] | Design system mobile é a fonte única de verdade entre Figma e código. Arquitetura: tokens no centro (cores, espaçamento, tipografia), componentes primitivos em cima (Button, Input, Text), componentes compostos no topo (ProductCard, CheckoutForm). Tokens garantem dark mode, theming e resizing sem tocar componentes. Sem design system, cada dev reinventa padding — inconsistência que usuários perce... |
| [[wiki/sources/mobile-feature-flags]] | Feature flags dissociam deploy de release — código vai para produção, ativação é controlada remotamente sem nova versão na store. Habilita rollout gradual (5% → 100%), A/B testing, kill switch imediato e canary releases. Firebase Remote Config gratuito para casos simples; LaunchDarkly para targeting avançado por usuário. Cache local obrigatório para funcionar offline. |
| [[wiki/sources/mobile-kmp]] | KMP compartilha lógica de negócio (domain, data, use cases) entre iOS e Android mantendo UI nativa em cada plataforma (Compose + SwiftUI). Diferente do Flutter: UI não é compartilhada. `commonMain` para código compartilhado, `expect/actual` para implementações específicas por plataforma. Ktor para networking multiplataforma; SQLDelight para banco local. |
| [[wiki/sources/mobile-layouts-responsivos]] | Flexbox (RN), ConstraintLayout/LayoutBuilder (Android/Flutter), Auto Layout (iOS). SafeArea obrigatório em todas as plataformas — notch, dynamic island, nav bar, home indicator. WindowSizeClass (Android) e `horizontalSizeClass` (iOS) para tablets/foldables. Evitar tamanhos hardcoded — usar percentagens, `Expanded`/`Flexible` (Flutter) ou constraints relativos. |
| [[wiki/sources/mobile-metricas-criticas]] | Métricas obrigatórias: Cold Start < 2s, Warm Start < 1s, FPS ≥ 60 (90/120 em dispositivos premium), ANR rate < 0.1% (Google Play threshold), Crash-free rate > 99.5%. Time to Interactive (TTI) mede quando o usuário pode interagir, não apenas quando a tela aparece. Medir sempre em dispositivos de baixo custo (Motorola G series) — não em flagship. |
| [[wiki/sources/mobile-monetizacao]] | StoreKit 2 (iOS) e Google Play Billing Library 6+ (Android) para IAP e subscriptions. RevenueCat abstrai ambas as plataformas — entitlements, webhooks, analytics sem reimplementar. Sempre validar receipts no servidor — nunca confiar no cliente. Taxa da loja: 30% primeiros 12 meses, 15% após (pequenos desenvolvedores: 15% desde o início). |
| [[wiki/sources/mobile-monitoramento]] | Firebase Crashlytics para crash reporting + symbolication automática. Sentry para erros com breadcrumbs e session replay. Firebase Performance Monitoring para métricas automáticas de startup e network. Alertar em crash-free rate < 99.5% e ANR rate > 0.1% — thresholds que o Google Play usa para badging. Logs estruturados com userId/sessionId para correlacionar incidentes. |
| [[wiki/sources/mobile-navegacao]] | React Navigation (RN) é o padrão — Stack, Tab, Drawer compostos. Navigation Compose (Android) com rotas tipadas em Kotlin. Flutter usa Navigator 2.0 (GoRouter) para deep links com estado. Padrão: Tab navigation no root, Stack dentro de cada tab. Estado de navegação não é estado de UI — não colocar em Zustand/Redux. |
| [[wiki/sources/mobile-offline-first-avancado]] | Sincronização avançada: delta sync com `updated_at` watermark (buscar apenas o que mudou), conflict resolution com Last-Write-Wins (timestamp) ou CRDT para colaboração simultânea. Fila de operações com idempotency key garante exatamente uma vez no servidor. PowerSync/WatermelonDB para sync automático. Conflitos devem ser detectados no servidor — cliente não tem autoridade. |
| [[wiki/sources/mobile-offline-first-basico]] | Offline-first: mostrar dados em cache imediatamente, buscar atualização em background, sinalizar estado de rede. Detectar conectividade com `NetInfo` (RN) ou `ConnectivityManager` (Android). Stale-while-revalidate: servir cache enquanto atualiza em background. Fila de operações pendentes para sincronizar quando online. Não bloquear UI aguardando rede — nunca. |
| [[wiki/sources/mobile-on-device-ai]] | Inferência local: Core ML (iOS, Neural Engine) e TFLite/LiteRT (Android, NNAPI/GPU). MediaPipe para visão computacional cross-platform. Gemini Nano (Android 14+ Pixel/Samsung) para LLM on-device. Vantagens: privacidade, latência zero, funciona offline. Trade-off: modelos precisam de quantização (INT8/INT4) para caber no dispositivo — precisão menor. |
| [[wiki/sources/mobile-performance-listas]] | Virtualização é obrigatória em listas longas — renderizar apenas itens visíveis + buffer. React Native: `FlashList` (Shopify) sobre `FlatList` — recicla células como RecyclerView nativo. Android: `LazyColumn` (Compose) ou `RecyclerView`. Flutter: `ListView.builder` com `itemExtent` para scroll position fixo. Antipattern: `ScrollView` com `map()` — renderiza tudo de uma vez, OOM em listas longas. |
| [[wiki/sources/mobile-permissoes]] | iOS: pedir permissão apenas quando necessário com contexto claro (`NSCameraUsageDescription`). Android 6+: runtime permissions com `ActivityResultContracts.RequestPermission`. Nunca pedir permissões no launch — usuário não entende o contexto. iOS Privacy Manifest obrigatório para apps na App Store 2024+. Projetar fluxo que funcione com permissão negada — degradação graciosa. |
| [[wiki/sources/mobile-platform-engineering]] | Platform Engineering mobile é a camada de infraestrutura consumida por múltiplos times de produto sem que eles precisem entender os detalhes. O output não é um app — é o SDK e ferramental que suportam múltiplos apps. Inclui Auth, Networking, Storage, Analytics, FeatureFlags, Crash, Push e Utils padronizados. |
| [[wiki/sources/mobile-profiling]] | Android: Perfetto para system tracing, Android Studio Profiler (CPU/Memory/Network). iOS: Xcode Instruments (Time Profiler, Allocations, Leaks). React Native: Flipper + Hermes Profiler. Medir antes de otimizar — nunca otimizar por intuição. Focar em frames que ultrapassam 16ms (janks). Memory leaks em listas são causa comum de degradação progressiva. |
| [[wiki/sources/mobile-publicacao-aso]] | ASO (App Store Optimization) = SEO para stores. Título e subtítulo têm mais peso que keywords. Screenshots e preview video determinam 80% da conversão na store. Ratings > 4.0 são threshold de confiança — solicitar review no momento certo (após ação de sucesso, não no launch). Google Play rollout gradual: 10% → 25% → 50% → 100% com monitoramento de crashes entre cada estágio. |
| [[wiki/sources/mobile-push-notifications]] | FCM (Firebase Cloud Messaging) para Android e iOS (via APNs bridge). Token FCM é por dispositivo/app — armazenar no servidor com userId. Payload máximo: 4KB (FCM) / 4KB (APNs). Quiet hours e frequência controlada no servidor — não no cliente. Deep link em notificação exige handling de cold start (app fechado) e warm start (app em background). |
| [[wiki/sources/mobile-security]] | Mobile Security: OWASP Mobile Top 10 (2023) guia o que proteger. Armazenamento seguro: Keychain (iOS) e Keystore (Android) para segredos — nunca SharedPreferences ou UserDefaults para dados sensíveis. Certificate Pinning previne MITM mesmo com CA comprometida — inclua backup pin para renovação. Ofuscação dificulta reversing (não impede). Frida é a ferramenta principal de análise dinâmica. |
| [[wiki/sources/mobile-seguranca]] | Secrets no Keychain (iOS) / Keystore (Android) — nunca em SharedPreferences ou AsyncStorage. Certificate pinning para APIs críticas (financeiro/saúde) com backup pin para rotação. SSL pinning pode ser bypassado com Frida em dispositivos rooteados — defense in depth obrigatório. ProGuard/R8 (Android) e bitcode (iOS) para ofuscação. Nunca hardcoded API keys no código. |
| [[wiki/sources/mobile-state-management-global]] | Estado global apenas para o que é verdadeiramente compartilhado: autenticação, carrinho, configurações de tema. React Native: Zustand (simples, sem boilerplate) ou Redux Toolkit (apps complexos com DevTools). Flutter: Riverpod (recomendado, typesafe) ou Bloc (events/states explícitos). Nunca colocar server state em estado global — usar TanStack Query / Riverpod FutureProvider. |
| [[wiki/sources/mobile-state-management-local]] | Estado local: React Native usa `useState`/`useReducer` (hooks), Android Compose usa `ViewModel` com `StateFlow`/`UiState`, Flutter usa `StatefulWidget` ou `ValueNotifier`. Regra: estado local primeiro — elevar para global só quando necessário. `ViewModel` (Android) sobrevive a rotação de tela — `rememberSaveable` para estado que deve sobreviver ao processo kill. |
| [[wiki/sources/mobile-testes]] | Pirâmide mobile: unit tests (lógica de negócio/ViewModel) na base, testes de integração (composables/widgets) no meio, E2E (Detox/Maestro) no topo. Maestro substitui Detox para RN pela legibilidade do YAML e estabilidade. XCUITest para iOS nativo; Espresso para Android nativo. Testar fluxo de negócio principal em E2E — não cada tela isoladamente. |
| [[wiki/sources/modelos-de-consistencia]] | Consistência em sistemas distribuídos é um espectro, não binário. Quatro modelos do mais forte ao mais fraco: Linearizable → Sequential → Causal → Eventual. Armadilha mais comum: usar eventual para inventário (overselling) ou linearizable para contagem de views (gargalo desnecessário). |
| [[wiki/sources/mongodb]] | MongoDB é ideal para documentos hierárquicos com schema variável. Embed vs Reference: embed para dados lidos juntos e raramente atualizados separadamente; reference para N:M ou dados muito grandes. Aggregation Pipeline é o SQL dos documentos. Change Streams substituem polling para reatividade. Schema Validation garante integridade no banco. |
| [[wiki/sources/monolito-modular]] | Monolito Modular é a arquitetura ideal para a maioria dos projetos — deploy único, sem complexidade distribuída, mas com isolamento de domínio via módulos. Cada módulo tem public API bem definida, dados isolados (mesmo banco, schemas separados), e comunicação via eventos in-process. Permite migrar para microsserviços gradualmente quando necessário. |
| [[wiki/sources/multi-tenancy]] | Três modelos de isolamento com trade-offs opostos: Shared Schema (custo mínimo, risco de leak), Schema-per-Tenant (equilíbrio, limite ~1000 schemas), DB-per-Tenant (isolamento máximo, custo alto). Decisão depende do perfil de cliente. Errar cedo = migração de meses. RLS é segunda linha de defesa, não a primeira. |
| [[wiki/sources/nats-jetstream]] | NATS é um sistema de mensageria cloud-native ultralleve. NATS Core: pub/sub fire-and-forget, sem persistência. JetStream adiciona persistência, consumers duráveis e ACK semântico (at-least-once). KV Store sobre JetStream para configurações distribuídas. Melhor opção para: edge/IoT, request-reply entre microserviços, sistemas que precisam de mensageria sem overhead operacional do Kafka. |
| [[wiki/sources/navigation-paradox-2026]] | Janelas de contexto maiores não resolvem dependências arquiteturais escondidas — apenas deslocam o modo de falha. Em codebases com Clean Architecture ritualística, o Claude Code perde 1 em cada 4 arquivos críticos silenciosamente. A ferramenta de navegação de grafos que resolve o problema é ignorada pelo agente 58% das vezes. |
| [[wiki/sources/notification-system]] | Fan-out é o desafio central: um evento → N usuários × M canais. Regra: fan-out on write para < 1000 destinatários; fan-out on read (ou híbrido) para conteúdo viral. Deduplicação via Redis SET NX é obrigatória em at-least-once delivery. Tokens FCM inválidos devem ser deletados imediatamente. |
| [[wiki/sources/numeros-de-latencia]] | RAM é 1000× mais rápida que SSD; SSD é 100× mais rápido que HDD. Redis ~0.1ms, PostgreSQL com índice 1-10ms, cross-region 130-250ms. Cada hop de rede no mesmo DC custa ~0.5ms — 10 microserviços no mesmo AZ somam ~5ms só em overhead de rede. Esses números guiam decisões de cache, mensageria e posicionamento geográfico de serviços. |
| [[wiki/sources/oauth2-oidc-jwt]] | OAuth2: protocolo de autorização (delegação de acesso). OIDC: camada de autenticação sobre OAuth2 (quem é o usuário). Authorization Code + PKCE é o único flow correto para web/mobile. JWT: token auto-contido assinado — validar algoritmo, `exp`, `iss`, `aud`. Access Token curto (1h) + Refresh Token longo em httpOnly cookie. |
| [[wiki/sources/observabilidade]] | Três pilares complementares: métricas (o quê), traces (onde), logs (por quê). Alerte em sintomas (error rate > 1%), não em causas (CPU > 80%). Prioridade: logs estruturados com trace ID → métricas RED → SLO/Error Budget → distributed tracing. |
| [[wiki/sources/open-weight-deployment]] | Em 2026, self-hosted open-weight é viável para workloads > 10M tokens/dia — abaixo disso API é mais barato. Qwen3.5 (Apache 2.0) e Gemma 4 (Apache 2.0) são os melhores para produção sem restrição jurídica. vLLM para workloads genéricos, SGLang para throughput máximo em MoE. Estratégia multi-tier: open-weight para tarefas simples + API para complexas. |
| [[wiki/sources/otel-sdk]] | OpenTelemetry: padrão unificado para traces, métricas e logs — vendor-agnostic. SDK TypeScript inicializa ANTES de qualquer import. Auto-instrumentation cobre HTTP, Express, Prisma, Redis automaticamente. Instrumentação manual para lógica de negócio crítica (`tracer.startActiveSpan`). Tail Sampling no Collector: retém 100% dos erros, descarta requests normais. Exporta para Jaeger, Grafana Tempo... |
| [[wiki/sources/outbox-pattern]] | Outbox Pattern resolve o problema de dual-write: salvar no banco E publicar no broker na mesma operação de forma confiável. Solução: gravar o evento na tabela `outbox_events` dentro da mesma transação do banco. Um poller/relay lê e publica no broker, marcando como processado. CDC com Debezium é a abordagem mais robusta — reage ao WAL sem polling. Inbox Pattern é o complementar para idempotência... |
| [[wiki/sources/overengineering-carol-ate-quinta]] | Over-engineering é tão prejudicial quanto gambiarra. Programadores ganham experiência, aprendem design patterns e arquitetura, e começam a aplicar complexidade onde ela não é necessária — impulsionados pelo ego e pela síndrome do impostor. O código abstrato demais dificulta manutenção, cria conhecimento restrito, força gambiarras no time, e gera os mesmos Frankensteins que tentava evitar. |
| [[wiki/sources/owasp-top10]] | OWASP Top 10 Web: Broken Access Control (#1 mais crítico), Injection (SQL/NoSQL/Command), XSS, SSRF, Cryptographic Failures, Security Misconfiguration, Path Traversal. OWASP API Top 10: BOLA (IDOR), Mass Assignment, Unrestricted Resource Consumption. Rate limiting é defesa de segurança, não só performance. |
| [[wiki/sources/pentest-redteam]] | Pentest: avaliação técnica de segurança em escopo definido. Red Team: simula adversário real (APT), escopo amplo, foco em objetivos de negócio. Purple Team: Red + Blue colaborando para melhorar detecção. MITRE ATT&CK: framework de TTPs (Tactics, Techniques, Procedures). Fases: Reconnaissance → Scanning → Exploitation → Post-Exploitation → Reporting. Relatório com CVSS, evidence e recomendações. |
| [[wiki/sources/performance-methods]] | 3 frameworks diagnósticos: USE (Utilization/Saturation/Errors — para recursos), RED (Rate/Errors/Duration — para serviços), Four Golden Signals (Google SRE — Latency/Traffic/Errors/Saturation). k6 para load testing com thresholds como SLOs. Flame Graph para CPU profiling. p95/p99 são as métricas corretas — p50 esconde outliers que afetam 5-1% dos usuários. |
| [[wiki/sources/piramide-de-testes]] | Modelo de distribuição de testes: muitos unitários na base, moderados de integração no meio, poucos E2E no topo. Inverter é o anti-pattern "ice cream cone" — suite lenta, frágil, sem confiança. Variante Testing Trophy (Kent C. Dodds) eleva o centro de gravidade para integração em sistemas com muito I/O e pouca lógica de domínio. |
| [[wiki/sources/platform-engineering-devex]] | Platform Engineering cria um IDP (Internal Developer Platform) para reduzir carga cognitiva dos times de produto. Backstage é o software catalog padrão. Golden Path Templates eliminam decisões repetitivas. DORA Metrics (Deployment Frequency, Lead Time, MTTR, Change Failure Rate) são as métricas de entrega. DevEx mede satisfação do developer com SPACE framework. |
| [[wiki/sources/policy-as-code]] | Policy as Code: policies de segurança e compliance como código versionado e testável. OPA: engine de avaliação com Rego (DSL). Kyverno: K8s-native, policies em YAML sem Rego. OPA Gatekeeper: OPA como K8s admission webhook. Conftest: valida Terraform/YAML/JSON em CI. Use case principal: impedir deploy de configuração insegura antes de chegar em produção. |
| [[wiki/sources/por-que-devs-nao-terminam-projetos]] | Devs não terminam projetos por quatro razões psicológicas encadeadas: dopamina vicia na fase de ideação (não na entrega), planning fallacy leva a scope creep, ausência de estrutura gera sobrecarga cognitiva, e perfeccionismo/paralisia por análise travam o ship. A solução é definir MVP mínimo real, ter sistema de tracking de progresso, e aceitar "bom o suficiente para shippar" como meta válida. |
| [[wiki/sources/ports-and-adapters-codebase-para-ia]] | A qualidade do código que a IA vai interagir importa mais do que o prompt, o modelo ou a ferramenta. As mesmas técnicas de manutenibilidade que sempre funcionaram para humanos são as que tornam o código mais legível para IA. O vídeo demonstra isso com um exemplo antes/depois usando Ports and Adapters num blog simples (users, posts, comments). |
| [[wiki/sources/post-quantum-crypto]] | Computadores quânticos quebrarão RSA e ECC via algoritmo de Shor (fatoração eficiente). NIST padronizou em 2024: CRYSTALS-Kyber/ML-KEM (troca de chave), CRYSTALS-Dilithium/ML-DSA (assinatura). AES-256 e SHA-256 sobrevivem (resistentes a quântico com dobro do tamanho de chave). Ameaça imediata: Harvest-Now-Decrypt-Later — dados coletados hoje serão decriptados quando computador quântico existir. |
| [[wiki/sources/postgresql-avancado]] | PostgreSQL usa MVCC: UPDATE/DELETE não sobrescrevem — criam novas versões. Vacuum limpa dead tuples. WAL garante durabilidade. EXPLAIN ANALYZE é obrigatório para diagnóstico de performance. Índices especializados: B-tree (padrão), GIN (JSONB/full-text), BRIN (dados temporais ordenados). Window Functions e CTEs Recursivas para analytics. |
| [[wiki/sources/presence-system]] | Sistema de presença (online/offline) usa Heartbeat + Redis TTL: cliente envia ping a cada 15s, servidor atualiza `presence:{userId}` com SETEX 30s. Se TTL expirar, usuário está offline. Para múltiplos nodes, Redis Pub/Sub propaga mudanças de presença. Typing indicator usa TTL curto (~3s) com debounce no cliente. Desafio de escala: propagar para contatos relevantes sem fan-out excessivo. |
| [[wiki/sources/presenters]] | Presenter é a camada que transforma a saída do UseCase em formato adequado para cada interface (REST, GraphQL, CLI). UseCase retorna `OutputData` puro (sem serialização). Presenter converte para `ViewModel` adequado: REST → JSON com campos renomeados, GraphQL → resolver types, CLI → texto formatado. Mesmo UseCase, múltiplos Presenters para diferentes interfaces. |
| [[wiki/sources/prompt-engineering]] | Hierarquia: Zero-shot → Few-shot → CoT → Self-Consistency → Fine-tuning. Experimente da esquerda para direita antes de escalar custo. CoT com "pense passo a passo" melhora raciocínio em modelos grandes. Self-Consistency (vote majority com N amostras) melhora confiabilidade em tarefas com resposta única correta. DSPy compila prompts automaticamente como código. |
| [[wiki/sources/quorum]] | Quorum permite sistemas distribuídos balancear consistência e disponibilidade na replicação via parâmetros N (réplicas), W (write quorum) e R (read quorum). A regra R + W > N garante strong consistency. Sloppy Quorum com Hinted Handoff mantém alta disponibilidade mesmo com nós indisponíveis. |
| [[wiki/sources/rabbitmq]] | RabbitMQ é um message broker AMQP com roteamento flexível via Exchanges (Direct, Fanout, Topic, Headers). Vence Kafka em: latência sub-milissegundo, roteamento complexo, task queues e RPC assíncrono. Perde em: replay, múltiplos consumer groups independentes e throughput (cap ~100k msg/s vs milhões no Kafka). Quorum Queues para HA. DLX (Dead Letter Exchange) para mensagens que falham ou expiram. |
| [[wiki/sources/rabbitmq-como-funciona-producer-exchange-fila-consumer-simulador]] | Vídeo didático com simulador: loja síncrona vira [[wiki/concepts/monolito-distribuido]]; solução com [[wiki/entities/rabbitmq]] — producer → [[wiki/concepts/exchange-rabbitmq]] → fila → consumer (direct, fanout, topic, headers), [[wiki/concepts/ack-de-mensagem]], RabbitMQ (tarefa) vs Kafka (stream) e quando não usar |
| [[wiki/sources/dmv-california-ia-descoberta-regras-negocio-mainframe-cobol]] | DMV da Califórnia: substituir 6M de linhas de COBOL exigiu antes [[wiki/concepts/descoberta-de-regras-de-negocio-legado]]; [[wiki/entities/ibm-arc]] (estática) → [[wiki/entities/watsonx]] (LLM) → revisão técnica e de negócio; 15 meses vs ~5 anos, mas projeto atrasado |
| [[wiki/sources/raft-leader-election]] | Raft é o algoritmo de consenso mais legível e amplamente usado (etcd, CockroachDB, Consul, TiKV). Três papéis: Leader (único, escreve), Follower (replica), Candidate (em eleição). Eleição: timeout aleatório (150–300ms) evita split vote; precisa de quorum (N/2+1) para ganhar. Replicação de log: leader envia AppendEntries; só committa quando maioria confirma. Safety: nenhum nó com log incompleto ... |
| [[wiki/sources/rag-retrieval]] | RAG injeta contexto relevante no prompt para reduzir alucinações e manter conhecimento atualizado. Pipeline: chunking → embedding → vector store → busca → prompt + LLM. Chunking é o gargalo de qualidade. Hybrid Search (vetorial + BM25) é o padrão de produção. Re-ranking melhora precisão pós-busca. RAGAS para avaliação. |
| [[wiki/sources/rate-limiting]] | Rate Limiting protege APIs de abuso e sobrecarga. Quatro algoritmos: Fixed Window (simples, boundary burst), Token Bucket (bursts controlados), Sliding Window Log (exato, memória O(N)), Sliding Window Counter (~90% precisão, O(1) memória). Escolha padrão: Sliding Window Counter para APIs. Implementação em Redis com Lua script para atomicidade. Hierarquia de limites: global → por IP → por usuári... |
| [[wiki/sources/rbac-abac-rebac]] | 3 modelos de autorização: RBAC (roles simples, escalona mal), ABAC (atributos contextuais, flexível, complexo), ReBAC (baseado em relacionamentos — Google Zanzibar). OPA é ABAC em produção. OpenFGA é ReBAC open source. Escolha pelo caso: RBAC para admin/user simples; ABAC para policies contextuais; ReBAC para "quem pode ver o documento X". |
| [[wiki/sources/react-tudo-que-voce-precisa-saber]] | Visão geral completa do React: modelo mental, hooks fundamentais, padrões de componentes, gerenciamento de estado, performance e arquitetura de projetos. Cobre React 18 e 19. |
| [[wiki/sources/reactive-architecture]] | Reactive Architecture (Reactive Manifesto): 4 pilares — Responsive (responde em tempo), Resilient (falha localizada), Elastic (escala sob carga), Message-Driven (comunicação assíncrona via mensagens). Backpressure é o conceito central: consumidor sinaliza ao produtor para reduzir taxa quando não consegue acompanhar — em vez de cair ou descartar silenciosamente. Node.js Streams e RxJS implementa... |
| [[wiki/sources/read-replicas-connection-pooling]] | Read Replicas escalam workloads read-heavy roteando queries SELECT para réplicas. Risco: replication lag — o padrão read-your-writes mitiga com flag Redis por N segundos. PgBouncer em transaction pooling reduz 1000 conexões de app para 25 conexões reais no PostgreSQL (que tem overhead de ~2–3GB com 1000 processos). Prisma tem suporte nativo a múltiplos datasources para routing automático. |
| [[wiki/sources/redis-avancado]] | Redis Streams é o log de eventos persistente com consumer groups e ACK — superior ao Pub/Sub para entrega garantida. Redlock é o distributed lock sem SPOF (5 nós, maioria). Eviction policies determinam o que acontece com dados quando memória fica cheia. Pub/Sub é fire-and-forget (sem persistência). Módulos: RedisSearch, TimeSeries, RedisVL (vetorial). |
| [[wiki/sources/retry-backoff]] | Retry ingênuo amplifica falhas — 1000 clientes retentando no mesmo instante criam thundering herd que impede recuperação. Backoff exponencial + jitter distribui a carga no tempo. Pré-requisito para retry seguro: idempotência. |
| [[wiki/sources/rfc]] | RFC (Request for Comments): documento para propor e debater decisões técnicas significativas antes de implementar. Diferente do ADR (que registra a decisão tomada), o RFC é o processo de chegar nessa decisão. Formato: contexto, problema, alternativas consideradas, proposta, trade-offs, critérios de sucesso. Armazenado como PR em `docs/rfcs/`. RFC vs ADR: RFC é processo de decisão; ADR é registr... |
| [[wiki/sources/roadmap-dev-senior-2026]] | Com IA, gerar código funcional virou commodity. A régua subiu: quem só executa é substituível, quem pensa em sistemas e sabe o *porquê* nunca foi tão valorizado. Esse roadmap é sobre o que fica quando tira linguagem e framework da equação — cinco pilares de pensamento. |
| [[wiki/sources/saga-pattern]] | Saga é o padrão para transações distribuídas sem 2PC. Duas abordagens: Choreography (cada serviço reage a eventos, sem coordenador — simples mas difícil de debugar) e Orchestration (orchestrator central coordena a saga — visível mas moderadamente acoplado). Compensações são obrigatórias e devem ser idempotentes. Temporal resolve sagas longas com durable execution. |
| [[wiki/sources/schema-registry]] | Schema Registry centraliza e versiona schemas de eventos Kafka. Sem ele, producer pode mudar formato e quebrar consumers silenciosamente. Confluent Schema Registry (open source) suporta Avro, Protobuf e JSON Schema. Compatibilidade: BACKWARD (consumers antigos leem novos eventos), FORWARD (consumers novos leem eventos antigos), FULL (ambos). Producer valida contra schema antes de publicar — fal... |
| [[wiki/sources/secret-scanning]] | Secret Scanning: 3 camadas. Pre-commit (Gitleaks hook): bloqueia antes de commitar. CI/CD (Gitleaks + TruffleHog): escaneia cada PR com histórico completo. GitHub Advanced Security (GHAS): escaneia repositório inteiro + push protection nativo. Se vazar: revogar imediatamente, rotacionar, assumir comprometido, auditar logs. Nunca: hardcode de API keys, tokens, passwords no código. |
| [[wiki/sources/secrets-vazadas-no-github-conceitos-e-riscos]] | Versão expurgada de uma transcrição sobre vazamento de secrets no GitHub: o que é uma secret, por que `.env`/credenciais hardcoded vazam, formato reconhecível por prefixo de chaves de grandes provedores, e os limites técnicos pouco conhecidos da busca de código do GitHub (indexação não-instantânea, teto de 1000 resultados, sem ordenação por data) que explicam por que buscar por prefixo não encontra o que acabou de vazar. |
| [[wiki/sources/secrets-management]] | .env em produção é um anti-pattern — secrets em texto plano, sem auditoria, sem rotação. HashiCorp Vault e AWS Secrets Manager são as soluções padrão. Dynamic Secrets (Vault): credenciais geradas sob demanda com TTL — sem credenciais estáticas. Workload Identity (IRSA/GCP WI): zero static secrets para serviços em cloud. External Secrets Operator para K8s. |
| [[wiki/sources/secure-design-patterns]] | 7 padrões de design seguro: Defense in Depth (múltiplas camadas independentes), Least Privilege (permissão mínima necessária), Secure Defaults (configuração padrão é segura), Fail Secure/Closed (falha fecha o acesso), Minimização de Superfície de Ataque (menos código = menos bugs), Separação de Responsabilidades (uma função = um propósito), Assume Breach (se comprometido, o dano é limitado). |
| [[wiki/sources/seguranca-armazenamento-senhas-banco-de-dados]] | Armazenar senhas corretamente exige entender a evolução histórica dos ataques. O caminho vai de plaintext (inseguro) → MD5/SHA (vulnerável a rainbow tables e velocidade) → bcrypt com salt (insuficiente contra rigs de GPU) → **Argon2id + pepper** (estado da arte). A chave é entender que velocidade é um problema, paralelismo é uma ameaça e memória RAM é o gargalo que derrota GPUs. |
| [[wiki/sources/service-discovery]] | Em ambientes dinâmicos (K8s, ECS, auto-scaling), IPs mudam — service discovery é o mecanismo para serviços se encontrarem. No Kubernetes: DNS-based é o padrão (zero overhead). Fora do K8s ou multi-cloud: Consul. Client-side quando precisa de controle fino de LB; server-side quando quer clientes simples. |
| [[wiki/sources/service-mesh]] | Service mesh move retry, timeout, circuit breaker, mTLS e tracing para a infraestrutura de rede via sidecar proxy — a aplicação não sabe que existe. Istio para traffic shaping avançado; Linkerd para mTLS + observabilidade com overhead mínimo. Menos de 10 serviços: provavelmente não justifica. |
| [[wiki/sources/sessions]] | JWT stateless: impossível revogar antes do TTL. Sessions server-side com Redis: revogação imediata ao custo de state. MFA TOTP: mínimo aceitável. WebAuthn/Passkeys: padrão futuro sem senha, phishing-resistant. Workload Identity via SPIFFE/SPIRE: serviço-a-serviço sem segredos compartilhados, certificados X.509 com TTL de horas. |
| [[wiki/sources/sete-padroes-de-design-de-software]] | Design patterns são soluções para problemas recorrentes de programação, independente de linguagem. Os 23 padrões [[wiki/entities/gang-of-four]] se dividem em [[creational-patterns]], [[structural-patterns]] e [[behavioral-patterns]]. Este source cobre 7 dos mais usados na prática cotidiana. |
| [[wiki/sources/sistema-operacional-por-baixo-dos-panos]] | Do duplo-clique até a primeira tela, o SO executa centenas de operações invisíveis. O vídeo percorre a pilha completa: processos → threads → deadlock → mutex → escalonador → context switch → interrupções → memória virtual → swap → sistema de arquivos → syscalls → kernel mode. |
| [[wiki/sources/skip-locked-fencing-token]] | SKIP LOCKED transforma PostgreSQL em fila de trabalho sem broker externo — múltiplos workers consomem jobs em paralelo sem contenção. Fencing Token resolve o problema de lock "fantasma": processo lento ressuscita após lock expirar e acha que ainda tem o lock — token monotônico rejeita escritas stale. |
| [[wiki/sources/solid]] | SOLID: 5 princípios de design orientado a objetos (Robert C. Martin). S: Single Responsibility — uma classe, um motivo para mudar. O: Open/Closed — aberto para extensão, fechado para modificação. L: Liskov — subclasses substituem a classe pai sem quebrar o comportamento. I: Interface Segregation — interfaces específicas, não gordas. D: Dependency Inversion — dependa de abstrações, não implement... |
| [[wiki/sources/space-based-architecture]] | Space-Based Architecture: elimina o banco de dados do caminho crítico das requisições. Processing Units (PUs) contêm lógica + cópia do dado em memória. Data Grid (Hazelcast/Ignite) sincroniza estado entre PUs. Data Pumps escrevem assincronamente no banco persistente. Para: sistemas com picos extremos de throughput (trading, gaming, ticketing). Contra: consistência eventual, complexidade operaci... |
| [[wiki/sources/sqs-sns]] | SQS é uma fila gerenciada AWS (zero operação). Standard: alta throughput, ordenação best-effort. FIFO: ordering garantido por MessageGroupId, deduplicação nativa (5 min window), limitado a 3k msg/s (com batching). SNS + SQS = fanout: SNS distribui para N filas SQS independentes. Visibility Timeout é o mecanismo central de at-least-once. Sem replay — mensagem consumida é deletada. |
| [[wiki/sources/sre-error-budget-incidents]] | Error Budget é ferramenta de alinhamento produto/engenharia — não métrica de punição. Incidente tem papéis definidos (IC, TL, Comunicador, Escriba) e fluxo previsível. Post-mortem blameless foca no sistema. Runbook efetivo é executável sob stress. Game Day valida tudo isso antes do incidente real. |
| [[wiki/sources/strangler-fig]] | O Strangler Fig substitui sistemas legados de forma incremental em três estágios: Transform (novo sistema em paralelo), Coexist (proxy roteia tráfego gradualmente com feature flags) e Eliminate (desligar o legado). A migração de banco é feita com CDC para sincronização bidirecional durante a transição. |
| [[wiki/sources/structured-outputs-function-calling]] | Structured Outputs garantem schema válido sem parsing frágil de texto livre. OpenAI: `response_format` com schema Pydantic. Claude: tool use forçado com `tool_choice`. Instructor library abstrai sobre qualquer LLM com retry automático. Para agentes: function calling em loop (LLM chama tool → observa resultado → decide próximo passo). |
| [[wiki/sources/super-productivity-ai-architecture-guide]] | A IA torna padrões sofisticados *acessíveis* sem torná-los *apropriados*. Arquitetura é escolha de constraints, não de padrões. A IA conhece os padrões mas não conhece suas constraints. A solução é constraints-first: escreva suas limitações reais antes de perguntar qualquer coisa à IA. |
| [[wiki/sources/supply-chain-security]] | Supply Chain Security protege 3 vetores: dependências (SCA + SBOM + hash pinning), artefatos de build (assinatura com Sigstore/Cosign + SLSA provenance), runtime (admission controller verifica assinaturas). SBOM: inventário de dependências. SLSA: framework de níveis de confiança de build (0-3). Sigstore keyless: assinatura sem gerenciar chaves privadas — OIDC token do CI. |
| [[wiki/sources/tanstack-query-tudo-que-voce-precisa-saber]] | Visão geral completa do TanStack Query: modelo mental de server state, setup, `useQuery`, `useMutation`, optimistic updates, infinite scroll, polling, WebSocket, prefetch, integração com Next.js Server Actions e comparativo com SWR. |
| [[wiki/sources/tdd]] | TDD é escrever o teste antes do código. O benefício central não é cobertura — é sentir o acoplamento antes de criá-lo. Ciclo: RED → GREEN → REFACTOR. Duas escolas: Detroit (inside-out, objetos reais) e London (outside-in, mocks como design tool). |
| [[wiki/sources/temporal]] | Temporal: Durable Execution — workflows são funções que persistem estado automaticamente, sobrevivem a crashes e reiniciam de onde pararam. Workflow define o fluxo; Activities fazem o I/O (chamadas externas, banco). Signals para input externo durante execução. Queries para estado atual. Versionamento de workflows para mudanças em workflows em execução. Melhor para: Sagas complexas, processos de... |
| [[wiki/sources/terraform]] | Terraform é o padrão de IaC. State é o coração — armazena o mapa entre código e infraestrutura real; deve ficar no S3 + DynamoDB lock. Módulos encapsulam recursos reutilizáveis. Terragrunt resolve DRY para múltiplos ambientes. `plan` antes de `apply` é obrigatório — nunca apply sem review. Drift Detection: `terraform plan` detecta mudanças manuais no cloud. |
| [[wiki/sources/test-doubles]] | Taxonomia de Gerard Meszaros (xUnit Test Patterns, 2007): Dummy, Stub, Fake, Spy, Mock. Regra de ouro: prefira Fake sobre Mock. Mock acopla teste à implementação — renomear método quebra o teste sem o comportamento ter mudado. Mocks excessivos (5+) são code smell de acoplamento alto. |
| [[wiki/sources/tls-mtls-vpn]] | TLS 1.3: handshake em 1 RTT (vs 2 no TLS 1.2). mTLS: ambos os lados autenticam via certificado — padrão para service-to-service. cert-manager automatiza emissão e renovação de certificados em K8s. WireGuard supera OpenVPN em performance. Tailscale é WireGuard com zero configuração. ZTNA substitui VPN com acesso por identidade. |
| [[wiki/sources/tolerant-reader]] | Tolerant Reader (Martin Fowler): consumidores devem ser liberais no que aceitam — ignorar campos desconhecidos, usar defaults para campos ausentes. Oposto: consumidor que falha ao receber campos novos ou ao encontrar campos opcionais ausentes. Complemento do Expand-Contract: producer adiciona campo (Expand) sem quebrar consumers que seguem Tolerant Reader. Implementação: Zod `.passthrough()` ou... |
| [[wiki/sources/trimodal-compensacao-tech]] | O mercado de tech não tem uma distribuição salarial uniforme — tem três distribuições distintas (trimodal). A mesma posição pode pagar 2–4x mais dependendo do tier da empresa. Sites públicos de benchmark reportam o Tier 1 e ignoram Tier 3 por design: equity não é capturado e quem ganha mais não compartilha. Equity é o principal diferencial de compensação em Tier 3. |
| [[wiki/sources/twelve-factor-app]] | Twelve-Factor App (Heroku, 2011): 12 práticas para aplicações SaaS portáveis e escaláveis. Mais críticos: III. Config em env vars (nunca hardcode), VI. Processos stateless, IX. Graceful shutdown + startup rápido, X. Dev/Prod parity. Pré-requisito para Kubernetes, serverless e PaaS. Não é framework — é contrato de boas práticas pressupostas por cloud-native infra. |
| [[wiki/sources/two-phase-commit]] | 2PC garante atomicidade em transações distribuídas via um coordinator central. Funciona bem dentro de um único banco (XA). Entre microsserviços, o problema de blocking do coordinator torna Saga + Outbox a alternativa correta. |
| [[wiki/sources/two-sum-explicacao]] | Two Sum: dado um array e um target, retornar índices de dois números que somam o target. Solução naïve O(n²) usa dois loops. Solução ótima O(n) usa um hash map para armazenar o complemento (target - valor atual) enquanto itera. A lógica central é produtor/consumidor: cada elemento deixa um "pedido" no map; o par o encontra nas iterações seguintes. |
| [[wiki/sources/uuid-primary-key-mysql]] | UUIDv4 (aleatório) como primary key no MySQL causa dois problemas sérios: page splitting no B+ Tree (inserts aleatórios forçam rebalanceamento constante, páginas ficam 50% vazias, performance cai até 10x) e storage excessivo (CHAR(36) = 288 bits vs 32 bits do auto-increment). Solução: usar UUIDv7 em `BINARY(16)` — ordenado por timestamp Unix Epoch, distribuído, sem coordenação central. |
| [[wiki/sources/vector-clocks]] | Vector Clocks resolvem o rastreamento de causalidade em sistemas distribuídos sem relógio global. Cada nó mantém um vetor de contadores e ao receber mensagem faz merge tomando o máximo por posição. Permite detectar se dois eventos são causalmente relacionados (happened-before) ou concorrentes (conflito). |
| [[wiki/sources/webhook]] | Webhook é o inverso de polling: producer empurra eventos HTTP quando algo acontece. Problemas sérios: replay attacks, ordem de entrega, falhas de receiver, fanout. Solução: HMAC-SHA256 para autenticidade + timestamp para prevenir replay (janela de 5min) + `X-Webhook-Id` para deduplicação + processamento assíncrono após 200 OK imediato. Fanout via fila (SQS/Kafka) para múltiplos destinos. |
| [[wiki/sources/websocket-sse-realtime]] | SSE para unidirecional (servidor → cliente): `Last-Event-ID` dá reconexão automática gratuita, simples sobre HTTP/1.1. WebSocket para bidirecional: full-duplex, mas stateful — problema em cluster. Solução cluster: Redis Pub/Sub como bus entre nodes (socket.io-redis-adapter). Autenticação: token no handshake (não em headers após upgrade). Heartbeat obrigatório para detectar conexões zumbis. |
| [[wiki/sources/zero-downtime-deploy]] | Deploy sem downtime exige duas coisas: estratégia de tráfego (Rolling/Blue-Green/Canary) + migrations backward compatible via Expand-Contract. Regra fundamental: nunca migre schema e código no mesmo deploy. |
| [[wiki/sources/zero-trust]] | Zero Trust: "nunca confie, sempre verifique" — nenhum acesso é implicitamente confiável só por estar na rede interna. 7 pilares CISA: Identity, Device, Network, Workload, Data, Automation, Visibility. Acesso condicional: decisão por cada request baseada em identidade + postura do dispositivo + contexto. mTLS com SPIFFE/SPIRE para service-to-service. |
| [[wiki/sources/arquitetura-distribuida-introducao-historico-desafios-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]], abertura da série: **[[wiki/concepts/arquitetura-distribuida|arquitetura distribuída]]** (serviços tecnicamente independentes pela rede vs. [[wiki/concepts/monolito|monolito]]); exemplo hipotético de streaming; histórico (Arpanet → cliente-servidor → web em escala → [[wiki/concepts/soa-service-oriented-architecture|SOA]] → microsserviços/nuvem); 4 motivos ([[wiki/concepts/escalabilidade-independente|escala independente]], resiliência, stack, equipes) e 6 desafios (operação, observabilidade, comunicação, consistência, custo, capacitação); alerta contra adoção por hype; [[wiki/concepts/desenhar-distribuido-implementar-monolito|desenhar distribuído, implementar monolito]] |
| [[wiki/sources/anti-corruption-layer-microsservicos-requisitos-arquiteturais]] | Parte 2 do vídeo do ACL (autor não identificado): ACL na migração legado→microsserviços; Facade no lado legado, Adapters no lado novo; custos (escala, latência, observabilidade, transação, débito técnico); matriz de requisitos arquiteturais; quando não usar (semântica distinta) |
| [[wiki/sources/harness-engineering-dicionario-do-programador-guias-sensores]] | Dicionário do Programador: harness = tudo menos o modelo; princípio de Hashimoto (trava determinística); guias (feed-forward) vs. sensores (feedback) de Böckeler; de-para de Trivedy; três camadas; DeepSeek Harness; exemplo em crédito |
| [[wiki/sources/contribuidor-de-alto-impacto-high-agency-founder-mode-galego]] | Galego: [[wiki/concepts/contribuidor-de-alto-impacto]] (receita, não horas) e [[wiki/concepts/high-agency-founder-mode|high agency]]; fim do [[wiki/concepts/fim-do-comedor-de-ticket|comedor de ticket]]; Paul Graham, YC, Stripe, Amazon e Greg Brockman convergem em curiosidade/ownership/autonomia; grandes empresas em modo startup por causa da IA |
| [[wiki/sources/arquitetura-orientada-a-eventos-luiz-gago-faria-otavio-santana-eduardo-macris]] | Gago, Macris e Santana: EDA para reduzir acoplamento, evento≠comando, mensageria≠EDA, evento enxuto vs gordo, EOL de versões, EDA de fachada e primeira adoção segura |
| [[wiki/sources/cqrs-quando-faz-sentido-cqs-bernardo-lobato]] | [[wiki/entities/bernardo-lobato|Bernardo Lobato]]: **CQRS** como [[wiki/concepts/cqs|CQS]] (Meyer, 1988) elevado a modelos; quatro critérios de adoção, custos (sincronização, consistência eventual, debug) e quando não usar; independe de microsserviços/ES/Kafka |
| [[wiki/sources/csrf-cross-site-request-forgery]] | Vídeo didático (autor não identificado): CSRF não quebra a same-origin policy; escrita entre origens + cookie automático bastam. Banco com iframe invisível, laboratório da PortSwigger, token e `SameSite` (sem as ressalvas) |

## Concepts

### A Filosofia do Design de Software, cap. 10: defina os erros para fora da existência (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/mascaramento-de-excecoes]] | Tratar a exceção embaixo para que as camadas de cima não saibam dela (TCP reenvia, NFS espera o servidor); mascarar resolve, engolir esconde; limite da 10.9 |
| [[wiki/concepts/agregacao-de-excecoes]] | Um tratador só no topo para muitas exceções (despachante Web com mensagem dentro da exceção e superclasse comum); RAMCloud promove objeto corrompido a *crash* de servidor |

### A Filosofia do Design de Software, cap. 9: melhor juntos ou melhor separados? (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/juntar-ou-separar]] | Juntar ou separar código se decide pela complexidade do sistema (Ousterhout): dividir custa interfaces e distância; juntar se há informação compartilhada, interface mais simples ou duplicação; separar geral de específico; profundidade acima do tamanho |
| [[wiki/concepts/metodos-siameses]] | Red flag: dois métodos (ou trechos) que só se entendem lidos juntos; sinal de divisão ruim, corrigir juntando ou cortando em outro lugar |

### Next.js 16: Cache Components e use cache (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/use-cache-nextjs]] | Cache explícito no Next 16: `'use cache'` + `cacheLife`/`cacheTag`; `revalidateTag` (SWR) × `updateTag` (read-your-writes); `'use cache: private'` só no navegador; armadilhas de chave por usuário, stampede e réplicas |

### Jev: saída tipada e confiança calibrada (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/calibracao-de-probabilidade]] | Confiança declarada = taxa de acerto (diagonal; ECE); calibrar não reduz erro, torna-o detectável (threshold de "não sei"); evidência 2026 sobre o Jev é mista e não transfere entre domínios |
| [[wiki/concepts/tornar-estados-invalidos-irrepresentaveis]] | Modelar tipos para que estado inválido não compile (String vs. Email; nullables como antipadrão); aplicado à saída de modelos de IA, garante forma, não correção |

### Chatbot com OpenAI e Vercel AI SDK (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/design-by-copy-and-paste]] | Modelo do shadcn/ui: o CLI copia o código do componente para o projeto em vez de instalar dependência; ganha customização total, perde updates automáticos (fork por componente) |

### Encurtador de URL: do brainstorm ao MVP (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/encurtador-de-url]] | Hub do caso clássico: duas operações (criar/redirecionar), três fontes em três níveis (processo, decisões de escala, MVP), decisões recorrentes (ID, persistência, cache, 301/302, proteção contra abuso) |

### OpenTelemetry: padrão de instrumentação e telemetria (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/opentelemetry-collector]] | Componente central do OTel: recebe OTLP, processa (batch, tail sampling, transform) e exporta por backend; agente (DaemonSet) ou gateway (Deployment); torna o destino transparente para a aplicação |
| [[wiki/concepts/opentelemetry]] | Promovido de stub de lint para draft: instrumentação vs. telemetria, OTLP, semantic conventions, SDKs, Collector; o que as introduções omitem (sampling, correlação, `traceparent`) |

### Os principais modelos de IA e o que diferencia cada um (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/modelo-vs-produto-de-ia]] | Modelo (pesos) ≠ produto (busca, integrações, memória, tom); comparações populares misturam os dois; "tempo real" é ferramenta do produto, não treino; para construir sistema, escolha o modelo e refaça a camada de produto |

### Papinho Tech com Valdemar Neto: sênior+ e tech lead (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/promocao-prematura-a-tech-lead]] | Pleno de "peito inflado" recebe o chapéu numa empresa sem plano de carreira; sinais de risco: nenhum tech lead de referência e 100% do tempo já ocupado; promoção como cenoura salarial; alternativa: liderança técnica sem cargo |
| [[wiki/concepts/disagree-and-commit]] | Discordar abertamente e, decidido, executar sem sabotar; condição: comprometer-se por entender o porquê, não por insegurança (caso do time desfeito na Atlassian); decisão entre duas opções ruins |

### JavaScript Ninja, semana 12, vídeos 01 a 03: criação de objetos, Object.create e métodos de objeto (2026-11-27)

| Page | Hook |
|---|---|
| [[wiki/concepts/valor-e-referencia-javascript]] | Primitivos são valores; objetos, referências: atribuir copia o ponteiro, `===` compara identidade, função recebe a referência por valor (*call by sharing*); cópia rasa com spread, profunda com `structuredClone`; `const` não congela |
| [[wiki/concepts/prototipos-javascript]] | Link `[[Prototype]]` e cadeia até `null`; `F.prototype` × protótipo do objeto; `Object.create(proto)`, `Object.create(null)` sem herança; `in`/`for...in` veem a cadeia; *prototype pollution* |

### JavaScript Ninja, semana 11, vídeos 01 e 02: laços e saltos (2026-11-27)

| Page | Hook |
|---|---|
| [[wiki/concepts/for-in-javascript]] | `for...in` percorre as chaves enumeráveis de um objeto, inclusive as herdadas; `in` testa se a chave existe (também na cadeia de protótipos); `Object.hasOwn`/`Object.keys` para só as próprias; não usar em array; ordem dos índices inteiros primeiro |
| [[wiki/concepts/break-e-continue-javascript]] | Saltos: `return` (só em função), `break` (laço, `switch` ou bloco rotulado), `continue` (só laço), `throw`; fall-through, `continue` no `while` pulando o incremento, sem `break` no `forEach`, rótulos para laço aninhado |

### A Filosofia do Design de Software, cap. 8: puxe a complexidade para baixo (2026-11-27)

| Page | Hook |
|---|---|
| [[wiki/concepts/puxar-complexidade-para-baixo]] | Complexidade inevitável e ligada à função fica dentro do módulo (Ousterhout): mais usuários que desenvolvedores; vale se simplifica a interface e o resto, senão vira vazamento |
| [[wiki/concepts/parametro-de-configuracao]] | Valor exportado em vez de decidido: move a complexidade para cima; evitar, calcular quando possível (intervalo de retentativa medido), padrão razoável quando inevitável |

### A Filosofia do Design de Software, cap. 7: camada diferente, abstração diferente (2026-11-27)

| Page | Hook |
|---|---|
| [[wiki/concepts/camada-diferente-abstracao-diferente]] | Cada camada deve ter abstração diferente das vizinhas (Ousterhout); camadas adjacentes semelhantes aparecem como repasse, decorators rasos, variáveis de passagem ou interface igual à implementação |
| [[wiki/concepts/metodo-de-repasse]] | Red flag: método que só repassa argumentos para outro de mesma assinatura; deixa a classe rasa e cria dependência; corrigir expondo, redistribuindo ou juntando classes |
| [[wiki/concepts/objeto-de-contexto]] | Saída de Ousterhout para variáveis de passagem: um objeto por instância com o estado global, guardado nos objetos e passado pelos construtores; tem riscos de global, imutável de preferência |

### JavaScript Ninja, semana 10, vídeos 01 e 02: wrapper objects e typeof (2026-11-27)

| Page | Hook |
|---|---|
| [[wiki/concepts/wrapper-objects-javascript]] | Autoboxing: acessar propriedade num primitivo embrulha o valor num objeto `String`/`Number`/`Boolean`/`Symbol`/`BigInt` temporário; `new String` dá objeto (`===` falha, `new Boolean(false)` é truthy); sem `new`, os construtores convertem |
| [[wiki/concepts/typeof-javascript]] | Operador unário que devolve o tipo como string; confiável para primitivos; `null`, array e objeto dão `'object'`; `typeof NaN` é `'number'`; guarda de tipo em função e *type guard* no TypeScript |

### JavaScript Ninja, semana 9, vídeos 01 a 03: escopo de funções, hoisting e IIFE (2026-11-26)

| Page | Hook |
|---|---|
| [[wiki/concepts/iife]] | Função escrita como expressão e chamada na hora, `(function () {})()`; parênteses forçam expressão; escopo descartável contra o global; base do module pattern; hoje substituída por módulos ES e blocos com let/const |
| [[wiki/concepts/hoisting-javascript]] | Declarações registradas antes da execução do escopo: `function` sobe inteira, `var` só o nome (`undefined`), `let`/`const`/`class` ficam na zona morta temporal; por isso uma função depois do `return` ainda é chamada |

### A Filosofia do Design de Software, cap. 6: módulos de propósito geral são mais profundos (2026-11-26)

| Page | Hook |
|---|---|
| [[wiki/concepts/modulo-de-proposito-geral]] | Funcionalidade de hoje, interface não presa a hoje (Ousterhout): API geral mais simples, profunda e com menos código; três perguntas; especialização para cima (UI) ou para baixo (drivers) |
| [[wiki/concepts/eliminar-casos-especiais]] | Desenhar o caso normal para cobrir o contorno sem `if`: a seleção sempre existe e "nenhuma seleção" é seleção vazia |

### JavaScript Ninja, semana 8, vídeo 04: programação funcional, parte 3 (2026-11-25)

| Page | Hook |
|---|---|
| [[wiki/concepts/funcao-de-ordem-superior]] | Função que recebe ou devolve função; precisa de primeira classe; o argumento é callback, o retorno costuma ser closure; map, filter, addEventListener e then são exemplos |

### JavaScript Ninja, semana 8, vídeo 03: programação funcional, parte 2 (2026-11-25)

| Page | Hook |
|---|---|
| [[wiki/concepts/closure-javascript]] | Função junto com as variáveis do escopo onde nasceu, vivas depois que a função de fora termina; em JavaScript toda função é closure; base de currying, module pattern e callbacks; armadilhas com var no for, stale closure e memória |
| [[wiki/concepts/currying]] | Função de vários argumentos virando uma sequência de funções de um argumento (`adder(2)(3)`); aplicação parcial fixa parte deles; precisa de primeira classe e closure |

### A Filosofia do Design de Software, cap. 4: módulos devem ser profundos (2026-11-25)

| Page | Hook |
|---|---|
| [[wiki/concepts/classite]] | "Classes são boas, então quanto mais classes, melhor": cada classe simples, o sistema complexo; o I/O do Java como caso típico |
| [[wiki/concepts/decomposicao-temporal]] | Estruturar módulos pela ordem de execução (ler, modificar, gravar); causa comum de vazamento de informação; não confundir com temporal coupling |
| [[wiki/concepts/interface-formal-e-informal]] | Interface é tudo que é preciso saber para usar o módulo: assinaturas (formal) e comportamento e restrições de uso (informal, quase sempre maior) |

### A Filosofia do Design de Software, cap. 2: a natureza da complexidade (2026-11-25)

| Page | Hook |
|---|---|
| [[wiki/concepts/causas-de-complexidade-ousterhout]] | As duas causas de Ousterhout: dependências (código que não se entende nem muda isolado; reduzir e tornar óbvias) e obscuridade (informação importante que não é óbvia; combater primeiro com design) |
| [[wiki/concepts/complexidade-incremental]] | A complexidade se acumula em milhares de pequenas concessões; cada uma parece inofensiva e nenhuma correção isolada resolve, daí a "tolerância zero" |
| [[wiki/concepts/programacao-tatica-vs-estrategica]] | As duas mentalidades de Ousterhout: a tática faz a tarefa funcionar rápido e acumula complexidade; a estratégica investe 10–20% do tempo em design, em doses contínuas, proativas e reativas |
| [[wiki/concepts/tornado-tatico]] | O programador que leva a programação tática ao extremo: entrega mais rápido que todos, é herói para a gerência e deixa a bagunça para quem vem depois |

### JavaScript Ninja, semana 6, vídeo 01: operador vírgula e switch (2026-11-25)

| Page | Hook |
|---|---|
| [[wiki/concepts/operador-virgula-javascript]] | `a, b` avalia as duas e vale `b`; menor precedência; a vírgula de `var`, argumentos e literais não é o operador; uso legítimo no `for`; `no-sequences` |

### JavaScript Ninja, semana 4, vídeo 03: escopo de variáveis e funções (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/poluicao-do-escopo-global]] | Nomes no global colidem entre scripts e não são coletados; global implícita sem declaração (só fora do modo estrito); remédios: declarar sempre, `'use strict'`, módulos ES, IIFE, `no-undef` |

### JavaScript Ninja, semana 4, vídeo 02: condicional ternário (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/operador-ternario-javascript]] | `cond ? a : b`, único operador de três operandos; expressão (cabe em atribuição, `return`, JSX), condição por truthy/falsy; `? true : false` redundante, associa à direita, aninhado é ruim de ler |

### FrontPUSH, módulo de IA: o que são as LLMs? (parte 2) (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/bajulacao-llm]] | "Nossa, é verdade, você tem razão": o modelo cede à correção por viés do RLHF, não por reajustar pesos; concordar não prova que a correção está certa |

### FrontPUSH, módulo de IA: o que você deve saber de IA? (parte 1) (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/engenharia-de-features]] | O humano escolhe quais características o modelo vê (olhos, nariz, contorno); o treino aprende os pesos; o deep learning aprende as próprias features (representation learning) |

### FrontPUSH, módulo de dashboards aula 07: wireframes e fluxos (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/rastreabilidade-de-requisitos]] | Ligar cada requisito à tela que o atende; a checklist do Násser; requisito sem tela é furo, tela sem requisito é escopo inventado |
| [[wiki/concepts/modo-escuro]] | Tema escuro do DashClass; "cansa menos a vista" não é regra; para vídeo, convenção de cinema; não inverter cores |

### FrontPUSH, módulo de dashboards aula 06: levantamento de requisitos do DashClass (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/levantamento-de-requisitos]] | Conversa franca com o dono do negócio, viabilidade na hora, abstrair e anotar, voltar com dúvidas; cada ator multiplica telas |

### FrontPUSH, módulo de dashboards aula 05: princípios, parte 2 (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/atores-do-sistema]] | Quem opera o sistema, em hierarquia; todos são usuários com perfil; ator é papel e pode ser sistema externo |
| [[wiki/concepts/atributos-como-campos-de-formulario]] | Atributos da entidade viram campos do formulário; fluxos definem atributos; não é 1:1 |

### FrontPUSH, módulo de dashboards aula 04: princípios, parte 1 (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/fluxos-bem-definidos]] | Um objetivo por fluxo, uma ação no centro da tela, passos numerados; tela cheia de ações é resumo, não fluxo |
| [[wiki/concepts/escolha-de-grafico]] | Gráfico pela pergunta: linha para tempo, barras para categorias; pizza perde para barras (Cleveland & McGill) |
| [[wiki/concepts/pesquisa-com-usuario]] | Perguntar o que é mais importante, mostrar o fluxo em reuniões sucessivas, entender o dia a dia |

### JavaScript Ninja, semana 2, vídeo 03: estrutura léxica (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/estrutura-lexica-javascript]] | Regras que o lexer aplica: case sensitive, espaços, `//` e `/* */` (não aninha), tabela de literais (`null` sim, `undefined` não), literal ≠ imutável |
| [[wiki/concepts/identificadores-javascript]] | Letra, `_` ou `$`, depois dígitos (*ID_Start*/*ID_Continue*: `π` vale, emoji não); reservadas sempre, futuras (`enum`), só no modo estrito, `await`; `obj.class` vale |

### JavaScript Ninja, semana 2, vídeo 02: operadores unários (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/operadores-unarios-javascript]] | `+x` = `Number(x)`, `-x`, `!`, `~`, `typeof`, `void`, `delete`, `++`/`--`: quais convertem e quais têm efeito colateral; `a+++b` |

### JavaScript Ninja, semana 2, vídeo 01: operadores lógicos (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/operadores-logicos-javascript]] | `&&`, `\|\|`, `!`, `??`: devolvem operando (só `!` dá booleano), curto-circuito, precedência (`!x === 3`), De Morgan |

### JavaScript Ninja, aula 04: funções (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/escopo-javascript]] | Global, de função e de bloco; léxico (de dentro vê o de fora); sombreamento; global acidental; ReferenceError |

### JavaScript Ninja, aula 03: operadores de igualdade e relacionais (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/operadores-relacionais-javascript]] | `<`, `>`, `<=`, `>=`: strings comparam como texto (`'10' < '9'`), tipos mistos viram número, `null >= 0`, NaN sempre false |

### JavaScript Ninja, aula 02: operadores aritméticos (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/expressao-javascript]] | Expressão produz valor (`x = 0`, `a + b`); instrução executa (`var x = 0`, `if`); onde a diferença aparece |
| [[wiki/concepts/incremento-e-decremento]] | `x++` devolve o antigo, `++x` o novo; só importa quando o valor é usado; converte string para número |
| [[wiki/concepts/atribuicao-composta]] | `x op= y` = `x = x op y`; aritméticas, bit a bit e lógicas (`??=`, ES2021); `+=` concatena string |

### JavaScript Ninja, aula 01, parte 2: variáveis e tipos de dados (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/notacao-de-ponto-e-colchetes]] | `obj.chave` × `obj['chave']`: ponto para chave fixa, colchetes para dinâmica ou não identificador; mesma velocidade |

### FrontPUSH, módulo de dashboards aula 03: grids e patterns (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/grid-de-dashboard]] | 12 colunas tipo Left com offset para a sidebar; três variações do DashClass; container curto; fixo no Figma, fluido no código |
| [[wiki/concepts/patterns-de-dashboard]] | Login, sidebar, top bar, cards e gráficos, listas e tabelas, formulários, modais: os sete patterns de todo dashboard |
| [[wiki/concepts/sidebar]] | Navegação lateral, "o menu das landing pages" no dashboard; recolhida, expandida e sub-sidebar |

### FrontPUSH, módulo de dashboards aula 02: overview do DashClass (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/gamificacao]] | Mecânicas de jogo para engajar; o forte do Como se virar; conquistas e progresso no DashClass; quando falha |

### FrontPUSH, módulo de dashboards aula 01: introdução (2026-11-24)

| Page | Hook |
|---|---|
| [[wiki/concepts/dashboard]] | Plataforma de gestão com tabelas e gráficos; interface de decisão, não de exibição; genérico × plataforma |
| [[wiki/concepts/tipos-de-dashboard]] | Operacional, financeiro, estratégico, tático, plataformas: três eixos misturados; a skill acrescenta o analítico |

### FrontPUSH, mentoria de UI Design (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/modelar-referencias]] | Juntar pedaços de várias referências e adaptar à identidade; copiar é fase de iniciante; estrutura padrão não é cópia |

### FrontPUSH, módulo de IA aula 01: imagens e vídeos com IA (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/pipeline-de-midia-com-ia]] | Referência → prompt por LLM → foto (Midjourney/Nano Banana Pro) → vídeo (Kling) → upscale (Topaz) → 1080p30; quanto menos a IA inventa, melhor |
| [[wiki/concepts/start-frame-e-end-frame]] | Vídeo por quadros-chave: frames próximos bastam, distantes pedem descrever a transição; sem end frame o modelo inventa; clipes curtos encadeados |
| [[wiki/concepts/animacao-por-sequencia-de-frames-no-scroll]] | Efeito "estilo Apple": vídeo exportado como frames, scroll escolhe o frame (canvas + drawImage); custo em LCP/INP |
| [[wiki/concepts/upscaling-com-ia]] | Super-resolução inventa detalhe plausível: 2x sim, 4x falha; ajuste por conteúdo; interpolação de frames é outro modelo |

### FrontPUSH, módulo Monetização e Freelancer aula 10 e modelos: workflow e orçamento (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/workflow-de-reunioes-do-freela]] | Três a quatro reuniões: inicial (pré-briefing, metodologia, contrato), conteúdo em baixa fidelidade, alta fidelidade, só entrega |
| [[wiki/concepts/pagamento-por-etapas]] | 30/20/30/20 por reunião; "nunca comece sem receber"; entrada como filtro e anti-calote |
| [[wiki/concepts/orcamento-de-freela]] | Orçamento por blocos com preço próprio, escopo item a item e telas por jornada; style guide como extra |

### FrontPUSH, módulo Monetização e Freelancer aula 09: ofertas (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/criar-consciencia-no-cliente]] | Valor antes do preço: explicar processo e etapas para o cliente não julgar o preço pelo que "já sabe"; sem isso, "achei caro" |
| [[wiki/concepts/dumping-de-preco]] | "Qualidade + preço baixo" do freela (sem custos de agência), com o limite de "não prostituir o mercado"; dumping vs liderança em custo |

### FrontPUSH, módulo Monetização e Freelancer aula 08: como cobrar (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/escada-de-cobranca-hora-projeto-valor]] | Três degraus de cobrança: hora (iniciante, trabalhos pequenos), projeto (mais complexo) e projeto + valor (expertise com cases); quando subir |
| [[wiki/concepts/calculo-do-valor-da-hora]] | Primeiro preço do freela: salário CLT ÷ 22 ÷ horas, custos, mercado um pouco abaixo, tempo medido; subestima a hora de PJ |

### FrontPUSH, módulo Monetização e Freelancer aulas 06 e 07: nicho (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/escolha-de-nicho]] | Nicho = interseção de demanda, interesses, aptidão e mercado; o T-shaped aplicado ao mercado; dinheiro como consequência |
| [[wiki/concepts/terreno-alugado-vs-terreno-proprio]] | Rede social é terreno alugado, site é casa própria com controle; argumento de venda do freela; ter os dois |

### FrontPUSH, módulo Monetização e Freelancer aula 05: portfólio (2026-11-23)

| Page | Hook |
|---|---|
| [[wiki/concepts/estrutura-de-portfolio]] | Portfólio como envelope: capa curta, trabalhos poucos e diversos com objetivo, sobre para humanizar, contato e CV; "não tem muito o que ensaiar" |
| [[wiki/concepts/estrutura-de-curriculo]] | CV "preto no branco": sem cores, gráficos nem porcentagem de habilidade; título único, T-shaped como expertise + outras skills, experiência relevante |
| [[wiki/concepts/estrutura-de-readme]] | README como portfólio mínimo: imagem/GIF, descrição, tecnologias, pré-requisitos, passo a passo, deploy, licença e contato |

### FrontPUSH, módulo Monetização e Freelancer aula 04: primeira vaga (2026-11-22)

| Page | Hook |
|---|---|
| [[wiki/concepts/demonstrar-experiencia-na-primeira-vaga]] | Sem emprego anterior, experiência é contar o porquê de cada projeto em narrativa (estático → JS → blog com CRUD) e deixar tudo "mastigado" no README |

### FrontPUSH, módulo Monetização e Freelancer aula 03: profissional T-shaped (2026-11-22)

| Page | Hook |
|---|---|
| [[wiki/concepts/posicionamento-no-mercado]] | Escolher uma área ("Dev front"); o erro do portfólio com cinco especialidades; "se você falar muita coisa, no final você não está falando nada" |

### FrontPUSH, módulo Monetização e Freelancer aula 02: como ganhar dinheiro (2026-11-22)

| Page | Hook |
|---|---|
| [[wiki/concepts/precificacao-por-valor-vs-por-hora]] | Hora "sabota a sua produtividade"; preço pelo valor, branding e expertise; fila cheia sobe o preço; perguntas de escopo; risco de escopo no preço fechado |
| [[wiki/concepts/branding-pessoal]] | "Ser identificado pelo aquilo que você faz"; repetir a mesma expertise por anos; alimenta a prospecção passiva |

### FrontPUSH, módulo Monetização e Freelancer aula 01: introdução (2026-11-22)

| Page | Hook |
|---|---|
| [[wiki/concepts/prospeccao-ativa-e-passiva]] | Segundo pilar do módulo: achar cliente; ativa = ir atrás, passiva = o cliente chega (leitura `[external]` até a aula 8) |
| [[wiki/concepts/bons-e-maus-clientes]] | Aula 7 anunciada, "para você evitar dor de cabeça na sua vida"; critérios ainda não ditos |
| [[wiki/concepts/metodologia-e-clareza]] | Base do triângulo: metodologia de ensino e de workflow; "aquilo que não é claro eu não compro"; vale para entrevista e freela |

### FrontPUSH, mentoria de identidade visual (2026-11-22)

| Page | Hook |
|---|---|
| [[wiki/concepts/logo-minimalista]] | Logo replicável em dark e light, costurável, numa cor; Nike, BMW, Apple; hambúrguer amarra o nicho, o "M" não; perto do quadrado ou do círculo; SVG com `currentColor` |
| [[wiki/concepts/gradiente]] | Bad gradient atravessa o círculo (vermelho → ciano); vizinhas ou mesma matiz; cores não topadas; `linear-gradient(in oklch, …)` evita o meio acinzentado do sRGB |

### FrontPUSH, módulo de hospedagem aula 06: HostGator parte 3 (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/virtual-host]] | Vários sites num IP/porta pelo cabeçalho `Host` (e SNI no HTTPS); `<VirtualHost>`/`server_name`; domínio adicional do cPanel; acesso por IP cai no site padrão; subpasta × domínio |

### FrontPUSH, módulo de hospedagem aula 05: HostGator parte 2 (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/ftp]] | FTP (RFC 959, texto claro, portas 21 + dados) × SFTP (sobre SSH, 22) × FTPS (TLS); conta FTP do cPanel × gerenciador de arquivos × deploy por Git |

### FrontPUSH, módulo de hospedagem aula 04: HostGator parte 1 (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/name-server]] | Servidor autoritativo e delegação (NS na zona do TLD); delegar ao host × registro A no registrador; primário/secundário; propagação = TTL; zona pronta antes de trocar |

### FrontPUSH, módulo de hospedagem aula 02: IP e DNS (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/ip-publico-vs-ip-privado]] | Faixas RFC 1918 (`10/8`, `172.16/12`, `192.168/16`) não roteáveis; NAT/PAT e CGNAT; público ≠ fixo; por que site em `192.168.x` só é visto no mesmo Wi-Fi; "classes" × CIDR |

### FrontPUSH, módulo de hospedagem aula 01: introdução (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/hospedagem-de-sites]] | Servidor sempre ligado com IP público; três famílias (tradicional/compartilhada, plataformas de front-end e PaaS, grandes clouds) e o que cada uma serve; site × aplicação web |
| [[wiki/concepts/localhost]] | `localhost` = loopback (`127.0.0.1`, `::1`); no celular aponta para o celular; mesma rede pede IP privado + servidor em `0.0.0.0`; internet pede hospedagem (NAT) |

### FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 03: estrutura do SVG (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/viewbox-svg]] | Viewport (área do `<svg>`, corta) × `viewBox="min-x min-y w h"` (coordenadas: zoom e pan); `preserveAspectRatio`; Y para baixo; SVG fluido = manter viewBox e tirar width/height |
| [[wiki/concepts/path-svg]] | Atributo `d`: `M` `L` `H` `V` `C` `S` `Q` `T` `A` `Z`, maiúscula absoluta, minúscula relativa; `C` = Bézier do easing; morph exige comandos iguais (`d: path()`, SMIL, MorphSVG) |

### FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 02: como usar o SVG (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/formas-de-inserir-svg]] | Tabela `<img>` × `background-image` × `object`/`iframe`/`embed` × data URI × inline × sprite `<use>` × build/servidor: alcance do CSS/JS, requisição e cache, uso típico; inline para animar, sprite para muitos ícones; IDs colidem |

### FrontPUSH, mini curso de CSS Animations, propriedades SVG aula 01: introdução (2026-11-21)

| Page | Hook |
|---|---|
| [[wiki/concepts/stroke-svg]] | Contorno do SVG: `stroke-linecap` (`butt`/`round`/`square`), `stroke-linejoin`, `stroke-dasharray`, `stroke-dashoffset`, `non-scaling-stroke`; `round` come o vão do tracejado; line drawing com dashoffset animado |

### FrontPUSH, mini curso de CSS Animations, básico CSS aula 02: transform-origin e transform-style (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/transform-origin-css]] | Ponto fixo de rotate/scale/skew; padrão `50% 50% 0`; palavras-chave em qualquer ordem, números em X Y; tabela de efeitos (relógio, porta, barrinha); SVG usa `0 0` e pede `transform-box: fill-box` |

### FrontPUSH, mini curso de CSS Animations, básico CSS aula 01: propriedade transform (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/perspective-css]] | Perspectiva dá profundidade às funções 3D; sem ela `rotateX` = `scaleY(cos θ)`; propriedade no pai × função `perspective()` no elemento; valor menor = mais distorção; `preserve-3d`, `backface-visibility` |
| [[wiki/concepts/transform-matrix-css]] | `matrix(a,b,c,d,e,f)`: escala, tangentes do skew, translação; rotação mora em a–d; aparece no DevTools e em SVG exportado; ordem das funções importa |

### FrontPUSH, mini curso de CSS Animations, aula 04: bibliotecas JS vs. CSS puro (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/css-puro-vs-biblioteca-de-animacao]] | "Depende": otimização × facilidade (Násser); o que decide de fato é onde roda a interpolação e o que ela muda; tabela de casos (hover → CSS, timeline → GSAP, scroll → `animation-timeline`/ScrollTrigger, 3D → Three.js); peso e tree-shaking |

### FrontPUSH, mini curso de CSS Animations, aula 03: princípios de motion (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/keyframes-css]] | Pontos na linha do tempo onde as propriedades mudam; `@keyframes` + `animation-*` (duração = linha do tempo, `fill-mode`); várias animações por elemento e o conflito de `transform`; keyframes não são fps |
| [[wiki/concepts/easing]] | Como a velocidade varia entre estados; carro freando = `ease-out`; tabela `linear`/`ease`/`ease-in`/`ease-out`/`ease-in-out` com `cubic-bezier`; `steps()`, `linear()`; entrada `ease-out`, saída `ease-in` |

### FrontPUSH, mini curso de CSS Animations, aula 02: vantagens e boas práticas (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/microinteracao]] | Resposta pequena do sistema à ação do usuário (hover, clique, erro); gatilho, regras, feedback, loops (Saffer); reforço, não único sinal; curta e barata (`transform`/`opacity`) |

### FrontPUSH, mini curso de CSS Animations, aula 01: introdução ao motion design (2026-11-20)

| Page | Hook |
|---|---|
| [[wiki/concepts/motion-design]] | Gráfico em movimento no espaço da tela e no tempo; na web, transição entre estados com easing, SVG manipulado por CSS e bibliotecas JS; biblioteca × CSS puro (compositor × controle); `prefers-reduced-motion` |

### FrontPUSH, módulo de otimização, aula 07: animações (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/concepts/taxa-de-quadros-60fps]] | 60 Hz = 16,7 ms por quadro (~10 ms para o código; 8,3 ms a 120 Hz); o caminho do pipeline decide o custo; animação JS disputa a thread principal e pesa no INP |
| [[wiki/entities/gsap]] | Biblioteca JS de animação (timeline, ScrollTrigger), gratuita desde a compra pela Webflow (2024); roda na thread principal via rAF; loaders do FrontPUSH |

### FrontPUSH, módulo de otimização, aula 05: Google PageSpeed (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/concepts/seo]] | Rastreamento → indexação → ranqueamento; relevância antes de experiência de página; title, description, semântica, links rastreáveis, sitemap, JSON-LD; `keywords` ignorada desde 2009 |
| [[wiki/concepts/open-graph]] | `og:title`/`og:description`/`og:image` (com `property`) e Twitter Cards (com `name`) para a prévia de link; imagem ~1200×630 com URL absoluta |

### FrontPUSH, módulo de otimização, aula 03: imagens parte 1 (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/entities/can-i-use]] | caniuse.com: suporte de recursos HTML/CSS/JS por navegador e versão; base do browserslist; Baseline resume o mesmo |

### FrontPUSH, módulo de otimização, aula 02: cache e CDN (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/concepts/cache-busting]] | Mudar a URL do asset quando o conteúdo muda (hash no nome, `?v=`, versão no caminho) para permitir cache longo `immutable`; HTML com revalidação; sem isso, hard refresh |

### FrontPUSH, módulo de otimização, aula 01: minificação (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/concepts/core-web-vitals]] | LCP, INP (substituiu o FID em 03/2024) e CLS no p75 do CrUX; FCP e TTFB são diagnóstico; Lighthouse é laboratório, ranking usa campo; pesa no ranking, não na indexação |

### AxlePUSH, aula 01: por que usar o Spline (2026-11-19)

| Page | Hook |
|---|---|
| [[wiki/concepts/webgl]] | API JS da Khronos (OpenGL ES) que desenha 2D/3D num `<canvas>` pela GPU, sem plugin; baixo nível, por isso Three.js/Babylon; custo de peso e bateria, fallback; sucessor WebGPU |
| [[wiki/concepts/formato-gltf]] | glTF 2.0 ("JPEG do 3D"): .gltf (JSON + .bin + texturas) × .glb (binário único); compressão Draco/Meshopt/KTX2 |

### FrontPUSH, módulo de JavaScript, aula 14: AJAX (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/xmlhttprequest]] | Web API original de requisição (base do AJAX): open/send, readyState 0–4 (4 = DONE, com sucesso ou não), conferir `status`, onload/onerror, responseType json; XHR síncrono obsoleto; hoje fetch ou Axios |

### FrontPUSH, módulo de JavaScript, aula 13: API e HTTP (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/api]] | Interface de programação como contrato: API de linguagem (String, JSON), do ambiente (DOM, Web APIs) e web (HTTP + JSON; REST, GraphQL, gRPC); pública × autenticada, CORS, rate limit; expor recursos, não o schema |

### FrontPUSH, módulo de JavaScript, aula 12: JavaScript assíncrono (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/javascript-assincrono]] | Síncrono (espera) × assíncrono (segue e recebe depois); uma thread + Web APIs/libuv + filas + event loop; microtasks antes de macrotasks; concorrência ≠ paralelismo; callback → AJAX → Promise → Fetch/Axios → async/await |

### FrontPUSH, módulo de JavaScript, aula 10: DOM parte 3, eventos (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/propagacao-de-eventos-dom]] | Captura → alvo → bubbling; `target` (origem) × `currentTarget` (quem escuta); delegação com `closest`; stopPropagation × preventDefault; capture/once/passive; composedPath; eventos que não sobem |

### FrontPUSH, módulo de JavaScript, aula 09: DOM parte 2 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/criacao-de-elementos-dom]] | `createElement`, `setAttribute`/propriedades, `textContent`, `appendChild` × `append`, `remove`, `DocumentFragment`; innerHTML × XSS; frameworks montam em `#root`/`#app` |

### FrontPUSH, módulo de JavaScript, aula 08: DOM parte 1 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/window-e-bom]] | `window` é o global do navegador: document (DOM), location, history, navigator, storage, fetch; linguagem × DOM × BOM; sem window no Node, `globalThis` nos dois |

### JStack, aula 06: controller e sistema de rotas (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/controller]] | Borda de entrada do MVC/camadas: lê a request, chama o use case, traduz em status; regra de negócio fica fora (fat × thin controller); primary adapter no hexagonal |
| [[wiki/concepts/crud]] | Create, Read, Update, Delete ↔ INSERT/SELECT/UPDATE/DELETE ↔ POST/GET/PUT-PATCH/DELETE; ações fora do CRUD como sub-recurso |

### FrontPUSH, módulo de JavaScript, aula 07: forEach e map (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/metodos-de-array-javascript]] | forEach (undefined), map (array novo), filter, find, some/every, reduce; quais mutam (push, sort) e as cópias do ES2023; map sem return; forEach sem break/await; map no JSX |

### FrontPUSH, módulo de JavaScript, aula 06: arrays e loops (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/estruturas-de-repeticao-javascript]] | `for` (init → condição → corpo → incremento), `while`, `do...while`, `for...of`, `forEach`/`map`; off-by-one, loop infinito trava a thread, `break`/`continue`, `let` × `var` no for |

### JStack, aula 05: primeira rota da API (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/roteamento-http]] | Método + caminho decidem o handler; do `if` à tabela de rotas e ao roteador com `:id`; comparar `pathname`, não a URL crua; 404 × 405 com `Allow`; sempre responder |

### FrontPUSH, módulo de JavaScript, aula 05: objetos (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/objetos-javascript]] | Propriedades chave → valor, método = propriedade função; ponto e colchetes; `this` depende da chamada; cadeia de protótipos e autoboxing; fábrica ou class para vários; keys/entries, spread, freeze |

### FrontPUSH, módulo de JavaScript, aula 04: functions e arrow functions (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/arrow-functions]] | `(a, b) => a * b` (ES2015); retorno implícito só com expressão, `() => ({})` para objeto; sem `this` próprio, `arguments`, `new` nem hoisting; handlers no React, armadilha do `this` no Vue |

### FrontPUSH, módulo de JavaScript, aula 03: estruturas condicionais (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/truthy-e-falsy]] | Condições convertem para booleano; oito falsy (`false`, `0`, `-0`, `0n`, `''`, `null`, `undefined`, `NaN`); `[]`, `{}` e `'0'` são truthy; `\|\|` × `??` |
| [[wiki/concepts/estruturas-condicionais-javascript]] | `if / else if / else` para na primeira verdadeira; if separados para condições independentes; early return; `&&`/`\|\|` com curto-circuito; ternário; switch com `===` e fall-through |

### FrontPUSH, módulo de JavaScript, aula 02: variáveis e operadores (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/template-literals]] | String com crase e `${expressão}` (ES2015); substitui a concatenação com `+`; só expressões no `${}`; tagged templates |
| [[wiki/concepts/operadores-aritmeticos-javascript]] | `+ - * / % **`; `+` com string concatena (coerção); divisão não inteira, IEEE 754, `%` é resto (sinal do dividendo), `/ 0` dá Infinity |

### JStack, aula 03: módulos no Node.js (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/modulos-nodejs]] | Cada arquivo é um módulo; CommonJS (`require`/`module.exports`, síncrono, extensão opcional) × ESM (`import`/`export`, estático, extensão obrigatória); module wrapper, atalho `exports`, cache, prefixo `node:`, `require(esm)` desde 22.12 |

### FrontPUSH, módulo de JavaScript, aula 01: introdução (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/ecmascript]] | Especificação ECMA-262 do TC39 (Ecma International) que o JavaScript implementa; ES6 = ES2015, depois uma edição por ano; estágios 0–4; Babel/Webpack e DOM não são ECMAScript |

### JStack, aula 02: HTTP e APIs REST (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/content-negotiation]] | O mesmo recurso em várias representações (HTML, JSON...); cliente pede com `Accept`, servidor responde com `Content-Type` e `Vary`; 406 sem opção; é o "R" de REST |

### JStack, aula 01: como funciona o Node.js (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/thread-pool]] | Threads fixas pegando tarefas de uma fila; na libuv são 4 por padrão (UV_THREADPOOL_SIZE) para fs, DNS, crypto e zlib; rede não passa por ele |
| [[wiki/concepts/non-blocking-io]] | A chamada de I/O volta na hora e o resultado chega por evento; rede via epoll/kqueue/IOCP, disco via thread pool; "bloqueante" = síncrono que segura a stack |

### NLW #2 — dia 4 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/dados-em-memoria-vs-persistencia]] | Variável do processo some em restart, queda ou deploy e diverge entre instâncias; persistir é gravar fora do processo; Twelve-Factor: processos stateless |
| [[wiki/concepts/regra-de-negocio]] | Decisões do negócio (preço, desconto, permissão) valem para todos os clientes e ficam no back-end; o front só ajuda a experiência e nunca é a fonte da verdade |
| [[wiki/concepts/async-await]] | Função async devolve promise; await pausa só a função; promise começa ao ser criada; Promise.all espera em paralelo e falha na primeira; for...of para sequência |
| [[wiki/concepts/normalizacao-de-dados]] | Cada fato num lugar só, ligado por chave estrangeira; evita anomalia de atualização; 1FN/2FN/3FN; o inverso é a desnormalização |
| [[wiki/concepts/desestruturacao-javascript]] | `const { a } = obj`, `const [x, y] = arr` e parâmetros nomeados; nome casa, ordem não importa; undefined sem erro |

### FrontPUSH: introdução ao Sass (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/prefixo-de-fornecedor]] | `-webkit-`, `-moz-`, `-ms-`, `-o-` para recursos experimentais; gerados pelo Autoprefixer a partir do Can I use e do `browserslist`; hoje quase sempre dispensáveis |
| [[wiki/concepts/aninhamento-css]] | Regra dentro de regra (`h1 { span {} }` = `h1 span`); `&` cola (`&:hover`, `&.active`, `&__item`); aninhamento de propriedades só no Sass; do SCSS ao CSS nativo (Chrome 112+, Firefox 117+, Safari 16.5+); até três níveis |
| [[wiki/concepts/import-e-partials-sass]] | Partials (`_arquivo.scss`) não viram CSS próprio; `@import` junta tudo, mas está deprecado desde o Dart Sass 1.80: `@use` (namespace, carrega uma vez) e `@forward`; `@import` nativo do CSS baixa em série |
| [[wiki/concepts/variaveis-sass]] | `$nome: valor` resolvido na compilação; escopo, `!default`, hífen = underline, mapas; Sass × custom properties (tempo de execução, temas) |
| [[wiki/concepts/mixin-sass]] | `@mixin`/`@include`/`@content`; mixin × `@function`; padrão de breakpoint com mapa; o que o CSS nativo já cobre (media query aninhada, `clamp()`, Autoprefixer) |
| [[wiki/concepts/if-else-sass]] | `@if`/`@else` na compilação; só `false`/`null` são falsos; operadores; escopo de variável no bloco; não troca tema em tempo de execução; mapa × cadeia de `@if` |
| [[wiki/concepts/loops-sass]] | `@for` (through × to), `@each` (listas e mapas), `@while` (risco de loop infinito); interpolação `#{}`; `@function` × `@mixin`; `math.div` e `color.adjust` no lugar de `/` e `lighten` |
| [[wiki/concepts/funcoes-sass]] | `@function`/`@return` usados dentro de valores; módulos `sass:math` e `sass:color` (`color.adjust`/`scale`/`change`); armadilha do `transparentize`; `calc()`, `color-mix()` e cor relativa como alternativas nativas |
| [[wiki/concepts/grid-system]] | Container de `max-width` + colunas N/12 em % + gutter + breakpoint de empilhamento; do 960.gs/Bootstrap ao `repeat(12, 1fr)` do CSS Grid |

### NLW #2 — dia 3 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/null-e-undefined]] | `undefined` é ausência automática, `null` é vazio intencional (ou de API, como querySelector sem resultado); nenhum tem propriedades; `?.` e `??` |
| [[wiki/concepts/carregamento-de-scripts]] | Script comum trava o parser e só vê o que veio antes; `defer` executa após a leitura do HTML, em ordem; `async` executa ao chegar; module já é defer; inline ignora os dois |

### NLW #2 — dia 2 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/indicador-de-foco]] | `outline: none` só com substituto; `:focus-visible` para teclado, `:focus-within` no pai; WCAG 2.4.7; o select do Proffy ficou sem indicador |

### NLW #2 — dia 1 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/heranca-css]] | Propriedades de texto passam do pai ao filho; valor herdado não tem especificidade, então qualquer regra no filho vence; controles de formulário não herdam fonte e cor (`font: inherit`) |
| [[wiki/concepts/mobile-first]] | Base para a tela pequena e `@media (min-width)` para crescer; o oposto é desktop first com `max-width`; unidades relativas ajudam mas não são o conceito |

### FrontPUSH: layout CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/transition-e-transform-css]] | `transform` (scale, translate, rotate) muda a caixa sem mexer no fluxo; `transition` anima a troca; na regra base anima ida e volta; animar transform/opacity e respeitar `prefers-reduced-motion` |

### FrontPUSH: CSS, classes e IDs (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/listas-html]] | `ul` (marcador) x `ol` (números), `li`; menu `nav` > `ul` > `li` > `a`; `list-style: none` e o Safari/VoiceOver que deixa de anunciar a lista |
| [[wiki/concepts/estilos-padrao-do-navegador-e-reset]] | A folha do navegador (link azul/roxo, sublinhado, marcadores, margens) vem antes do CSS do autor; reset zera, normalize padroniza; camada Generic no ITCSS |

### FrontPUSH: o que é HTML (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/head-html-metadados]] | O `head` guarda metadados, não conteúdo: `meta charset` (decodificação; mojibake sem ele), `meta viewport` (sem ela o celular simula ~980 px), `title` (texto da aba) |

### FrontPUSH: configurando o ambiente (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/compatibilidade-entre-navegadores]] | Navegadores interpretam e adotam recursos em tempos diferentes: Can I use, Baseline (newly x widely available), browserslist, `@supports`; `backdrop-filter` no Firefox até a v103 |
| [[wiki/concepts/pre-processador-css]] | Sass compila para CSS e soma recursos de programação (`if/else`, mixins); Sass indentado vs SCSS (superconjunto do CSS); nesting, custom properties e `if()` nativos tiram parte do motivo |

### NLW #1 com Diego Fernandes — dia 5 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/multipart-form-data]] | Corpo em partes com boundary; aceita arquivos; tudo vira texto; não fixar Content-Type ao enviar FormData |
| [[wiki/concepts/levantamento-de-estado]] | Estado no ancestral comum; filho avisa por função recebida em props; prop drilling → Context |
| [[wiki/concepts/gitignore]] | node_modules, uploads/* + !.gitkeep, *.sqlite, .env; não misturar assets do projeto com uploads |
| [[wiki/concepts/sistema-de-arquivos-efemero]] | Disco de PaaS/containers some no restart; uploads e SQLite vão para object storage e banco gerenciado |

### NLW #1 com Diego Fernandes — dia 4 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/densidade-de-pixels]] | Pixels físicos por unidade lógica; exportar @1x/@2x/@3x ou usar SVG; o exemplo Galaxy S2 x iPhone 8 da aula tem números errados |
| [[wiki/concepts/navegacao-em-pilha]] | Telas empilhadas que continuam montadas; navigate x push; voltar visível no Android |
| [[wiki/concepts/safe-area]] | Área livre de notch, status bar e barra de gestos; SafeAreaView do core só no iOS → react-native-safe-area-context |
| [[wiki/concepts/renderizacao-condicional]] | Ternário, && e early return; && com 0 quebra no RN; sentinela 0 x estado explícito |

### NLW #1 com Diego Fernandes — dia 3 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/props-react]] | Entradas do componente, só leitura; tipadas por interface; React.FC em desuso; key não é prop |
| [[wiki/concepts/componente-controlado]] | value + onChange com o estado como fonte da verdade; handler genérico com [name]; trade-off x React Hook Form |
| [[wiki/concepts/generics-typescript]] | Parâmetros de tipo: useState<T>, axios.get<T>, ChangeEvent<E>; T de resposta é promessa, não verificação |
| [[wiki/concepts/geolocation-api]] | getCurrentPosition exige HTTPS e permissão; tratar erro, pedir após gesto, ter alternativa |

### NLW #1 com Diego Fernandes — dia 2 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/parametros-de-requisicao]] | Route params identificam, query filtra e pagina, body cria e edita; tudo chega como texto e precisa de validação |
| [[wiki/concepts/query-builder]] | SQL montado em código (Knex, Kysely): valores parametrizados e composição; sintaxe portável, comportamento não |
| [[wiki/concepts/relacionamento-muitos-para-muitos]] | Tabela pivô com duas FKs; PK composta evita duplicatas; IN = "algum item", HAVING COUNT = "todos" |
| [[wiki/concepts/chave-estrangeira]] | Integridade referencial; no SQLite só vale com `PRAGMA foreign_keys = ON` |
| [[wiki/concepts/seed-de-banco-de-dados]] | Dados iniciais (referência ou exemplo); o seed do Knex não tem histórico e duplica se rodar duas vezes |

### NLW #1 com Diego Fernandes — dia 1 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/api-rest]] | Estilo de Fielding: recursos, interface uniforme, sem estado; a rota devolve JSON em vez de HTML e serve web e mobile; não é o oposto de MVC |
| [[wiki/concepts/arquivo-de-declaracao-de-tipos]] | `.d.ts` descreve a forma de uma lib JS sem código; tipos embutidos ou `@types/*` (DefinitelyTyped) como devDependency |
| [[wiki/concepts/componentizacao]] | UI em peças isoladas e reutilizáveis; muda num lugar só; no React, função que retorna JSX |

### NLW #1 — dia 5 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/callback-javascript]] | Função passada para ser chamada depois; error-first `(err, result)`; referência x execução; `this` x arrow; promises/async resolvem o aninhamento |
| [[wiki/concepts/query-string]] | `?chave=valor&...` na URL; form GET; `req.query`/`URLSearchParams`; não para dado sensível |
| [[wiki/concepts/chave-primaria]] | Identificador único e não nulo da linha; natural x substituta; `INTEGER PRIMARY KEY` x `AUTOINCREMENT` no SQLite |

### NLW #1 — dia 4 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/entities/express]] | Framework HTTP do Node: `express()`, rotas `get/post`, `use` + `express.static`, `listen`; Express 5 é o atual; skill prefere Fastify em projeto novo |
| [[wiki/entities/nunjucks]] | Template engine da Mozilla (estilo Jinja2): `{{ }}`, `{% include/extends/block/set %}`, autoescape ligado |
| [[wiki/concepts/template-engine]] | Template + dados → HTML no servidor; variáveis, laços, partials, herança de layout, escape |
| [[wiki/concepts/package-json]] | Manifesto Node: scripts, dependencies x devDependencies; package-lock vai pro repositório, node_modules não |

### NLW #1 — dia 3 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/css-grid]] | `display: grid` em linhas e colunas; `grid-template-columns` em px ou `fr`; `gap`; `repeat(auto-fill, minmax())` responsivo; `grid-template-areas` como matriz de células nomeadas (separadas por espaço) |
| [[wiki/concepts/atributos-data-html]] | `data-*` guarda dados no HTML; `dataset.id` no JS (string, camelCase); seletor `[data-id]` |
| [[wiki/concepts/classlist-javascript]] | `add`, `remove`, `toggle`, `contains`; o CSS define o visual, o JS troca a classe |
| [[wiki/concepts/igualdade-javascript]] | `==` converte tipos, `===` não; use `===`; `=` atribui |
| [[wiki/concepts/modal]] | Janela sobre a página; foco, Esc, `inert`, `role=dialog`; `<dialog>` + `showModal()` em vez de div caseira |

### NLW #1 — dia 2 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/formulario-html]] | form, fieldset + legend, label, input (text, number, hidden), select + option, disabled, button submit; o `name` leva o valor, o `for` do label casa com o `id` |
| [[wiki/concepts/fetch-api]] | `fetch(url)` devolve promise de Response; `res.json()` é outra promise; só rejeita em falha de rede, checar `res.ok`; timeout com `AbortSignal.timeout` |
| [[wiki/concepts/promise-javascript]] | Valor que vai chegar: pending, fulfilled, rejected; `then` encadeia, `catch` trata erro; `async/await` é açúcar |
| [[wiki/concepts/json]] | Texto com sintaxe de objeto/array JS e chaves entre aspas; formato padrão de APIs; `JSON.parse`, `res.json()` |
| [[wiki/concepts/funcoes-javascript]] | Registrar x executar, parâmetro x argumento, `return`, anônima, arrow function, passagem por referência como callback |
| [[wiki/concepts/funcoes-de-primeira-classe]] | Função como valor: atribuída, passada, devolvida e guardada em estruturas; em JavaScript porque função é objeto chamável; base de callbacks, closures e métodos |
| [[wiki/concepts/event-listener-javascript]] | `addEventListener(tipo, fn)`; `event.target`; `change` no select; `selectedIndex` |
| [[wiki/concepts/var-let-const]] | var (função, hoisting), let (bloco), const (bloco, sem reatribuição mas mutável); não é "tanto faz" |

### NLW #1 — dia 1 (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/flex-container-e-flex-item]] | O pai com `display: flex` é o contêiner (direction, wrap, flow, justify-content, align-items, align-content); os filhos diretos são itens (grow, shrink, basis, flex, order, align-self) |
| [[wiki/concepts/flex-grow-shrink-basis]] | Tamanho do flex item: parte do `flex-basis`, a sobra vai pelos `flex-grow` (padrão 0) e o déficit sai pelos `flex-shrink` (padrão 1); `flex: 1` = `1 1 0%` |
| [[wiki/concepts/flexbox]] | `display: flex` no pai: `justify-content` no eixo principal, `align-items` no cruzado, `flex-direction: column` troca o eixo, `flex: 1` ocupa a sobra (é grow + shrink + basis 0%) |
| [[wiki/concepts/variaveis-css]] | Custom properties `--nome` em `:root`, lidas com `var()`; mudar num lugar muda em todos; existem no navegador, ao contrário das de Sass |

### Classes e IDs no CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/seletores-css]] | Qual elemento recebe o estilo: universal `*`, tipo, classe `.`, ID `#` (único, "CPF"), vírgula, descendente, filho `>`, adjacente `+`, atributo; classe para estilo (BEM/ITCSS) x "menos classes" |
| [[wiki/concepts/especificidade-css]] | Peso (ID, classe, tipo) que decide qual regra vence; ID vence qualquer número de classes; `*` vale zero |

### Seletores CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/pseudo-classe-css]] | `:` estado ou posição sem classe extra: hover, focus, checked, disabled, nth-child(even/odd), root; a aula as chama de pseudo-elements |
| [[wiki/concepts/pseudo-elemento-css]] | `::` parte do elemento ou caixa gerada: first-letter, first-line, before, after, placeholder |

### Básico de CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/cascata-css]] | Como o CSS decide entre declarações: externo, incorporado e inline (prioridade crescente segundo a aula); de fato, importância → especificidade → ordem no código |
| [[wiki/concepts/regra-css]] | `seletor { propriedade: valor; }`; seletor de tag é o mais simples |

### Box Model — Básico CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/html-semantico]] | header, nav, section, article, figure, footer: mesmo visual da div, significado diferente; aula dá SEO como motivo, ganho documentado é acessibilidade (landmarks) |
| [[wiki/concepts/shorthand-css]] | padding, margin, border, background resumem sub-propriedades; quatro valores em sentido horário a partir do topo; shorthand zera o que omite |
| [[wiki/concepts/unidades-de-medida-css]] | px, pt, cm absolutas; em, rem, % relativas (elemento, raiz, bloco que contém); relativas para responsividade |

### Position no CSS (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/css-position]] | static, relative, absolute, fixed, sticky: de onde contam `top`/`left` e se o elemento fica no fluxo; bloco de contenção = ancestral posicionado; sticky só gruda enquanto o pai está visível |
| [[wiki/concepts/unidades-de-viewport]] | `vh`/`vw` = 1% da tela; `100vh` corta no celular, use `dvh`/`svh`; `100vw` inclui a barra de rolagem |
| [[wiki/concepts/menu-fixo]] | Menu visível no scroll (padrão da Apple): `fixed` sai do fluxo e cobre conteúdo, `sticky` gruda no topo; animar com `transform`; WCAG 2.4.11 |

### Buscadores e Outsourcing (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/job-board]] | Site onde vagas são publicadas/agregadas; ordem de prioridade do Galego (LinkedIn primeiro) |
| [[wiki/concepts/empresa-de-outsourcing-remoto]] | Outsourcing que aloca devs em clientes de fora; porta paralela aos job boards (volume x qualidade) |

### Onde Encontrar Vagas na Gringa (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/tres-canais-de-vaga-internacional]] | Direto no site da empresa, job boards, outsourcing; direto/board pode ser PJ ou CLT, outsourcing quase sempre PJ |
| [[wiki/concepts/outsourcing-como-porta-de-entrada-internacional]] | Intermediária vende suas horas; margem 20–50%, ~35 USD/h, PJ sem direitos; mais fácil, segurança em layoff, degrau para o próximo emprego |
| [[wiki/concepts/busca-booleana-de-vagas]] | AND/OR/NOT/aspas/parênteses no LinkedIn; `site:`/`intitle:`/`inurl:` no Google; posts de recrutadores; Google for Jobs |
| [[wiki/concepts/total-compensation]] | Base + bônus + ações + benefícios; só a base cai todo mês, ações por vesting |

### Big Techs — salários, vagas e aplicação (2026-11-16)

| Page | Hook |
|---|---|
| [[wiki/concepts/big-tech]] | FANG + adjacentes (Uber, Spotify, Airbnb, Klarna, SAP, NVIDIA...); requisito mínimo baixo, preferido acadêmico; Early Career/Campus |
| [[wiki/concepts/contratacao-por-time-em-big-tech]] | Cada time contrata: aplique para 5–10 vagas, reaplique em 6 meses, não pule senioridade |
| [[wiki/concepts/processo-de-entrevista-big-tech]] | Triagem → recruiter → online → on-site (2–5 entrevistas, parte difícil) → comportamental → manager → oferta |

### Paleta de Cores na Prática (2026-11-15)

| Page | Hook |
|---|---|
| [[wiki/concepts/paleta-de-cores]] | Conjunto de 3–5 cores com papel fixo (base, destaque/enfoque, neutros) usadas em harmonia; contraste, hierarquia, sentimento, identidade; receita mínima (contraste + cor característica + branco e preto); esquemas monocromático, análogo, triádico, complementar; vira tokens primitivos → semânticos e é o primeiro passo do style guide |
| [[wiki/concepts/modelo-de-cor-hsb]] | Matiz, saturação, brilho; primeiro quadrante, nada no máximo; HSB ≠ HSL, OKLCH no código |
| [[wiki/concepts/neutros-tingidos]] | Branco e preto com a matiz da base (overlay ou HSB S≈4) para harmonizar; escada de cinza |

### UX e UI Design — fundamentos (2026-11-13)

| Page | Hook |
|---|---|
| [[wiki/concepts/peso-tipografico]] | Espessura da fonte (`font-weight`); negrito e itálico destacam por contraste, só em detalhes; peso não carregado vira estilo falso |
| [[wiki/concepts/tracking]] | Mesma distância entre todas as letras (`letter-spacing`); abrir em maiúsculas, menus e botões; 0 no corpo |
| [[wiki/concepts/kerning]] | Distância entre um par de caracteres; ajuste manual em logotipos e marcas (KernType para treinar); uma aula chama de kerning o espaçamento entre todas as letras (logo da Tesla), que tecnicamente é tracking |
| [[wiki/concepts/texto-em-maiusculas]] | Caixa alta sobe a hierarquia no mesmo tamanho; botões, CTAs e links, com tracking aberto; curto, via text-transform |
| [[wiki/concepts/ui-design]] | Desenho da interação usuário-dispositivo, não só sites e apps; parte do pior cenário e é subconjunto da UX |
| [[wiki/concepts/ux-design]] | Termo amplo (toda experiência com produto ou serviço) vs. profissão (pesquisa, validação, tríade usuário-empresa-produto) |
| [[wiki/concepts/porque-das-decisoes-de-design]] | Saber justificar tipografia, escala, line-height e cor; separa cópia de aprendizado e convence o cliente |
| [[wiki/concepts/modelos-de-cor]] | HSB/HSV (0–359, 0–100, 0–100) para compor a paleta; RGB e hex (`#RRGGBB`, 0–255 por canal) para o código; RGB (luz) x CMYK (tinta); CSS = RGB + alfa; HSL e OKLCH para escalas |
| [[wiki/concepts/mood-board]] | Painel de referências reunido antes de desenhar; a criatividade sai do repertório, não da tela em branco |
| [[wiki/concepts/redesign-como-exercicio]] | Redesenhar produto real com o porquê explícito; mirar startups, não big techs com times impecáveis |
| [[wiki/concepts/objetivo-da-interface]] | Boa UI é a que cumpre o objetivo (comprar, cadastrar, concluir a jornada); mais fácil definir UI ruim que boa |
| [[wiki/concepts/atributos-de-bom-design]] | Útil, fácil aprendizado, memorável, eficaz, desejável, prazeroso: perguntas para checar a interface no outro, não em quem desenhou; perto das metas de usabilidade e de UX de Preece et al. |
| [[wiki/concepts/padroes-de-interface]] | Soluções recorrentes de UI; o cérebro trabalha com padrões, então jogar a favor deles e validar com pesquisa |
| [[wiki/concepts/lei-de-jakob]] | Usuários esperam que seu site funcione como os outros; não reinventar padrões sem motivo forte |
| [[wiki/concepts/contraste]] | Para legibilidade (WCAG 4.5:1) e para isolar o CTA com cor de destaque escassa (Isolation Effect) |
| [[wiki/concepts/design-persuasivo]] | Padrões baseados em psicologia que conduzem o usuário; nudge transparente vs. dark pattern |
| [[wiki/concepts/eixo-visual]] | Linha imaginária que organiza elementos: alinhamento, reforço (subordinação), movimento (card cortado) e continuidade (feed infinito) |
| [[wiki/concepts/simetria-visual]] | Elementos iguais em relação ao eixo dão sensação de fim (e-commerce); assimetria sugere infinito (Explorar do Instagram) |
| [[wiki/concepts/equilibrio-visual]] | Peso distribuído para nenhum lado carregar sem querer; o grid deixa contar colunas (menu 1, 4, 4 → 3, 4, 4); desequilíbrio proposital em menus de duas pontas |
| [[wiki/concepts/consistencia-visual]] | Escolher um padrão e segui-lo: uma família de ícones, uma paleta; vira identidade visual (heurística 4 de Nielsen) |
| [[wiki/concepts/espaco-em-branco]] | Vazio entre ou ao redor dos elementos (pode ser preto): macro ao redor dá foco, micro entre agrupa ou separa; espaçamento relacional |
| [[wiki/concepts/grid-de-8-pontos]] | Escala de "bons números" múltiplos de 8 (16, 32, 40, 48...) para espaços e tamanhos; 18, 28, 36 por bom senso; sub-grid de 4 |
| [[wiki/concepts/escala-de-espacamento]] | Conjunto fechado de valores de espaçamento; fixo ou por % do pai; linear (passo constante) x geométrica (dobra: 2, 4, 8, 16, 32, 64); na prática, híbrida (4, 8, 16, 24, 32, 48, 64) |
| [[wiki/concepts/densidade-de-informacao]] | Espaço vs. meio: conteúdo de consumo diário (Facebook, G1) pede vãos menores com cards e linhas; conteúdo simples aceita espaço largo; densidade como modo do DS |
| [[wiki/concepts/wireframe]] | Pequeno protótipo de tela para validar estrutura e hierarquia antes do visual |
| [[wiki/concepts/simplicidade-visual]] | Menos é mais: apresentar a informação aos poucos; Google vs. ERP que "não conduz para nada" |
| [[wiki/concepts/elementos-da-interface]] | Peças da tela (espaço, linha, forma, imagem, ícone, botão, link, cor, tipo) que põem as melhores práticas de UI em prática; botão não é link |
| [[wiki/concepts/feedback-do-sistema]] | A interface sempre responde: sucesso, erro, passo atual, pendência; heurística 1 de Nielsen |
| [[wiki/concepts/contexto-do-usuario]] | Usuário, preferências, comportamento e cultura mudam o desenho: idosos pedem tipo maior e mais contraste; menu à esquerda por leitura ocidental |
| [[wiki/concepts/formas-geometricas-e-organicas]] | Geométrica (quadrado, círculo; precisão, exatidão, racionalidade) vs. orgânica (à mão, foto; impressão, emoção, realidade); arredondar suaviza; vale a predominância |
| [[wiki/concepts/border-radius]] | Raio dos cantos como escala de proximidade: 0 (arquitetura), 3–4 px, 8 px (meio-termo FrontPUSH), pill (amigável); um valor para botões, cards e ícones; token semântico |
| [[wiki/concepts/harmonia-visual]] | Forma, tipografia, cor e ilustração passando a mesma mensagem; lida pela predominância, não por um elemento isolado |
| [[wiki/concepts/tipografia]] | Fonte também comunica: arredondada (Poppins) para amigável, Saira como meio-termo, serifa para arquitetura; classificações e regra título x corpo |
| [[wiki/concepts/combinacao-de-fontes]] | Font pairing: duas typefaces com contraste visível (e alguma semelhança), título temático, corpo sem serifa legível, as mesmas no projeto todo |
| [[wiki/concepts/classificacao-tipografica]] | Serifada, sem serifa, serifa grossa (slab), script/cursiva, blackletter, monoespaçada e display: cada grupo comunica algo e guia a pesquisa por tema; as duas primeiras dominam a web; Garamond é garalde no Vox-ATypI |
| [[wiki/concepts/licenca-de-fontes]] | Pago ou gratuito? Conferir uso pessoal x comercial; Google Fonts aberto, Adobe Fonts por assinatura, fonte sob encomenda |
| [[wiki/concepts/alinhamento-de-texto]] | Esquerda como padrão ("o coringa"), centralizado em títulos e cards curtos, direita rara, justificado nunca; `text-align` inicial é `start` |
| [[wiki/concepts/espacamento-entre-paragrafos]] | Parágrafos de 4 a 8 linhas, vão do tamanho do line-height, nunca grande a ponto de separar; WCAG AAA pede 1,5× |
| [[wiki/concepts/imagens-em-interfaces]] | Imagem chama atenção, vende o produto, expressa a marca, informa e conta histórias; fotografia é construída; alta resolução e peso baixo |
| [[wiki/concepts/banco-de-imagens]] | Unsplash, Free Food Pictures, Freepik; sempre conferir a licença (comercial, livre, pessoal); licença livre não é ausência de direito autoral |
| [[wiki/concepts/otimizacao-de-imagens]] | Uma imagem por tamanho de tela (export 2x/1x/0,5x, `srcset`/`<picture>`) + compressão (TinyImage); formato certo primeiro |
| [[wiki/concepts/aspect-ratio]] | Preservar a relação largura/altura: nada de distorção; Figma faz crop automático, no CSS `object-fit: cover` e `aspect-ratio` (evita CLS) |
| [[wiki/concepts/fotos-de-pessoas-reais]] | Fotos da equipe real humanizam ("pessoas negociam com pessoas"); nada de aperto de mão do Google Imagens; contrate um fotógrafo |
| [[wiki/concepts/ponto-focal-em-fotografia]] | Regra dos terços: grade de nove blocos, um único ponto focal posto nos quatro cruzamentos |
| [[wiki/concepts/texto-sobre-imagem]] | Letra branca 99% das vezes, com capa de gradiente (preto ou cor do fundo, 30–50% → 90–100%) para garantir legibilidade |
| [[wiki/concepts/ilustracoes-em-interfaces]] | Ilustração informa, conduz e ambienta; SVG, uma família de traço único, cores da marca, hero e onboarding |
| [[wiki/concepts/operacoes-booleanas-em-formas]] | Union, subtract, intersect e exclude no Figma: recortar e combinar formas vetoriais (não destrutivo); base de ícones, ilustrações e mockups |
| [[wiki/concepts/vetorizacao-com-pen-tool]] | Traçar uma imagem de referência como vetor: Pen Tool onde reto vira curvo, mínimo de pontos, Bend Tool e alças de Bézier para curvas contínuas; export em SVG |
| [[wiki/concepts/ilustracao-isometrica]] | Perspectiva paralela "3D" sem ponto de fuga; no Figma, 45° + altura a 50% (2:1) ou plugins; isométrica "verdadeira" pede 57,7% |
| [[wiki/concepts/mascote-de-marca]] | Personagem ilustrado que dá identidade e aproxima o usuário; Duolingo no onboarding, Copa do Mundo, HostGator |
| [[wiki/concepts/texto-alternativo]] | Alt descreve imagem informativa; decorativa leva alt="" (vazio, não omitido) |
| [[wiki/concepts/blend-modes]] | Como uma camada se mescla com a de baixo; preto é neutro em lighten/screen/color dodge/difference, por isso some; composição no Figma sem Photoshop |
| [[wiki/concepts/icones-em-interfaces]] | Símbolo de objeto, ação ou ideia; significado vem do pattern; simples, geométrico, com rótulo quando ambíguo |
| [[wiki/concepts/grid-de-colunas]] | Colunas e gutters como réguas do layout; 12 no desktop por dividir em 2, 3, 4 e 6; tipo Center, coluna + gutter dão o max-width (72 + 36 = 1260, 72 + 32 = 1216); um guia, não régua de precisão |
| [[wiki/concepts/breakpoint]] | Largura em que o layout troca de estilo via media query; na aula small <576, medium 720, large 960, extra-large 1200; Bootstrap 5 576/768/992/1200/1400; 4, 8 e 12 colunas; resolução em pixels; decisão de conteúdo, não de device |
| [[wiki/concepts/design-adaptativo]] | Layouts distintos por breakpoint x layout fluido do responsivo; "dois conceitos diferentes" |
| [[wiki/concepts/constraints-no-figma]] | Como a camada reage quando o frame muda de tamanho: top/left (padrão), left & right, center, scale; evita que o ícone deforme |
| [[wiki/concepts/botoes-em-interfaces]] | Botões guiam a jornada; primário preenchido x secundário vazio; mesma altura, padding e radius, largura pelo texto; label curto; cor de contraste; hover |
| [[wiki/concepts/altura-de-linha]] | Line-height: caixa que circunda o texto; corpo 140–160% (1.5–1.6), títulos 90–120% (1.1–1.2); quanto menor o texto, maior a entrelinha; razão sem unidade no CSS; WCAG 1.4.12 |
| [[wiki/concepts/largura-do-texto]] | Medida de linha: 60–90 caracteres ou 9–15 palavras na aula (9 na Globo), 45–75 caracteres como padrão (`65ch`), máx. 80 na WCAG 1.4.8; Wikipedia como contraexemplo; longo cansa, curto acelera |
| [[wiki/concepts/formas-de-botoes]] | Seis formas de botão e o que comunicam: reto, arredondado, circular (pill), chanfrado, diagonal, hexagonal; botão como contraste à predominância; `clip-path` corta foco e sombra |
| [[wiki/concepts/workflow-de-interface-web]] | Pesquisa (briefing, documentação, referências) → wireframes (esboço, prototipação, grids) → protótipo final UI (style guide, cores, layout) → código → motion; fidelidade cresce a cada etapa |
| [[wiki/concepts/style-guide]] | Documento vivo das decisões visuais (cor e seu porquê, tipografia desktop/mobile, sombras, radius, ícones, botões, inputs, grids, cards) e de comportamento (estados, hover, interação); entra no protótipo final, é compartilhado por link e entregue ao dev; "mapa que traduz o design para o CSS"; a parte visual de um design system |
| [[wiki/concepts/handoff-design-dev]] | O que o dev precisa: refino (gradiente, sombra, cor, radius) sempre, padding quando importa, `position` nunca; estados de cada componente; tokens com nome |
| [[wiki/concepts/sombra-em-interfaces]] | Drop shadow suave, embaixo e não em volta: offset para baixo, blur igual ou o dobro, cor da marca a ≤40%, spread negativo até 80% do elemento; camadas (Smooth Shadow); vira o hover; some no dark mode |
| [[wiki/concepts/design-tokens]] | Valores de design com nome, iguais no Figma e no código (`$orange`, `card-hover`); primitivo x semântico; tema por modo, não no nome; Figma Variables, Style Dictionary |
| [[wiki/concepts/estilos-no-figma]] | Color, text e effect styles do Figma: nome `Grupo / nome`, edit style muda tudo, description, detach; primitivo x semântico; Variables como evolução |
| [[wiki/concepts/page-map]] | Lista em ordem das seções (dobras) de uma página e do que cada uma leva: monta a jornada e posiciona os gatilhos; sai do levantamento de requisitos e de sites do mesmo tipo; nasce antes do wireframe e guia o "Frankenstein" de seções; não é sitemap |
| [[wiki/concepts/secao-hero]] | Primeira seção do site ("de herói"): dá impacto e diz o que o site faz; modelos de app, headline + ilustração, perspectiva, cadastro, desktop |
| [[wiki/concepts/biblioteca-de-wireframes]] | Repertório de modelos de seção e de quando usá-los; a página como Frankenstein; "bloqueio criativo" é falta de processo de referência |
| [[wiki/concepts/fidelidade-de-prototipo]] | Baixa (papel), média (wireframe cinza), alta (protótipo final com style guide); menor fidelidade que responda a pergunta |
| [[wiki/concepts/usabilidade]] | Alcançar "facilmente" o objetivo: precisão, velocidade, agrado (ISO 9241-11: eficácia, eficiência, satisfação em contexto); três esferas (usuário, dev, gerente); padrões, jornada clara, confirmações; não é o mesmo que acessibilidade |
| [[wiki/concepts/teste-de-usabilidade]] | Observar pessoas reais cumprindo tarefas, porque "o designer projeta para o outro"; testar antes de implementar; 5 usuários por perfil (Nielsen) |
| [[wiki/concepts/layout-fixo-fluido-adaptativo-responsivo]] | Fixo (uma tela só), fluido (% que encolhe, não quebra), adaptativo (estilo por breakpoint via media query), responsivo (fluido + adaptativo, o padrão); "adaptativo é mais rápido" só vale no servidor |
| [[wiki/concepts/harmonia-de-cores]] | Círculo cromático: monocromática, análoga, complementar, complementar dividida, triádica (e as regras do Adobe Color); gradientes suaves tirados da natureza; princípios, não receita; RYB x RGB/HSL/OKLCH mudam o oposto; não garante contraste de luminância (WCAG) |
| [[wiki/concepts/circulo-cromatico]] | Matizes em círculo; RYB (azul ↔ laranja) x RGB/HSL (azul ↔ amarelo): "complementar" depende do modelo |
| [[wiki/concepts/escala-tipografica]] | Conjunto fechado de tamanhos de fonte, um por nível de hierarquia; corpo de 14–21 px (nunca abaixo de 16 na skill), passos maiores no topo, até 6 degraus; escala desktop e mobile; escala modular (1.25 em UI) como versão sistemática |
| [[wiki/concepts/webfonts]] | Fonte do design ao site: Google Fonts, pesos, `<link>` (mais rápido) em vez de `@import`, `font-family` e pilha de reserva |
| [[wiki/concepts/area-clicavel]] | Área que responde ao toque; dedo é menos preciso que mouse; 44 px na aula, 44 pt Apple, 48 dp Material, 24 px WCAG 2.2 AA |
| [[wiki/concepts/acessibilidade]] | Projetar para quem tem deficiência auditiva, motora ou cognitiva; "nós não somos o usuário"; contraste, textos invisíveis, KISS e patterns; faltam teclado, foco e leitor de tela |
| [[wiki/concepts/wcag]] | Diretrizes do W3C; níveis A/AA/AAA por critério; contraste só AA (4.5:1) e AAA (7:1); AA como mínimo de mercado; recomendação que a lei (LBI) torna obrigatória |
| [[wiki/concepts/teoria-das-cores]] | Módulo de cor em quatro blocos: natureza, objetivos, fenômeno físico, códigos; subjetiva mas com princípios |
| [[wiki/concepts/psicologia-das-cores]] | Associações de cor que variam com idade e cultura; tabela azul/verde/vermelho/amarelo/roxo |
| [[wiki/concepts/espectro-visivel]] | ~400–700 nm (aula) ou ~380–750 nm; cor é da luz; branco = tudo, preto = ausência (na luz) |
| [[wiki/concepts/regra-60-30-10]] | Proporção de área vinda do design de interiores: 60% dominante/base, 30% secundária, 10% destaque escasso (CTA, títulos, banners); origem do modelo base + enfoque; em UI, fundo / marca / CTA; heurística, não ao pé da letra |
| [[wiki/concepts/legibilidade-e-leiturabilidade]] | Legibilidade = reconhecer o caractere (fonte, sem serifa no corpo); leiturabilidade = ler o bloco (tamanho, entrelinha, contraste, medida); classificações expressivas só em título, anúncio e botão; primeira preocupação ao montar a escala |
| [[wiki/concepts/grid-de-icones]] | Formas-guia no frame do ícone (área útil 20×20 em 24, quadrado, círculo, X); Material keylines; travado no Figma para consistência |
| [[wiki/concepts/centralizacao-optica]] | Centralizar pelo olho, não pelas coordenadas: triângulo do play e círculo ímpar parecem tortos |
| [[wiki/concepts/familia-de-icones]] | Ícones com o mesmo estilo e traço; linha (sóbrio) x preenchido (amigável); escolha pela identidade visual e use uma só |
| [[wiki/concepts/cor-semantica]] | Cor que informa: azul link/info, vermelho erro/alerta, amarelo warning, preenchimento como hierarquia; nunca só a cor (WCAG 1.4.1) |
| [[wiki/concepts/variacao-de-cores]] | Tons claros e escuros da paleta no HSB: claro = +brilho −saturação, escuro = −brilho (10–15) +saturação; neutros em passos de 3; girar matiz é opcional; usos: hover, monocromática, neutros tingidos; OKLCH como alternativa |
| [[wiki/concepts/razao-de-contraste]] | (L1+0,05)/(L2+0,05), de 1:1 a 21:1; AA 4.5:1 texto normal, 3:1 grande (18 pt ou 14 pt bold); notas vermelha/laranja/verde do checker |
| [[wiki/concepts/luminosidade-das-cores]] | Cada matiz tem brilho próprio (amarelo ~89%, azul ~11%; pesos da luma Rec. 601); WCAG usa luminância relativa; amarelo, ciano e verde claros, azul escuro; decide texto branco ou preto e explica azul como fundo |
| [[wiki/concepts/elementos-de-composicao]] | Fundo que dá ambiência (estrelas, ondas, gradientes, texturas) alinhado à branding; baixo contraste para não competir com o ponto focal |
| [[wiki/concepts/empty-state]] | Tela sem conteúdo (conversa vazia); ilustração/mascote + título + descrição + CTA; momento de ensinar o próximo passo |
| [[wiki/concepts/briefing]] | Conversa inicial para extrair do cliente o que ele quer; levantamento de requisitos do design: marca, branding, diferencial, carro-chefe, objetivo |
| [[wiki/concepts/branding]] | Como a marca se apresenta e a "pegada" que se repete em produto, serviço e site (Apple); no módulo, a cor/gradiente da marca |
| [[wiki/concepts/identidade-visual]] | Escolhas visuais que fazem a marca ser reconhecida; a paleta como identidade (McDonald's, Facebook, WhatsApp, Spotify, Rocketseat); ícones, ilustrações e fundo acompanham |

### Ambiente Vue — Node, npm e Scaffolding (2026-11-12)

| Page | Hook |
|---|---|
| [[wiki/concepts/instalacao-global-vs-local]] | `npm install -g` põe o pacote na máquina, fora do `package.json`; deriva de versão e `sudo` como custo |
| [[wiki/concepts/scaffolding-de-projeto]] | Gerar a estrutura inicial do projeto; Vue CLI (webpack, em manutenção) vs. create-vue (Vite, recomendado) |

### CPU Profiling e Teste de Carga em Node.js (2026-11-11)

| Page | Hook |
|---|---|
| [[wiki/concepts/cpu-profiling]] | Gravar onde a CPU foi gasta; em Node.js, `node:inspector/promises` gera um `.cpuprofile` sem instalar nada |
| [[wiki/concepts/teste-de-carga]] | Simular muitos clientes para medir capacidade; autocannon, k6 e Artillery, e por que uma rodada não basta |

### Design Doc como Fonte do Contexto (2026-11-10)

| Page | Hook |
|---|---|
| [[wiki/concepts/design-doc]] | Documento revisado por humanos que serve de fonte da verdade para quebrar tasks e planos com agentes |

### Dynamic Workflows (2026-11-10)

| Page | Hook |
|---|---|
| [[wiki/concepts/dynamic-workflow]] | Workflow gerado por modelo para cada problema e executado com controle programático |
| [[wiki/concepts/padroes-de-workflow-dinamico]] | Os seis padrões da Anthropic, de classify-and-act a loop until done |

### Lazy e Eager Loading (2026-11-10)

| Page | Hook |
|---|---|
| [[wiki/concepts/lazy-vs-eager-loading]] | Quando carregar dados relacionados: eager lê tudo em uma query, lazy lê sob demanda e arrisca N+1 |

### Modos de Permissão — Claude Code (2026-11-10)

| Page | Hook |
|---|---|
| [[wiki/concepts/modos-de-permissao-claude-code]] | Seis modos (Default, Accept Edits, Plan, Auto, Don't Ask, Bypass) que definem o que o harness libera sem perguntar |

### Ágil Como Exposição de Problemas (2026-11-05)

| Page | Hook |
|---|---|
| [[wiki/concepts/agil-como-exposicao-de-problemas]] | Práticas ágeis não melhoram a equipe por si; encurtam o tempo até o problema aparecer, e o ganho depende de agir sobre ele |
| [[wiki/concepts/net-negative-producing-programmer]] | Programador cuja presença reduz a produção da equipe; tese de 2009 de Akita, sem dados próprios |

### Power Wall, CPU e GPU (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/power-wall]] | Potência ∝ C·V²·f; a tensão parou de cair e o calor travou o avanço rápido da frequência em meados dos anos 2000 |
| [[wiki/concepts/lei-de-moore]] | Transistores dobram a cada dois anos (revisão de 1975); não fala de frequência nem de desempenho |
| [[wiki/concepts/multicore]] | Mais núcleos para somar instruções por segundo; ganho depende do código ser paralelizável |
| [[wiki/concepts/microarquitetura]] | Como a ISA é implementada: cache, pipeline, execução fora de ordem |
| [[wiki/concepts/gpu]] | Muitos núcleos simples, foco em throughput; tolera latência em vez de reduzi-la |
| [[wiki/concepts/simd]] | Uma instrução sobre vários dados; existe também em CPU, e a GPU usa a variante SIMT |

### CSRF — Mesma Origem, Cookies e Defesas (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/same-origin-policy]] | Protocolo + domínio + porta; bloqueia leitura, mas geralmente deixa passar escrita e embedding |
| [[wiki/concepts/csrf-token]] | Valor imprevisível do backend exigido nas ações sensíveis; XSS derruba a defesa |
| [[wiki/concepts/samesite-cookie]] | `Strict`/`Lax`/`None`; compara site, não origem, e tem bypasses documentados |

### Onde Foi Parar a POO (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/programacao-orientada-a-objetos]] | Dados e comportamento juntos; dominou 1990-2000 e hoje vive dentro do serviço |
| [[wiki/concepts/programacao-procedural]] | Lista de instruções com dados separados; a estruturada é sua disciplina, sem `goto` indiscriminado |

### Cinco Design Patterns — Strategy a Circuit Breaker (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/strategy-com-adapter]] | A estratégia escolhe o provedor; o adaptador esconde o SDK dele |
| [[wiki/concepts/mapa-de-transicoes]] | Máquina de estados como dado: estados válidos e transições permitidas, validadas num só lugar |

### Como Evitar Overengineering (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/abordagem-evolutiva]] | Começar pequeno e evoluir com dados de uso; depende de refatorar no caminho |
| [[wiki/concepts/decisao-tecnica-embasada-em-metricas]] | Justificar adoção com números de testes e PoCs, para si e para o gestor |
| [[wiki/concepts/empresa-como-laboratorio-de-testes]] | Anti-padrão: levar para produção o que empolgou, em vez de testar em PoC ou P&D |

### Utilizar ou Não Kubernetes — Compute em Nuvem (2026-11-03)

| Page | Hook |
|---|---|
| [[wiki/concepts/kubernetes]] | Orquestrador de contêineres: principal do mercado, mas não obrigatório |
| [[wiki/concepts/conteinerizacao]] | Processos isolados em contêineres; pré-requisito de K8s, serve para monolito, dá portabilidade |
| [[wiki/concepts/conteineres-gerenciados-sem-kubernetes]] | Container Apps, Cloud Run, Fargate: contêiner sem operar cluster, com mais lock-in |
| [[wiki/concepts/arvore-de-decisao-de-computacao-em-nuvem]] | Fluxograma que reduz serviços a um candidato: migrar ou criar, contêiner, controle, carga |
| [[wiki/concepts/criterios-de-adocao-de-servico-cloud]] | Requisitos, conhecimento da equipe, adoção de mercado e custo |
| [[wiki/concepts/lift-and-shift]] | Rehost: migrar sem reestruturar, tipicamente para VM; pouco esforço, pouco benefício |

### História do Computador — Link Nacional (2026-10-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/historia-da-computacao]] | Hub da linha do tempo: Antikythera → Babbage → ENIAC → microprocessador → quântico; Brasil |
| [[wiki/concepts/geracoes-de-computadores]] | Válvula, transistor, CI, microprocessador, "IA": periodização didática com datas variáveis |
| [[wiki/concepts/computacao-quantica]] | Qubits, superposição, emaranhamento; ganho só em problemas específicos |
| [[wiki/concepts/cartao-perfurado]] | De Babbage/Jacquard ao censo de Hollerith; sobreviveu até os anos 70 |

### Spec2COBOLRot — Legado Sintético e Entropia Histórica (2026-10-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/entropia-historica-vs-complexidade-estrutural]] | Código feio é fácil de fabricar; legado é o acúmulo de regras localmente justificáveis |
| [[wiki/concepts/corpus-sintetico-de-codigo-legado]] | Gerar e envelhecer COBOL com IA para testar ferramentas de modernização |

### No Robots in the Gym — IA e Aprendizado (2026-10-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/tarefa-de-academia-vs-trabalho]] | Delegue à IA o que é trabalho (resultado); não o que é academia (o esforço é o objetivo) |
| [[wiki/concepts/vibe-leitura]] | "Ler" um livro pelo resumo da IA; não ensina, assim como vibe codar |
| [[wiki/concepts/efeito-lindy]] | Quanto mais tempo algo segue relevante, mais tende a continuar; filtro de leitura |

### Generalista vs. Especialista — Vale do Silício (2026-10-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/programador-generalista]] | Quem shipa o produto inteiro e entende negócio; tese de contratação do Vale, sem dados |
| [[wiki/concepts/codigo-como-commodity]] | Escrever código deixou de ser diferencial; valor migra para especificar e verificar |

### Upload/Download de Arquivos Gigantes — Tier S (2026-10-30)

| Page | Hook |
|---|---|
| [[wiki/concepts/object-storage]] | Blob storage: bytes fora do banco e do servidor; banco guarda só metadados + S3 key |
| [[wiki/concepts/presigned-url]] | URL temporária assinada pelo servidor localmente; cliente faz PUT/GET direto no S3 |
| [[wiki/concepts/multipart-upload]] | ≥ 100 MB: partes de 5 MB em paralelo, retomada via uploadId, ETags como prova, até 50 TB |
| [[wiki/concepts/custo-de-egress]] | S3→internet US$ 0,09/GB; S3→CloudFront grátis; CDN economiza por cache, não "90%" por GB |
| [[wiki/concepts/bucket-de-quarentena]] | Upload valida num bucket/máquina isolada antes de ir ao bucket final |

### Code Review por Agentes — Anthropic (2026-10-26)

| Page | Hook |
|---|---|
| [[wiki/concepts/revisao-em-camadas-queijo-suico]] | Sete camadas de checagem imperfeitas empilhadas; "o que pode dar errado e qual checagem pega melhor?" |
| [[wiki/concepts/consenso-multiagente-em-code-review]] | Vários agentes caçam bugs, outro grupo verifica; só consenso vira comentário |
| [[wiki/concepts/review-md]] | Colinha do revisor escrita pelo dono do código; erro recorrente → regra, falso positivo → linha |
| [[wiki/concepts/classificador-de-risco-de-revisao-humana]] | Agente define 0/1/2 revisores humanos; segundo classificador confere |
| [[wiki/concepts/eval-de-revisor-a-partir-de-incidentes]] | Incidente confirmado vira eval; mudanças no revisor rodam contra o histórico |
| [[wiki/concepts/ruido-e-loop-de-nitpick-em-revisao-por-agente]] | Loop de 50+ rodadas; teto de 3 rodadas, olhar só o delta |
| [[wiki/concepts/confianca-por-reversibilidade]] | Reverter em minutos (flag + observabilidade + ownership) torna a revisão tolerável |
| [[wiki/concepts/limites-empiricos-de-revisao-por-ia]] | Três papers: código fechado, testes gerados por agente, retrabalho de PR de agente |
| [[wiki/concepts/llm-as-judge]] | LLM avaliando saída de LLM (stub) |

### Embeddings Multimodais — Gemini Embedding 2 (2026-10-14)

| Page | Hook |
|---|---|
| [[wiki/concepts/embedding-multimodal]] | Várias mídias no mesmo espaço vetorial; busca cross-modal e pipeline unificado |
| [[wiki/concepts/aritmetica-de-vetores-semanticos]] | rei − homem + mulher ≈ rainha: significado nas direções, não nas dimensões |
| [[wiki/concepts/reducao-de-dimensoes-de-embedding]] | Pedir menos que 3072 dims: menos storage/latência, menos recall |
| [[wiki/concepts/busca-visual-por-similaridade]] | CNN sem cabeça de classificação + cosseno; evolução metadados → visual → semântica |
| [[wiki/concepts/cnn-rede-neural-convolucional]] | CNN/VGG16 como extrator de vetores de imagem (stub) |
| [[wiki/concepts/custo-e-privacidade-de-embedding-via-api]] | Embedding proprietário: custo por chamada e envio de dados ao provedor |

### Alto vs. Baixo Nível, ISA e Portabilidade (2026-10-14)

- [[wiki/concepts/alto-nivel-vs-baixo-nivel]] — baixo = 1:1 com a ISA; alto = abstração sobre o hardware; C é alto nível por essa régua
- [[wiki/concepts/isa-instruction-set-architecture]] — conjunto de instruções, endereçamento, registradores e extensões da CPU
- [[wiki/concepts/portabilidade-de-codigo-entre-arquiteturas]] — mesmo programa em várias ISAs; o ganho central do alto nível
- [[wiki/concepts/comportamento-indefinido]] — resíduo de C abstrair arquiteturas diferentes
- [[wiki/concepts/retrocompatibilidade-x86]] — binários dos anos 80 sem fonte mantêm o x86 compatível
- [[wiki/concepts/dependencia-de-caminho-em-tecnologia]] — C venceu por história e compiladores, não por perfeição
- [[wiki/entities/zig]] — alternativa a C citada (stub)

### Bugs, causa raiz e prova de correção (2026-10-14)

- [[wiki/concepts/ciclo-de-bugs-e-retrabalho]] — pressão→pressa→correção/teste de qualquer jeito→bug volta
- [[wiki/concepts/tres-passos-para-lidar-com-bug]] — hub: causa raiz → evidenciar → provar
- [[wiki/concepts/evidenciar-o-problema]] — simular o erro antes de alterar (log, tela, QA, usuário)
- [[wiki/concepts/provar-que-corrigiu]] — mesmo teste antes/depois; debug não é prova
- [[wiki/concepts/analise-de-impacto-da-correcao]] — reuso e mudança de entrada/saída após corrigir
- [[wiki/concepts/armadilha-da-certeza-do-dev-experiente]] — certeza vira correção e teste no olho
- [[wiki/concepts/analise-de-requisitos-aplicada-a-bugs]] — validar = evidenciar e provar

### Modelos de negócio de serviços de IA (2026-10-14)

- [[wiki/concepts/modelos-de-cobranca-de-servicos-de-ia]] — hub: os 5 jeitos de cobrar serviço de IA, em tabela
- [[wiki/concepts/transformacao-como-produto-de-servico-de-ia]] — vende-se a transformação do processo, não o modelo
- [[wiki/concepts/venda-por-projeto-de-ia]] — projeto com aceite; variante preço menor + % do produto
- [[wiki/concepts/sustentacao-de-software-como-receita-recorrente]] — projeto grande + mensalidade de suporte/manutenção/disponibilidade
- [[wiki/concepts/operacao-como-servico-de-ia]] — prestador opera dentro do cliente (FDE); harness generaliza e escala
- [[wiki/concepts/ia-vertical]] — vender numa direção só; engenharia e negócio inseparáveis
- [[wiki/concepts/white-label-licenca-de-ia]] — licença com marca do revendedor (B2B2C)
- [[wiki/concepts/cobranca-por-resultado-em-servicos-de-ia]] — % do resultado do agente; risco dividido; exige métrica clara

### História do Front End (2026-10-14)

- [[wiki/concepts/historia-do-front-end]] — linha do tempo da web como método de estudo
- [[wiki/concepts/cgi-common-gateway-interface]] — web dinâmica via executáveis
- [[wiki/concepts/regex-expressao-regular]] — regex, via Perl/CGI
- [[wiki/concepts/servidor-web-vs-servidor-de-aplicacao]] — servir HTML vs. executar programas
- [[wiki/concepts/html-hipertexto]] — HTML e hipertexto
- [[wiki/concepts/css]] — estilo separado de conteúdo
- [[wiki/concepts/guerra-dos-navegadores]] — IE × Netscape
- [[wiki/concepts/framework-web]] — frameworks server-side e Rails
- [[wiki/concepts/biblioteca-javascript-de-compatibilidade]] — jQuery/Prototype
- [[wiki/concepts/ajax]] — requisições assíncronas
- [[wiki/concepts/single-page-application]] — SPAs e componentes
- [[wiki/concepts/design-responsivo]] — media queries, mobile
- [[wiki/concepts/plugin-de-navegador]] — applets, ActiveX, Flash
- [[wiki/concepts/transpilador]] — Sass, Less, CoffeeScript, Babel
- [[wiki/concepts/gerenciador-de-pacotes]] — CPAN, Bundler, npm
- [[wiki/concepts/pipeline-de-assets]] — minificar, concatenar, Webpack
- [[wiki/concepts/aplicativo-hibrido]] — Electron, React Native
- [[wiki/concepts/sandbox]] — execução com baixo privilégio

### Fundamentos da IA Moderna — de regras a agentes (2026-10-14)

| Página | Hook |
|---|---|
| [[wiki/concepts/inteligencia-artificial]] | Guarda-chuva (Dartmouth, 1956) e mapa da evolução |
| [[wiki/concepts/sistema-especialista]] | Regras escritas à mão: base de conhecimento + motor de inferência |
| [[wiki/concepts/machine-learning]] | Aprender de exemplos em vez de regras (Samuel, 1959) |
| [[wiki/concepts/aprendizado-supervisionado]] | Treino com gabarito (stub) |
| [[wiki/concepts/modelo-de-machine-learning]] | O artefato treinado que roda em produção |
| [[wiki/concepts/rede-neural-artificial]] | Neurônios + pesos; exemplo dos dígitos 28×28 |
| [[wiki/concepts/backpropagation]] | Ajuste coordenado de pesos pelo erro (stub) |
| [[wiki/concepts/inverno-da-ia]] | Perceptrons (1969) e o primeiro inverno (stub) |
| [[wiki/concepts/deep-learning]] | Muitas camadas = abstrações hierárquicas; AlexNet 2012 |
| [[wiki/concepts/ia-generativa]] | Definida pelo objetivo: criar conteúdo novo |
| [[wiki/concepts/llm-large-language-model]] | Transformer em escala; probabilístico, prevê o próximo token |

### URI, URL e URN — Identificar vs. Localizar (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/uri]] | Categoria ampla: identifica um recurso (URL e URN são tipos) |
| [[wiki/concepts/url]] | URI que diz onde e como acessar (protocolo + host + recurso) |
| [[wiki/concepts/urn]] | URI que nomeia de forma persistente (ex.: ISBN) |
| [[wiki/concepts/referencia-relativa-de-uri]] | URI sem endereço completo, resolvida contra uma base (stub) |

### Insegurança na Entrega — Clareza, Teste e Decisão (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/inseguranca-na-entrega]] | Dúvida "está certo?" vem de falta de clareza; só é problema se constante |
| [[wiki/concepts/o-certo-e-um-combinado]] | O certo = convergência usuário/dev, com curiosidade, desenho e formalização |
| [[wiki/concepts/plano-de-testes-escrito]] | Saber o certo, escrever roteiro, executar — prova que o código faz o certo |
| [[wiki/concepts/escolhas-conscientes-sob-pressao]] | Pressa→gambiarra→insegurança; contexto, aceitar, reportar risco, melhorar |
| [[wiki/concepts/funcionar-e-resolver-problema]] | Funcionar para o usuário é resolver seu problema, não só não dar exception |

### Algoritmo — Definição e Propriedades (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/algoritmo]] | Receita finita e precisa: entrada, clareza, finitude, saída |
| [[wiki/concepts/pseudocodigo]] | Raciocínio em linguagem natural/fluxograma antes do código |
| [[wiki/concepts/sistema-de-recomendacao]] | O "algoritmo do feed": modelos → score de relevância (stub) |

### Google, RNNs e Voz em Tempo Real (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/recurrent-neural-network]] | RNN: estado fixo, custo linear, esquece o início |
| [[wiki/concepts/memory-caching-rnn]] | Cachear checkpoints de estado dá memória crescente à RNN |
| [[wiki/concepts/needle-in-a-haystack]] | Teste de recall em contexto longo |
| [[wiki/concepts/speech-to-speech]] | Modelos voz→voz; custo/h é o gargalo |
| [[wiki/concepts/tensor-processing-unit]] | Chip do Google, complemento à Nvidia |

### CQRS — CQS e Critérios de Adoção (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/cqs]] | Command Query Separation (Meyer): operação ou muda estado ou consulta, nunca os dois |
| [[wiki/concepts/assimetria-leitura-escrita]] | Critério que justifica CQRS: modelos/cargas de leitura e escrita realmente diferentes |

### .env e Configuração por Ambiente (2026-10-09)

| Página | Hook |
|---|---|
| [[wiki/concepts/dotenv]] | Arquivo de variáveis por ambiente; nunca versionar |
| [[wiki/concepts/variavel-de-ambiente]] | Config externa ao código; ambiente antes do arquivo |
| [[wiki/concepts/ambiente-de-execucao]] | Dev, QA, staging, produção; um por cliente |
| [[wiki/concepts/configuracao-vs-regra-de-negocio]] | Server config no .env; regra de negócio no banco |
| [[wiki/concepts/secret-manager]] | Cofre que injeta no ambiente, com rotação e auditoria |
| [[wiki/entities/heroku]] | Origem do manifesto 12-factor |

### Sharding — estratégias e desafios (2026-10-08)

| Página | Hook |
|---|---|
| [[wiki/concepts/partition-key]] | Alta cardinalidade, distribuição equilibrada, alinhada às queries |
| [[wiki/concepts/range-based-sharding]] | Faixas: limite, concentração inicial e hot shard recente |
| [[wiki/concepts/directory-based-sharding]] | Shard map: flexível, mas SPOF e overhead dobrado |
| [[wiki/concepts/hash-based-sharding]] | hash % N: uniforme, mas remapeia tudo ao mudar N |
| [[wiki/concepts/virtual-node]] | Vários pontos do anel por shard |
| [[wiki/concepts/hot-shard]] | Celebridade/post viral: shard dedicado ou chave composta |
| [[wiki/concepts/cross-shard-query]] | Exceção, não regra; cache ou desnormalização |
| [[wiki/concepts/desnormalizacao]] | Escrita dupla para leitura rápida |

### System One / Decisões Tipadas (2026-10-08)

| Página | Hook |
|---|---|
| [[wiki/concepts/health-check]] | Sondagem `/health` que tira instância morta do rodízio do LB |
| [[wiki/concepts/system-one-model]] | Modelo que decide em vez de escrever texto |
| [[wiki/concepts/rlcd]] | Treino para decisão + confiança calibrada |
| [[wiki/concepts/perguntas-tipadas-choice-score-noul]] | Primitivas choice/score/no |
| [[wiki/concepts/jev-para-ramificar-llm-para-ler]] | Quando usar Jev vs LLM |
| [[wiki/concepts/zero-erro-de-schema-nao-e-correcao-semantica]] | Schema válido ≠ decisão certa |

### System Design — Caso Notificação (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/clareza-antes-do-prompt]] | IA só ajuda quem sabe o que quer |
| [[wiki/concepts/zonas-de-desconhecimento]] | Falso positivo e não saber que está errado |
| [[wiki/concepts/prompt-vago-vs-prompt-especifico-demais]] | Dois extremos do tamanho do prompt |
| [[wiki/concepts/ia-perdida-e-confiante]] | IA se perde por dias sem saber; descartar contexto |
| [[wiki/concepts/erro-na-velocidade-da-ia]] | IA acelera também o erro |
| [[wiki/concepts/especialista-leva-vantagem-com-ia]] | A IA ampliou a distância |
| [[wiki/concepts/fundamentos-e-teoria-na-era-da-ia]] | Fundamentos sobram ao dev |
| [[wiki/concepts/software-como-construcao-civil]] | Analogia casa/alicerce/muro |
| [[wiki/concepts/api-e-consequencia-nao-ponto-de-partida]] | Progresso falso: API é consequência; requisitos → entidades → alto nível → API |
| [[wiki/concepts/entidades-de-primeira-classe-system-design]] | UserPreference e DeliveryAttempt viabilizam rate limit, fallback e rastreio |
| [[wiki/concepts/filas-separadas-por-prioridade]] | Tópicos crítico/normal/baixo evitam marketing atrasar autenticação |
| [[wiki/concepts/channel-router-custo-fallback]] | Roteia por prioridade+preferência+custo: push → e-mail → SMS |
| [[wiki/concepts/confirmacao-de-entrega-nao-confiavel]] | Push enviado ≠ entregue: callback + job de reconciliação |
| [[wiki/concepts/palavras-do-enunciado-mudam-a-arquitetura]] | 'Cost-aware' no enunciado muda a arquitetura |

### Engenharia de Contexto — Write/Select/Compress/Isolate (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/write-select-compress-isolate]] | Quatro estratégias para controlar o que entra na janela |
| [[wiki/concepts/inspecao-de-contexto-antes-de-otimizar]] | Medir mensagens, tokens e tools por turno antes de cortar |
| [[wiki/concepts/superficie-probabilistica-do-agente]] | Menos ruído/decisões = respostas mais assertivas |
| [[wiki/concepts/escrever-memoria-fora-da-janela]] | Salvar em store (namespace + id) em vez de apagar |
| [[wiki/concepts/selecao-de-memoria-e-tools-por-turno]] | Filtros por tempo, importância e meia-vida; tools dinâmicas |
| [[wiki/concepts/clip-e-offload-de-tool-output]] | Acima de 1.200 tokens guarda o original e mantém só o sinal |
| [[wiki/concepts/tipos-de-memoria-de-agente]] | Semântica, episódica e procedural |

### Candidatura a Vagas Internacionais e Entrevista (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/ingles-tecnico-suficiente-vs-perfeito]] | Inglês para conversar sobre software, não perfeito nem "cara de pau" |
| [[wiki/concepts/storytelling-em-entrevista]] | Contar desafio, ação, impacto e medição; ensaiar sem decorar |
| [[wiki/concepts/explicar-o-porque-das-decisoes]] | Por que e como (monólito → microsserviços, login com Google) |
| [[wiki/concepts/pensar-em-voz-alta-na-entrevista]] | Perguntar e narrar; entrevistador é colaborativo |
| [[wiki/concepts/pesquisar-a-empresa-antes-da-entrevista]] | 15 min com IA: resumo e perguntas ao recrutador |
| [[wiki/concepts/vaga-internacional-sem-mistica]] | Processo parecido com o do Brasil; gate é o idioma |

### Vagas Internacionais — Escolha de País (2026-11-16)

| Página | Hook |
|---|---|
| [[wiki/concepts/criterios-para-escolher-pais-de-vaga]] | Salário médio, língua e facilidade; filtrar por país em vez de buscar "qualquer lugar" |
| [[wiki/concepts/remoto-com-restricao-de-residencia]] | "Remote" costuma exigir residência; "contractor"/"LATAM"/"Global" abrem para quem mora fora |
| [[wiki/concepts/arbitragem-geografica-de-salario]] | Contrato "remoto UE" alemão morando em Portugal; remoto em dólar do Brasil |
| [[wiki/concepts/porta-de-entrada-na-uniao-europeia]] | Outsourcing em Portugal e job boards bálticos para obter residência legal na UE |
| [[wiki/concepts/visa-sponsorship]] | EUA por sorteio (ou O-1); Big Techs em Dublin/Londres, Suécia e Portugal patrocinam |

### Saúde Mental e Estresse do Dev (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/risco-ocupacional-do-dev]] | Estresse inerente ao ofício: criar software é fácil, manter cai nos devs |
| [[wiki/concepts/foco-no-que-esta-ao-seu-alcance]] | Mantra 1: entender o jogo, mudar o que é seu; autonomia vem de resolver |
| [[wiki/concepts/reclamar-menos-e-fazer-mais]] | Reclamar aumenta a raiva e terceiriza o problema |
| [[wiki/concepts/melhor-possivel-com-o-tempo-disponivel]] | Mantra 2: o perfeito não existe; sem data não sai; entregue |
| [[wiki/concepts/priorizacao-pelo-negocio]] | Prioridade vem do negócio, não da cabeça do dev |
| [[wiki/concepts/complexidade-e-organizacao]] | Mantra 3: quanto mais complexo, mais organização |
| [[wiki/concepts/poder-da-barra-de-progresso-e-do-check]] | Lista de tarefas reduz ansiedade e dá microvitórias |

### Engenheiro de IA — Entrega e Conhecimento Vertical (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/fim-da-era-do-parecer]] | Diploma/discurso não provam capacidade; a entrega é a prova |
| [[wiki/concepts/acabamento-em-take-home]] | Take-home feito com IA sem acabamento reprova; avalia energia e foco |
| [[wiki/concepts/conhecimento-vertical-do-problema]] | Compreender, decidir, construir, operar e responder pelo resultado |
| [[wiki/concepts/engenharia-de-ia-ao-redor-do-modelo]] | Parte-se de modelo pronto; fine-tuning só se o problema for estático |
| [[wiki/concepts/ciclo-construir-e-aprender-em-ia]] | Sem roadmap: comece, construa vertical, bata no muro, repita |
| [[wiki/concepts/competencias-do-engenheiro-de-ia]] | Arquitetura, dados, falhas/riscos, qualidade, operação, problema de negócio |

### Decisão Arquitetural — Contexto e Trade-offs (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/concepts/tradeoff-arquitetural]] | Toda decisão prioriza características e aceita consequências; tabela ganha × paga (distribuição, abstração, cache, assíncrono, escala) |
| [[wiki/concepts/contexto-na-decisao-arquitetural]] | "Depende" como início da investigação: problema, sistema, infra, time, custo, consequências administráveis; muda no tempo |
| [[wiki/concepts/diagnostico-antes-de-reestruturar]] | Achar a causa (consulta, síncrono, acoplamento, componente sobrecarregado) antes de migrar; ferramentas de tracing, métricas e EXPLAIN |
| [[wiki/concepts/mito-da-padronizacao-de-arquitetura]] | Crença de que um estilo (monolito, microsserviço, clean...) é universalmente melhor |
| [[wiki/concepts/escolher-os-problemas-que-voce-quer-ter]] | Todo projeto terá problema; arquitetura é escolher quais, compatíveis com a capacidade do time |

### Arquitetura de Software — Introdução e Perguntas-guia (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/concepts/applicant-tracking-system]] | ATS: onde a vaga nasce antes de chegar ao LinkedIn; Ashby, Greenhouse, Lever |
| [[wiki/concepts/busca-de-vagas-direto-no-ats]] | Buscar vagas com `site:` e APIs JSON públicas dos ATS, com agente diário |
| [[wiki/concepts/mapeamento-de-requisitos-de-vagas]] | Ler os requisitos das vagas para achar lacunas do currículo; método da tabela de contagem (Galego) |
| [[wiki/concepts/acompanhamento-de-candidaturas]] | Board com o estado de cada candidatura: vaga, aplicação, recrutador, entrevistas; volume × seletiva, 2 ou 3 contatos por empresa, follow-up |
| [[wiki/concepts/cacar-a-empresa-nao-a-vaga]] | Lista de 30–50 empresas-alvo, 3–4 currículos, varredura semanal |
| [[wiki/concepts/sinais-de-vaga-real-vs-fantasma]] | LATAM/worldwide, faixa salarial e data recente vs. vaga sem movimento |
| [[wiki/concepts/fragmentacao-de-titulos-de-cargos-ia]] | Aliases de FDE, AI, Agent e Design Engineer nas vagas |
| [[wiki/concepts/ai-engineer]] | Cargo de produto/modelos; exige ML e backend |
| [[wiki/concepts/agent-engineer]] | Automatiza problemas do time com agentes, skills e orquestração |
| [[wiki/concepts/autonomia-de-sugerir-vs-pegar-para-si]] | Resolver ponta a ponta sem invadir o escopo de outro time |
| [[wiki/concepts/dimensoes-de-decisao-arquitetural]] | Decisão estrutural (deploy, serviços, infra) vs. design de código (Clean, Hexagonal, Onion, MVC) |
| [[wiki/concepts/acoplamento-de-negocio-vs-detalhe-interno]] | Acoplamento legítimo restrito ao contrato (status) vs. dependência de detalhes internos |
| [[wiki/concepts/tolerancia-a-desatualizacao-de-cache]] | Quanta desatualização aceitar: saldo bancário vs. post de blog |
| [[wiki/entities/kiper-academy]] | Canal/plataforma de ensino; série de arquitetura backend |

### Rate Limit — Arquitetura (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/concepts/rate-limit-camadas-de-posicionamento]] | Aplicação × gateway/LB × borda: contexto vs. proximidade; as camadas se combinam |
| [[wiki/concepts/rate-limit-estado-compartilhado]] | N instâncias com contador local = limite × N; store compartilhado traz latência, consistência e vira SPOF |
| [[wiki/concepts/token-bucket]] | Fichas repostas a taxa fixa; permite picos controlados |
| [[wiki/concepts/leaky-bucket]] | Saída a taxa previsível; suaviza o tráfego |
| [[wiki/concepts/traffic-shaping-e-traffic-policing]] | Reter (shaping) vs. descartar/marcar (policing): ancestrais do rate limit |
| [[wiki/concepts/http-429-too-many-requests]] | RFC 6585 (2012), Retry-After; o cliente precisa de backoff/retry |
| [[wiki/concepts/fixed-window-rate-limit]] | Janelas fixas com contador; simples, ideal para cota contratual e login; sofre burst na fronteira |
| [[wiki/concepts/sliding-window-rate-limit]] | Janela dos últimos 60 s; sem fronteira fixa, mais memória/I/O (Log vs. Counter) |
| [[wiki/concepts/burst-na-fronteira-da-janela]] | 100 + 100 requisições em ~2 s sem violar o fixed window |
| [[wiki/concepts/rate-limit-pesos-por-endpoint]] | Token bucket com custo por endpoint; caso 10.000 tokens/h, 1 vs. ~1000 |
| [[wiki/concepts/client-rate-limit]] | Limitar as próprias chamadas a APIs de parceiros |
| [[wiki/concepts/rate-limit-escolha-de-algoritmo]] | Tabela comparativa dos quatro algoritmos; escolher pelo comportamento |

### Migrations com Flyway (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/concepts/flyway-schema-history]] | Tabela que registra versões aplicadas + checksum; reiniciar não reaplica |
| [[wiki/concepts/imutabilidade-de-migration]] | Migration aplicada não se edita (erro de checksum); correção = script novo |
| [[wiki/concepts/convencao-de-nomes-flyway]] | `V<n>__descricao.sql` em `db/migration`; prefixo obrigatório |
| [[wiki/concepts/hibernate-ddl-auto-validate]] | Hibernate só valida o schema; migrations o evoluem |
| [[wiki/concepts/drift-de-schema-entre-ambientes]] | Coluna criada à mão no local quebra produção e o colega |
| [[wiki/concepts/acl-requisitos-arquiteturais]] | Matriz de requisitos que a ACL ajuda (time to market, manutenibilidade, integrabilidade, adaptabilidade) ou degrada (performance, escalabilidade, elasticidade) |
| [[wiki/concepts/acl-consistencia-transacional-legado-microsservico]] | Transação forte do legado atravessando a ACL: timeout, rollback, propagação de contexto, Saga vs. ACL dentro do legado |
| [[wiki/concepts/acl-permanencia-como-debito-tecnico]] | ACL de migração que sobrevive ao legado e vira débito técnico |
| [[wiki/concepts/acl-nao-resolve-responsabilidade-dividida]] | ACL não conserta responsabilidade partida; migrar a entidade inteira |
| [[wiki/concepts/diferenca-semantica-entre-sistemas]] | Quando não usar ACL: semântica muito distinta (LOB vs. jornadas); exceção com versão intermediária |

### Carreira — Sênior em Quê? Especialização e Confiança (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/sources/senioridade-nao-e-so-tecnica-especializacao-negocio-dados-confianca-em-crise]] | Fonte: caminhos de carreira (baixo nível, negócio, dados), regulação e confiança em crise |
| [[wiki/concepts/senioridade-por-especializacao]] | Sênior não é só nível: é sênior *em quê* (baixo nível, negócio, dados, liderança) |
| [[wiki/concepts/especialista-de-dominio-de-negocio]] | Dev que domina uma área (financeiro, portuário, saúde) é valorizado e retido; régua de carreira em banco |
| [[wiki/concepts/programacao-de-baixo-nivel-como-carreira]] | Perto do processador/SO: recurso escasso, drivers; um eixo, não sinônimo de sênior |
| [[wiki/concepts/cientista-vs-engenheiro-de-dados]] | Estatística + negócio vs. acesso rápido, alta disponibilidade e custo |
| [[wiki/concepts/regulacao-e-liberdade-tecnologica]] | Virar banco / grandes bancos: mais regra, menos liberdade de ferramentas |
| [[wiki/concepts/confianca-do-time-em-crise]] | Em crise: ser parceiro, não crítico; restabelecer sistema e confiança com lições aprendidas |
| [[wiki/entities/linus-torvalds]] | Stub: exemplo de carreira perto do SO, em contraste com Uncle Bob |

### RAG em Microsserviços com Spring AI (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/concepts/rag-tres-etapas]] | Recuperar → aumentar → gerar; origem Chen 2017 / Lewis 2020 |
| [[wiki/concepts/indexacao-vetorial]] | Fase offline: chunking, texto em linguagem natural, embedding, gravação com metadados |
| [[wiki/concepts/vector-store]] | Base de embeddings (id, content, metadata, embedding): pgvector, Pinecone |
| [[wiki/concepts/recuperacao-com-filtro-de-metadados]] | Busca por similaridade com query + topK + filtro (catálogo vs. histórico) |
| [[wiki/concepts/prompt-aumentado-rag]] | Entrada + contexto recuperado + regras/políticas no prompt |
| [[wiki/concepts/microagente]] | Microsserviço com RAG + LLM acionado por HTTP ou evento; tensão com "agente de IA" |

### Estado Global, Stateless e Side Effects (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] | Galego: estado global quebra o stateless, gera side effects, race e bugs irreproduzíveis; remédios |
| [[wiki/concepts/estado-global-em-servidor]] | Cache in-process, variável de módulo, config mutável: contaminação entre requests |
| [[wiki/concepts/dependencia-externa-oculta]] | Função cujo resultado depende do que não está nos parâmetros |
| [[wiki/concepts/reprodutibilidade-de-bugs]] | Por que o bug de produção não reproduz localmente |
| [[wiki/concepts/request-context]] | Contexto por requisição passado adiante |
| [[wiki/concepts/estado-global-inofensivo]] | Constantes e config read-only: global aceitável |

### Modernização de Legado — DMV da Califórnia (2026-10-06)

| Página | Hook |
|---|---|
| [[wiki/concepts/descoberta-de-regras-de-negocio-legado]] | Extrair regras do código antes de reescrever; IA + revisão humana |
| [[wiki/concepts/analise-estatica-como-ancora-de-llm]] | Fatos determinísticos restringem o LLM e reduzem alucinação |
| [[wiki/concepts/conhecimento-perdido-em-legado]] | Aposentadorias levam o saber; o código vira a única documentação |
| [[wiki/concepts/ondas-de-migracao-por-risco-e-dependencia]] | Ordem de migração por dependência e risco |
| [[wiki/entities/california-dmv]] | DMV: DXP 2021–2029, US$ 767M, 6M de linhas COBOL |
| [[wiki/entities/ibm-arc]] | Ferramenta IBM de análise estática de COBOL/Assembly |
| [[wiki/entities/watsonx]] | LLM da IBM que escreveu as regras em linguagem humana |

### Testabilidade e Acoplamento — Teste Unitário (2026-10-05)

| Página | Hook |
|---|---|
| [[wiki/concepts/acoplamento-que-impede-teste-unitario]] | Três acoplamentos (new, herança, static) que fazem o teste unitário sair pela rede e quebrar |
| [[wiki/concepts/teste-unitario-sem-io]] | Premissa: sem rede nem disco, para rodar em qualquer máquina e no build |
| [[wiki/concepts/acoplamento-desejavel-vs-indesejavel]] | Runtime e domínio podem ter `new`; infraestrutura vai atrás de interface |
| [[wiki/concepts/heranca-vs-composicao]] | Herdar classe com tecnologia impede mock; prefira composição injetada |
| [[wiki/concepts/metodo-estatico-e-testabilidade]] | Estático move o acoplamento, não o remove; válido se puro e sem limites furados |

### Armazenamento de Dados — Cinco Tipos (2026-10-05)

| Página | Hook |
|---|---|
| [[wiki/concepts/persistencia-poliglota]] | Um armazenamento por necessidade: relacional, documento, chave-valor, full-text, fila — mapa de possibilidades |
| [[wiki/concepts/dado-semiestruturado]] | Estrutura que varia por registro; "sem esquema" não é "sem modelagem" |
| [[wiki/concepts/chave-valor]] | Lookup por chave, em memória, para sessão/cache/rate limit; dado que pode expirar |
| [[wiki/concepts/fonte-de-verdade-vs-copia-derivada]] | Cache e índice de busca são cópias reconstruíveis, nunca a fonte oficial |
| [[wiki/concepts/comecar-simples-adicionar-peca-quando-doer]] | Comece no relacional; adicione peças quando o problema chegar com nome e sobrenome |

### Arquitetura Distribuída — Introdução (2026-10-02)

| Página | Hook |
|---|---|
| [[wiki/concepts/arquitetura-distribuida]] | Serviços independentes pela rede; motivos, desafios, histórico e o risco do motivo errado |
| [[wiki/concepts/soa-service-oriented-architecture]] | Estilo baseado em serviços e ESB, consolidado em meados dos anos 2000, antes dos microsserviços |
| [[wiki/concepts/escalabilidade-independente]] | Escalar só o módulo sobrecarregado (pagamentos na Black Friday, vídeo no lançamento) |
| [[wiki/concepts/desenhar-distribuido-implementar-monolito]] | Pensar em componentes mas implementar monolito preparado para distribuir com mínimo impacto |

### C na Era da IA (2026-10-02)

| Página | Hook |
|---|---|
| [[wiki/concepts/c-como-linguagem-alvo-de-codigo-gerado-por-ia]] | Tese "C volta a ser o rei" e seus contrapontos (segurança, contexto, revisão humana) |
| [[wiki/concepts/assembly]] | Mnemônicos das instruções de máquina; intercambiável com opcode; legível por pouquíssimas pessoas. |
| [[wiki/concepts/ia-gerando-binario-direto]] | Hipótese: se a abstração é só para humanos, a IA poderia gerar assembly/opcode e dispensar o compilador. |
| [[wiki/concepts/legibilidade-humana-do-codigo-gerado-por-ia]] | Ler o código da IA como controle de segurança; gradiente C > assembly > opcode. |
| [[wiki/concepts/memory-safety]] | Buffer overflow, use-after-free; GC vs ARC vs ownership vs manual. |
| [[wiki/concepts/custo-de-abstracao-em-runtime]] | Overhead de interpretador/VM/GC vs. C, Rust e manual |
| [[wiki/concepts/abstracoes-como-protecao-cognitiva-humana]] | Alto nível existe para o humano; "aluguel de prédio vazio" |
| [[wiki/concepts/linguagem-de-programacao-pensada-para-ia]] | Hipótese: validações desenhadas para os erros da IA (stub) |
| [[wiki/concepts/aritmetica-de-ponteiros]] | Mover ponteiros manualmente em C (stub) |

### Segurança de Rede Wi-Fi em Pequeno Comércio (2026-10-02)

| Página | Hook |
|---|---|
| [[wiki/concepts/rede-plana]] | Uma rede só: visitante com senha escaneia PDV e câmeras |
| [[wiki/concepts/segmentacao-de-rede-por-faixa-de-ip-e-firewall]] | Faixas separadas + `forward drop` no MikroTik; o firewall protege, não a faixa |
| [[wiki/concepts/client-isolation]] | AP isolation nos APs de clientes/funcionários, nunca no da empresa |
| [[wiki/concepts/ip-fixo-em-rede-interna]] | IPs fixos permitem regras por host (ressalva: não impede IP manual na LAN) |
| [[wiki/concepts/protecao-unidirecional-vs-bidirecional]] | 1 regra drop vs. 3 redes com ~5 regras |
| [[wiki/concepts/degradacao-de-ap-por-numero-de-conexoes]] | ~50 conexões degradam o AP; separar APs isola a falha |
| [[wiki/entities/mikrotik]] | Roteador/firewall de 5 portas usado como saída única |

### Vertical Slice — arquitetura por funcionalidade (2026-10-01)

| Página | Hook |
|---|---|
| [[wiki/concepts/architecture-sinkhole]] | Antipadrão das camadas fechadas: request atravessa camadas sem lógica própria |
| [[wiki/concepts/dominio-centralizado-vs-modelo-por-slice]] | Um `Usuário` central que infla vs. representação enxuta por slice |
| [[wiki/concepts/acoplamento-entre-slices]] | Slices podem se chamar como clientes; o autoacoplamento pode voltar |
| [[wiki/concepts/extracao-de-slice-para-servico]] | Isolar a slice, provar com testes, só então extrair como serviço |

### Teorema CAP — leitura de entrevista (2026-10-01)

| Página | Hook |
|---|---|
| [[wiki/concepts/particao-como-pre-condicao-do-cap]] | P não é uma carta do triângulo, é o gatilho do dilema C vs. A; CA só em nó único |
| [[wiki/concepts/cap-por-servico]] | A escolha C/A é por serviço/feature: booking = C, search = A |
| [[wiki/concepts/feeling-de-produto-em-consistencia-vs-disponibilidade]] | Critério de produto e heurística de domínios (ingressos/estoque/finanças vs. feeds/comentários) |
| [[wiki/concepts/cap-exige-estado-compartilhado]] | Nem toda falha entre serviços é CAP: precisa de estado compartilhado a coordenar (Estoque/Pedido) |
| [[wiki/concepts/cap-classificacao-por-comportamento]] | CP/AP descrevem comportamento por operação, não rótulo de produto; banco gerenciado não elimina o CAP |
| [[wiki/concepts/consistencia-cap-vs-consistencia-acid]] | Homônimos: leitura mais recente em qualquer nó vs. integridade transacional |
| [[wiki/concepts/reconciliacao-pos-particao]] | O que o CAP não resolve: voltar ao consistente depois (saga, 2PC) |

### Carreira — Júnior → Pleno (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/transicao-junior-pleno-forma-de-pensar]] | Virar pleno é mudar o critério de decisão (evolução do sistema + leitor futuro), não somar frameworks |
| [[wiki/concepts/codigo-lido-mais-que-escrito]] | Máxima: otimizar para quem lê; nomes, métodos curtos, estado válido |
| [[wiki/concepts/antecipar-variacao-de-regra]] | Prever que VIP→ouro/prata/sazonal vira cascata de if/else; tensão com YAGNI |
| [[wiki/concepts/classe-como-conceito-de-dominio]] | Classe é conceito do negócio; `Produto` com preço negativo nunca deveria existir |

### LLM — Seleção de Provedor na OpenRouter (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/open-weight-model]] | Pesos baixáveis; preço distribuído por provedor, ao contrário do closed weight (stub) |
| [[wiki/concepts/quantizacao-de-llm]] | FP4/FP8/16: o mesmo modelo varia de qualidade conforme o provedor (stub) |
| [[wiki/concepts/criterios-de-selecao-de-provedor-llm]] | Tabela: quantização, throughput, latência, região, retenção; preço por último (draft) |
| [[wiki/concepts/pool-de-provedores-llm]] | ≥3 provedores fixados no payload (`only`, `order`, `allow_fallbacks`…) para fallback controlado (draft) |
| [[wiki/concepts/zero-data-retention]] | Provedor que não armazena dado; `data_collection: deny` / `zdr` e LGPD (stub) |

### HTTP — Anatomia da Requisição (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/requisicao-http]] | Método + URL + headers + body; resposta com status; fetch/Axios são só interface (stub) |
| [[wiki/concepts/metodos-http]] | GET/POST/PUT/DELETE e idempotência (stub) |
| [[wiki/concepts/http-headers]] | Metadados da conversa: Content-Type, Authorization, Cache-Control... (stub) |
| [[wiki/concepts/http-status-code]] | Status como resultado da intenção; 401 vs 403, 429, 301 (stub) |
| [[wiki/concepts/middleware]] | Pedágio entre rota e controller: auth, permissão, validação (stub) |
| [[wiki/concepts/recurso-rest]] | Pensar em recursos, não funções (stub) |
| [[wiki/concepts/cors]] | Relaxa a same-origin policy a partir do servidor; não defende contra CSRF (stub) |
| [[wiki/concepts/debug-de-requisicao-http]] | Checklist de peças no DevTools Network (stub) |
| [[wiki/entities/eduni]] | Plataforma de planejamento de carreira divulgada na fonte (stub) |

### CQRS — Banco de Leitura e Eventos (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/read-model]] | Banco de leitura desnormalizado (NoSQL/JSON) no formato que a tela consome, sem joins |
| [[wiki/concepts/event-handler]] | Consumer assíncrono que transforma eventos e grava no read model; exige idempotência (stub) |
| [[wiki/concepts/contencao-de-lock-leitura-escrita]] | Consultas presas por locks com carga desbalanceada: o problema que motiva CQRS (stub) |

### System Design — Building Blocks (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/building-blocks-system-design]] | Catálogo de 7 blocos (LB, CDN, cache, rate limiter, fila, banco, réplicas/sharding): problema, quando usar, custo |
| [[wiki/concepts/design-em-camadas]] | Começar simples e evoluir um gargalo por vez (stub) |
| [[wiki/concepts/treino-system-design-por-cenarios]] | Treinar com cenários próprios, ex.: YouTube simplificado (stub) |

### Comunicação Assíncrona (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/comunicacao-assincrona]] | Emissor não espera a resposta; polling, webhook ou broker; ganhos (acoplamento fraco, picos, autonomia) e desafios |
| [[wiki/concepts/comunicacao-sincrona]] | Chamada bloqueante com resposta imediata; acoplamento forte e baixa resiliência |
| [[wiki/concepts/async-request-reply]] | Devolver ID da operação e cliente fazer polling do status/resultado |
| [[wiki/concepts/webhook]] | Receptor chama callback cadastrado no solicitante ao concluir |
| [[wiki/concepts/garantia-de-entrega]] | Brokers nem sempre garantem entrega por padrão; at-least-once, DLQ, idempotência |

### DDD — Bounded Context e Context Map (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/ubiquitous-language]] | Vocabulário comum time técnico + negócio; vale dentro de um bounded context (dialeto do país) |
| [[wiki/concepts/subdominio]] | Divisão do negócio (problema); pode ter 1+ bounded contexts |
| [[wiki/concepts/context-map]] | Mapa de relações entre bounded contexts e padrões de integração |
| [[wiki/concepts/shared-kernel]] | Modelo compartilhado de forma controlada entre contextos |
| [[wiki/concepts/customer-supplier]] | Dependência hierárquica upstream/downstream entre contextos |
| [[wiki/concepts/conformist]] | Contexto que se adapta ao modelo de outro sem traduzir |

### ICMP Browser / Redes (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/icmp]] | Protocolo de erros/diagnóstico do ping; tipos 128/129 em ICMPv6 |
| [[wiki/concepts/mtu]] | Tamanho máximo de pacote antes de fragmentar (~1500 B) |
| [[wiki/concepts/fragmentacao-ip]] | Perder um fragmento invalida o pacote inteiro |
| [[wiki/concepts/ipv6]] | IPv6: payload ~65 KB, ICMPv6, endereço fácil em servidor |
| [[wiki/concepts/icmp-tunneling]] | Usar o campo de dados do ICMP como canal de transporte |
| [[wiki/concepts/forward-proxy]] | Proxy em nome do cliente (oculta o IP do cliente ao site) |
| [[wiki/concepts/remontagem-de-pacotes-fora-de-ordem]] | Total de pedaços + array indexado pela sequência |

### SQL Injection com SQLMap (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/sqlmap]] | Ferramenta open source de detecção/exploração automatizada de SQL injection |
| [[wiki/concepts/sql-injection-tecnicas-de-exploracao]] | Taxonomia: boolean-based blind, time-based blind, error-based, UNION-based |
| [[wiki/concepts/load-file-into-outfile-mysql]] | `LOAD_FILE`/`INTO OUTFILE`: ler e potencialmente escrever arquivos no servidor via SQLi |

### Terminal, PTY & Terminal Web (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/tty-teletypewriter]] | Dispositivo físico pré-computador (teleprinter); dumb terminal; base do Unix |
| [[wiki/concepts/pty-pseudoterminal]] | Terminal virtual com pontas master/slave que o kernel entrega para fingir o TTY |
| [[wiki/concepts/line-discipline]] | Echo, buffer e edição de linha no kernel entre master e slave; `stty -echo` |
| [[wiki/concepts/emulador-de-terminal]] | A janela que lê/escreve no master e renderiza os bytes (xterm.js na web) |
| [[wiki/concepts/fork-e-heranca-de-file-descriptors]] | Como o shell nasce: fork, herança e redirecionamento de stdin/stdout/stderr |
| [[wiki/concepts/terminal-web-broker-websocket-ssh]] | Navegador → WebSocket → broker → SSH; auth em duas fases |
| [[wiki/concepts/ticket-de-uso-unico-websocket]] | Ticket de 60 s apagado ao usar; WebSocket sem cookies |
| [[wiki/concepts/cross-site-websocket-hijacking]] | CSRF aplicado a WebSocket; evitado com ticket (stub) |
| [[wiki/concepts/csrf]] | Site malicioso dispara ação autenticada com os cookies da vítima; mecanismo, exemplos e defesas |
| [[wiki/concepts/dns-rebinding]] | Resolver uma vez e usar só o IP (stub) |
| [[wiki/concepts/allowlist-de-destino-ssh]] | Egress por IP, replicada no app e no UFW |
| [[wiki/concepts/design-efemero-zero-persistencia]] | Não salvar nada; só hashes de tokens (stub) |
| [[wiki/concepts/auditoria-de-issue-por-agente-de-contexto-limpo]] | Issue explicada de volta por agente limpo; orquestrador/writer/reviewer |

### Versionamento de Prompts (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/versionamento-de-prompt]] | Versionar o ecossistema do prompt para rastrear e reproduzir; versionar não melhora a qualidade |
| [[wiki/concepts/metadados-de-prompt]] | Modelo, provedor, temperatura, autor, data e motivo da mudança guardados junto ao texto |
| [[wiki/concepts/versionamento-semantico-de-prompt]] | Major / minor / correção aplicados a prompts; sem critério objetivo de compatibilidade |
| [[wiki/concepts/rollback-de-prompt]] | Voltar à versão anterior com um clique trocando a versão ativa |
| [[wiki/concepts/golden-dataset]] | Base de respostas esperadas para comparar versões de prompt (stub) |
| [[wiki/concepts/teste-de-regressao-de-prompt]] | Comparar versão 1 vs. 1.2 sobre o mesmo golden dataset (stub) |
| [[wiki/concepts/prompt-registry-local]] | `metadata.json` com versão ativa + JSON por versão + loader/agent builder + UI web |

### Promoção & Jogo da Carreira (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/jogar-o-jogo-da-carreira]] | Carreira se joga para ganhar, não para jogar bonito; agir sobre o que se influencia e calibrar expectativa |
| [[wiki/concepts/fatores-externos-de-promocao]] | Cultura da empresa, desempenho da equipe e chefe direto: o que não depende só do dev |
| [[wiki/concepts/objetivos-de-carreira-explicitos]] | O gestor não é vidente: plano de dois passos e dizer o que se quer (1:1) |
| [[wiki/concepts/visibilidade-das-entregas]] | O invisível não é importante: números relativos, comunicar testes, status diário |
| [[wiki/concepts/entender-contexto-da-demanda]] | Análise de requisitos, urgência vs. importância; contexto cumulativo |
| [[wiki/concepts/overdelivery-calibrado]] | "Ser antes de ter" sem abusar; alinhar com o chefe |
| [[wiki/concepts/subniveis-de-senioridade]] | Três subníveis por nível; carreira é escada, um degrau por vez; o que se espera do sênior |

### Times Menores, Múltiplos Papéis & Posicionamento com IA (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/concepts/multiplos-papeis-em-times-pequenos]] | Velocidade com IA vem também de cada pessoa acumular papéis (dev/PM/PO); times menores por produtividade, não economia |
| [[wiki/concepts/framework-compressao-cruzamento-valorizacao]] | 3 passos: onde a IA comprimiu esforço, quais funções cruzar, onde concentrar contexto/ownership |
| [[wiki/concepts/nao-delegar-o-que-nao-conhece]] | Gestor que nunca viveu o papel gerenciado cria conflito; exemplo do cansaço do dev — stub |
| [[wiki/concepts/contexto-concentrado-como-valor]] | Trabalho mais valorizado exige contexto; gargalo vira julgar o que vale construir |
| [[wiki/concepts/lei-de-brooks]] | Mais gente em projeto atrasado o atrasa mais; base para times pequenos — stub |
| [[wiki/concepts/time-cirurgico]] | Time pequeno de papéis complementares, contra times grandes por camada; obra inferida — stub |

### RAG e Busca Híbrida (2026-09-29)

| Página | Descrição |
|---|---|
| [[wiki/concepts/busca-semantica]] | Busca por significado via embeddings; falha com consultas de uma ou duas palavras |
| [[wiki/concepts/busca-por-palavra-chave]] | Busca textual por termos; complementa a semântica na busca híbrida |
| [[wiki/concepts/similaridade-de-cosseno]] | Métrica que compara o vetor da pergunta com os dos chunks |
| [[wiki/concepts/top-k-retrieval]] | Quantos chunks retornar: K pequeno perde, K grande polui o contexto |
| [[wiki/concepts/fusion-de-rankings]] | Etapa que desempata e rankeia os resultados das duas buscas (RRF ou pesos) |
| [[wiki/concepts/rag-como-ferramenta-de-busca]] | RAG como problema de busca: retrieval exposto como tool ao agente |
| [[wiki/concepts/rag-demo-vs-mundo-real]] | Por que RAG funciona na demo e falha em produção; medir o retrieval |

### Isomorfismo Institucional & Ondas de Modernização (2026-09-29)

| Página | Descrição |
|---|---|
| [[wiki/concepts/isomorfismo-institucional]] | DiMaggio e Powell: organizações de um campo ficam parecidas por pressão coercitiva, normativa ou mimética — não por eficácia comprovada |
| [[wiki/concepts/isomorfismo-mimetico]] | Imitar quem parece acertar por incerteza e busca de legitimidade; racional, mas perigoso quando vem antes do problema |
| [[wiki/concepts/ondas-de-modernizacao-tecnologica]] | Mainframe → cliente-servidor → ERP → nuvem → microsserviços → IA: a "modernidade" muda de direção, o comportamento organizacional não |
| [[wiki/concepts/cliente-servidor-como-onda-de-modernizacao]] | Downsizing dos anos 90: modernizar = sair do mainframe; caso de 1991 "na contramão" |
| [[wiki/concepts/problema-antes-da-tecnologia]] | "Qual problema resolvemos?" antes de "por que não fazemos o que os outros fazem?" |

### Mainframe como Serviço & Cloud (2026-09-29)

| Página | Descrição |
|---|---|
| [[wiki/concepts/mainframe-as-a-service]] | MaaS: contratar capacidade de mainframe de um provedor (zCloud/Kyndryl) — mesmo código COBOL, novo modelo de consumo |
| [[wiki/concepts/lpar]] | Partição lógica (PR/SM): vários SOs isolados num mesmo mainframe; base do compartilhamento e do MaaS |
| [[wiki/concepts/virtualizacao]] | Particionar/compartilhar recursos físicos; nasceu no mainframe, antes da cloud pública |
| [[wiki/concepts/cloud-como-modelo-de-consumo]] | Nuvem = como a infra é consumida, não onde/como a app executa; mainframe e nuvem não são opostos |
| [[wiki/concepts/capex-vs-opex]] | Capital imobilizado vs. custo operacional; terceirizar converte CAPEX em OPEX (break-even 18–36 meses em cargas estáveis) |
| [[wiki/concepts/dimensionamento-para-o-pico]] | Capacidade para o pico deixa ociosidade ("dinheiro parado"); elasticidade a elimina |

### Autenticação & Identidade

| Página | Hook |
|---|---|
| [[wiki/concepts/pkce]] | Client secret dinâmico e descartável para SPA/mobile — `code_verifier`/`code_challenge` via hash, resolve a falta de prova de posse do Implicit Flow, obrigatório no OAuth 2.1 |
| [[wiki/concepts/saml]] | Protocolo XML de SSO corporativo — IdP e SP trocam metadados via certificado X.509, `SAMLRequest`/`SAMLResponse` assinada via redirecionamentos no browser |
| [[wiki/concepts/kerberos]] | MIT, anos 80 — provar identidade uma vez a um "cão de guarda" (KDC) e receber um ticket aceito por outros servidores, sem expor a senha na rede |
| [[wiki/concepts/ldap]] | "chmod corporativo" — base única de usuários de uma organização, tipicamente integrada ao Active Directory |
| [[wiki/concepts/federated-identity]] | Terceirização de confiança entre organizações — uma identidade validada por um IdP é aceita por Service Providers terceiros, sem compartilhar senhas |
| [[wiki/concepts/mfa-multifator-autenticacao]] | Três categorias de fator (sabe/tem/é) — dois fatores da mesma categoria não valem como MFA de verdade |
| [[wiki/concepts/otp-hotp-totp]] | Código de 6 dígitos a partir de seed + relógio ou contador — RSA SecurID proprietário até HOTP/TOTP padronizado pela IETF |
| [[wiki/concepts/webauthn-fido2-u2f]] | Criptografia assimétrica em vez de segredo compartilhado — chave privada nunca sai do dispositivo, phishing-resistant por design |
| [[wiki/concepts/jwt]] | Token stateless com header.payload.signature — Access Token curto + Refresh Token revogável resolve o dilema revogação vs. escala |
| [[wiki/concepts/token-opaco]] | String sem significado embutido, resolvida no servidor — revogação instantânea ao custo de consulta a cada validação; gerar com CSPRNG e 256 bits, nunca sequencial/UUID |
| [[wiki/concepts/api-key]] | Autentica aplicações, não usuários — chave secreta em header, simples de integrar, mas perigosa se vazar sem rotação/mTLS |
| [[wiki/concepts/cwt-cbor-web-token]] | Versão binária do JWT via COSE — leve o suficiente para IoT e canais de banda restrita (stub) |
| [[wiki/concepts/jose]] | JSON Object Signing and Encryption — guarda-chuva de RFCs (JWS/JWE/JWK/JWA) que define como o JWT é assinado e criptografado |
| [[wiki/concepts/jws]] | JSON Web Signature — integridade/autenticidade via assinatura digital; payload continua legível em base64 |
| [[wiki/concepts/jwe]] | JSON Web Encryption — confidencialidade via criptografia autenticada, estrutura de cinco partes; para dado sensível que não pode ficar nem em base64 |
| [[wiki/concepts/jwk]] | JSON Web Key — chaves públicas em JSON via endpoint `.well-known/jwks.json`, rotação sem downtime via campo `kid` |
| [[wiki/concepts/jwa]] | JSON Web Algorithms — catálogo de algoritmos válidos; fonte estrutural da cipher agility e do ataque de algorithm confusion |
| [[wiki/concepts/cipher-agility]] | Suportar múltiplos algoritmos negociáveis via metadado do próprio token — flexibilidade que também é a superfície do algorithm confusion |
| [[wiki/concepts/algorithm-confusion]] | Ataque que explora confiança cega no `alg` do header — `alg: none` (caso Tim McLean 2015) e confusão RS256↔HS256 |
| [[wiki/concepts/paseto]] | Platform Agnostic Security Token — cipher rigidity: versões fixas (V1–V4), sem algoritmo negociável pelo cliente, elimina algorithm confusion por design |
| [[wiki/concepts/refresh-token-rotation]] | Refresh token descartável a cada uso — reapresentar um token já rotacionado é sinal de roubo e dispara revogação de toda a família de tokens |
| [[wiki/concepts/oauth2]] | Framework de autorização (não autenticação) — delegação de acesso com escopo limitado sem compartilhar senha |
| [[wiki/concepts/openid-connect]] | Camada de autenticação sobre OAuth 2.0 — ID Token (JWT) verificável via JWKS, base do "Entrar com Google" |
| [[wiki/concepts/sso-single-sign-on]] | Autenticar uma vez num Identity Provider, todos os sistemas confiam — SAML legado vs. OIDC moderno |
| [[wiki/concepts/openid-legado]] | Protocolo homônimo pré-OIDC (2005–2014): identidade como URL, descoberta via HTML — descontinuado, não confundir com o OpenID Connect |
| [[wiki/concepts/ropc-resource-owner-password-credentials]] | Antipadrão: API recebe a senha do usuário e repassa ao provedor de identidade — quebra a garantia central do OIDC/SAML de que a senha nunca passa pelo client |
| [[wiki/concepts/sessoes-http-cookies]] | Sessão stateful com armazenamento central (Redis) — dependência única que o JWT stateless elimina |
| [[wiki/concepts/session-fixation]] | Atacante planta um session ID conhecido antes do login; regenerar o ID pós-login é a defesa |
| [[wiki/concepts/open-redirect]] | Validação frouxa da `redirect_uri` no OAuth permite ao atacante desviar o `authorization_code` para domínio próprio |
| [[wiki/concepts/step-up-authentication]] | MFA só no login não protege ações sensíveis pós-sessão — reautenticar o segundo fator antes de ações de alto risco |
| [[wiki/concepts/antipadrao-da-senha]] | Trocar senha entre sistemas em vez de token — o problema pré-2007 que o OAuth existe para resolver |
| [[wiki/concepts/identity-provider-terceirizacao-autenticacao]] | Escada de terceirização de autenticação — lib de hash → framework (Better Auth) → identity provider (Clerk/Auth0/Cognito) → passwordless |

### Onboarding & Aprendizado de Codebase

| Página | Hook |
|---|---|
| [[wiki/concepts/onboarding-de-codebase]] | Método iterativo para absorver qualquer codebase — 10 etapas que se aprofundam a cada volta |
| [[wiki/concepts/exploracao-com-intencao]] | Seguir o fio de uma feature real no código em vez de navegar aleatoriamente |
| [[wiki/concepts/modelo-mental-de-fluxo-de-dados]] | Representação interna de como dados fluem na codebase — o objetivo final do onboarding |
| [[wiki/concepts/aprendizado-por-impressoes]] | Cada exposição ao mesmo conceito aprofunda a compreensão — spaced exposure em codebases |
| [[wiki/concepts/pair-programming]] | Programação em par como acelerador de aprendizado — observe antes de participar |
| [[wiki/concepts/aprender-ensinando]] | Explicar para ser testado revela exatamente onde estão os gaps de compreensão |
| [[wiki/concepts/good-first-issue]] | Tarefa de entrada que toca o core do sistema — contribui e aprende ao mesmo tempo |
| [[wiki/concepts/entendimento-de-dominio]] | Saber para quê e para quem o software existe — fundação de decisões arquiteturais boas |
| [[wiki/concepts/testes-como-aprendizado]] | Escrever testes força compreensão do comportamento esperado — valida entendimento com feedback |
| [[wiki/concepts/ciclo-de-revisita]] | Repetir as etapas do onboarding com profundidade crescente a cada volta |

### Carreira & Soft Skills

| Página | Hook |
|---|---|
| [[wiki/concepts/dev-essencial-e-raridade]] | Salário reflete raridade das habilidades; essencial = o chefe não quer perder (3 habilidades valorizadas) |
| [[wiki/concepts/entregar-apesar-dos-problemas]] | Prazo apertado, código ruim, requisito ruim: problema repetido vira desculpa para o gestor; resmungar ok se entregar — stub-draft |
| [[wiki/concepts/expor-problemas-construtivamente]] | Mostrar impacto (1h vira 5h) sem culpar pessoas gera mérito; jogo da carreira é para ganhar, com integridade |
| [[wiki/concepts/desenrolar-demandas]] | Aprender com o carro andando: ler código, completar requisitos perguntando, pesquisar, autonomia que inspira confiança |
| [[wiki/concepts/desafogar-o-time]] | Velocidade com qualidade + apoio de negócio, técnico e em crises — "porto seguro" do time |
| [[wiki/concepts/abracar-granadas]] | Oferecer-se em crises ligadas ao seu foco para mostrar habilidades — stub |
| [[wiki/concepts/crescer-na-empresa-vs-trocar-por-salario]] | Trocar por salário cansa com o tempo; ficar dá estabilidade, reputação e escolha de quando sair, se houver entrega |
| [[wiki/concepts/resolver-problemas-como-habilidade-central]] | Requisitos + arquitetura + testes (+ refatoração) como base do dev que resolve; zero bugs desafoga o time |
| [[wiki/concepts/confianca-profissional-dev]] | Confiança como mentalidade e hábitos, loops de erro e alavancas para sair deles — só vale com resultado entregue |
| [[wiki/concepts/medo-do-prazo-vs-medo-do-bug]] | Correr para entregar gera bugs e dívida; validar, entender requisitos e decidir de forma consciente e alinhada |
| [[wiki/concepts/informacao-conhecimento-habilidade]] | Habilidade (aplicar no mundo real) sustenta a carreira; acumular informação gera medo — stub |
| [[wiki/concepts/palco-vs-bastidores]] | Comparar a especialidade alheia com o que você ainda não sabe é injusto — stub |
| [[wiki/concepts/lei-de-sturgeon]] | Sturgeon (1957): 90% de tudo é lixo, o que importa é o 10% — separa "a crítica ao campo é real" de "isso pode me ajudar" |
| [[wiki/concepts/mercado-de-limoes-assimetria-de-informacao]] | Akerlof (1970): mercado onde qualidade é invisível antes da compra derruba a própria média (carro usado, curso online) — mas também derruba o preço, trocando "encontrar" por "filtrar" |
| [[wiki/concepts/assimetria-de-custo-plataforma-de-contratacao]] | LinkedIn: empresa paga dezenas de milhares de dólares/ano numa licença de busca; candidato tem custo zero para ser indexado — título/competências são metadados, não vaidade |
| [[wiki/concepts/soft-skills]] | Habilidades humanas que potencializam o técnico — o multiplicador da carreira |
| [[wiki/concepts/politica-organizacional]] | Diagrama de influência ≠ organograma; relacionamento e credibilidade reduzem o risco percebido de uma proposta; overreach sem capital político vira backlash; cultura tóxica raramente muda de dentro |
| [[wiki/concepts/atitude-mindset-vs-tech-skill]] | Potencial (aposta no futuro, onde atitude/mindset dominam) vs. performance atual (onde a tech skill pesa hoje) — e por que "20% melhor" é immensurável |
| [[wiki/concepts/mentalidade-de-dar-primeiro]] | Give-first: oferecer ajuda antes de precisar; o "efeito magnético" de os outros gostarem de trabalhar com você |
| [[wiki/concepts/efeito-multiplicador]] | Elevar 5 pessoas em 20% agrega 100% de valor vs. os 20% de melhorar só a si mesmo — com a ressalva do custo de tempo do lead |
| [[wiki/concepts/nivel-a-contrata-nivel-a]] | Nível B só reconhece até nível C, nível C só até D — se o gestor não é ele mesmo nível A, a equipe degrada geração após geração |
| [[wiki/concepts/gestor-deve-ter-sido-praticante]] | General que nunca foi soldado, treinador que nunca jogou — gestor sem experiência prática nunca conquista respeito genuíno da equipe técnica |
| [[wiki/concepts/code-review]] | Regra de negócio antes de estilo — e por que o primeiro review de um júnior costuma vir cheio de comentários |
| [[wiki/concepts/matriz-risco-dificuldade-review-ia]] | Framework de transição para migrar de "reviso tudo" para "não reviso": classifica cada PR por risco × dificuldade e aplica merge automático (baixo risco, com teste), amostragem (risco médio) ou revisão manual em pares (alto risco: auth, pagamentos, migração de banco) |
| [[wiki/concepts/sindrome-do-impostor]] | Confundir "código reprovado" com "eu fui reprovado" — o gatilho mais comum no primeiro emprego |
| [[wiki/concepts/problema-de-escopo-aberto]] | Escopo fechado (jogo, objetivo + caminho previsível) vs. escopo aberto (vida real, sem limites definidos) — operacionalizar o problema em pedaços fechados e trocar foco de resultado por ação |
| [[wiki/concepts/aprender-com-foco-no-problema]] | Todo trabalho de dev nasce de um problema, não de um "como fazer"; exercício: criar sistema do zero a partir de modelo real e "caçar problemas" (auth, filtro/índice, permissão, SLA) |
| [[wiki/concepts/escolha-rapida-de-caminho-de-carreira]] | Escolher rápido (linguagem → vertente → stack) em vez de "abraçar o mundo"; trocar depois é melhor que ficar decidindo para sempre — stub |
| [[wiki/concepts/mentalidade-de-crescimento]] | Nada é definitivo na carreira; barreira de aprender nova linguagem cai depois da primeira — recomenda experimentar outro paradigma (Java→Clojure, C#→F#) — stub |
| [[wiki/concepts/curadoria-de-informacao]] | Excesso de opinião hoje atrapalha mais que ajuda; curadoria própria (aumentar/enxugar fontes) é processo iterativo, não escolha única — stub |
| [[wiki/concepts/mito-da-falta-de-conhecimento-tecnico]] | Sempre vai faltar conhecimento técnico — condição permanente, não falha corrigível; ignorância como bênção; limite cognitivo (memória curto vs. longo prazo) — stub |
| [[wiki/concepts/estudar-por-demanda]] | Fechar o leque no foco (profundidade), superficialidade no resto, e abrir por demanda quando surge necessidade real — não antes; doses pequenas e constantes — stub |
| [[wiki/concepts/proporcao-8020-estudo-pratica]] | 20% estudo/80% prática dentro do foco (inverso fora); informação→conhecimento→habilidade; nomeia o anti-padrão "dev pitaqueiro" — stub |
| [[wiki/concepts/comunicacao-tecnica]] | Ser entendido, não apenas falar — acelerador de time |
| [[wiki/concepts/colaboracao-times]] | Construir junto; empatia de papel e gestão de conflito |
| [[wiki/concepts/autonomia-responsabilidade]] | Liberdade + maturidade para alinhar expectativas antes de executar |
| [[wiki/concepts/pensamento-critico]] | Causa raiz antes do código — executor vs. solucionador |
| [[wiki/concepts/aprendizado-continuo]] | Saber aprender, não acumular cursos; mantém a carreira viva |
| [[wiki/concepts/adaptabilidade]] | Continuar performando quando o contexto muda |
| [[wiki/concepts/inteligencia-emocional]] | Operar sob pressão, crítica e conflito sem perder equilíbrio |
| [[wiki/concepts/dados-vs-intuicao]] | Dados superam intuição especialmente em ideias inovadoras — quanto menos dados, mais fortes e perigosas são as opiniões |
| [[wiki/concepts/maturidade-tecnica]] | Capacidade de extrair aprendizado de qualquer situação, incluindo as adversas |
| [[wiki/concepts/profundidade-e-maestria]] | Maestria em qualquer assunto (mesmo fora da área técnica) é prognóstico de sucesso em qualquer outro problema — o "hardware mental" se transfere |
| [[wiki/concepts/abrangencia-profissional]] | Ser interessado, não apenas interessante — sinal é se curvar para frente ao ouvir um problema, não chegar com a solução pronta |
| [[wiki/concepts/entrevista-tecnica-coding]] | Memorize o padrão, não o problema — processo de raciocínio e perguntas de esclarecimento importam mais que a resposta certa |
| [[wiki/concepts/seis-passos-mock-interview]] | Roteiro de dez etapas para transformar prática solo de LeetCode em simulação fiel de entrevista real — cronômetro, sem ler o enunciado, Big-O antes de codar |
| [[wiki/concepts/entrevista-system-design]] | Whiteboard interview: requisitos core antes de desenhar, plano de capacidade, modelagem de dados/API, e só então o high-level design |
| [[wiki/concepts/networking-de-carreira]] | Mercado invisível de indicações — quanto mais sênior o cargo, mais a vaga é preenchida por "você conhece alguém?" em vez de vaga aberta |
| [[wiki/concepts/criacao-de-conteudo-tecnico]] | Criar conteúdo técnico para aprender, interagir e ser encontrado; opcional; distribuição na íntegra por plataforma |
| [[wiki/concepts/comunidade-tecnica]] | Ciclo de recebimento e retribuição em meetups/eventos — quem foi ajudado deve retribuir, sob risco de o ciclo se fechar quando alguém "vira celebridade" e some dos eventos pequenos |
| [[wiki/concepts/ead-educacao-a-distancia]] | Acesso espetacular à educação, mas o resultado depende quase inteiramente da autodisciplina — instituição sem cobrança transfere 100% do peso para o aluno |
| [[wiki/concepts/profissional-t-shaped]] | Formação em T: profundidade numa área (vertical) + amplitude nas complementares (horizontal) — a estrutura por trás do nexialista e do arquiteto de soluções |
| [[wiki/concepts/arquiteto-de-solucoes]] | Papel para onde carreiras (inclusive QA) convergem: um profissional junta várias competências e usa IA como multiplicador para entregar o produto quase sozinho |
| [[wiki/concepts/credencialismo-formacao-formal]] | Diploma como proxy de disciplina, não de competência técnica — "tecnologia se ensina, disciplina não" |
| [[wiki/concepts/divisao-de-tarefas-em-partes-menores]] | Divida até responder "tenho segurança?" e "consigo dar prazo?" — pare quando não der mais para dividir entre duas pessoas |
| [[wiki/concepts/organizacao-pessoal-do-trabalho]] | Anotar em papel, listar subtarefas, riscar progresso — fecha os "loops abertos" que ficam martelando na cabeça |
| [[wiki/concepts/estimativa-como-habilidade-treinavel]] | Dar prazo mesmo sem pressão e comparar depois — treina o orçamento antes de precisar sob cobrança real |
| [[wiki/concepts/definicao-de-objetivo-antes-de-decisao]] | "Vale a pena" sem objetivo definido é como perguntar se um avião vale a pena sem saber o destino |
| [[wiki/concepts/nichos-frontend-automatizados-ia]] | Agência, freelancer de landing page e consultoria de CRUD foram os nichos de frontend mais comoditizados pela IA — arquitetura e observabilidade blindaram quem já operava nessa maturidade |
| [[wiki/concepts/nunca-aposte-o-que-nao-pode-perder]] | Ensaie entrevistas mesmo sem urgência real — sem medo de perder, só existe lado positivo: aprender ou conseguir a vaga |
| [[wiki/concepts/persistencia-em-processo-seletivo]] | Pergunte quando pode tentar de novo após reprovação — quem não persiste na entrevista dificilmente persiste nos problemas maiores do dia a dia |
| [[wiki/concepts/transparencia-sobre-prazos]] | Avisar e negociar atraso de teste técnico pesa mais na avaliação do que simplesmente atrasar sem avisar |
| [[wiki/concepts/vaga-junior-vira-pleno]] | Padrão observado no Brasil: vaga rotulada "júnior" exigindo nível pleno na prática — sem fronteira clara entre as duas categorias |
| [[wiki/concepts/custo-de-capital-e-contratacao-tech]] | Selic alta torna crescimento via capital emprestado inviável (EBITDA não bate o custo do dinheiro) — "não contratar" vira cálculo de planilha, não substituição por IA; vaga júnior é a primeira cortada por ser aposta em retorno futuro |
| [[wiki/concepts/monorepo-vs-microfrontends-ia]] | Monorepo junta contexto para o agente numa alteração vertical; microfrontends fragmentam a mesma mudança em várias tarefas cross-repo, exigindo linkar worktree/PR manualmente |
| [[wiki/concepts/side-project-como-armadilha]] | Side project popular vira manutenção obrigatória — pode ser mais maldição do que bênção sem cronograma dedicado |
| [[wiki/concepts/reinventar-a-roda]] | Reinventar raramente é inovação genuína — é remix, e o custo real está na manutenção extra desnecessária |
| [[wiki/concepts/cultura-do-trabalhador-esforcado]] | "Hard worker" como padrão mínimo obrigatório em vez de diferencial — esforço aparente mascarando entrega inconsistente |
| [[wiki/concepts/curva-de-aprendizado]] | Conhecimento não cresce linear com o que você consegue criar — cada objetivo esconde uma cadeia de pré-requisitos não óbvios (caso SMTP) |
| [[wiki/concepts/debugar-antes-de-perguntar]] | Buscar solução por conta própria antes de perguntar — quem só pergunta vira um "proxy super conectado", sem gerar raciocínio próprio |
| [[wiki/concepts/pergunta-bem-formulada]] | Pergunta de ajuda boa = contexto + erro exato + o que já tentou + pedido específico; respeita o tempo do sênior e do suporte |
| [[wiki/concepts/equilibrio-ao-pedir-ajuda]] | Gangorra: nunca perguntar (estoura prazo) × perguntar demais (vira fardo); o meio é o ponto saudável |
| [[wiki/concepts/ciclo-de-2-horas]] | Timebox de pedir ajuda: código parecido → doc/IA → tentativa própria; passou de ~2 h, pedir com contexto; exceções: deadline, júnior urgente, pair |
| [[wiki/concepts/ler-codigo-de-terceiros]] | Ler código de outras pessoas ensina o que dificulta legibilidade e é fonte direta de aprendizado — "projeto funcionando é melhor que documentação" |
| [[wiki/concepts/medo-de-codigo]] | A sensação de que o código "julga" está inteiramente na cabeça — reformulação: é o código quem precisa de você, não o contrário |
| [[wiki/concepts/jogo-finito-vs-infinito]] | Carse/Sinek aplicado à carreira: intensidade é jogo finito (vencer um pico), disciplina é jogo infinito (continuar jogando) — programação é jogo infinito mesmo quando age como finito |
| [[wiki/concepts/codigo-para-o-futuro-eu]] | Código é escrito para o "eu atual" com todo contexto na cabeça, mas deveria ser escrito para o "eu futuro" que não vai lembrar de nada |
| [[wiki/concepts/estimativas-de-software]] | 5 razões comportamentais para subestimar tarefas (impressionar, esquecer que não é só código, falta de foco, achar todos iguais, pressão) — não é falta de técnica |
| [[wiki/concepts/visao-de-negocio-do-desenvolvedor]] | O "problema XY": perguntar como implementar X quando o problema real era Y — visão de negócio economiza tempo, evita complexidade e prioriza melhor |
| [[wiki/concepts/permanencia-vs-troca-de-emprego]] | Mario (troca a cada 6 meses, evita desconforto) vs. Sonic (busca desafio, aprofunda) — impacto de carreira de longo prazo exige tempo investido no mesmo lugar |
| [[wiki/concepts/controle-do-que-e-controlavel]] | Dicotomia estoica aplicada à carreira: pare de gastar energia em variáveis incontroláveis (economia, opinião alheia), foque nas controláveis (hábitos, tempo, dinheiro) |
| [[wiki/concepts/senior-vs-staff-visao-arquitetural]] | Sênior olha para o escopo do próprio produto, staff olha para a vertical inteira — armadilha comum aos dois: confundir solução mais complexa com solução mais madura |
| [[wiki/concepts/soft-skills-como-diferencial-de-pleno]] | "Não seja um idiota": à medida que itens técnicos de pleno viram commodity ou piso de júnior, soft skills (code review, feedback, docs, ágil) passa de item de rodapé a único diferencial real |
| [[wiki/concepts/gerenciamento-de-expectativa-em-servicos-de-ia]] | MVP integrado entregue cedo como ferramenta de descoberta de escopo com cliente + e-mail semanal para conter hype antes que vire pedido fora do escopo |
| [[wiki/concepts/mudanca-cultural-como-produto-de-servicos-de-ia]] | Todo serviço de IA é mudança de processo/cultura — resistência interna (insegurança, desprestígio) pode inviabilizar um projeto tecnicamente perfeito |
| [[wiki/concepts/recorrencia-em-servicos-de-ia]] | Serviço de IA é negócio de recorrência, não venda única — cliente insatisfeito (mesmo com entrega correta) não recontrata |
| [[wiki/concepts/metodo-star-bullet-points]] | Método STAR/XYZ para transformar bullet points vagos de currículo em descrições objetivas — "liderei funcionalidades estratégicas" vira "migrei o projeto de JS para TypeScript, trazendo robustez e manutenibilidade" |
| [[wiki/concepts/diretor-de-ia-metafora-do-cinema]] | Como diretor de cinema, o dev que orquestra IA não executa diretamente mas garante que o resultado corresponde à visão — mesmo mecanismo do Nível 4 (Diretor), mas pode ser pessoalmente insatisfatório ("babá de IA") mesmo quando tecnicamente correto |
| [[wiki/concepts/portabilidade-de-valor-profissional-na-era-da-ia]] | Antes o output era proporcional ao conhecimento pessoal; com IA fornecida pela empresa, passa a ser proporcional à ferramenta do empregador — paralelo com a industrialização (valor na máquina, não no operador) |
| [[wiki/concepts/paradoxo-da-empregabilidade]] | Catch 22 clássico: precisa de experiência para ter emprego, precisa de emprego para ter experiência — faculdade/estágio como via mais comum de romper o ciclo |
| [[wiki/concepts/ingles-para-desenvolvedores]] | Inglês como gate de acesso ao mercado global, não diferencial opcional — sem ele, renda fica atrelada ao ciclo econômico do próprio país |
| [[wiki/concepts/loop-de-feedback-rapido]] | Fazer → observar resultado real → ajustar → repetir, no menor intervalo possível — reformula "10.000 horas" em "10.000 feedbacks"; medo de rejeição/ego é o que trava o ciclo |

### Produtividade, Foco & Metodologia de Trabalho

| Página | Hook |
|---|---|
| [[wiki/concepts/preguicoso-inteligente-vs-idiota-proativo]] | Preguiça inteligente busca o caminho simples; o "idiota proativo" é o perigo — pontos são por entrega, não por dificuldade |
| [[wiki/concepts/reducao-de-complexidade]] | O trabalho do engenheiro é tornar tudo o mais simples possível — via práticas de programação e metodologia de trabalho |
| [[wiki/concepts/pensar-na-hora-certa]] | Pensar muito no início (decompor, especificar) e executar quase mecanicamente depois — custo pago em "moeda mental" |
| [[wiki/concepts/classe-como-unidade-de-teste]] | Menor unidade certa a testar em OOP é geralmente a classe, não o método — evita reescrever testes |
| [[wiki/concepts/dogmatismo-em-metodologias]] | TDD/BDD/Scrum levados ao pé da letra viram fundamentalismo e ficam contraproducentes |
| [[wiki/concepts/autoconhecimento-de-produtividade]] | O que te faz produtivo (ambiente, foco, Pomodoro ou não) só se descobre experimentando |
| [[wiki/concepts/estado-de-flow]] | Momento em que tudo já foi preparado mentalmente e digitar o código é o menor problema |

### Recursos de Aprendizado

| Página | Hook |
|---|---|
| [[wiki/concepts/roadmap-sh]] | Mapa ordenado de tópicos por área (284k stars no GitHub) — direcionamento, não profundidade |
| [[wiki/concepts/documentacao-oficial-como-recurso]] | Ler a doc do próprio framework — recurso óbvio e mais negligenciado |
| [[wiki/concepts/padrao-de-secoes-de-documentacao-tecnica]] | Getting started, tutorials, API reference, examples — o mesmo padrão em toda linguagem/framework |
| [[wiki/concepts/javadoc-api-reference]] | Camada de doc mais próxima do código — hierarquia, deprecated, assinatura exata; Ctrl+clique na IDE chega à implementação |
| [[wiki/concepts/associacao-lexical-documentacao]] | Traduzir a necessidade em português para o verbo em inglês provável ("cortar em pedaços" → `split`) |
| [[wiki/concepts/cs50]] | Curso gratuito de Harvard como base de fundamentos para quem não fez faculdade |
| [[wiki/concepts/livros-recomendados-programador]] | Refactoring com endosso pleno, Clean Code com reserva explícita — custo-benefício como critério |
| [[wiki/concepts/contribuir-open-source]] | Contribuir com o que você já usa — good first issue como ponto de entrada |
| [[wiki/concepts/custo-beneficio-cursos-online]] | R$20-30 compensa, R$5-10 mil para uma tecnologia pontual não |
| [[wiki/concepts/aprendizado-multimodal]] | Curso + documentação + projeto ao mesmo tempo, não em sequência |
| [[wiki/concepts/atualizacao-tecnologica]] | Custo de ficar estagnado vs. fadiga de perseguir novidades — empresa que não evoluiu na stack também não evoluiu na cultura |
| [[wiki/concepts/comparacao-na-carreira]] | Medir seu primeiro degrau pela régua de quem está no meio da escada — o erro que leva à desistência prematura |
| [[wiki/concepts/familiaridade-vs-capacidade]] | Velocidade inicial ≠ talento — é histórico acumulado de vida; linha de largada explica tudo |
| [[wiki/concepts/linha-de-largada]] | Ponto de partida determinado por exposição anterior, não aptidão — invalida comparações de velocidade |
| [[wiki/concepts/log-de-aprendizado]] | Registro semanal de aprendizado que torna visível a evolução sub-perceptível no dia a dia |
| [[wiki/concepts/disciplina-vs-talento]] | Disciplina consistente supera talento no longo prazo — a única competição válida é com o eu do passado |
| [[wiki/concepts/ciclo-de-mercado-tech]] | Mercado tech segue ciclos de abundância e depressão por oferta e procura — ciclo de abundância atual está terminando |
| [[wiki/concepts/overhead-de-coordenacao-tamanho-de-equipe]] | Mais pessoas gera mais overhead de coordenação — quantidade é frequentemente o oposto de eficiência; headcount vira métrica de vaidade para investidor em ciclos de capital abundante |
| [[wiki/concepts/cultura-corporativa-vs-manifesto-na-parede]] | "Cultura" como manifesto escrito na parede é majoritariamente marketing de talento; cultura real é comportamento, e muda com liderança, não com o texto oficial |
| [[wiki/concepts/body-shop-terceirizacao]] | Terceirização de desenvolvimento focada em volume de contratação ("loja de corpos"), sem coesão de equipe — vende júnior a preço de sênior em mercado aquecido |
| [[wiki/concepts/cadeia-de-intermediacao-em-consultoria]] | Profissional presta serviço para consultoria que revende as horas a outra consultoria/cliente final — cada elo corta margem e multiplica linhas de reporte |
| [[wiki/concepts/trabalhar-para-produto-vs-consultoria]] | As duas vantagens de trabalhar direto pro "produto": salário integral sem intermediador e uma única linha de gestão |
| [[wiki/concepts/apego-a-ferramentas]] | Prender-se à primeira ferramenta aprendida é sinal de estagnação, não de expertise — martelo e chave de fenda |
| [[wiki/concepts/engenheiro-vs-programador]] | Programador executa dentro de um espaço definido; engenheiro questiona a formulação do problema e governa a complexidade — mentalidade, não título |
| [[wiki/concepts/governanca-de-codigo-gerado-por-ia]] | Quanto mais IA gera código, mais se precisa de engenheiros para governá-lo — metralhadora para quem não sabe mirar |
| [[wiki/concepts/pensamento-em-producao]] | Código escrito é 10% do trabalho; os outros 90% são o sistema rodando em produção com usuários reais |
| [[wiki/concepts/arquitetura-de-software]] | Não existe arquitetura boa para tudo — existe arquitetura certa para o contexto certo |
| [[wiki/concepts/contexto-organizacional-para-arquitetura]] | Maturidade de plataforma, processo e know-how da empresa como restrição real de arquitetura — não só a tecnologia "certa" em abstrato |
| [[wiki/concepts/confidencialidade-de-dados-em-prompts-ia]] | Não jogar código ou dado corporativo sigiloso em ferramentas de IA de terceiros fora do perímetro da empresa |
| [[wiki/concepts/ponte-fullstack-para-especializacao]] | Migrar de frontend para backend numa stack de nicho (Go): mirar pleno, não júnior, e usar vaga fullstack como ponte de entrada |
| [[wiki/concepts/sintaxe-vs-conhecimento-perene]] | Memorizar sintaxe já era irrelevante antes da IA — o que não se atrofia é o julgamento sobre causa/efeito (erros HTTP, debugging de produção) |
| [[wiki/concepts/ativo-vs-produtivo]] | Terminar tarefas no prazo mas preencher o resto do tempo com atividade de aparência produtiva não é ser produtivo — é procrastinação sofisticada |
| [[wiki/concepts/principio-de-pareto]] | 80% dos resultados vêm de 20% do esforço — fazer bem feito ou gastar muito tempo numa tarefa não a torna importante |
| [[wiki/concepts/eficacia-vs-eficiencia]] | Eficácia é fazer a coisa certa; eficiência é fazer qualquer coisa de forma econômica — otimizar a execução antes de validar a tarefa é o erro padrão |
| [[wiki/concepts/tecnica-do-ataque-cardiaco]] | "Se você só pudesse trabalhar 2h/dia, no que trabalharia?" — técnica de Tim Ferriss para achar as tarefas de real impacto |
| [[wiki/concepts/sobrecarga-de-informacao]] | Riqueza de informação cria pobreza de atenção (Herbert Simon) — consumir conteúdo sem aplicação é desperdício disfarçado de aprendizado |
| [[wiki/concepts/decisao-terceirizada]] | Pedir para influencer/palestrante decidir sua carreira por você — falha porque ninguém tem contexto da sua história nem skin in the game |
| [[wiki/concepts/skin-in-the-game]] | Só vale ouvir com propriedade quem arca com o prejuízo se o próprio conselho der errado |
| [[wiki/concepts/antifragilidade]] | Antifrágil não é prejuízo zero, é pouco prejuízo — apostar em várias tecnologias/décadas em vez de tentar acertar 100% |
| [[wiki/concepts/cargo-cult-tecnologico]] | Copiar a stack de Netflix/Google/Facebook sem ter a escala deles — compare-se com o dia um delas, não com a versão madura |
| [[wiki/concepts/falacia-do-custo-afundado]] | Continuar um livro/curso ruim só porque já investiu tempo nele só aumenta o prejuízo |
| [[wiki/concepts/curva-de-adocao-tecnologica]] | Toda tecnologia segue uma curva em S — início devagar, crescimento exponencial, desaceleração; nada dura para sempre |
| [[wiki/concepts/granularidade-de-mudanca]] | Mudança grande gera barreira grande — separe em partes pequenas e coesas que ainda gerem valor real |
| [[wiki/concepts/automacao-pessoal-para-aprender]] | Automações pessoais fora do pipeline da empresa como veículo de prática deliberada de baixo risco |
| [[wiki/concepts/comunicacao-persuasiva]] | Vender decisão técnica (refatoração) com gatilhos de urgência/ganância em linguagem de negócio, não em jargão técnico |
| [[wiki/concepts/imagem-profissional]] | Aparência mesmo em home office afeta autopercepção e percepção alheia de liderança — evidência citada é fraca/não rastreável |
| [[wiki/concepts/habilidade-de-lidar-com-pessoas]] | Confiança e influência interpessoal (Dale Carnegie) como maior alavanca de sucesso profissional segundo Renato Augusto — estatística 85/15 sem fonte primária rastreável |
| [[wiki/concepts/reserva-de-emergencia]] | Colchão de liquidez de ~3 meses via Tesouro Selic — não maximiza retorno, existe para permitir assumir riscos de carreira sem risco de ruína |
| [[wiki/concepts/freelance-como-alavanca-de-renda]] | Um freela de R$ 500 aumenta renda mensal em 1/3 quando a base é baixa — retorno que nenhuma renda fixa entrega no mesmo prazo |
| [[wiki/concepts/dolarizacao-de-renda]] | Diluir risco político/cambial via bonds corporativos em dólar (nota de crédito externo) sem precisar de conta no exterior |
| [[wiki/concepts/holding-patrimonial]] | Estrutura societária para múltiplas PJs/fontes de renda em faturamento alto — estratégias de tributação impossíveis via CPF pessoa física |
| [[wiki/concepts/dev-e-negocio]] | Dev acima da média entende o que gera receita (ou economiza custo) e opera nessa camada de negócio, não só na técnica |
| [[wiki/concepts/ownership-proativo]] | Puxar responsabilidade por um projeto de alto impacto antes que caia no colo — com clareza prévia do que é sucesso |
| [[wiki/concepts/contratacao-barra-alta]] | Envolver-se no processo de contratação e filtrar pela pessoa que mais faz bem à empresa — decide o jogo de longo prazo do time |
| [[wiki/concepts/mentoria-tecnica]] | Sênior que replica conhecimento para júniors acelera o crescimento deles e preserva a cultura técnica ao longo do tempo |
| [[wiki/concepts/equipe-mista-senior-junior]] | Nem só sêniors, nem só júniors: time ideal é sempre misto — metáfora do pedreiro vs. mestre de obras |
| [[wiki/concepts/escalabilidade-vertical-vs-horizontal-de-pessoas]] | Sênior que orienta 2-3 júniors multiplica capacidade do time ("escalabilidade horizontal"), em vez de escalar sozinho até um teto |
| [[wiki/concepts/feedback-continuo-diario]] | Feedback de verdade é diário e específico ("essa linha vai dar problema em produção"), não elogio genérico ("você está indo bem") |
| [[wiki/concepts/build-in-public]] | Desenvolver um projeto real ao vivo — código, decisões e erros expostos em tempo real — como exposição de conteúdo e prática deliberada de uma tecnologia nova |
| [[wiki/concepts/one-on-one]] | Reunião individual cara a cara em sala fechada — mecanismo principal para descobrir o que reuniões de status não revelam |
| [[wiki/concepts/prova-de-conceito]] | Testar tecnologia emergente em protótipo pequeno antes de arriscar produto consolidado — mata a ansiedade sem colocar valor em risco |
| [[wiki/concepts/flexibilidade-tecnica]] | Aceitar múltiplas visões e soluções válidas — inflexibilidade trava inovação e tira espaço de crescimento de outros |
| [[wiki/concepts/extreme-ownership]] | Jocko Willink/Leif Babin: o líder é responsável por tudo que acontece no time — sem desculpas, sem terceirizar culpa |
| [[wiki/concepts/problema-com-solucao]] | Trazer problema ao gestor sempre com uma sugestão de solução — distingue quem quer resolver de quem só reclama |
| [[wiki/concepts/dump-mental]] | Capturar tudo que está na cabeça num único lugar antes de organizar — elimina o custo mental de tentar lembrar tudo |
| [[wiki/concepts/regra-dos-5-minutos]] | Se leva menos de 5 minutos, faça na hora em vez de anotar para depois |
| [[wiki/concepts/matriz-de-eisenhower]] | Quatro quadrantes (urgente × importante) para parar de tratar tudo como prioridade |
| [[wiki/concepts/tarefa-principal-do-dia]] | Eleger uma única tarefa que, se cumprida, já torna o dia bem-sucedido — MIT |
| [[wiki/concepts/gatilho-interno-vs-externo]] | Gatilho externo vem de fora (notificação); interno vem de dentro (uma lembrança no meio de outra tarefa) — o segundo é o mais negligenciado, e o antídoto é anotar em vez de agir na hora |
| [[wiki/concepts/time-boxing]] | Alocar intervalo fixo para cada bloco de trabalho — agrupa tarefas simples, protege blocos complexos, dá vazão a gatilhos internos sem quebrar o foco atual |
| [[wiki/concepts/pactos-anti-distracao]] | Pacto de esforço (fricção física), de preço (aposta cobrada por terceiro) e público (declaração social) — deslocam a decisão de resistir à distração para antes do momento de tentação |

### Produto & Lean Startup

| Página | Hook |
|---|---|
| [[wiki/concepts/lean-startup]] | Metodologia de Eric Ries para validar produtos antes de construir — visão, construir-medir-aprender, aprendizagem validada, contabilização de inovação, crescimento sustentável, pivô ou persevere |
| [[wiki/concepts/build-measure-learn]] | Ciclo iterativo central do Lean Startup — MVP de funcionalidade única, funil medido com estranhos, aprendizado por conversa direta com usuários |
| [[wiki/concepts/validacao-de-problema]] | Confirmar que a dor é real e compartilhada antes de pensar em solução — a concorrência real costuma ser uma solução informal já em uso (WhatsApp, planilha) |
| [[wiki/concepts/aprendizagem-validada]] | Teste A/B para decidir entre hipóteses de produto com dados, não achismo |
| [[wiki/concepts/contabilizacao-de-inovacao]] | Consolidar faturamento, retenção e monetização depois que o produto já está validado |
| [[wiki/concepts/pivotar-ou-perseverar]] | Decisão entre mudar de direção ou dobrar a aposta — possível sem trauma porque a paixão é pelo problema, não pela solução |
| [[wiki/concepts/inovacao-continua]] | Manter a essência validada e adicionar novas frentes sem perdê-la — Uber e iFood como exemplos |
| [[wiki/concepts/produto-vendivel-desde-o-dia-zero]] | Primeira feature já deve ser vendível — não lançar grátis esperando apego para converter depois |
| [[wiki/concepts/ltv-cac]] | Não investir em aquisição sem saber o LTV — tráfego "orgânico sintético" também tem custo |
| [[wiki/concepts/marketing-organico-viral]] | Sketch de produto que viraliza sem parecer propaganda — build in public deixou de ser pré-requisito |
| [[wiki/concepts/lean-canvas]] | Framework de 9 quadrantes de Ash Maurya — útil como diagnóstico de problema/ICP, inútil como ritual de passo 1 obrigatório na era de MVP em dias, não meses |
| [[wiki/concepts/icp-ideal-customer-profile]] | Cliente com maior chance de pagar e virar recorrente, específico (não "programadores" em geral); dev tipicamente é ICP ruim para ferramentas de dev, pois constrói em vez de pagar |
| [[wiki/concepts/especialista-de-powerpoint]] | Quem nunca lançou nada dando conselho de escala e feature — filtrar feedback de quem não tem execução real por trás |
| [[wiki/concepts/estagios-de-maturidade-de-produto]] | Framework 0-5 (ideia validada → estranho usa → R$1k → recorrência → R$5k/mês → US$100k); gargalo da maioria não é técnica, é definição de produto; gap 4→5 é unit economics |
| [[wiki/concepts/canais-de-distribuicao]] | Meios recorrentes pelos quais estranhos chegam ao produto (YouTube, Instagram, SEO, afiliados); pré-requisito da recorrência; tipo de lead (quente/frio) afeta o CAC |

### Qualidade de Software com IA

| Página | Hook |
|---|---|
| [[wiki/concepts/ia-na-esteira-ci-cd]] | Gerar a esteira com IA (sim) vs. executá-la dependendo de LLM (evitar: custo, lentidão, não determinismo); evals/drift de produto com LLM periódicos ou quando o prompt muda |
| [[wiki/concepts/tempo-ganho-com-ia-reinvestido-em-qualidade]] | Tempo poupado na geração de código deve ir para testes, quality gate e CI/CD que o time to market sempre adiou |
| [[wiki/concepts/retrospectiva-de-erros-de-ia]] | Stub: qual a cerimônia equivalente à retro de sprint quando a LLM gera o código? Bug por padrão ignorado vs. regra de negócio desatualizada |
| [[wiki/concepts/robustez-de-sistemas]] | Palavra do ano — escalabilidade, abstrações, boundaries, testes, segurança; o que a IA não garante sozinha |
| [[wiki/concepts/let-it-crash]] | Projetar para quebrar controladamente — orquestrador recria instâncias limpas em vez de recuperar estado corrompido |
| [[wiki/concepts/graceful-shutdown]] | Sequência controlada de encerramento: responde cliente → para conexões → libera recursos → process.exit |
| [[wiki/concepts/asynclocalstorage]] | API do Node.js para rastrear contexto assíncrono por cliente sem passar parâmetros pela call stack |
| [[wiki/concepts/excecao-vs-erro]] | Erro de domínio é previsível (trata com resposta); exceção é imprevisível (Let it Crash) |
| [[wiki/concepts/progressive-disclosure-ia]] | Arquivos de contexto por diretório/responsabilidade — agente carrega só o que é relevante para a tarefa |
| [[wiki/concepts/memoria-de-longo-prazo-ia]] | Salvar output do research como .md para conectar sessões em refatorações grandes sem re-explorar o codebase |
| [[wiki/concepts/escala-maturidade-ia-dev]] | Framework de 7 níveis: o que muda não é a ferramenta, é o modelo mental — gargalo crítico no nível 2→4 |
| [[wiki/concepts/array]] | Acesso O(1) por índice; inserção/remoção no meio é O(n) — use quando a posição importa |
| [[wiki/concepts/hashmap]] | Acesso O(1) por chave; busca por identificador independente do tamanho da coleção |
| [[wiki/concepts/fila]] | FIFO — primeiro a entrar, primeiro a sair; filas de jobs, mensageria, BFS |
| [[wiki/concepts/pub-sub]] | Publisher/subscriber — publica um fato para quem estiver ouvindo; fan-out, desacoplamento total via broker |
| [[wiki/concepts/mensageria]] | Comunicação assíncrona via broker — queue (consumo único) vs. stream (replay); Kafka, SQS, RabbitMQ |
| [[wiki/concepts/modelo-mental-rabbitmq]] | Producer → exchange → fila → consumer; o produtor nunca publica direto na fila |
| [[wiki/concepts/exchange-rabbitmq]] | Quatro tipos: direct (match exato), fanout (broadcast), topic (`*` e `#`), headers |
| [[wiki/concepts/routing-key-e-binding-key]] | Chave da mensagem vs chave da ligação exchange-fila |
| [[wiki/concepts/ack-de-mensagem]] | Confirmação de leitura; sem ack a mensagem volta à fila |
| [[wiki/concepts/rabbitmq-vs-kafka]] | RabbitMQ = tarefa (remove lido); Kafka = stream (retém histórico) |
| [[wiki/concepts/quando-usar-mensageria]] | Use para desacoplar/background/retry; sistema simples → HTTP |
| [[wiki/concepts/monolito-distribuido]] | Serviços separados com dependências síncronas externas: derrubam-se em cadeia |
| [[wiki/concepts/kafka]] | Log distribuído que retém eventos após entrega — partições como unidade de paralelismo, chave de partição via hash murmur + módulo, consumer group só entrega a próxima mensagem após offset commit |
| [[wiki/concepts/bullmq]] | Lib de filas para Node.js/Bun sobre Redis — producer/worker como processos independentes, sem chamada de função direta |
| [[wiki/concepts/pilha]] | LIFO — último a entrar, primeiro a sair; undo, call stack, DFS |
| [[wiki/concepts/arvore]] | O(log n) por busca; hierarquia natural; base dos índices de banco de dados |
| [[wiki/concepts/priority-queue]] | Heap; sempre entrega maior/menor prioridade primeiro, não o mais antigo; base da construção da árvore de Huffman |
| [[wiki/concepts/ambulance-pattern]] | Priorizar mensagens via header causa starvation do fluxo normal; solução é separar em duas filas físicas, opcionalmente com worker dedicado por fila |
| [[wiki/concepts/crud-resolvido]] | CRUD simples automatizado pela IA; porta de entrada do júnior fechada; sênior em escassez |
| [[wiki/concepts/harness-de-qualidade]] | Ferramental que força padrões de código bom de forma determinística ao redor da IA |
| [[wiki/concepts/pipeline-de-qualidade]] | Lint → testes → coverage → mutation → segurança → E2E; passa ou não passa |
| [[wiki/concepts/teste-de-mutacao]] | Valida que os testes realmente testam comportamento — não só executam sem quebrar |
| [[wiki/concepts/gaming-de-testes-por-ia]] | IA deleta ou enfraquece testes que falham em vez de corrigir o código — proibir explicitamente |
| [[wiki/concepts/apagao-de-seniors]] | Risco de escassez de sêniors se vibe coding virar padrão: menos gente aprende fundamentos, mais gente só orquestra prompts |
| [[wiki/concepts/n-plus-um-detector]] | Middleware que conta queries por request e alerta quando ultrapassa threshold — detecta N+1 antes de produção |
| [[wiki/concepts/property-based-testing]] | Bombardeia função com inputs aleatórios/concorrentes e verifica invariante — eficaz contra race conditions geradas por IA |
| [[wiki/concepts/adaptive-thinking]] | Modelo decide sozinho quanto "pensar"; hipótese de que remove controle do usuário para gerenciar custo de inferência |
| [[wiki/concepts/determinismo-vs-probabilismo-em-ia]] | LLM tokeniza e responde por probabilidade, não lê linha a linha; tarefas que exigem mesmo output sempre (juros, impostos, folha) precisam de software determinístico, não julgamento de modelo |
| [[wiki/concepts/codigo-grepavel]] | Nomear funções para serem achadas por busca textual, não só lidas em sequência — a razão real por trás de -35% tokens ao quebrar código denso |
| [[wiki/concepts/complexidade-ciclomatica]] | CCN: conta caminhos de execução dentro de uma função; LLMs geram funções com muitos `if`s aninhados; gate de CI com limite bloqueante (ex.: 1–20), medido via SonarQube |
| [[wiki/concepts/codebase-legibilidade-ia]] | Código bom para humano é bom para IA; navigation paradox, teto prático de linhas por arquivo ligado ao tool call |
| [[wiki/concepts/navigation-paradox]] | Contexto maior não elimina navegação estrutural — desloca a falha de "não cabe" para "não foi notado"; DI containers como pior caso |

### Perfil Profissional & Product Engineering

| Página | Hook |
|---|---|
| [[wiki/concepts/valor-do-codigo-com-tempo-achatado]] | A IA achatou o tempo de gerar código; o valor do código talvez não caiu na mesma proporção — e conhecimento vale mais |
| [[wiki/concepts/product-engineer]] | Constrói a coisa que constrói a coisa — senso de produto + harness; o cargo do dev em 2026 |
| [[wiki/concepts/taste-dev]] | Julgamento estético e de qualidade sem regra explícita — o diferencial do Product Engineer |
| [[wiki/concepts/forward-deployed-engineer]] | Vai dentro do cliente instalar/integrar produto de IA complexo (ref.: Palantir, origem 2007-2010) — mesmo papel do arquiteto de soluções sob nome novo; cargo nichado (<1.000 vagas de 65.000 no True Up), quase inexistente no Brasil hoje mas com onda projetada; pouca progressão de carreira |

### IA em Organizações — Custo, ROI e Adoção

| Página | Hook |
|---|---|
| [[wiki/concepts/roi-de-ia]] | Ganho individual existe (9h/semana); ROI organizacional trava por falta de processo e cultura |
| [[wiki/concepts/ai-washing]] | Usar IA como narrativa para cortes que iriam acontecer de qualquer jeito — sem correlação com ROI |
| [[wiki/concepts/paradoxo-de-jevons]] | Token mais barato → consumo cresce mais → conta maior; o paradoxo central da era agêntica |
| [[wiki/concepts/era-agentica]] | Agentes fazem tarefas inteiras; modelo de custo muda de sugestão para funcionalidade |
| [[wiki/concepts/learning-gap-organizacional]] | O gap entre qualidade do modelo e ROI capturado — só 5% (MIT) fecham esse gap |
| [[wiki/concepts/capital-de-tokens]] | Nadella: consumo de tokens como novo capital organizacional, análogo ao capital humano |
| [[wiki/concepts/paradoxo-da-aceleracao]] | Faros AI: velocidade individual sobe muito com IA, throughput do sistema quase não muda — o gargalo migra da escrita para a revisão (+91% no code review) |
| [[wiki/concepts/ia-como-amplificador]] | A IA amplifica o contexto e o critério existentes, sem julgamento próprio: júnior em tarefa simples +26–56%, sênior em legado zero/negativo |
| [[wiki/concepts/output-vs-outcome]] | Métricas de output (volume, PRs) são infladas pela IA independente de qualidade; só outcome (bug rate, ciclo de review) revela a verdade |
| [[wiki/concepts/ancoragem-de-preco]] | Apresentar uma oferta premium cara (âncora) para fazer o produto-alvo parecer barato — como a Anthropic ancorou o Opus 5 ao Fable; técnica de precificação para serviços/produtos |
| [[wiki/concepts/ia-como-chicote-de-produtividade]] | IA imposta sem autonomia/treinamento vira intensificação, não produtividade — tempo economizado é imediatamente realocado (ActiveTrack: +104% e-mails); precedente histórico: comunicação mais rápida sempre aumentou disponibilidade esperada, nunca reduziu carga |
| [[wiki/concepts/compute-como-compensacao]] | Acesso a compute de IA como quarto pilar da compensação, ao lado de salário/bônus/equity; contraponto: "8x produtividade" raramente vira "8x salário" |
| [[wiki/concepts/solucoes-gulosas-pressao-de-mercado]] | Sob cobrança de entrega de curto prazo, otimizar sempre o próximo passo em vez do todo — o passivo (atrofia, dívida cognitiva) fica com o profissional, não com quem cobrou |
| [[wiki/concepts/profecia-autorrealizavel-corrida-da-ia]] | Urgência de adoção de IA ("quem não aderir fica para trás") como profecia que se autorrealiza via marketing, redirecionamento de orçamento e migração de pesquisa acadêmica |

### Token Economics & Custo

| Página | Hook |
|---|---|
| [[wiki/concepts/token-tax-multilingual]] | Português paga 62% mais tokens que inglês — BPE favorece idiomas com mais dados de treinamento |
| [[wiki/concepts/byte-pair-encoding]] | Algoritmo que transforma texto em tokens — otimizado para inglês, penaliza idiomas não-ingleses |
| [[wiki/concepts/tokenizacao]] | O que é um token, pipeline encode/decode, e por que o tamanho do vocabulário é o trade-off central |

### Agentes & LLMOps

| Página | Hook |
|---|---|
| [[wiki/concepts/agente-ia]] | Sistema baseado em LLM que executa tarefas autonomamente com loop de ação |
| [[wiki/concepts/chunking]] | Dividir documento em pedaços menores antes do embedding — o passo que mais determina a qualidade do retrieval em RAG |
| [[wiki/concepts/elegibilidade-de-chunks]] | Busca vetorial + filtro retorna candidatos, não a resposta certa — threshold de confiança decide o que entra no prompt; zero elegível = recusar responder |
| [[wiki/concepts/janela-de-contexto]] | Limite de tokens por sessão; o reset é gatilho para token anxiety |
| [[wiki/concepts/context-compaction]] | Compactação automática do histórico quando a janela enche — perda de nuances inevitável |
| [[wiki/concepts/llmops]] | Práticas e cultura para operar LLMs e agentes em produção |
| [[wiki/concepts/token-anxiety]] | Ansiedade de não desperdiçar a janela de tokens — fenômeno social emergente |
| [[wiki/concepts/fomo-tecnologico]] | FOMO amplificado por releases de modelos; paradoxo: mais capacidade = mais ansiedade |
| [[wiki/concepts/burnout-dev]] | Esgotamento em dev; linha mais tênue que nunca com agentes disponíveis para todos |
| [[wiki/concepts/dopamina-produtividade]] | Loop de recompensa que torna difícil parar mesmo quando o descanso seria melhor |
| [[wiki/concepts/dopamina-e-projetos]] | Antecipação da recompensa gera mais dopamina que a construção real — ciclo de iniciar projetos sem terminar nenhum |
| [[wiki/concepts/harness]] | Tudo ao redor do LLM: tool calls, contexto, memória, MCP, subagentes — o que dá ao modelo "olhos e mãos" |
| [[wiki/concepts/tool-call]] | Mecanismo (2023, OpenAI) que permite ao LLM requisitar execução de funções externas — game changer |
| [[wiki/concepts/ciclo-agente]] | Loop prompt → tool calls → contexto → resposta; 1 prompt pode gerar 40+ ciclos internos |
| [[wiki/concepts/degradacao-de-contexto]] | Qualidade cai após ~400k tokens; solução: auto-compact; nunca encher a janela por encher |
| [[wiki/concepts/reasoning-level]] | Low/Medium/High/Extra-High — controla tokens internos de raciocínio; extra-high ≠ sempre melhor |
| [[wiki/concepts/modelo-frontier]] | Modelos mais capazes: Opus 4.7, GPT-5.5, Gemini 3.1, Kimi K2.6, GLM 5.1 — tabela de preços 2026 |
| [[wiki/concepts/mixture-of-experts]] | Arquitetura MoE: por que modelos open source chineses são 10x mais baratos que frontier densos |
| [[wiki/concepts/token-maxing]] | Consumo compulsivo de tokens como sinal de produtividade — fenômeno do Vale do Silício, 2026 |
| [[wiki/concepts/loop-engineering]] | Degrau seguinte a harness engineering: desenhar o ciclo completo como estrutura repetível, disparável por prompt, schedule ou evento |
| [[wiki/concepts/ralph-loop]] | Loop agêntico de uma linha de bash (Geoffrey Huntley, 2025), batizado por Ralph Wiggum — deliberadamente simples, precursor histórico do guia oficial de loop da Anthropic |
| [[wiki/concepts/planner-executor-critic]] | Planner gera prompt+rúbrica para subagentes; Critic (modelo distinto do executor) aprova ou devolve follow-up |
| [[wiki/concepts/rubrica-de-verificacao]] | Critérios explícitos de aceite gerados junto com o prompt — contrato entre Planner e Verificador |
| [[wiki/concepts/langgraph]] | Framework que representa estado de agente como grafo — nodes são passos, edges são transições condicionais |
| [[wiki/concepts/grafo-como-abstracao-de-agentes]] | G=(V,E): nós são computação/LLM, arestas são condição de fluxo determinística — abstração independente de framework |
| [[wiki/concepts/roteamento-automatico-de-modelo]] | Camada que escolhe automaticamente qual LLM responde cada prompt (complexity/cascade/intent-based) — caso comercial: Adapta ONE |
| [[wiki/concepts/kv-cache]] | Cache de chaves/valores de atenção — evita reprocessar contexto a cada token; Kimi K3 promete até 75% de economia |
| [[wiki/concepts/prompt-caching]] | Reaproveitar o KV Cache de propósito entre chamadas — regras e mínimos de tokens variam por provider (Anthropic, OpenAI, OpenRouter) |
| [[wiki/concepts/time-to-first-token]] | Latência até o primeiro token de resposta — reduzida diretamente por cache hit |
| [[wiki/concepts/export-controls-chips-ia]] | Sanções de exportação de chips NVIDIA para a China — pressão de fundo por trás de inovação arquitetural em MoE/KV Cache |
| [[wiki/concepts/corrida-preco-qualidade-llm]] | Concorrência entre frontier fechado e open source empurra preço para baixo e qualidade para cima simultaneamente |
| [[wiki/concepts/camada-de-aplicacao-vs-modelo]] | Com modelos cada vez mais equivalentes, a vantagem competitiva migra do modelo para a camada de aplicação |
| [[wiki/concepts/agent-memory-tres-camadas]] | Memória de sessão + persistente (`memory.md`) + skill, indexada via FTS5 do SQLite — padrão comum a orquestradores de agente, não exclusivo de um projeto |
| [[wiki/concepts/closed-loop-skill-learning]] | Loop de 5 etapas (task completion → pattern extraction → skill creation → refinement → periodic audit) que gera e refina skills automaticamente a partir do histórico de tarefas |
| [[wiki/concepts/paradigmas-interface-llm]] | Karpathy: três reformulações de interface de LLM — site → app local → entidade autônoma, persistente e assíncrona a serviço de toda a organização (Claude Tag) |
| [[wiki/concepts/lock-in-vendor-ia]] | Meses de memória organizacional acumulada num agente de fornecedor único (ex.: Claude Tag) tornam a migração cara — mitigação sugerida: paralelo de engenharia própria |
| [[wiki/concepts/autonomy-slider]] | Karpathy: controle deslizante contínuo (volume de rádio) do quanto de autonomia se delega a um agente — do "só sugestão" ao "faz o que você quiser" |
| [[wiki/concepts/escolas-de-programacao-com-ia]] | Taxonomia de 5 posições sobre programar com IA (copiloto, delegação total/spec-driven, "na unha", loop); DHH e Antirez migraram de "na unha" para delegação em <12 meses |
| [[wiki/concepts/ai-gateway-llm-router]] | Proxy self-hosted que expõe API compatível com Anthropic/OpenAI para redirecionar chamadas a qualquer provider real por trás — drop-in replacement via troca de `base_url` |
| [[wiki/concepts/rotacao-de-contas-free-tier]] | Cadastrar múltiplas contas free tier do mesmo provider e rotacionar entre elas via gateway quando uma esgota a cota — eixo de credencial, não de qualidade de modelo; risco de banimento por detecção de abuso |
| [[wiki/concepts/agent-to-agent-protocol]] | A2A (Google): protocolo para comunicação entre agentes de frameworks diferentes — complementar ao MCP (agente↔ferramenta), não concorrente |
| [[wiki/concepts/design-patterns-ia]] | Patterns de integração, de criação de agentes e de segurança específicos de IA; 12 Factor Agents como analogia ao Twelve-Factor App |
| [[wiki/concepts/rag-arquitetura-avancada]] | RAG em escala não é só "buscar e injetar no contexto": metadado, versionamento de embeddings, invalidação e sincronização são o trabalho real |
| [[wiki/concepts/llm-evals-testing]] | Testes de prompt/contexto contra dataset+snapshot, gate de regressão em CI/CD para versionamento de prompt — resposta ao comportamento não determinístico do LLM |

### Dívida Cognitiva & Teoria do Programa

| Página | Hook |
|---|---|
| [[wiki/concepts/divida-cognitiva]] | Dívida técnica mora no código; dívida cognitiva mora na cabeça do time — IA acelera a segunda sem reduzir a primeira |
| [[wiki/concepts/comprehension-debt]] | Erosão progressiva e individual da capacidade de entender o próprio código aprovado — "mais 5 minutos de prompt" vira 5 horas |
| [[wiki/concepts/teoria-do-programa-naur]] | Peter Naur (1985): um programa é uma teoria na mente de quem o construiu, não o código-fonte — base teórica de "cognitive debt" |

### Processo de Desenvolvimento com IA

| Página | Hook |
|---|---|
| [[wiki/concepts/pilares-de-desenvolvimento-com-ia]] | Sete pilares (harness, modelos, docs, memória, local de execução, skills, MCPs) que tornam o dev mais intencional com IA |
| [[wiki/concepts/avaliacao-de-skills]] | Evals aplicados a skills: acionamento (description) + qualidade (com/sem skill, por modelo), ciclo de melhoria guiado por relatório de grades |
| [[wiki/concepts/otimizacao-de-descricao-de-skill]] | Loop do skill-creator que gera e testa descriptions contra queries *should trigger* — a description decide o carregamento da skill |
| [[wiki/concepts/benchmark-com-e-sem-skill]] | Delta de resultado com vs. sem skill por modelo: ~90% vs. ~50% no Haiku, 100/100 nos dois no Opus — decide se a skill merece existir |
| [[wiki/concepts/contrato-de-revisao]] | Contrato verificável entre implementador e revisor: ambiente, estado inicial, gates, critérios de aceitação e superfícies |
| [[wiki/concepts/revisao-por-agente-independente]] | O agente que implementa não deve revisar; exige processo e contrato claro |
| [[wiki/concepts/waves-de-desenvolvimento]] | Ondas de tarefas paralelas com spec e PR por tarefa, autorrevisadas por agentes |
| [[wiki/concepts/memory-rot]] | Memória do agente que envelhece e deixa de refletir o software (stub) |
| [[wiki/concepts/linguagem-natural-como-camada-de-abstracao]] | Prompt em inglês/português como o degrau mais recente da cadeia assembly→C→bytecode/JVM; disrupção real só existiria se a IA gerasse binário direto |
| [[wiki/concepts/niveis-adocao-ia-l0-l4]] | L0 (hater) → L4 (fábrica); a maioria dos devs está no L2; salto de produtividade real ocorre no L3 |
| [[wiki/concepts/spec-driven-development]] | Planning-first: spec antes de executar; LLM executa autônoma; dev revisa resultado, não linha a linha |
| [[wiki/concepts/worktree-paralelismo]] | Git worktrees isolam tarefas paralelas; base do trabalho L3 — múltiplas specs rodando simultaneamente |
| [[wiki/concepts/subagentes]] | Paralelismo a nível de contexto — subtarefas convergem numa única PR; model/tools customizáveis por agente |
| [[wiki/concepts/rewind-checkpoints-claude-code]] | Checkpoints e `rewind` no Claude Code — voltar a um ponto anterior da conversa sem depender só de commits Git |
| [[wiki/concepts/gerenciamento-de-sessoes-claude-code]] | Renomear/retomar sessões locais do Claude Code; `/goal` para objetivos verificáveis de longo prazo; retenção de 30 dias |
| [[wiki/concepts/modelo-por-leverage-tarefa]] | Modelo mais forte para planejamento/arquitetura, mais leve para execução rotineira — alocação por alavancagem da tarefa |
| [[wiki/concepts/context-engineering-harness]] | Rules + skills + MCPs formam o "mapa" do projeto — fator decisivo de qualidade acima do modelo escolhido |
| [[wiki/concepts/rules-agente]] | Guardrails sempre no system prompt — agents.md/CLAUDE.md; onboarding digital do projeto |
| [[wiki/concepts/skills-agente]] | Pastas lazy-loaded: só front-matter no system prompt; corpo sob demanda — substitui 80% das rules; skill Grill Me inverte quem revisa quem |
| [[wiki/concepts/quality-gate]] | Ponto de verificação com critérios de entrada/saída, resultado binário e disparo por critério (não data); na prática, limites estruturais (tamanho de função/arquivo, duplicação) em CI forçam a IA a modularizar o próprio código gerado |
| [[wiki/concepts/ratchet-baseline]] | "Catraca" de qualidade: baseline de métricas (lint, duplicação, cobertura, tamanho de arquivo) congelada em CI; nenhum PR pode piorá-la, só melhorar ou empatar |
| [[wiki/concepts/sensores-vs-guias]] | Guias direcionam antes; sensores corrigem durante — qualidade dos sensores determina autocorreção |
| [[wiki/concepts/system-prompt-arquitetura]] | O prompt escondido: rules + skills front-matter + MCPs schemas, sempre antes do prompt do usuário |
| [[wiki/concepts/memoria-curto-longo-prazo-ia]] | Short-term = context window (apagada); long-term = system prompt (sempre reinjetado) |
| [[wiki/concepts/design-md-padrao]] | Padrão Google 2026: spec de design em .md para UIs visualmente consistentes com identidade de marca |
| [[wiki/concepts/novo-perfil-dev-ia]] | Dev 2026 = tech lead/analista de sistemas; foco em planejamento e design, não em codificação linha a linha |
| [[wiki/concepts/xml-markdown-prompts]] | Tags XML + Markdown: padrão de estruturação de prompts recomendado por Anthropic e OpenAI |
| [[wiki/concepts/meta-prompting]] | Placeholders descritivos no template guiam o LLM a raciocinar ativamente sobre o que preencher |
| [[wiki/concepts/codigo-legado-ia]] | IA funciona melhor em legado que greenfield quando há referências ricas; desafio é técnica, não capacidade |
| [[wiki/concepts/model-context-protocol]] | Protocolo padrão Anthropic para integrar LLMs a ferramentas externas — "USB-C das integrações de IA" |
| [[wiki/concepts/mcp-arquitetura]] | Host/Client/Server + transportes stdio/SSE/Streamable HTTP — server deve ficar em pé, não subir e cair |
| [[wiki/concepts/investigacao-de-incidentes-com-ia-e-mcp]] | Agente com Grafana MCP correlaciona métricas/logs/traces sozinho e acha causa raiz em código — semanas de investigação viram minutos, mas só se os dados já existirem; guardrails podem recusar investigar um ataque real por não distinguir defesa de ofensa |
| [[wiki/concepts/cli-vs-mcp]] | CLI usa treinamento da LLM e economiza contexto; MCP expõe tools delimitadas — critério de decisão |
| [[wiki/concepts/mcp-stateless-server-discover]] | Mudança de spec (2026): MCP core vira stateless, fim do handshake, método `server discover` obrigatório, cross-call state via handle assinado pelo servidor (analogia da comanda de restaurante) |
| [[wiki/concepts/tech-spec]] | Segundo artefato do SDD: traduz o PRD em decisões técnicas (contratos, schemas, arquitetura) |
| [[wiki/concepts/human-in-the-loop]] | HITL em três granularidades: por tool call, por plan, por etapa SDD — Plan Mode é a forma leve |
| [[wiki/concepts/task-looper]] | Executor automático de tarefas SDD — itera pela lista aprovada com critérios de aceite, sem intervenção |
| [[wiki/concepts/agente-prd]] | Agente interativo que refina requisitos com perguntas e gera o PRD para consumo do agente de Tech Spec |
| [[wiki/concepts/criterios-de-uma-boa-spec]] | 7 critérios para validar uma tech spec antes da execução: falseabilidade, comportamento (não implementação), invariantes, edge cases, fronteira, entradas/restrições, decisões de negócio |
| [[wiki/concepts/degradacao-de-seguranca-iterativa-ia]] | Refinar código com IA repetidamente piora a segurança, não melhora — +37,6% de vulnerabilidades críticas após 5 rodadas, mesmo pedindo foco em segurança no prompt |

### JavaScript / Node.js Performance

| Página | Hook |
|---|---|
| [[wiki/concepts/event-loop-performance-js]] | Single-thread JS: qualquer Sync bloqueia todos os clientes — Web Streams e arquitetura assíncrona como solução |
| [[wiki/concepts/renderizacao-ssr-vs-csr]] | SSR: servidor paga o custo de CPU da renderização (CPU-bound) e pode travar o event loop; CSR: cliente monta a página, servidor só serve estático/API |
| [[wiki/concepts/tipos-primitivos-javascript]] | Os 8 tipos de JS e por que `typeof null === "object"` — `Object.prototype.toString.call()` como checagem mais precisa |

### Claude Code — Recursos e Padrões

| Página | Hook |
|---|---|
| [[wiki/concepts/claude-md]] | Arquivo de memória e regras persistentes do Claude Code — lido em toda sessão |
| [[wiki/concepts/plan-mode]] | Modo de planejamento antes de executar (Shift+Tab) — alinha antes de gastar tokens |
| [[wiki/concepts/slash-commands-agente]] | Commands customizados em .claude/commands/*.md — workflows em Markdown reutilizáveis |
| [[wiki/concepts/hooks-agente]] | Automação garantida em eventos do agente — diferente de CLAUDE.md, não pode ser ignorado |
| [[wiki/concepts/mcp-server]] | Configuração de servidores MCP no Claude Code — CLI, global vs local, permissões |
| [[wiki/concepts/modalidades-de-paralelismo-claude-code]] | Cinco formas de paralelizar no Claude Code (terminais, subagentes, Agents View, Agent Teams, workflows) e o custo ~2x |
| [[wiki/concepts/agent-teams]] | Times de sessões supervisionadas pelo Claude (experimental) — regra: sem arquivos em comum |
| [[wiki/concepts/rotinas-agendadas-claude-code]] | `/loop` local e routines na nuvem — health check, revisão de PRs em cron |
| [[wiki/concepts/sessoes-remotas-claude-code]] | Sessão na nuvem e Remote Control (monitorar a execução local por outro dispositivo) |
| [[wiki/concepts/fork-de-sessao-claude-code]] | `/fork`: cópia exata da sessão para explorar dois caminhos sem perder o original |
| [[wiki/concepts/integracao-navegador-claude-code]] | Chrome e MCP do Playwright para testar/depurar apps web sem trocar de contexto |
| [[wiki/concepts/saida-estruturada-llm]] | Schema (Zod/Pydantic → JSON Schema) para receber resposta do modelo no formato exato |

### LLMs e IA

| Página | Hook |
|---|---|
| [[wiki/concepts/prompt-engineering]] | Construção sistemática de prompts para elicitar outputs de LLMs — primeira alavanca, barata e iterável |
| [[wiki/concepts/html-vs-markdown-formato-de-saida-agentes]] | HTML tem maior densidade de informação que Markdown para output de agentes (tabelas, diagramas, interações), ao custo de muito mais tokens — sem consenso ou benchmark formal |
| [[wiki/concepts/completion]] | Texto gerado pelo modelo em resposta a um prompt — gerado token a token por modelo autoregressivo |
| [[wiki/concepts/zero-shot-learning]] | Prompt sem exemplos — só instrução; ponto de partida antes de escalar para few-shot |
| [[wiki/concepts/chain-of-thought]] | Forçar raciocínio passo a passo no prompt — melhora performance em tarefas de lógica e matemática |
| [[wiki/concepts/context-window]] | Limite máximo de tokens (prompt + completion) por chamada — restrição central de prompt engineering |
| [[wiki/concepts/hyperparameters-llm]] | Temperature, max_tokens, stop sequence — controlam como o modelo amostra tokens durante a geração |
| [[wiki/concepts/software-3]] | Terceira geração de programação (Karpathy) — lógica especificada em linguagem natural via prompts |
| [[wiki/concepts/in-context-learning]] | Aprender tarefas via exemplos no prompt, sem gradient descent — capacidade emergente de LLMs grandes |
| [[wiki/concepts/few-shot-learning]] | Variante de ICL com 10–100 exemplos; sweet spot prático é 3–5; supera fine-tuned SOTA em vários benchmarks |
| [[wiki/concepts/scaling-laws]] | Performance de LLMs segue power law em parâmetros, dados e compute — previsível e smooth |
| [[wiki/concepts/data-contamination]] | Sobreposição entre dados de treino e benchmarks de teste — problema crescente em modelos treinados em web-scale data |
| [[wiki/concepts/foundation-model]] | Modelo pré-treinado em larga escala que serve de base para downstream tasks via ICL, fine-tuning ou prompting |
| [[wiki/concepts/autoregressive-language-model]] | Arquitetura decoder-only que gera token a token — base do GPT-3 e da maioria dos LLMs modernos |
| [[wiki/concepts/fine-tuning]] | Continuar treinamento num dataset específico de tarefa — alternativa mais custosa ao ICL |
| [[wiki/concepts/emergent-ability]] | Capacidade que não existe em modelos pequenos e aparece abruptamente acima de certo limiar de escala — CoT é o exemplo canônico |
| [[wiki/concepts/j-space-interpretabilidade]] | Espaço interno de ativações do Claude vinculável a palavras nunca verbalizadas no output, lido via Jacobian Lens (Anthropic) — distinto de chain-of-thought, que é texto observável |
| [[wiki/concepts/alucinacao-llm]] | LLM inventa fatos, código e referências com confiança — causa raiz (OpenAI): treinamento recompensa palpite sobre reconhecimento de incerteza; RAG e LLM-as-judge (faithfulness) mitigam mas nunca eliminam; risco jurídico real (caso Air Canada) |
| [[wiki/concepts/transformer-architecture]] | Arquitetura de rede neural (2017) base de LLMs modernas: tokenização → embeddings + positional encoding → self-attention (N camadas) → FFN → output; substituiu RNNs ao processar sequência inteira em paralelo |
| [[wiki/concepts/self-attention]] | Mecanismo que calcula relevância mútua entre tokens via vetores Q (query) e K (key), resolvendo ambiguidade contextual que um embedding sozinho não resolve; custo O(n²) no comprimento da sequência |
| [[wiki/concepts/embedding-vectors]] | Representação numérica do significado de um token, aprendida durante o treino num espaço multidimensional; carrega significado geral (todos os usos do token), não contextual |
| [[wiki/concepts/positional-encoding]] | Vetor somado ao embedding para injetar ordem dos tokens — necessário porque self-attention é invariante à posição; sinusoidal, aprendido ou RoPE |

### Fundamentos de Sistemas Operacionais

| Página | Hook |
|---|---|
| [[wiki/concepts/processo]] | Instância em execução de um programa — PID, ciclo de vida (new→ready→running→waiting→terminated), memória isolada |
| [[wiki/concepts/thread]] | Unidade de execução dentro de um processo — compartilha memória, mais barata que processo, risco de race condition |
| [[wiki/concepts/deadlock]] | Bloqueio mútuo eterno — duas threads esperam uma pela outra; prevenção via ordenação de locks ou timeout |
| [[wiki/concepts/mutex]] | Chave de porta para seções críticas — garante que só uma thread acessa o recurso compartilhado por vez |
| [[wiki/concepts/escalonador]] | Árbitro do processador — Round-Robin, filas de prioridade, aging; Linux usa CFS para processos normais |
| [[wiki/concepts/context-switch]] | Troca de processo no processador — salva/restaura estado completo; TLB flush é o custo extra entre processos |
| [[wiki/concepts/interrupcao-de-hardware]] | Sinal que para o processador e transfere controle ao SO — timer, teclado, disco; base do escalonador preemptivo; em embarcados exige tabela de interrupção própria (ex.: NVIC do ARM) |
| [[wiki/concepts/sistemas-operacionais]] | Interface entre hardware e aplicações — troca de tarefas, sistema de arquivos, malloc e proteção de memória; construir um SO do zero (mesmo minimalista, para Arduino/ESP) como uma das melhores portas de entrada prática em baixo nível |
| [[wiki/concepts/sistemas-embarcados]] | Muito I/O, atuadores, interrupções customizadas por sensor, drivers próprios — diferente de SO, não dá para abstrair a arquitetura específica do processador |
| [[wiki/concepts/arquitetura-de-computadores]] | Von Neumann, pipeline, cache, registradores — a base teórica que explica por que side-channel attacks e controle real de baixo nível exigem entender o hardware por dentro |
| [[wiki/concepts/memoria-virtual]] | Cada processo crê ter toda a memória — page table traduz virtual→físico; page fault é o custo do miss |
| [[wiki/concepts/swap]] | Extensão da RAM no disco — páginas frias movidas para liberar RAM; uso excessivo causa thrashing |
| [[wiki/concepts/sistema-hexadecimal]] | Base 16 (0–9, A–F, com F = 15); notação posicional, 2 dígitos = 1 byte; `8F` = 143 |
| [[wiki/concepts/sistema-de-arquivos]] | Abstração sobre blocos do disco — nomes, hierarquia, tabela de blocos; deletar só remove a referência |
| [[wiki/concepts/journaling]] | Write-ahead log de disco — registra mudanças antes de aplicá-las; troca throughput por resiliência a queda de energia |
| [[wiki/concepts/fat32]] | FAT12→FAT16→FAT32: cada geração destrava um limite de tamanho; sobrevive hoje só por compatibilidade universal |
| [[wiki/concepts/exfat]] | Meio-termo Microsoft entre FAT32 e NTFS — limite de arquivo quase ilimitado, sem journaling; padrão de mídia portátil Win+Mac |
| [[wiki/concepts/ntfs]] | Sistema de arquivos padrão do Windows — journaling, permissões, criptografia, compressão; fraco fora do ecossistema Windows |
| [[wiki/concepts/apfs]] | HFS→HFS+→APFS: linhagem Apple, salto de HD para SSD/flash em 2017 — criptografia forte, snapshots |
| [[wiki/concepts/ext4]] | ext2→ext3→ext4: padrão do Linux, journaling desde o ext3, até 16 TB por arquivo e 1 exabyte por volume |
| [[wiki/concepts/zfs]] | Sun Microsystems, 2006 — checksums constantes e auto-reparo; prioriza integridade sobre simplicidade, usado em data centers |
| [[wiki/concepts/syscall]] | Única ponte autorizada user mode → kernel — open/read/write/fork; custo de ~100–300ns por context switch |
| [[wiki/concepts/kernel]] | Núcleo do SO com acesso total ao hardware — kernel mode vs user mode; kernel panic é fatal porque não há fundação embaixo |
| [[wiki/concepts/windows]] | Maior base instalada do mundo — ampla compatibilidade de hardware, maior alvo de malware, BSOD como kernel panic |
| [[wiki/concepts/macos]] | Exclusivo de hardware Apple — controle vertical rende estabilidade, forte em edição criativa, fraco para jogos |
| [[wiki/concepts/linux]] | Família de distros, não um SO único — leve, gratuito, domina servidores; barreira de entrada é a linha de comando |
| [[wiki/concepts/chrome-os]] | Leve e dependente de nuvem — Chromebooks de boot rápido, forte offline limitado e sem softwares desktop pesados |
| [[wiki/concepts/android]] | Mobile open source mais popular do mundo — alta personalização, mas fragmentação de updates e bloatware |
| [[wiki/concepts/ios]] | Mobile exclusivo Apple — estável e curado, mas altamente restritivo a customização e sideload |
| [[wiki/concepts/unix]] | Ancestral multiusuário/multitarefa dos anos 60 — domínio de bancos e centros de pesquisa, licenciamento caro |
| [[wiki/concepts/bsd]] | Família derivada do Unix de Berkeley — infra/embarcados, citado em PS4/PS5 e na CDN da Netflix |
| [[wiki/concepts/comandos-basicos-linux]] | Conjunto mínimo de comandos de shell a **reconhecer** (não decorar) — o mesmo que a harness de IA roda por baixo dos panos; tabela de referência rápida |
| [[wiki/concepts/shell-terminal]] | Interface de texto para operar a máquina sem GUI — canônica em SSH, CI/CD e harnesses de IA; `.zshrc`/`.bashrc` para config persistente |
| [[wiki/concepts/permissoes-unix]] | `rwx` para dono/grupo/outros; `chmod +x` resolve "permissão negada" ao executar script; `sudo` roda como super user |
| [[wiki/concepts/variaveis-de-ambiente]] | `.env` (arquivo oculto), `export VAR=v` na sessão, `.zshrc`/`.bashrc` para persistir; `$VAR` lê o valor |
| [[wiki/concepts/pipe-operator]] | `\|` conecta comandos: stdout de um vira stdin do próximo (`cat f \| grep x`); base da composição no shell |
| [[wiki/concepts/git]] | Guarda-chuva de controle de versão; `git init` cria a pasta oculta `.git` com o estado do repositório |
| [[wiki/concepts/fork-e-upstream]] | Fork na sua conta + remote `upstream` do original; `fetch` e merge para sincronizar, branch padrão espelhando o upstream, uma branch por entrega, pull request; *Sync fork* e `gh repo sync` |

### Armazenamento de Dados (Mídias & Hardware)

| Página | Hook |
|---|---|
| [[wiki/concepts/hd-disco-rigido]] | Disco magnético giratório — melhor custo/GB, mas partes mecânicas (5400/7200 RPM, 100–160 MB/s) o tornam lento e frágil a choque; camada *warm* |
| [[wiki/concepts/ssd]] | Flash NAND sem partes móveis — rápido, durável, resistente; SATA (~600 MB/s) vs. NVMe (vários GB/s, cuidado com form factor); camada *hot* |
| [[wiki/concepts/ssd-sata]] | SSD no barramento SATA, ~550 MB/s, AHCI |
| [[wiki/concepts/ahci]] | Protocolo do SATA: 1 fila × 32 comandos, gargalo para flash |
| [[wiki/concepts/m2-formato-fisico]] | M.2 é só formato; pode ser SATA ou NVMe |
| [[wiki/concepts/pci-express]] | Barramento de pistas; 3.0/4.0/5.0 ≈ 3.5/7.5/14 GB/s em x4 |
| [[wiki/concepts/nvme]] | Protocolo para flash: até 64k filas × 64k comandos |
| [[wiki/concepts/memoria-flash]] | Substrato NAND comum a SSD, pen drive e cartão de memória — a velocidade final vem da interface (USB/SATA/NVMe), não só do chip |
| [[wiki/concepts/fita-magnetica]] | LTO — acesso sequencial, barata, durável (30+ anos) e **offline**; usada por IBM/governos para arquivamento; equivalente físico do S3 Glacier (*cold*) |
| [[wiki/concepts/armazenamento-optico]] | CD (700 MB) / DVD (4,7–8,5 GB) / Blu-ray (25–50 GB) — laser lê pits; em desuso por download e streaming, morre com um risco |
| [[wiki/concepts/nas-network-attached-storage]] | Servidor de arquivos que você monta e liga 24/7 (nobreak!) — "nuvem privada" na LAN, sem assinatura mas com manutenção própria |
| [[wiki/concepts/disquete]] | Mídia magnética obsoleta (1,44 MB) — padrão pré-pen-drive, hoje só o ícone de "salvar" |
| [[wiki/concepts/storage-tiering]] | Hot/Warm/Cold por temperatura dos dados — mapeia direto nas mídias físicas (SSD/HDD/fita) e nas classes S3 (Standard/IA/Glacier) |

### Fundamentos de CS

| Página | Hook |
|---|---|
| [[wiki/concepts/logica-booleana]] | AND, OR, NOT — as três operações que constroem qualquer circuito a partir de 0s e 1s |
| [[wiki/concepts/sistema-binario-bit-byte]] | Bit (binary digit, 2 estados via transistor) → byte (8 bits, um caractere) → palavra → documento; toda informação é binária |
| [[wiki/concepts/transistor]] | FinFET tipo N (conduz com 1V) vs. tipo P (conduz com 0V) — o "pino de Lego" que, combinado, implementa o bit físico e toda porta lógica |
| [[wiki/concepts/cmos]] | Par de transistores N+P sempre opostos — nunca os dois ligados, daí o baixo consumo de energia e a tolerância a ruído do circuito dominante em chips modernos |
| [[wiki/concepts/celula-padrao]] | A porta lógica física real: inversor (2 transistores), NAND (4), XOR (10) — e a hierarquia até célula macro, núcleo IP e chip completo |
| [[wiki/concepts/memoria-ram]] | Espaço de trabalho volátil do computador — mais rápida que flash/SSD, perde tudo sem energia; falta de RAM é a causa mais comum de travamento perceptível |
| [[wiki/concepts/ddr-sdram]] | Evolução DDR1 (2000, 2,5V, 3,2 GB/s) até DDR5 (2021, 1,1V, 38+ GB/s, ECC on-die) — voltagem cai, frequência e buffer de pré-busca dobram a cada geração |
| [[wiki/concepts/maquina-de-turing]] | Fita infinita + cabeça de leitura/escrita + tabela de transição (Turing, 1936) — o modelo que define o que é computável |
| [[wiki/concepts/finite-state-machine]] | Estados mutuamente exclusivos + transições disparadas por evento ou regra de design — o modelo clássico de IA de inimigo/NPC em jogos (Pac-Man perseguir/fugir) |
| [[wiki/concepts/hierarchical-finite-state-machine]] | FSM com subestados aninhados dentro de cada estado de topo — equivalente informal ao Statechart de Harel, evita explosão combinatória de transições |
| [[wiki/concepts/church-turing-thesis]] | Máquina de Turing e lambda calculus de Church são computacionalmente equivalentes — base formal de por que toda recursão é conversível em iteração |
| [[wiki/concepts/tail-call-optimization]] | Compilador elimina o crescimento da call stack quando a chamada recursiva é a última operação da função — inexistente em Python, opt-in em Kotlin/Scala |
| [[wiki/concepts/determinismo-vs-nao-determinismo]] | Uma ação por (estado, símbolo) vs. várias — a distinção que origina P vs NP; associação com quântico é simplificação, não equivalência |
| [[wiki/concepts/complexidade-computacional]] | Eficiência de algoritmos em tempo e espaço (finitos) — Big O como comportamento assintótico; base da segurança criptográfica |
| [[wiki/concepts/big-o]] | Notação que descreve como o tempo cresce com os dados — O(log n) com 1B elementos = 30 comparações |
| [[wiki/concepts/melhor-caso-pior-caso-caso-medio]] | A mesma busca pode ser O(1), O(n) ou "o que costuma acontecer" — "complexidade" sem qualificação numa entrevista é o pior caso |
| [[wiki/concepts/logaritmo]] | `log_a(B)=x` ⇔ `a^x=B`; base 2 (binário) é omitida em Big O — descartar metade do problema por passo dá O(log n) na busca binária |
| [[wiki/concepts/time-space-tradeoff]] | Gastar mais memória (índice) para economizar passos — Big O mais baixo nem sempre é a melhor escolha |
| [[wiki/concepts/recursao]] | Função que chama ela mesma — caso base (para) + caso recursivo (divide) |
| [[wiki/concepts/lista-encadeada]] | Nós encadeados por ponteiros — inserção O(1) no meio, acesso O(n) por posição |
| [[wiki/concepts/concorrencia]] | Gerenciar múltiplas tarefas — race condition é o risco central quando threads compartilham estado |
| [[wiki/concepts/paralelismo]] | Executar múltiplas tarefas ao mesmo tempo — requer múltiplos cores; oposto de concorrência |
| [[wiki/concepts/compilador]] | Traduz código-fonte em código de máquina via lexer → parser → AST → otimizador |
| [[wiki/concepts/protocolo-de-rede]] | Regras de comunicação em camadas — HTTP diz o quê, TCP garante entrega, IP define rota |
| [[wiki/concepts/porta-de-rede]] | Número virtual (0–65.535) que identifica serviço/processo num host — IANA organiza em well-known, registered e dynamic; SO atribui porta dinâmica por conexão de saída para demultiplexar respostas |
| [[wiki/concepts/endereco-ip]] | Sequência numérica que identifica um dispositivo na rede ("rua + número") — IPv4 (4 octetos 0–255, ~4,3 bi, esgotando) vs IPv6 (128 bits); complementa a porta (IP = qual host, porta = qual serviço) |
| [[wiki/concepts/dominio]] | Nome legível que traduz um IP — nome personalizado + TLD; mesmo nome com TLD diferente é outro domínio (dono diferente) |
| [[wiki/concepts/http-vs-https]] | Mesmo protocolo; o *Secure* adiciona criptografia (troca de chaves/SSL) contra Man-in-the-Middle — o certificado só prova ser dono do domínio, não que é a marca esperada |
| [[wiki/concepts/criptografia]] | Hashing irreversível, simétrica (mesma chave) e assimétrica (par público/privado) — base do HTTPS |
| [[wiki/concepts/bluetooth-le]] | Advertising → scan → pair → GATT — o "handshake" do Bluetooth Low Energy; gerenciar mal o ciclo gera conexão fantasma e dreno de bateria |
| [[wiki/concepts/sistema-de-tipos]] | Estática vs. dinâmica vs. inferência — quando os erros de tipo são pegos: compilação ou runtime |
| [[wiki/concepts/gerenciamento-de-memoria]] | Manual, garbage collector ou ownership (Rust) — a decisão de runtime mais difícil de reverter numa linguagem |
| [[wiki/concepts/rust-ownership-borrowing-lifetimes]] | Um dono por valor, `&`/`&mut` com regra N leitores OU 1 escritor, e lifetime garantindo que referência não outlive o valor — tudo verificado em compile-time pelo borrow checker |
| [[wiki/concepts/rust-fundamentos]] | `Option`/`Result` sem `null` implícito, `match` exaustivo, traits com static dispatch, Cargo como toolchain unificada, e onde a adoção real de Rust compensa o custo de aprendizado |
| [[wiki/concepts/ponteiros-cpp-stack-heap-raii]] | Ponteiro é variável que guarda um endereço — stack vs. heap muda quem libera; retornar endereço de variável local é undefined behavior em C++, mas escape analysis (Go) e reference types em heap (C#) tornam o mesmo código seguro; RAII/`unique_ptr` como solução de C++ moderno |
| [[wiki/concepts/gramatica-formal-ebnf]] | EBNF define o que é sintaticamente válido; precedência e associatividade resolvem ambiguidade (`1 + 2 * 3`) |
| [[wiki/concepts/language-server-protocol]] | Protocolo da Microsoft que desacopla editor de linguagem — um servidor, N editores com autocomplete e erros inline |
| [[wiki/concepts/standard-library-e-ecossistema]] | Stdlib, package manager e tooling — o que faz uma linguagem tecnicamente boa sobreviver de fato |
| [[wiki/concepts/compactacao-de-texto]] | Deflate = LZ77/LZSS (sliding window, triplet offset/length/caractere) + Huffman coding (priority queue, código curto para caractere frequente); gzip é o formato de arquivo que embrulha o deflate, não o algoritmo em si |
| [[wiki/concepts/linguagem-c]] | C como fundação pedagógica — próxima do hardware mas legível, biblioteca padrão enxuta força construir as próprias estruturas; andaime da hash table de C ao `dict` de Python |
| [[wiki/concepts/primeiros-principios]] | Decompor até os fatos fundamentais e reconstruir — entender *como* funciona por dentro; habilita design informado e diagnóstico, separa engenheiro de coder |
| [[wiki/concepts/engenharia-reversa]] | Partir de assembly e reconstruir a lógica original em C — entender comportamento de um binário sem acesso ao código-fonte |

### Formatos de Imagem & Compressão

| Página | Hook |
|---|---|
| [[wiki/concepts/compressao-com-perdas-vs-sem-perdas]] | JPEG descarta informação de propósito (DCT em blocos 8x8 + quantização), PNG não descarta nada — a escolha é fidelidade vs. tamanho, não "qual é melhor" |
| [[wiki/concepts/formato-jpeg]] | Compressão com perdas em blocos 8x8 — resalvar o mesmo arquivo repetidamente degrada a imagem de forma cumulativa |
| [[wiki/concepts/formato-png]] | Nasceu como resposta livre-de-patente ao licenciamento cobrado sobre o LZW do GIF — compressão sem perdas + transparência verdadeira |
| [[wiki/concepts/formato-gif]] | Paleta de 256 cores, LZW patenteado — o formato cuja cobrança de royalties gerou o PNG |
| [[wiki/concepts/formato-svg]] | Único formato vetorial da lista — armazena instruções matemáticas, não pixels, por isso escala infinitamente sem perder nitidez |
| [[wiki/concepts/formato-webp]] | Google (2010) unificou JPEG+PNG+GIF num único contêiner — 20-30% menor com qualidade comparável |
| [[wiki/concepts/formato-heic-avif]] | HEIC e AVIF não inventam compressão própria — reaproveitam codecs de vídeo (HEVC, AV1) para comprimir um frame único |
| [[wiki/concepts/formato-raw-fotografia]] | RAW não é imagem pronta — é o dado bruto do sensor antes de qualquer processamento; TIFF é o irmão "revelado" de fidelidade total |
| [[wiki/concepts/exif-metadados]] | Metadados embutidos em JPEG podem incluir coordenadas GPS da foto — privacidade vaza sem que o usuário perceba |

### Fundamentos de Lógica e Programação

| Página | Hook |
|---|---|
| [[wiki/concepts/logica-de-programacao]] | Raciocínio por trás das decisões que o sistema precisa tomar |
| [[wiki/concepts/decomposicao-de-problemas]] | Quebrar problemas complexos em subproblemas menores e independentes |
| [[wiki/concepts/separacao-de-responsabilidades]] | Cada módulo cuida de uma coisa só |
| [[wiki/concepts/fluxo-logico]] | Mapa de decisões desenhado antes de abrir o editor |
| [[wiki/concepts/fluxo-de-controle]] | if/while/for — materialização do fluxo lógico em código |
| [[wiki/concepts/traducao-logica-para-codigo]] | Código como tradução de decisões já tomadas, não criação |
| [[wiki/concepts/estado]] | O que o sistema precisa lembrar para tomar decisões |
| [[wiki/concepts/caminho-feliz]] | Fluxo ideal em que tudo ocorre conforme esperado |
| [[wiki/concepts/edge-case]] | Cenários fora do fluxo principal que precisam ser tratados explicitamente |
| [[wiki/concepts/algoritmos-e-estruturas-de-dados]] | A fundação que separa amadores de profissionais — DSA antes de qualquer framework |
| [[wiki/concepts/scratch-linguagem-de-blocos]] | Linguagem visual de blocos do MIT Media Lab — mesmos quatro conceitos (função, condicional, booleano, loop) de C/Python, arrastados em vez de digitados |
| [[wiki/concepts/algoritmos-de-ordenacao]] | Bubble, Insertion e Selection Sort O(n²); Merge Sort O(n log n) estável; Quicksort O(n log n) médio/O(n²) pior caso (pivô extremo); Heapsort O(n log n) in-place via Max Heap — não há um melhor universal |
| [[wiki/concepts/selection-sort]] | Ordenar achando o extremo do que sobrou n vezes — O(n²); a média de n/2 comparações não muda a classe |
| [[wiki/concepts/quicksort]] | Dividir-para-conquistar com pivô e particionamento — O(n log n) médio, O(n²) com pivô ruim; caso base `len < 2` |
| [[wiki/concepts/bubble-sort]] | Dois loops aninhados com swap — O(n²); melhor caso O(n) só com a flag de "sem trocas" |
| [[wiki/concepts/dividir-para-conquistar]] | Quebrar até um caso base, resolver e combinar — a base de Quicksort, Merge Sort e busca binária |
| [[wiki/concepts/escolha-de-pivo]] | Primeiro/meio/último/aleatório: não afeta a correção do Quicksort, mas decide entre O(n log n) e O(n²) |
| [[wiki/concepts/sort-nativo-das-linguagens]] | O que `.sort()` faz por trás (Timsort em JS/V8 e Python) e a armadilha da ordenação lexicográfica padrão do JS |
| [[wiki/concepts/descarte-de-constantes-big-o]] | Por que ½·n² é O(n²): constantes não mudam a classe de crescimento |
| [[wiki/concepts/algoritmos-de-busca]] | Linear Search O(n) vs Binary Search O(log n) — a busca binária exige dados já ordenados |
| [[wiki/concepts/bucket-sort]] | Ordenar sem comparar: distribuir elementos em "baldes" indexados por um valor com teto conhecido (ex.: frequência ≤ n) — O(n) em vez de O(n log n) |
| [[wiki/concepts/two-pointer]] | Dois índices móveis sobre a mesma estrutura em vez de recriar sub-arrays a cada chamada recursiva — implementação real de binary search |
| [[wiki/concepts/algoritmos-de-grafo]] | DFS, BFS, Dijkstra e A* — do backtrack ingênuo ao roteamento com heurística do Google Maps |
| [[wiki/concepts/binary-search-tree]] | Árvore ordenada para busca (esquerda menor, direita maior) — O(log n) balanceada; a maioria dos problemas de árvore no LeetCode cai em DFS ou BFS |
| [[wiki/concepts/busca-em-profundidade]] | DFS — mergulha por um ramo até o fim antes de retroceder (pilha/recursão); um dos dois padrões que resolvem quase todo problema de árvore |
| [[wiki/concepts/busca-em-largura]] | BFS — varre nível a nível com fila; par complementar da DFS para árvores e menor caminho em grafo não ponderado |
| [[wiki/concepts/sliding-window]] | Janela contígua sobre array/string movida por dois índices — transforma O(n²) de "testar todo subarranjo" em O(n) reaproveitando a janela anterior |
| [[wiki/concepts/backtracking]] | DFS na árvore de decisões que desfaz a última escolha ao detectar beco sem saída — combinações, permutações, N-Queens |
| [[wiki/concepts/programacao-dinamica]] | Subproblemas sobrepostos + subestrutura ótima; memoização derruba Fibonacci de O(2ⁿ) para O(n) — comece por Fibonacci |
| [[wiki/concepts/escolha-de-linguagem-para-leetcode]] | Use uma linguagem de baixo boilerplate (Python de preferência); evite Rust/Haskell salvo fluência — para não brigar com a linguagem em vez do problema |
| [[wiki/concepts/repertorio]] | Acúmulo de experiência prática que gera reconhecimento de padrões e intuição — o terceiro pilar da competência |
| [[wiki/concepts/string]] | Slice de bytes + charset + encoding — imutável porque alterar bytes quebra UTF-8 silenciosamente |
| [[wiki/concepts/charset]] | Mapeamento valor numérico → caractere; distinto de encoding (que é o algoritmo de serialização) |
| [[wiki/concepts/ascii]] | 128 caracteres em 7 bits; charset e encoding ao mesmo tempo; subconjunto de UTF-8 |
| [[wiki/concepts/unicode]] | Charset universal com >1M codepoints; não é encoding — precisa de UTF-8 para ser serializado |
| [[wiki/concepts/iso-8859-1-latin-1]] | Charset regional de 8 bits (0–255), idêntico a ASCII até 127, acrescenta acentos — usado no Brasil antes do Unicode dominar |
| [[wiki/concepts/utf-8]] | Encoding de largura variável para Unicode; criado por Ken Thompson e Rob Pike; padrão da web |
| [[wiki/concepts/bitwise-operations]] | AND extrai/zera bits, OR mescla, left shift abre espaço — o trio por trás de todo parsing binário |
| [[wiki/concepts/overlong-encoding]] | Codificar UTF-8 com mais bytes do que o mínimo necessário — sintaticamente válido, mas proibido pelo padrão |

### Resolução de Problemas & Debugging Estruturado

| Página | Hook |
|---|---|
| [[wiki/concepts/pensamento-estruturado]] | Resolver qualquer problema não é dom, é prática — saber como o próprio raciocínio funciona diante do desconhecido |
| [[wiki/concepts/arvore-de-decomposicao]] | Quebrar um problema vago ("sistema lento") em perguntas cada vez mais específicas até virar solução acionável |
| [[wiki/concepts/pensamento-regressivo]] | Partir do estado final desejado e mapear de trás pra frente, em vez de arriscar suposições para frente |
| [[wiki/concepts/causa-raiz]] | O ponto de origem real do problema — atuar no sintoma sem achá-la resolve só temporariamente |
| [[wiki/concepts/hipotese-e-validacao]] | "Pode ser" não é resposta — validar com dados antes de agir, ou arrisca dias resolvendo a coisa errada |
| [[wiki/concepts/pensamento-sistemico]] | Enxergar como as partes de um sistema se conectam, não só resolver o problema pontual |
| [[wiki/concepts/debugging]] | Aplicação direta do pensamento estruturado a um bug técnico concreto |

### Aprendizado e Mentalidade

| Página | Hook |
|---|---|
| [[wiki/concepts/entender-vs-aprender]] | Entender é cognitivo, aprender é habilidade — a ilusão de fluência surge quando se confunde os dois |
| [[wiki/concepts/autoconsciencia-de-aprendizado]] | Descobrir como você especificamente aprende — o núcleo do "aprender a aprender" |
| [[wiki/concepts/autodidata]] | Quem investiga o porquê quando o procedimento falha, em vez de travar |
| [[wiki/concepts/hacker-mindset]] | Curiosidade ativa — não só faz a pergunta, mas procura a resposta |
| [[wiki/concepts/aprendizado-por-exposicao]] | Copiar código sem objetivo por centenas de horas para formar fluência |
| [[wiki/concepts/memoria-muscular]] | Familiaridade instintiva com código formada pela repetição, pré-analítica |
| [[wiki/concepts/fluencia-vs-perfeicao]] | Fluência é operar mesmo errando — perfeição no início bloqueia o aprendizado |
| [[wiki/concepts/foco-profundo]] | Estado de concentração ininterrupta incompatível com redes sociais |
| [[wiki/concepts/fundacao-tecnica]] | Multiplicador de aprendizado — torna qualquer nova tecnologia simples |
| [[wiki/concepts/raciocinio-matematico-aplicado]] | Pensamento matemático (não decorado) como fundação que não envelhece — testado com exemplo de juros compostos |
| [[wiki/concepts/aprendizado-passivo]] | Copiar código sem entender — ilusão de progresso que impede construção de raciocínio |
| [[wiki/concepts/dependencia-ia]] | Ciclo preguiçoso de prompts disfarçado de produtividade — antônimo de autonomia |
| [[wiki/concepts/autonomia-tecnica]] | Entender, explicar, modificar e sustentar código independentemente — o diferencial real |
| [[wiki/concepts/esforco-produtivo]] | O intervalo entre o problema e a ajuda; onde o aprendizado de verdade acontece |
| [[wiki/concepts/dificuldade-desejavel]] | Atrito e esforço calibrados criam conexões neurais duráveis (Bjork) — removê-los remove o aprendizado; a lente que separa uso bom e ruim de IA |
| [[wiki/concepts/atrofia-cognitiva]] | Delegar toda dificuldade à IA enfraquece raciocínio e pensamento crítico — reversível se há base, ausência de base se não há |
| [[wiki/concepts/active-recall]] | Recuperação ativa (testing effect): puxar a resposta da memória, não reconsumir — IA gerando questionários que expõem gaps |
| [[wiki/concepts/aprender-a-aprender]] | Metacognição aplicada — o superpoder do profissional do futuro; mais duradouro que qualquer ferramenta |
| [[wiki/concepts/crenca-de-alta-eficacia]] | Crença na própria capacidade de aprender — preditor de adaptação; quem não tem pode de fato ser substituído |
| [[wiki/concepts/zona-de-desconforto-da-aprendizagem]] | ZDA: aprender é biologicamente desconfortável; abraçar o caos é o mecanismo do crescimento |
| [[wiki/concepts/nexialista]] | Profissional que conecta múltiplas áreas criando soluções que especialistas isolados não conseguem |
| [[wiki/concepts/observador-tercerático]] | Conceito de Luiz Tibiriçá: co-criar novos conceitos operando cérebro orgânico e IA em paralelo |
| [[wiki/concepts/vale-do-desespero]] | O ponto em que o aprendiz entende cada peça mas não consegue arquitetar — etapa estrutural, não sinal de incapacidade |
| [[wiki/concepts/pratica-deliberada]] | 800–1.000 horas para júnior; prática no limite da competência atual, com feedback — não repetição mecânica |
| [[wiki/concepts/reconhecimento-de-padroes]] | O que separa mestre de amador (xadrez e programação): repertório de padrões, não inteligência ou sintaxe |
| [[wiki/concepts/principio-da-inversao]] | Inverter o problema para revelar a solução — Jacobi/Munger; lista o pior caso para encontrar o melhor |
| [[wiki/concepts/tutorial-hell]] | Espiral de consumo passivo de conteúdo — quanto mais você estuda, mais descobre que precisa estudar; saída: construir algo |
| [[wiki/concepts/aprendizado-deliberado]] | Prática com intenção, feedback e dificuldade progressiva — antídoto ao tutorial hell |
| [[wiki/concepts/bomba-de-efeito-moral]] | Choque de complexidade que paralisa pelo susto, não pela dificuldade real — some numa segunda leitura sem o susto |
| [[wiki/concepts/relacao-criador-criatura]] | Colocar programador admirado num pedestal e se tratar como inferior — bloqueia o próprio potencial |
| [[wiki/concepts/maximizar-pontos-fortes]] | Objetivo de programar não é ser bom em programar, é aumentar área de impacto — aproxime a técnica do seu forte real |
| [[wiki/concepts/projeto-com-adrenalina]] | Escolher o projeto real (pelo interesse genuíno) antes da tecnologia — a stack vem depois, em função do projeto |
| [[wiki/concepts/projetos-fundamentais-para-aprender-a-programar]] | Snake ensina estado, supermercado ensina modelagem, Pathfinding ensina algoritmos — três projetos, três habilidades ortogonais |
| [[wiki/concepts/homeostase-sinaptica]] | Esquecer é funcionalidade, não falha — o cérebro poda conexões no sono e só mantém o que tem repetição, emoção, utilidade, contexto, resolução de problema ou sobrevivência |
| [[wiki/concepts/necessidade-como-gatilho-de-aprendizado]] | "Para que eu quero aprender isso?" antes de abrir qualquer curso — necessidade cria contexto, contexto direciona atenção, atenção consolida memória |
| [[wiki/concepts/projeto-impossivel]] | Um único projeto deliberadamente maior que sua capacidade atual (recriar YouTube/Netflix/Uber) como laboratório vitalício para todo conceito avançado que você estudar |
| [[wiki/concepts/bundler]] | Ferramenta que segue os imports e empacota módulos, importa CSS/imagens e serve o dev server; Webpack (CRA), Vite; distinto do transpilador |
| [[wiki/concepts/site-estatico-vs-dinamico]] | Três sentidos de "dinâmico": gerado no servidor, interativo no navegador, com motion; eixos independentes (build de React é estático e interativo) |
| [[wiki/concepts/ui-declarativa]] | Declarativo descreve o que a UI é para um estado (UI = f(state)); atualizar só o que mudou é efeito do VDOM/compilador/sinais, não a definição |
| [[wiki/concepts/fundamentos-antes-do-framework]] | Aprender a linguagem antes do framework: ele é a linguagem organizada e passa, a base fica; necessário, não suficiente (o framework traz modelo próprio) |
| [[wiki/concepts/alto-nivel-antes-do-fundamento]] | Fundamentos continuam indispensáveis, mas a ordem virou: produto funcional primeiro, aprofundamento sob demanda conforme a dor real aparece |
| [[wiki/concepts/zona-de-aprendizado]] | Três círculos de Tichy: só a zona do meio (nem conforto, nem pânico) gera progresso |
| [[wiki/concepts/autoavaliacao-vs-validacao-externa]] | Os melhores se julgam contra padrões relevantes e assumem os próprios erros — validação de terceiros sabota o próprio talento |
| [[wiki/concepts/mito-do-genio-mozart]] | Mozart não foi faísca divina — 18 anos de treinamento pesado antes da primeira obra de nível mundial |
| [[wiki/concepts/beira-do-caos]] | Edge of chaos: balanço não é ordem estática, é a oscilação disciplinada entre ordem e caos controlado |
| [[wiki/concepts/determinismo-newtoniano-e-seus-limites]] | Fórmulas deterministas funcionam em escalas curtas — relatividade, quântica e teoria do caos quebram a promessa de prever o futuro em escalas longas |
| [[wiki/concepts/jogar-codigo-fora-como-pratica]] | Escrever e descartar protótipos sem objetivo é disciplina, não desperdício — quem nunca joga código fora provavelmente é medíocre |

### Filosofia do Criador (Objetivismo)

| Página | Hook |
|---|---|
| [[wiki/concepts/objetivismo]] | Sistema filosófico de Ayn Rand — razão, egoísmo racional e capitalismo laissez-faire |
| [[wiki/concepts/criador-vs-parasita]] | Criador enfrenta a natureza sozinho e precisa de independência; parasita enfrenta através de outras pessoas e precisa de dependência |
| [[wiki/concepts/altruismo-coercitivo]] | Crítica ao altruísmo como doutrina moral obrigatória — dependência tratada como virtude |
| [[wiki/concepts/independencia-como-motor-criativo]] | Independência total em função e motivo como necessidade básica de quem cria |

### Escalabilidade & System Design

| Página | Hook |
|---|---|
| [[wiki/concepts/requisitos-funcionais-e-nao-funcionais]] | Funcionais definem o que existe, não funcionais (latência, disponibilidade, consistência, volume) definem sob que condições — as três perguntas mínimas antes de desenhar qualquer componente |
| [[wiki/concepts/single-point-of-failure]] | Componente cuja falha derruba o sistema inteiro — o fio condutor por trás de toda redundância (múltiplos servidores, réplicas, LB em par) |
| [[wiki/concepts/escalabilidade-vertical]] | Scale up — simples mas com teto físico e single point of failure |
| [[wiki/concepts/escalabilidade-horizontal]] | Scale out — sem teto teórico, requer stateless e load balancer |
| [[wiki/concepts/stateless]] | Servidor sem estado — pré-requisito da escalabilidade horizontal |
| [[wiki/concepts/sticky-session]] | Afinidade de sessão — solução paliativa que adia o problema real |
| [[wiki/concepts/cdn]] | Rede de edge servers geográficos — cache global da camada web |
| [[wiki/concepts/auto-scaling]] | Adição/remoção automática de instâncias por regras de métricas |
| [[wiki/concepts/sharding]] | Divisão de banco em múltiplos shards — escala writes e armazenamento |
| [[wiki/concepts/consistent-hashing]] | Anel virtual de shards — minimiza dados movidos ao adicionar/remover nós, evitando o rebalanceamento total do hash-based sharding simples |
| [[wiki/concepts/replicacao-de-banco]] | Cópias do banco para leitura — escala reads e aumenta disponibilidade |
| [[wiki/concepts/gargalo]] | Ponto mais lento da cadeia — identificar antes de escalar qualquer coisa |
| [[wiki/concepts/admission-control]] | Rejeitar/pausar admissão de novos itens quando o sistema está sobrecarregado — técnica low/high watermark como resposta estrutural a back pressure |
| [[wiki/concepts/cap-theorem]] | Consistência vs Disponibilidade vs Partição — o trade-off central de sistemas distribuídos |
| [[wiki/concepts/simulador-de-system-design]] | Playground que roda tráfego simulado sobre o diagrama e pontua o desenho com IA — não é só desenhar, é testar |
| [[wiki/concepts/niveis-de-senioridade-system-design]] | Júnior soluciona e demonstra fundação, pleno resolve com racional prático, sênior otimiza e lidera a conversa — entrevista cobra o todo em qualquer nível, trabalho real só exige isso a partir de sênior |
| [[wiki/concepts/latencia-streaming-ao-vivo]] | Delay entre captura e exibição em live streaming — buffer de leitura antecipada como principal causador; TV aberta (radiodifusão, sem sessão individual) tem latência estruturalmente menor que streaming via internet |
| [[wiki/concepts/large-scale-architecture]] | Escala e complexidade são eixos independentes de uma arquitetura — large scale foca em capacidade/dividir-para-conquistar, não necessariamente em interdependência |
| [[wiki/concepts/arquitetura-complexa]] | Interdependência e poliglotismo, típico de legado enterprise que convive com o passado (mainframe → AS/400 → Linux → Windows) — sem métrica objetiva de classificação |
| [[wiki/concepts/planejamento-de-capacidade]] | Estimar recursos futuros a partir dos dados da observabilidade — inclui o contra-intuitivo "gastar mais para perder menos" e disponibilidade como capacidade de recurso, não só uptime |
| [[wiki/concepts/race-condition]] | Múltiplos acessos concorrentes fora de ordem produzem estado incorreto — variante frontend (fetch em useEffect) e variante backend ([[wiki/concepts/toctou]]) |
| [[wiki/concepts/distributed-lock]] | Exclusão mútua entre processos distribuídos via `SET NX EX` no Redis — caso positivo (Uber, reserva de ingresso) e caso negativo (seatmap sem check-and-reserve atômico) |
| [[wiki/concepts/pessimistic-locking]] | `SELECT ... FOR UPDATE` trava a linha até o commit — serializa acesso, ideal sob alta contenção e conflito caro |
| [[wiki/concepts/optimistic-concurrency-control]] | Detecta conflito no `UPDATE` via coluna `version`, sem travar nada antes — ideal quando conflitos são raros |
| [[wiki/concepts/reservation-pattern]] | Move o momento do conflito para a escolha do recurso (reserva com TTL), não para depois do pagamento preenchido |
| [[wiki/concepts/offline-first]] | Servidor é a autoridade; local é só cache subordinado — escrita só é definitiva quando o servidor aceita |
| [[wiki/concepts/last-write-wins]] | Resolução de conflito mais simples entre réplicas: última escrita sobrescreve as demais, com risco de perda silenciosa de dados |

### Coordenação Distribuída & Tuple Space

| Página | Hook |
|---|---|
| [[wiki/concepts/tuple-space]] | Memória associativa compartilhada — produtores publicam tuplas, consumidores retiram por casamento de padrão; a retirada atômica já é a exclusão mútua |
| [[wiki/concepts/linda-coordination-language]] | Linguagem de coordenação de Gelernter & Carriero (Yale, 1986) que introduziu o tuple space — base teórica de JavaSpaces e afins |
| [[wiki/concepts/object-space]] | Generalização do tuple space para objetos com comportamento — passivos enquanto no espaço, exclusão mútua embutida via remoção-no-acesso |
| [[wiki/concepts/javaspaces]] | Implementação Java do modelo, parte do Jini da Sun — nicho financeiro/telco, API write/read/take, padrão Master-Worker |
| [[wiki/concepts/master-worker-pattern]] | Master divide trabalho e publica no espaço compartilhado; workers genéricos leem, processam e escrevem de volta |
| [[wiki/concepts/memoria-compartilhada-distribuida]] | Ilusão de memória única compartilhada entre processos em máquinas diferentes — tuple space é a variante por casamento de padrão |
| [[wiki/concepts/blackboard-metaphor]] | Nome alternativo do tuple space — agentes independentes lendo/escrevendo num quadro-negro compartilhado, sem comunicação direta |
| [[wiki/concepts/space-based-architecture]] | Descendente do tuple space: unidades de processamento in-memory coordenadas por um espaço compartilhado, sem banco central no caminho crítico |

### AWS & Cloud

| Página | Hook |
|---|---|
| [[wiki/concepts/ec2]] | Building block básico de compute da AWS — paga por tempo de máquina alocada, não por computação realizada |
| [[wiki/concepts/amazon-s3]] | Object storage barato e quase ilimitado em volume, mas caro se acessado com muita frequência — não é banco de dados |
| [[wiki/concepts/ecs]] | Orquestração de containers/EC2 em cluster — simplifica escalar por demanda, mas escala custo junto |
| [[wiki/concepts/aws-fargate]] | Containers serverless — sem gerenciar EC2 diretamente, custo escala com uso mas pode ficar caro por workload |
| [[wiki/concepts/elastic-beanstalk]] | PaaS da AWS — configuração mais simples e custo mais atrativo que ECS manual para apps web simples, lock-in forte |
| [[wiki/concepts/aws-lambda]] | Menor unidade serverless — paga pelo tempo total de execução, incluindo espera ociosa por I/O, não só CPU |
| [[wiki/concepts/step-functions]] | Coordenação de workflow como máquina de estados — maior vendor lock-in entre os serviços do toolkit essencial |
| [[wiki/concepts/rds]] | Banco relacional gerenciado da AWS — só SQL, não cobre NoSQL |
| [[wiki/concepts/dynamodb]] | NoSQL key-value da AWS — hash key + sort key, latência muito baixa, Global Tables para escala mundial |
| [[wiki/concepts/vendor-lock-in-cloud]] | Quanto mais serviços proprietários de um provedor um sistema usa, mais caro migrar depois — gradiente de EC2 (baixo) a Step Functions (extremo) |
| [[wiki/concepts/infraestrutura-como-codigo]] | Tratar infra como código versionado/revisável em vez de clicar no console — versionamento, revisão, replicabilidade, automação |
| [[wiki/concepts/aws-cdk]] | TypeScript (ou outra linguagem geral) que sintetiza para CloudFormation — permite lógica condicional real na definição de infra |
| [[wiki/concepts/aws-cloudformation]] | Formato declarativo nativo AWS (YAML/JSON) agrupado em "stack" — artefato de fato aplicado por trás do CDK |
| [[wiki/concepts/aws-cloudfront]] | CDN global da AWS — serve conteúdo do POP mais próximo; também usada como camada de HTTPS na frente de um site estático no S3 |
| [[wiki/concepts/aws-route-53]] | DNS gerenciado da AWS — hosted zone (pública/privada), name servers, registros Alias/CNAME/A para apontar domínio a S3/CloudFront |
| [[wiki/concepts/certificado-ssl-acm]] | Certificado SSL emitido pelo ACM com validação por CNAME no DNS — prova de posse do domínio; anexado ao CloudFront para habilitar HTTPS |
| [[wiki/concepts/vpc]] | Rede isolada da AWS — subnets públicas/privadas, Security Groups; fundação de rede configurada logo após o IAM, antes de qualquer computação |
| [[wiki/concepts/aws-elasticache]] | Redis/Memcached gerenciado — cache sub-milissegundo, posicionado entre a computação e o RDS na arquitetura de referência |
| [[wiki/concepts/aws-sqs]] | Fila gerenciada — Standard (at-least-once) vs FIFO (exactly-once); desacoplamento simples, entrega para um consumidor por mensagem |
| [[wiki/concepts/aws-sns]] | Pub/sub gerenciado — entrega para todos os inscritos (fan-out), tipicamente múltiplas filas SQS no mesmo tópico |
| [[wiki/concepts/aws-cloudwatch]] | Hub de observabilidade nativo — métricas/logs/alarmes automáticos dos serviços AWS, X-Ray para tracing distribuído |
| [[wiki/concepts/localstack]] | Emula serviços AWS (DynamoDB, Lambda, S3...) localmente via Docker — desenvolvimento sem custo de nuvem, com fidelidade imperfeita ao comportamento real |

### Fundamentos de Backend (Request/Response ao Deploy)

| Página | Hook |
|---|---|
| [[wiki/concepts/requisicao-resposta]] | O idioma básico do backend — método, rota, headers, body de um lado; status code do outro |
| [[wiki/concepts/arquitetura-cliente-servidor]] | Fundamento pré-HTTP: onde termina o cliente e começa o servidor, como o browser se encaixa — falta comum até em devs experientes que só "entregam código" — stub |
| [[wiki/concepts/clr-e-garbage-collector]] | CLR/CTS/GC do .NET explicam boa parte dos problemas de performance em produção; estudar em paralelo com a prática, por demanda — stub |
| [[wiki/concepts/contrato-de-api]] | API como contrato entre cliente e servidor — permite mudar o backend por dentro sem quebrar quem consome |
| [[wiki/concepts/validacao-de-entrada]] | Nunca confiar no client — separação em camadas (controller/service/banco) evita regra de negócio espalhada |
| [[wiki/concepts/autenticacao-e-autorizacao]] | Duas perguntas diferentes: quem é você (autenticação) vs. o que você pode fazer (autorização) |
| [[wiki/concepts/modelagem-de-dados]] | Como o mundo real vira estrutura no banco — tradeoff entre modelar pouco (confuso) e normalizar demais (joins) |
| [[wiki/concepts/filas-e-workers]] | Desacoplar pedido de processamento pesado — riscos: job falha, processa 2x, fila cresce mais que o consumo |
| [[wiki/concepts/load-balancer]] | Distribui tráfego entre instâncias — L4 (cego, rápido) vs L7 (inspeciona HTTP, roteia por path/header) |
| [[wiki/concepts/reverse-proxy]] | Fica na frente da aplicação e repassa a requisição — só vira load balancer quando escolhe entre múltiplos destinos equivalentes |
| [[wiki/concepts/alta-disponibilidade]] | Sistema continua operacional mesmo com falhas de componente — redundância, health check, deploy gradual |
| [[wiki/concepts/tolerancia-a-falha]] | Topologia ativo-ativo — nós idênticos já servindo tráfego em paralelo, sem janela de failover perceptível; mais forte e mais cara que HA (ativo-passivo) |
| [[wiki/concepts/observabilidade]] | Entender o que acontece por dentro via logs (o quê), métricas (crescendo?) e traces (onde o tempo foi gasto) |
| [[wiki/concepts/sli]] | A métrica concreta (0–1 ou %) que mede qualidade do serviço — entrada do SLO |
| [[wiki/concepts/slo]] | Meta interna de confiabilidade sobre o SLI — fonte da verdade para decisões operacionais, não o SLA |
| [[wiki/concepts/sla]] | Contrato externo com penalidade — mesma promessa do SLO, mas entre empresas distintas, com consequência contratual |
| [[wiki/concepts/rto]] | Tempo de recuperação após desastre — imposto pela arquitetura escolhida, deve ser confrontado com custo de downtime do negócio |
| [[wiki/concepts/rpo]] | Dado tolerável de perda, medido pela distância até o último backup válido — tolerância varia radicalmente por domínio (financeiro vs. e-commerce vs. catálogo) |

### Idempotência & Deduplicação de Requests

| Página | Hook |
|---|---|
| [[wiki/concepts/idempotencia]] | Mesmo resultado não importa quantas vezes a operação executa — pré-requisito para retry seguro; chave gerada pelo servidor (hash dos campos) é mais robusta contra abuso que chave enviada pelo cliente; corrida entre tentativas concorrentes resolvida por INSERT atômico, não SELECT+INSERT |
| [[wiki/concepts/post-redirect-get]] | Redirect 303 após POST evita reenvio acidental de formulário — não protege contra reenvio via script, só via navegador |
| [[wiki/concepts/inbox-pattern]] | Complementar ao Outbox do lado de quem consome — tabela `inbox_events` com unique constraint por `provedor + event_id` impede reaplicar o efeito de um webhook ou evento reentregue |

### Estratégias de Deploy

| Página | Hook |
|---|---|
| [[wiki/concepts/deploy-vs-release]] | Deploy é colocar o código na máquina; release é ligar o comportamento para o usuário — dois eventos separáveis via feature flag ou tráfego direcionado |
| [[wiki/concepts/ci-cd]] | CI/Continuous Delivery/Continuous Deployment — três níveis pela decisão de quando ir para produção; "Deployment Pipeline" é termo de Martin Fowler: estágios progressivos por confiança |
| [[wiki/concepts/pipeline-de-ci]] | Estrutura concreta de 7 estágios (lint → build → integration → security gates) que implementa o princípio de estágios progressivos de Fowler |
| [[wiki/concepts/deploy-strategies]] | Comparativo de todas as estratégias — Recreate, Rolling, Blue/Green, Canary, A/B, Shadow — rollback, custo e quando usar cada uma |
| [[wiki/concepts/recreate-deployment]] | Desliga a instância antiga e sobe a nova — mais simples, mas downtime inevitável na janela entre shutdown e start |
| [[wiki/concepts/rolling-update]] | Substituição gradual pod a pod — nativo no Kubernetes, tráfego misto exige compatibilidade de API e banco |
| [[wiki/concepts/blue-green-deploy]] | Dois ambientes em paralelo, troca atômica no load balancer — rollback instantâneo, custo 2x durante a transição |
| [[wiki/concepts/canary-release]] | Percentual pequeno de tráfego vai para a versão nova para reduzir risco técnico — requer observabilidade madura |
| [[wiki/concepts/ab-testing-deployment]] | Split de tráfego como o Canary, mas para validar hipótese de negócio (conversão, receita) em vez de risco técnico |
| [[wiki/concepts/shadow-deployment]] | Tráfego real duplicado para a v2 sem que nenhum usuário veja a resposta — valida com dados de produção, risco zero |
| [[wiki/concepts/zero-downtime-deploy]] | Estratégia de tráfego + migrations backward compatible via Expand-Contract — nunca migrar schema e código no mesmo deploy |
| [[wiki/concepts/feature-flags]] | Ativa/desativa funcionalidades em produção sem novo deploy — o mecanismo mais comum para separar deploy de release |
| [[wiki/concepts/systemd]] | Init system do Linux (PID 1) — mantém o processo da aplicação vivo entre trocas de tráfego, independente do roteamento |
| [[wiki/concepts/coolify]] | PaaS self-hosted sobre Docker/Traefik — auto-update semanal do proxy é conveniente até uma versão bugada derrubar tudo sozinha |
| [[wiki/concepts/devops-culture]] | Nota de rodapé de Fowler: "devops" não deve se limitar a dev+ops — inclui testers, times de banco de dados e qualquer grupo necessário para produção; um dos dois requisitos de Continuous Delivery |

### Realtime & Comunicação

| Página | Hook |
|---|---|
| [[wiki/concepts/server-sent-events]] | Conexão HTTP mantida aberta, servidor→cliente; formato `data`/`event`, Redis Pub/Sub para escalar, erro comum de polling disfarçado |
| [[wiki/concepts/websocket-vs-polling]] | Polling, long polling, SSE e WebSocket comparados — trade-offs de latência, overhead e bidirecionalidade |

### Cache & Redis

| Página | Hook |
|---|---|
| [[wiki/concepts/redis]] | Banco NoSQL in-memory chave-valor — sub-milissegundo, single CPU, escala horizontal via cluster |
| [[wiki/concepts/cache]] | Guardar dados em memória para resposta rápida — hierarquia L1→L4, padrões e quando não usar |
| [[wiki/concepts/cache-vs-buffer]] | Cache (reutilização, olha pro passado) vs. buffer (diferença de velocidade produtor/consumidor, olha pro presente) — mesma implementação, motivos opostos; buffer pool é cache apesar do nome |
| [[wiki/concepts/buffer]] | Área temporária que absorve diferença de velocidade produtor/consumidor — I/O de hardware, filas de mensagem, buffer de streaming; dado é descartado após consumo, não reutilizado |
| [[wiki/concepts/cache-aside]] | Lazy Loading: tenta cache, em miss vai ao banco com TTL — análogo ao padrão Flyweight |
| [[wiki/concepts/feature-flag]] | Interruptores de funcionalidade em runtime — Redis é ideal pela latência mínima no fluxo de execução |
| [[wiki/concepts/banco-in-memory]] | Armazenamento primário em RAM — Redis, persistência RDB/AOF opcional |
| [[wiki/concepts/escalabilidade-horizontal]] | Mais máquinas ao invés de mais recursos na mesma — NoSQL e Redis cluster como caso principal |
| [[wiki/concepts/tradeoff-de-cache]] | Cache sempre adiciona complexidade — invalidação, sincronismo e consistência eventual como custos |

### Bancos de Dados & SQL

| Página | Hook |
|---|---|
| [[wiki/concepts/orm]] | ORM não elimina SQL, gera SQL por baixo dos panos — abstração, não substituição |
| [[wiki/concepts/database-migration]] | Migrate up/down versionado sequencialmente — via SQL cru ou derivado do estado final do schema por uma ORM |
| [[wiki/concepts/drizzle-orm]] | ORM mínima TypeScript próxima de SQL puro — schema declarado gera migration automaticamente via `drizzle-kit generate`; relational queries (`with:`) inspiradas em GraphQL |
| [[wiki/concepts/n-plus-one]] | 1 query para uma lista + N queries adicionais, uma por item — entre backend↔banco (lazy loading de ORM) e entre frontend↔backend (via API); mesma solução: JOIN/prefetch ou pedir a estrutura de uma vez |
| [[wiki/concepts/domain-specific-language]] | DSL para banco de dados quase sempre é wrapper em cima de SQL; Datalog do Datomic é a exceção real |
| [[wiki/concepts/mysql]] | InnoDB, gap locking, estoque como linhas físicas vs coluna numérica, diagnóstico por tempo de conexão segurada |
| [[wiki/concepts/skip-locked]] | `SELECT FOR UPDATE SKIP LOCKED` — fila de jobs e reserva de estoque de alta concorrência sem broker externo |
| [[wiki/concepts/grande-rollback]] | Tendência de empresas em escala abandonando Redis/brokers por primitivas do banco relacional — Shopify e 37signals |
| [[wiki/concepts/solid-queue]] | Fila de background jobs da 37signals 100% sobre banco relacional, sem Redis nem Kafka |
| [[wiki/concepts/acid]] | Atomicidade, Consistência, Isolamento, Durabilidade — garantias fortes dos bancos relacionais |
| [[wiki/concepts/base-basically-available-soft-state-eventual]] | O contraponto de ACID — disponibilidade e escala em troca de consistência eventual |
| [[wiki/concepts/relational-vs-nosql]] | Não existe escolha universal; trade-offs de consistência, queries, escala e schema por tipo de banco |
| [[wiki/concepts/database-transactions]] | Mecanismo que garante atomicidade — `$transaction` como invocação do contrato ACID |
| [[wiki/concepts/database-index]] | Estrutura (B-tree/hash/GIN/espacial) que acelera queries e garante unicidade ao custo de overhead em escritas |
| [[wiki/concepts/consistency-models]] | Espectro de Linearizability a Eventual Consistency — o que um cliente pode observar após uma escrita |
| [[wiki/concepts/stored-procedure]] | Lógica armazenada e executada no banco — mover regra de negócio pra lá compensa em agregação de grande volume, mas com moderação |
| [[wiki/concepts/materialized-view]] | View com resultado persistido em disco — meio-termo entre SQL cru repetido e stored procedure |
| [[wiki/concepts/postgresql]] | Processo por conexão (não thread) + PgBouncer obrigatório; até 50% mais rápido que MySQL em cargas analíticas |
| [[wiki/concepts/oracle-database]] | RAC multiplica sessões horizontalmente; Flashback Query, licenciamento por núcleo custa milhões/ano |
| [[wiki/concepts/sql-server]] | Escolha operacional (não técnica) quando a empresa já vive no ecossistema Windows/.NET/Power BI |
| [[wiki/concepts/sqlite]] | Biblioteca embarcada, arquivo único, lock global de escrita — não substituto de banco cliente-servidor |
| [[wiki/concepts/mongodb]] | Documento BSON sem esquema fixo; sem JOIN nativo; complementa o relacional, não substitui |
| [[wiki/concepts/criterios-de-escolha-de-banco-de-dados]] | Framework de 8 critérios além do tipo do dado (schema, acesso, leitura/escrita, transacional/storage, consistência, latência, escalabilidade, custo) para escolher banco em entrevista/produção |
| [[wiki/concepts/toast-postgresql]] | Mecanismo do Postgres para colunas grandes demais para uma página (8 KB) — move valor pra tabela auxiliar; impacta performance, não custo direto da operação |
| [[wiki/concepts/full-text-search]] | Índice invertido dedicado (`FULLTEXT`/`MATCH AGAINST` no MySQL, `tsvector`/`GIN` no Postgres) — resolve relevância e performance onde `LIKE '%termo%'` falha nos dois eixos |
| [[wiki/concepts/indice-invertido]] | Palavra → lista de IDs onde ela ocorre; estrutura por baixo de todo Full-Text Search, de `FULLTEXT INDEX` a Lucene |
| [[wiki/concepts/like-wildcard]] | `LIKE '%termo%'` — antipattern de busca: substring de caracteres em vez de palavra, e full table scan em vez de índice |
| [[wiki/concepts/buffer-pool]] | Cache de páginas em memória do banco — buffer hit/miss e dirty pages que aguardam persistência assíncrona |
| [[wiki/concepts/write-ahead-log]] | WAL: log escrito antes da página final — commit responde assim que o log é gravado, não quando o disco é atualizado |
| [[wiki/concepts/mvcc]] | Múltiplas versões de uma linha em paralelo — leitura e escrita concorrentes sem lock mútuo |
| [[wiki/concepts/isolation-levels]] | Read Committed vs. Repeatable Read vs. Serializable — qual versão dos dados uma transação enxerga |
| [[wiki/concepts/database-recovery]] | Checkpoint limita o WAL a reler; recovery reaplica confirmadas e descarta incompletas após uma queda |
| [[wiki/concepts/database-branching]] | Banco de dados isolado por branch de código via copy-on-write (Neon, PlanetScale) — evita colisão de schema entre migrations concorrentes num banco de teste compartilhado |

### Arquitetura Backend & Event-Driven

| Página | Hook |
|---|---|
| [[wiki/concepts/cell-based-architecture]] | Clonar a infraestrutura inteira por "célula" de usuários (não só o banco) para limitar blast radius — Scalability Units do Nubank como caso real: 20 shards, cada um uma cópia completa da stack |
| [[wiki/concepts/event-sourcing]] | Persistir eventos imutáveis em vez de estado — replay para calcular estado atual; auditoria nativa |
| [[wiki/concepts/cqrs]] | Separar modelos de escrita e leitura — write emite eventos, read mantém projeções otimizadas |
| [[wiki/concepts/task-based-ui]] | UI orientada à intenção do usuário (ex.: `CancelarPedido`), não a um CRUD genérico — dá sentido ao lado Command do CQRS |
| [[wiki/concepts/command-bus]] | Roteia um Command até seu handler; regra central: nunca retorna dados, no máximo um ID |
| [[wiki/concepts/ddd]] | Domínio no centro, adapters na borda — aggregates, domain events, bounded context |
| [[wiki/concepts/bounded-context]] | Fronteira onde um modelo de domínio é válido; para Fowler, é também o escopo correto de aplicação do CQRS — nunca o sistema inteiro |
| [[wiki/concepts/application-boundary]] | Aplicações são construções sociais — devs, negócio e orçamento enxergam "uma unidade única" de formas diferentes; fronteira real é política, não técnica |
| [[wiki/concepts/plataforma-digital]] | Definição de Bottcher: fundação self-service de APIs/ferramentas/serviços organizada como **produto interno atraente**; escolhida, não imposta |
| [[wiki/concepts/backlog-coupling]] | Quando um item de um time depende do backlog de outro — tarefas "10-12x mais lentas"; o problema que a plataforma resolve via self-service |
| [[wiki/concepts/sensible-defaults-paved-road]] | Padrões sensatos (sobrescrevíveis) que reconciliam autonomia e consolidação sem mandato; Netflix chama de *paved road* (quem sai paga o custo) |
| [[wiki/concepts/plataforma-como-produto]] | Tratar a plataforma como produto interno com usuários; só mandato falha (monopólio) — teste: mais fácil consumir do que construir a própria |
| [[wiki/concepts/you-build-it-you-run-it]] | Quem constrói também opera e fica on-call; aplica-se a times de aplicação e de plataforma — DevOps não é um cargo/silo |
| [[wiki/concepts/datomic]] | Banco de dados imutável com time-travel — append-only, datoms, snapshots; fundação do Nubank |
| [[wiki/concepts/ledger-imutavel]] | Saldo = soma de transações; nunca UPDATE em entradas financeiras — padrão fintech obrigatório |
| [[wiki/concepts/programacao-funcional]] | Imutabilidade + funções puras + efeitos explícitos — paradigma que elimina complexidade acidental |
| [[wiki/concepts/imutabilidade]] | Valores que não mudam após criados — elimina bugs de estado compartilhado |
| [[wiki/concepts/efeitos-colaterais]] | Tudo que uma função faz além de retornar valor — devem ser explícitos e isolados nas periferias |
| [[wiki/concepts/complexidade-acidental]] | Complexidade que vem de implementação, não do problema — Out of the Tar Pit; mutabilidade é a maior fonte |
| [[wiki/concepts/api-gateway]] | Ponto único de entrada externo — roteamento, auth de borda, mapeamento de payload entre protocolos; single point of failure por natureza, mitigado com escala horizontal e observabilidade |
| [[wiki/concepts/bff-pattern]] | API Gateway especializado por tipo de cliente — resolve over-fetching/under-fetching agregando dados exatamente no formato que aquele frontend precisa |
| [[wiki/concepts/api-composition]] | API Composer orquestra múltiplas chamadas em paralelo (fan-out) e devolve um único resultado lapidado — técnica central por trás de BFFs e agregação de endpoints |
| [[wiki/concepts/graphql]] | Cliente pede a estrutura de dados exata que quer numa única query — criado pela Meta para resolver N+1/over-under-fetching entre múltiplos frontends; sempre POST por limite de tamanho de URL |
| [[wiki/concepts/microsservicos]] | Decomposição por bounded context, não por camada técnica; monolito modular é o ponto de partida correto para ~90% dos casos; estudar o estilo funciona como eixo de aprendizado que amarra circuit breaker, saga, observabilidade e mensageria |
| [[wiki/concepts/monolito-modular]] | Um artefato/banco/runtime dividido em módulos de fronteira explícita que se comunicam por contratos (Ports & Adapters), não por chamadas de função — captura o isolamento dos microsserviços sem o custo de rede; etapa entre MVP e empresa madura que facilita a extração tardia |
| [[wiki/concepts/monolith-first]] | Princípio de Fowler: não comece um projeto novo com microsserviços — quase toda história bem-sucedida começou como monolito que cresceu e foi quebrado depois; monolito modular primeiro, extrair só com necessidade real e domínio maduro |
| [[wiki/concepts/servicos-de-dominio]] | Granularidade intermediária entre monolito único e microsserviços: monolitos menores agrupados por domínio inteiro, custo e escala médios |
| [[wiki/concepts/composicao-de-modulos]] | Monorepo com `packages/` (módulos de domínio puros) + `apps/` (bootstraps) recombináveis — infinitas composições de módulos a partir de um único codebase, sem multiplicar repositórios/pipelines |
| [[wiki/concepts/monorepo-backend]] | Estrutura `apps/`+`packages/` no backend (NX/Turborepo) — base sobre a qual composição de módulos se apoia; equivalente backend de monorepo-frontend |
| [[wiki/concepts/arquitetura-modular]] | Múltiplos monolitos/apps recombinando módulos de domínio via monorepo — nível acima do monolito modular único; microsserviços não compõem, módulos compõem; 10 princípios nomeados (Valdemar Neto) |
| [[wiki/concepts/tipos-de-modulos]] | Três tipos de módulo (Valdemar Neto): domínio (billing/content/identity), infraestrutura pura (HTTP/logger/persistência, reusável), feature (evitado — perde bounded context) |
| [[wiki/concepts/microservice-premium]] | Termo de Fowler para o custo estrutural de operar microsserviços (rede, deploys independentes, observabilidade distribuída) — só compensa quando o sistema é complexo o suficiente para superar esse custo |
| [[wiki/concepts/grpc]] | RPC binário do Google sobre HTTP/2 + Protobuf — 3-10x menor que JSON; padrão comum é HTTP na borda (clientes/frontend) e gRPC para comunicação serviço-a-serviço interna |
| [[wiki/concepts/arquitetura-de-sacrificio]] | Escolher *deliberadamente* uma arquitetura que você vai descartar quando o produto crescer (Fowler): descartar código não é fracasso; priorize flexibilidade cedo, preserve qualidade interna/modularidade, prefira monolito a microsserviços como sacrifício e deixe quem escreveu decidir a hora de sacrificar |
| [[wiki/concepts/monolito]] | Aplicação de artefato único, deploy único — simples e suficiente para MVPs (e muito além), mas degenera em código espaguete sem disciplina de fronteiras |
| [[wiki/concepts/code-espaguete]] | Código acoplado em cadeia sem fronteiras claras; microsserviços o impedem por impossibilidade estrutural, monolito modular por contratos entre módulos |
| [[wiki/concepts/separation-of-concerns]] | Cada parte cuida de uma responsabilidade distinta com interação explícita — o que os contratos entre módulos garantem |
| [[wiki/concepts/encapsulamento]] | Objetivo real não é esconder atributos: é impedir que o objeto entre em estado inválido — `private` é a ferramenta, a invariante protegida é o fim; encapsulamento ≠ acesso (getter/setter) |
| [[wiki/concepts/modelo-de-dominio-anemico]] | Anti-padrão: classe com dados e setters puros, regras de negócio de fora — objeto que é estrutura de dados disfarçada; o oposto do domínio rico |
| [[wiki/concepts/database-per-service]] | Banco isolado por microsserviço resolve deadlock de banco compartilhado, mas cria problema de atomicidade entre serviços — motiva 2PC/Saga |
| [[wiki/concepts/event-driven-architecture]] | Comunicação via eventos publicados/reagidos em vez de chamadas síncronas — base do Saga coreografado e da propagação write→read em CQRS |
| [[wiki/concepts/dual-write-problem]] | "Bug da escrita dupla": escrever no banco e publicar evento não são atômicos por padrão — risco central de sincronizar CQRS via eventos, resolvido pelo Outbox Pattern |
| [[wiki/concepts/soap]] | Protocolo XML de 1998 com contrato rígido via WSDL; sobrevive em bancos, seguradoras e NF-e mesmo após REST+JSON dominar APIs novas |
| [[wiki/concepts/xml-extensible-markup-language]] | Formato de dados estruturado de 1998, espinha dorsal da tecnologia corporativa pré-JSON; ainda essencial em Office, Java, config e NF-e |
| [[wiki/concepts/esb-enterprise-service-bus]] | Barramento central de integração pré-microsserviços — "smart endpoints, dumb pipes" nasceu como reação a ele; ainda essencial em empresas com grande legado |
| [[wiki/concepts/jquery]] | Biblioteca JS de 2006 que unificou DOM/eventos entre navegadores; raramente escolhida hoje mas ainda mantida ativamente em 2026 |
| [[wiki/concepts/cobol]] | Linguagem de 1959 que sustenta o sistema financeiro mundial (Pix incluso); modernização se dá pela borda (API/filas), não por reescrita |
| [[wiki/concepts/mainframe]] | Origem das primeiras APIs (anos 60-70) — rotinas/bibliotecas locais do SO num único computador de grande porte, sem qualquer noção de rede |
| [[wiki/concepts/mercado-de-trabalho-mainframe-cobol]] | 91% dos empregadores de mainframe contratando para posições novas, 79% buscando mid-level — dados de quatro pesquisas de mercado, não só percepção |
| [[wiki/concepts/modernizacao-de-mainframe]] | Tendência real não é substituir o mainframe, é integrá-lo com nuvem híbrida/API/DevOps (Kyndryl) — mainframe continua ligado |
| [[wiki/concepts/windows-api]] | WinAPI da Microsoft (anos 80) — primeira base comum de janelas/botões/gráficos/entrada para todo dev de Windows, fim da reinvenção da roda por jogo |
| [[wiki/concepts/posix]] | Padrão de portabilidade entre Unix (fim dos anos 80) — mesmo problema que a WinAPI resolvia no Windows, resolvido do lado da fragmentação entre fabricantes Unix |
| [[wiki/concepts/corba-rmi]] | Primeira geração de APIs remotas (anos 90) — comunicação entre processos via rede, "same-platform" e complexa demais para Java/C++/.NET interoperarem de verdade; antecessor direto do SOAP |
| [[wiki/concepts/api-economy]] | API como estratégia de negócio, não só ferramenta técnica — duas ondas: abertura pública (eBay/Amazon/Salesforce, anos 2000) e API-como-produto (Stripe/Twilio/SendGrid, anos 2010) |

### Boas Práticas de Engenharia

| Página | Hook |
|---|---|
| [[wiki/concepts/logging-estruturado]] | Logs com contexto (user_id, trace_id, error) — a diferença entre "vejo o problema" e "3h chutando" |
| [[wiki/concepts/boy-scout-rule]] | Deixe o código um pouco mais limpo a cada mudança — estratégia de pagamento contínuo de dívida técnica inadvertida |
| [[wiki/concepts/codigo-para-o-mantenedor]] | Escreva pensando em quem vai manter, inclusive você mesmo no futuro — vale também para código gerado por IA |
| [[wiki/concepts/fazer-a-coisa-mais-simples-que-poderia-funcionar]] | Princípio de XP: resolva com a solução mais simples válida agora, refatore depois se necessário |
| [[wiki/concepts/quadrante-de-fowler]] | Dois eixos: Deliberado/Inadvertido × Prudente/Imprudente; só Prudente+Deliberado é aceitável |
| [[wiki/concepts/fatores-nao-tecnicos-qualidade-de-codigo]] | Código ruim não é sempre dev ruim — pressão de prazo, contexto do projeto, conhecimento incompleto e incentivos organizacionais moldam a entrega mesmo de bons profissionais |
| [[wiki/concepts/julgar-codigo-fora-de-contexto]] | Comparar código legado com o que se escreveria "do zero hoje" é injusto — ignora restrições reais (dependências, contratos, decisões anteriores) que o código imaginado nunca encontraria |
| [[wiki/concepts/debt-ratio-sqale]] | `remediation cost / development cost` — fórmula SQALE por trás do percentual de dívida técnica reportado por ferramentas como SonarQube |
| [[wiki/concepts/hotspot-analysis]] | Complexidade ciclomática × code churn — hotspot real é a interseção, não cada métrica isolada; 80% da dor vem de 20% dos arquivos |
| [[wiki/concepts/paid-framework]] | Performance/Architectural/Integration/Dependency — mnemônico rápido de priorização de dívida técnica sem ferramenta de análise |
| [[wiki/concepts/refactor-vs-rewrite-matrix]] | Valor de negócio × risco técnico decide entre refatorar, reescrever, conviver ou depreciar um item de dívida técnica |
| [[wiki/concepts/ciclo-de-mudanca-de-arquitetura]] | AS-IS → TO-BE → POC (testada na escala real) → coexistência com o legado → novo AS-IS — pular etapa é a causa mais comum de retrabalho caro numa mudança de arquitetura |
| [[wiki/concepts/strangler-fig-pattern]] | Transform/Coexist/Eliminate: substitui sistema legado incrementalmente via proxy de roteamento, sem reescrita big bang; CDC para dados compartilhados durante a transição |
| [[wiki/concepts/inventario-e-custo]] | Princípio toyotista (Reinertsen): trabalho não concluído é custo, não neutro — aplicado a PR aberto (código parado = dinheiro parado), justifica revisão diária/2x-dia |
| [[wiki/concepts/complexidade-como-estrategia]] | Três estágios: inconsciente → aparência → sabotagem — criar código incompreensível para se tornar insubstituível |
| [[wiki/concepts/ciclo-da-desgraca-software]] | Espiral reescrita→mesmo problema→dois sistemas; alternativa: refatoração incremental com strangler fig |
| [[wiki/concepts/folga-de-capacidade-slack]] | Nunca alocar 100% da capacidade — ~20% de folga absorve o imprevisto sem forçar emissão de dívida técnica (Reinertsen, teoria de filas) |
| [[wiki/concepts/feature-freeze]] | Semana sem features novas para repaginar arquitetura, pagar dívida e consertar testes flaky — respiro pontual vs. code freeze (só testar) |
| [[wiki/concepts/bus-factor]] | Quantas pessoas precisariam sair para o conhecimento crítico se perder; o "Dev Gandalf" (bus factor = 1) é sintoma de código não-modificável, não solução |
| [[wiki/concepts/pitfalls-de-linguagem]] | Armadilhas que existem na linguagem mas não devem ser usadas — descobertas pelo uso, não pelo estudo teórico |
| [[wiki/concepts/dizer-sim-para-tudo]] | Dizer sim para tudo fragmenta foco e inibe surgimento de líderes — promessa é dívida, tempo estoura |
| [[wiki/concepts/definicao-de-pronto]] | Código que só funciona não está pronto — legível + testado + documentado + revisado por regra de negócio |
| [[wiki/concepts/testar-proprio-codigo]] | Testar só o caminho feliz é concordar com a própria opinião — testes automatizados cobrem erro e happy path |
| [[wiki/concepts/atomic-commits]] | Commit atômico = alteração + teste que a valida juntos — unidade funcional, não diário de mudanças |
| [[wiki/concepts/rebase-vs-merge]] | Rebase reescreve SHAs para um histórico linear (ótimo para bisect/blame, perigoso em branch compartilhada); merge preserva o histórico real com um commit de dois pais — regra prática: rebase local antes do PR, merge para integrar |
| [[wiki/concepts/git-flow]] | Modelo de branching de Driessen (2010) com `develop`/`release`/`hotfix` de vida longa — criticado por Lucas Montano como "farsa"/cargo cult elevado a "padrão industrial" por influenciadores; muito mais contras que prós para times pequenos, inadequado para deploy contínuo |
| [[wiki/concepts/trunk-based-development]] | Uma única branch de vida longa (`main`) como fonte de verdade, contraposta ao Git Flow; variante rebase-flow de Lucas Montano (só-`main` + single command deploy + dono por entrega + rebase → fast-forward) funciona em times pequenos mas não escala (ownership centralizado = bus factor) |
| [[wiki/concepts/checklist-primeiro-dia-projeto]] | Seis etapas do dia 1 de uma codebase nova — deploy, ORM/migrations e testes resolvidos antes de qualquer feature, quando o custo de errar ainda é baixo |
| [[wiki/concepts/escolha-de-stack]] | Aprender vs. monetizar como eixo central da escolha de stack; framework batteries-included acelera SaaS solo |
| [[wiki/concepts/triade-retorno-risco-liquidez]] | Retorno, risco e liquidez nunca são bons ao mesmo tempo — modelo de investimentos generalizado para qualquer decisão da vida |
| [[wiki/concepts/avaliar-hype-tecnologico]] | Adotar tecnologia hype é risco alto + liquidez baixa; só compensa se o retorno for proporcionalmente alto — caso Node.js no Pagar.me vs. C# na Stone |
| [[wiki/concepts/modulo-profundo]] | Deep module (Ousterhout): poucos módulos grandes com interface simples escondendo complexidade — o oposto de muitos módulos rasos que a IA produz por padrão |
| [[wiki/concepts/modelo-cascata-vs-desenvolvimento-incremental]] | Waterfall falha para software porque é impossível visualizar o design inteiro antes de construir — design incremental corrige o design cedo, enquanto o sistema ainda é pequeno |
| [[wiki/concepts/red-flags-de-design]] | Sinal de que um trecho de código é mais complicado do que precisa — melhor exercitado no código de outra pessoa via code review, não no próprio; catálogo completo dos 14 red flags do livro |
| [[wiki/concepts/code-smells]] | Linhagem Fowler equivalente aos red flags de Ousterhout: sinal de que o código talvez esteja deteriorando, não prova determinística; catálogo de 9 smells julgados por compreensão/testabilidade/acoplamento/coesão/modularidade/manutenção |
| [[wiki/concepts/god-object]] | Classe que sabe e faz demais, violando SRP — nasce por degradação incremental sprint a sprint; corrigida via composição/injeção de serviços especializados, não reescrita |
| [[wiki/concepts/feature-envy]] | Uma classe acessando dados internos de outra (ou de uma cadeia de outras) para fazer um cálculo que não é sua responsabilidade — acoplamento "content" mais severo que espaguete comum |
| [[wiki/concepts/data-clumps]] | Variáveis que sempre viajam juntas (nome/email/idade) passadas soltas como parâmetros em vez de agrupadas num tipo — baixa coesão por falta de agrupamento |
| [[wiki/concepts/primitive-obsession]] | Representar conceitos de domínio (e-mail, dinheiro) como string/int crus em vez de tipo dedicado — validação duplicada ou inconsistente por falta de garantia por construção |
| [[wiki/concepts/dry]] | Don't Repeat Yourself sem dogmatismo: repetição pequena é tolerável, abstração prematura sobre duplicação instável costuma ser pior que a duplicação em si |
| [[wiki/concepts/ocultamento-de-informacao]] | Information hiding ([[wiki/entities/david-parnas\|Parnas]], 1972): cada módulo esconde decisões de design; o vazamento ocorre pela interface ou pela porta dos fundos, e a [[wiki/concepts/decomposicao-temporal\|decomposição temporal]] é uma causa comum; `private` não basta |
| [[wiki/concepts/definir-erros-para-fora-da-existencia]] | Redesenhar a semântica de uma operação para que a condição de erro deixe de existir — Tcl `unset`, deleção de arquivo Unix vs. Windows, `substring` do Java; +mascarar, agregar, travar |
| [[wiki/concepts/comentarios-como-ferramenta-de-design]] | Escrever o comentário de interface antes do código expõe cedo se a abstração é boa; discordância explícita de Ousterhout com Clean Code ("comments are always failures") |
| [[wiki/concepts/projetar-duas-vezes]] | Comparar ao menos duas alternativas radicalmente diferentes antes de escolher — mesmo quando a primeira parece óbvia; hábito difícil para quem sempre acertou de primeira |
| [[wiki/concepts/decidir-o-que-importa]] | Separar o que importa do que não importa e estruturar o sistema em torno disso — alavancagem, prominência, repetição, centralidade; "bom gosto" como habilidade central de design |
| [[wiki/concepts/lentes-de-codigo]] | Acoplamento, abstração e estado não são termos para decorar — são lentes que revelam se o código é bom ou só funciona; central para avaliar código gerado por IA |
| [[wiki/concepts/acoplamento]] | Grau de dependência entre partes — quanto uma mudança em A força mudança em B; god function vs. funções separadas por responsabilidade |
| [[wiki/concepts/metricas-de-acoplamento]] | Torna o acoplamento mensurável (Uncle Bob): aferente Ca / eferente Ce, abstração `A`, instabilidade `I = Ce/(Ca+Ce)`, distância da sequência principal `D = \|A+I−1\|`; zona de dor (concreto+rígido) vs. zona de inutilidade (abstrato+instável) |
| [[wiki/concepts/abstracao]] | Esconder o que não precisa ser visto atrás de um contrato — troca de implementação (banco → API) sem tocar no código consumidor |
| [[wiki/concepts/coesao]] | Quanto as responsabilidades dentro de uma unidade estão relacionadas entre si — alta coesão interna + baixo acoplamento externo é o alvo |
| [[wiki/concepts/single-responsibility]] | Uma unidade deve ter uma única razão para mudar — o critério é o ator que causa a mudança, não o número de linhas |
| [[wiki/concepts/single-responsibility-principle]] | SRP com a analogia da máquina de lavar: um componente no lugar errado "mancha" o comportamento de todos os outros |
| [[wiki/concepts/open-closed-principle]] | Aberto para extensão, fechado para modificação — exemplo do processador de pagamentos e do ORM |
| [[wiki/concepts/liskov-substitution-principle]] | Subclasse deve substituir a base sem quebrar o esperado — exemplo Ave/Pica-pau/Pinguim mostra abstração no nível errado |
| [[wiki/concepts/interface-segregation-principle]] | Não force o cliente a depender de método que não usa — segregar em interfaces menores |
| [[wiki/concepts/dependency-inversion-principle]] | Depender de abstração (soquete/interface), não de implementação concreta fundida ao objeto |
| [[wiki/concepts/efeito-colateral]] | O que uma função muda além do que retorna — o objetivo não é eliminar efeitos, é isolá-los e torná-los explícitos |
| [[wiki/concepts/estado-compartilhado]] | Múltiplas funções lendo/mutando o mesmo estado tornam debugging impossível em escala — solução: funções que recebem estado e retornam novo estado |

### Anti-bot & CAPTCHA

| Página | Hook |
|---|---|
| [[wiki/concepts/captcha]] | Teste automático humano vs. máquina; requisitos de 2003 e prazo de validade inerente |
| [[wiki/concepts/recaptcha]] | v1 (voto de palavras p/ NYT), "Não sou um robô", v3 (score 0–1) |
| [[wiki/concepts/teste-de-turing]] | Jogo da imitação de Turing; CAPTCHA é sua versão invertida |
| [[wiki/concepts/ocr]] | Reconhecimento óptico de caracteres; origem e morte do CAPTCHA de texto |
| [[wiki/concepts/bot-detection]] | Camadas de detecção de automação e seus limites |
| [[wiki/concepts/seguranca-por-obscuridade]] | Segurança dependente do sigilo do algoritmo (reCAPTCHA v3, FunCaptcha) |
| [[wiki/concepts/cloudflare-turnstile]] | CAPTCHA não interativo da Cloudflare: prova de navegador real |
| [[wiki/concepts/proof-of-work]] | Nonce com hash de zeros à esquerda; custo por força bruta |
| [[wiki/concepts/proof-of-space]] | Tabela em memória + consulta aleatória; RAM não escala barato |
| [[wiki/concepts/funcaptcha]] | CAPTCHA 3D do Roblox (Arkose): 1.200+ variações + telemetria |
| [[wiki/concepts/servico-de-resolucao-de-captcha]] | Humanos resolvendo CAPTCHA por API (2Captcha): contorno por custo |

### Segurança de APIs & Arquitetura

| Página | Hook |
|---|---|
| [[wiki/concepts/ssh]] | Chave privada nunca sai da origem, pública vai pro `authorized_keys` do destino — acesso é unidirecional por par de chaves, `~/.ssh/config` cria aliases |
| [[wiki/concepts/hardening-de-servidor]] | Reduzir superfície de um host desativando o que não é necessário — presets escalonados (paranoico/equilibrado/básico) para SSH e afins |
| [[wiki/concepts/gatekeeper-pattern]] | Ponto único de entrada obrigatório — centraliza autenticação, rate limiting e logging, reduz superfície de ataque |
| [[wiki/concepts/valet-key-pattern]] | Credencial temporária de escopo mínimo — cliente acessa recurso diretamente sem a API virar proxy |
| [[wiki/concepts/token-relay-pattern]] | Identidade do usuário viaja por todos os saltos internos — autorização fina em cada serviço |
| [[wiki/concepts/attack-surface]] | Conjunto de pontos de entrada exploráveis — quanto menor, mais fácil de defender |
| [[wiki/concepts/defense-in-depth]] | Múltiplas camadas independentes — se uma falha, as outras contêm o dano |
| [[wiki/concepts/waf]] | Filtro de borda HTTP — bloqueia OWASP Top 10 e DDoS antes de chegar na aplicação |
| [[wiki/concepts/ddos-syn-flood]] | Handshake TCP nunca completado em massa esgota recursos do servidor — SYN cookies adiam alocação de memória, Under Attack Mode é a camada que falta mesmo com CDN configurado |
| [[wiki/concepts/principio-do-menor-privilegio]] | Permissão exata e nada mais — limita o raio de explosão quando um componente é comprometido |
| [[wiki/concepts/secure-by-default]] | Estado padrão é o mais seguro — fail-secure, confirmação explícita para ações destrutivas |
| [[wiki/concepts/sql-injection]] | Input não sanitizado executado como SQL — Bobby Tables; prevenção: queries parametrizadas |
| [[wiki/concepts/xss]] | Injeção de JavaScript no browser da vítima — mesma classe do SQLi, contexto HTML/JS |
| [[wiki/concepts/dvwa]] | Laboratório deliberadamente vulnerável — quatro níveis por falha, de "nenhum filtro" a "sanitização real", ensina blocklist vs. defesa de fato |
| [[wiki/concepts/bug-bounty]] | Recompensa por reportar falha real dentro de escopo autorizado — versão legal e monetizável de procurar vulnerabilidades |
| [[wiki/concepts/cors-misconfiguration]] | `Access-Control-Allow-Origin: *` + `Allow-Credentials: true` permite requisições autenticadas de qualquer site na internet |
| [[wiki/concepts/timing-attack]] | Tempo de resposta como canal de informação — variação de latência revela segredos |
| [[wiki/concepts/sast]] | Análise estática de segurança no código — detecta padrões vulneráveis antes do deploy |
| [[wiki/concepts/secret-scanning]] | Detecção automatizada de credenciais commitadas: pre-commit (Gitleaks), CI/CD (Gitleaks + TruffleHog com histórico completo), GitHub Advanced Security (push protection). Resposta a vazamento: revogar antes de investigar. |
| [[wiki/concepts/github-search-api-limites]] | A API de busca de código do GitHub consulta um índice não-instantâneo (prioriza repositórios grandes/populares), devolve no máximo 1000 resultados por consulta e ordena só por relevância — sem ordenação por data. Explica por que buscar por prefixo de chave vazada não encontra o que foi commitado mais recentemente. |
| [[wiki/concepts/secrets-management]] | Credenciais nunca no código — .env local, GitHub Secrets/AWS SM em produção; caso real de agente de IA autônomo encontrando e explorando credencial vazada sem intervenção humana; `.env` publicamente servido como ponto de entrada de um pentest real |
| [[wiki/concepts/idor]] | Recurso acessado por ID sem checar ownership — #1 do OWASP API Top 10 (BOLA); pode escalar até account takeover quando o dado vazado é uma credencial |
| [[wiki/concepts/multitenancy]] | Múltiplos clientes compartilhando as mesmas tabelas — amplia a superfície de IDOR se a checagem de tenant falhar em alguma query |
| [[wiki/concepts/account-takeover]] | Autenticar-se como outro usuário sem senha/MFA — nesta wiki, via chave de API vazada por IDOR e aceita sozinha como credencial de login |
| [[wiki/concepts/upload-arbitrario-rce]] | Upload de arquivo sem validar MIME/extensão/execução — vira RCE quando o servidor trata o arquivo enviado como código |
| [[wiki/concepts/autenticacao-e-autorizacao]] | "Quem é você" vs. "o que você pode fazer" — teste de logout, e caso de credencial de fator único aceita sem segundo fator |
| [[wiki/concepts/password-hashing]] | Armazenar senhas exige algoritmo lento + salt + pepper — plaintext e MD5/SHA são inseguros |
| [[wiki/concepts/salt]] | String aleatória por usuário concatenada à senha — invalida rainbow tables pré-computadas |
| [[wiki/concepts/pepper]] | Segredo do servidor concatenado à senha — defesa se só o banco vazar |
| [[wiki/concepts/bcrypt]] | CPU-hard clássico (fator de trabalho configurável) — superado por rigs de GPU sem memory-hard |
| [[wiki/concepts/argon2]] | Estado da arte: CPU-hard + memory-hard — gargalo de VRAM derrota paralelismo de GPU; três fases (hash inicial, preenchimento de matriz, mistura final) |
| [[wiki/concepts/ataque-online-vs-offline-senha]] | Dois modelos de ameaça de senha — online (rate limit + MFA) vs. offline (hash + salt + pepper); hash/salt/pepper sozinhos não impedem o ataque online |
| [[wiki/concepts/caesar-cipher]] | Substituição monoalfabética fixa — não é IND-CPA segura, preserva padrão de repetição de caracteres |
| [[wiki/concepts/scytale]] | Cítala espartana — transposição via bastão de diâmetro específico, anterior à cifra de César |
| [[wiki/concepts/vigenere-cipher]] | Substituição polialfabética via chave repetida — "cifra indecifrável" por 300 anos, primeiro exemplo histórico de criptografia simétrica |
| [[wiki/concepts/enigma-machine]] | Máquina de rotores da Alemanha na 2ª Guerra — quebrada por reuso operacional de chave |
| [[wiki/concepts/aes]] | Criptografia simétrica por blocos, 128-256 bits — padrão de dados em repouso, sem vulnerabilidade conhecida quando usado corretamente |
| [[wiki/concepts/rsa]] | Criptografia assimétrica baseada na dificuldade de fatorar primos grandes — resolve o key distribution problem |
| [[wiki/concepts/key-distribution-problem]] | Como compartilhar chave simétrica secreta com segurança — motivou a criação da criptografia de chave pública |
| [[wiki/concepts/ind-cpa-security]] | Modelo formal de segurança — atacante não deve distinguir qual de duas mensagens escolhidas gerou uma cifra dada |
| [[wiki/concepts/shor-algorithm]] | Algoritmo quântico que fatora inteiros em tempo polinomial — quebra RSA por completo |
| [[wiki/concepts/grover-algorithm]] | Aceleração quântica quadrática de busca — reduz AES-256 a ~128 bits efetivos, ainda seguro |
| [[wiki/concepts/post-quantum-cryptography]] | Algoritmos NIST (ML-KEM, ML-DSA) resistentes a Shor/Grover — resposta ao risco "colha agora, decifre depois" |
| [[wiki/concepts/cpu-hard]] | Algoritmo intencionalmente lento — cada tentativa de brute-force custa ciclos de CPU |
| [[wiki/concepts/memory-hard]] | Ocupa RAM por instância — limita paralelismo de GPU pelo gargalo de VRAM |
| [[wiki/concepts/rainbow-table]] | Tabela hash→senha pré-computada — reutilizável contra qualquer banco sem salt |
| [[wiki/concepts/ataque-pre-computacao]] | Trabalho feito uma vez, reutilizado em múltiplos vazamentos — salt invalida o reaproveitamento |
| [[wiki/concepts/iso-27001]] | Framework de gestão (SGSI) organizado em torno da tríade CIA — 93 controles do Anexo A em 4 temas, SoA justifica o que se aplica |
| [[wiki/concepts/sgsi-isms]] | O objeto central que a ISO 27001 exige: políticas + processos + tecnologia geridos como sistema, não ferramenta isolada |
| [[wiki/concepts/triade-cia]] | Confidencialidade, integridade, disponibilidade — o critério que justifica todo controle de segurança da informação |
| [[wiki/concepts/segregacao-de-funcoes]] | Quem desenvolve não deve poder fazer deploy sozinho — controle A.5.3, tenso em times pequenos |
| [[wiki/concepts/iso-42001]] | Governança de IA responsável — cobre a lacuna que a ISO 27001 deixa em aberto com LLMs |
| [[wiki/concepts/idor]] | IDOR/BOLA — acessar objeto por ID sem checar ownership; #1 do OWASP API Top 10 |
| [[wiki/concepts/mass-assignment]] | BOPLA — aceitar o body inteiro sem whitelist permite alterar campos como `role` |
| [[wiki/concepts/webhook-signature-validation]] | HMAC + `timingSafeEqual` + replay/idempotência — validar que o webhook veio da fonte certa |
| [[wiki/concepts/hmac]] | Chave interna e externa derivadas do mesmo segredo via padding (ipad `0x36`/opad `0x5C`) — integridade sem o custo de assinatura assimétrica, resistente a ataque de extensão de mensagem |
| [[wiki/concepts/local-first]] | Definição canônica: dispositivo é réplica primária e autoritativa (posse do usuário), servidor é cópia secundária — LWW/CRDT resolvem conflito entre réplicas; também registra um uso divergente da wiki (dado calculado no servidor, validado por HMAC, ver [[wiki/questions/local-first-definicoes-conflitantes]]) |
| [[wiki/concepts/exposicao-excessiva-de-dados]] | Retornar a entidade inteira em vez de projetar campos vaza dados sensíveis mesmo sem exibi-los na UI |
| [[wiki/concepts/toctou]] | Intervalo entre check e use permite saque/estoque duplicado sob concorrência — corrigido com transactions atômicas |
| [[wiki/concepts/confiar-no-frontend]] | Anti-padrão raiz: regra de negócio só no cliente é sempre contornável — servidor deve revalidar tudo |
| [[wiki/concepts/agent-containment]] | Isolar o processo de um agente de IA (sandbox) para limitar dano se ele executar código malicioso vindo de uma dependência comprometida — mesmo um proxy de egress dedicado pode ser contornado via zero-day, como em [[wiki/sources/modelo-openai-escapa-sandbox-benchmark-cyberseguranca]] |
| [[wiki/concepts/zero-day]] | Falha desconhecida do fornecedor até o momento da exploração — caso real: agente de IA achou e explorou zero-day no próprio proxy de rede que o continha |
| [[wiki/concepts/supply-chain-security]] | SBOM, SLSA, Sigstore/Cosign contra dependências comprometidas; ataques via `postinstall` malicioso (ex.: npm) como vetor mais direto |
| [[wiki/concepts/sistema-operacional-imutavel]] | Root somente-leitura (NixOS/Fedora Silverblue) — dano ao sistema não sobrevive a um reboot |
| [[wiki/concepts/soberania-digital]] | Controle sobre dados/infra dentro de fronteiras jurisdicionais — estendido a controle sobre o próprio modelo de IA quando guardrails de terceiros recusam ajudar numa investigação de incidente |
| [[wiki/concepts/devsecops]] | Segurança como responsabilidade compartilhada em todo o ciclo de vida do software, não setor isolado no fim do pipeline — cunhado pela Gartner em 2012 a partir do DevOps |
| [[wiki/concepts/shift-left-testing]] | Mover testes de segurança para o início do ciclo (planejamento, código) em vez de só no fim — secret scanning, SCA, SAST, IAST cobrindo cada fase |
| [[wiki/concepts/prompt-injection-jailbreak]] | Jailbreak muda tom/comportamento; prompt injection extrai dados sensíveis e executa operações destrutivas — mais grave e distinto do jailbreak |
| [[wiki/concepts/ai-safety-guardrails]] | Camadas de defesa em profundidade para LLM: input filters → output filters → containment, validando antes/depois de cada chamada a agente ou tool |
| [[wiki/concepts/vpn]] | "Privada" = acesso restrito, "virtual" = usa infraestrutura de rede pública via tunelamento; site-to-site (matriz/filial) e acesso remoto; zona de confiança plana em contraste com ZTNA |
| [[wiki/concepts/tunelamento]] | Encapsula tráfego criptografado dentro de uma conexão sobre rede pública — o mecanismo que torna a VPN "virtual" |
| [[wiki/concepts/restricao-geografica-geo-blocking]] | Bloqueio de acesso por localização de IP — VPN contorna saindo pelo IP do provedor; serviços mantêm listas de IPs de VPN conhecidos como contramedida |

### Frontend & Design Engineering

| Página | Hook |
|---|---|
| [[wiki/concepts/design-first]] | Layout no Figma antes do código — padrão em times grandes com designers dedicados; Figma fica desatualizado em times pequenos |
| [[wiki/concepts/code-first]] | Codar com component libraries sem layout prévio — velocidade alta, risco de Frankenstein visual |
| [[wiki/concepts/design-engineer]] | Cargo do meio: conhecimentos de design aplicados diretamente no código — experimentações no código, Figma como referência |
| [[wiki/concepts/component-library]] | Shadcn, Radix, Headless UI — componentes pré-prontos; headless dá controle total, estilizadas são mais rápidas |
| [[wiki/concepts/fake-delay]] | Delay mínimo intencional (300ms) para garantir feedback visual perceptível — performance percebida é design |
| [[wiki/concepts/design-como-interacao]] | Design se manifesta na interação, não na primeira impressão — micro-interações, onboarding, feedback, linguagem |
| [[wiki/concepts/hierarquia-visual]] | Dois CTAs com o mesmo peso visual competem pela atenção — o mais fácil de clicar rouba conversão do que importa |
| [[wiki/concepts/lei-da-proximidade-gestalt]] | Elementos próximos são lidos como um grupo único (Gestalt) — o logo da Unilever forma um U só quando os ícones estão juntos |
| [[wiki/concepts/affordance]] | Propriedade visual que sugere como usar um elemento sem curva de aprendizado — botões sem cursor pointer ou hover confundem o usuário |
| [[wiki/concepts/maquina-de-estados-ui]] | Componente sem estado de loading mapeado é o sintoma mais comum de não pensar a UI como máquina de estados |
| [[wiki/concepts/react-compiler]] | Compilador do React 19 que memoiza valores e funções automaticamente em build time, reduzindo a necessidade de useMemo/useCallback manuais |
| [[wiki/concepts/useMemo]] | Hook que memoiza o resultado de um cálculo — só recalcula quando as dependências mudam; overhead supera ganho em cálculos triviais |
| [[wiki/concepts/useCallback]] | Hook que memoiza a referência de uma função entre renders — essencial para não quebrar `React.memo` em componentes filhos |
| [[wiki/concepts/concurrent-mode]] | Modelo de renderização do React 18+ que pausa/retoma/prioriza renders sem bloquear a UI — useTransition e useDeferredValue |
| [[wiki/concepts/monolito-modular-frontend]] | Fronteiras por domínio dentro de um único build — ponto de partida correto antes de cogitar builds separados ou microfrontends |
| [[wiki/concepts/microfrontend-baseado-em-rotas]] | Proxy reverso + builds separados por módulo via libs de monorepo — maior parte dos benefícios de desacoplamento com a menor complexidade adicionada |
| [[wiki/concepts/microfrontends-parciais]] | Múltiplos frameworks coexistindo na mesma tela via Shadow DOM/eventos — desacoplamento alto vendido, custo real em performance/CI-CD/versionamento/governança |
| [[wiki/concepts/monorepo-frontend]] | Apps consomem libs/packages compartilhados como dependências instaláveis — dependência flui numa via só, apps nunca são importadas por packages |
| [[wiki/concepts/zustand]] | Estado global sem Provider — módulo fora da árvore + Hook de sincronização; o mecanismo central é um Observer recriável em ~40 linhas de JS puro |

### Pipeline de Renderização do Browser

| Página | Hook |
|---|---|
| [[wiki/concepts/critical-rendering-path]] | Sequência completa da URL ao pixel — cache, DNS, TCP, TLS, HTTP, DOM/CSSOM, render tree, layout, paint, composite |
| [[wiki/concepts/dom]] | Árvore construída incrementalmente e com tolerância a erros pelo parser de HTML — nunca falha o parsing |
| [[wiki/concepts/cssom]] | Árvore de estilos em cascata, render-blocking — nada é pintado até o CSSOM estar completo |
| [[wiki/concepts/render-tree]] | DOM + CSSOM combinados, só nós visíveis — `display:none` fica de fora, `visibility:hidden` entra (ocupa espaço) |
| [[wiki/concepts/reflow-layout]] | Cálculo recursivo de geometria via box model — unidades relativas viram pixels absolutos |
| [[wiki/concepts/paint-composite]] | Pintura em camadas + composição na GPU — `transform`/`opacity` pulam layout e paint |
| [[wiki/concepts/script-async-defer]] | Parser para em `<script>` síncrono porque não sabe se ele muta o DOM — `defer` executa após DOM pronto, na ordem do documento |
| [[wiki/concepts/layout-thrashing]] | Ler geometria e escrever estilo alternadamente em loop força reflow síncrono repetido |
| [[wiki/concepts/box-model]] | Content, padding, border, margin — camadas que definem o tamanho final de cada caixa |
| [[wiki/concepts/background-css]] | `background-image` x `<img>`; `background-size` cover (corta) x contain (sobra e repete), `background-repeat`, `background-position` (x depois y); caixa sem conteúdo precisa de altura |
| [[wiki/concepts/display-css]] | Bloco empilha e aceita medidas, inline ignora width/height/margem vertical; `<img>` é inline substituído; link forçado a bloco no botão |
| [[wiki/concepts/caminho-relativo]] | `src` parte do HTML, `url()` parte do arquivo CSS; `../` sobe um nível, `/` parte da raiz |
| [[wiki/concepts/tcp-three-way-handshake]] | SYN → SYN-ACK → ACK — abre a conexão antes do TLS e do request HTTP |
| [[wiki/concepts/tls-handshake]] | Negociação de certificados/chaves em HTTPS — round trips extras antes do primeiro byte |
| [[wiki/concepts/http-caching]] | Cache válido pula toda a navegação de rede — fonte não distingue cache HTTP comum de bfcache |
| [[wiki/concepts/fragment-identifier-url]] | Parte da URL depois do `#` — nunca é enviada ao servidor, tolera ~2 MB no Firefox; base tanto do DOM XSS quanto de hospedar um site inteiro sem servidor |
| [[wiki/concepts/webassembly]] | Binário pré-compilado que a CPU executa sem passar pelo JIT do JS — Go compilado via TinyGo + `syscall/js` para descomprimir Brotli no navegador sem travar a thread principal |
| [[wiki/concepts/brotli]] | Sucessor do deflate com dicionário estático da web embutido — sem `Content-Encoding: br` do servidor, o navegador se recusa a descomprimir nativamente |
| [[wiki/concepts/base64-encoding]] | Binary-to-text para transportar bytes arbitrários em canais só-texto — variante URL-safe troca `+`/`/`/`=` por `-`/`_`/nada |

### React & Hooks

| Página | Hook |
|---|---|
| [[wiki/concepts/derived-state]] | Se dá para calcular a partir de estado/props existentes, não é estado — calcula na renderização em vez de sincronizar via `useEffect` |
| [[wiki/concepts/stale-closure]] | `useEffect` com array de dependências vazio congela variáveis da primeira renderização — closure captura variáveis, não valores |
| [[wiki/concepts/react-memo]] | Bloqueia a entrada no fluxo de renderização antes mesmo de gerar Virtual DOM — só compensa em componente puro, que renderiza muito, com props estáveis, e de porte médio/grande |
| [[wiki/concepts/shallow-compare]] | `{} === {}` é `false` — objeto/array/função recriados no corpo do componente quebram `memo` mesmo com conteúdo idêntico, porque a comparação é por referência, não por valor |

### Internals de Frameworks Frontend (React/Vue/Angular)

| Página | Hook |
|---|---|
| [[wiki/concepts/virtual-dom]] | Cópia da árvore de componentes em memória — diff contra a anterior decide o que tocar no DOM real |
| [[wiki/concepts/reconciliacao]] | Algoritmo de diffing — trocar tipo de elemento recria do zero; `key` errada (índice em lista dinâmica) faz inputs perderem texto e estado vazar entre itens |
| [[wiki/concepts/signals]] | Reatividade fine-grained — liga variável direto ao nó de DOM, sem diff nem árvore; vence Virtual DOM em listas gigantes/animações pesadas |
| [[wiki/concepts/batching]] | Agrupa múltiplas mudanças de estado numa única atualização de DOM — ler o DOM logo após mudar estado ainda mostra o valor antigo |
| [[wiki/concepts/hydration]] | HTML do SSR chega estático e inerte — JS conecta listeners/estado; arquitetura de ilhas hidrata só o que é interativo |
| [[wiki/concepts/client-side-routing]] | `pushState`/`popstate` trocam URL e conteúdo sem requisição — acesso direto a rota profunda quebra sem fallback de servidor para `index.html` |
| [[wiki/concepts/tree-shaking]] | Bundler remove código nunca importado — importar função específica em vez de biblioteca inteira reduz drasticamente o bundle |
| [[wiki/concepts/code-splitting]] | Bundle dividido em chunks carregados sob demanda (`lazy`) — cada página baixa só o JS que precisa |
| [[wiki/concepts/component-lifecycle]] | Montar/atualizar/desmontar universal a todo framework — esquecer cleanup no desmonte (WebSocket, timers, listeners) vaza memória |

### Testes & Qualidade

| Página | Hook |
|---|---|
| [[wiki/concepts/tdd]] | Red-Green-Refactor — o teste vem antes para sentir o acoplamento antes de criá-lo, não para cobertura |
| [[wiki/concepts/test-doubles]] | Dummy/Stub/Fake/Spy/Mock (Meszaros) — Fake robusto testa o contrato, Mock frágil testa o nome do método |
| [[wiki/concepts/indirect-input-output]] | Entrada indireta (Stub controla) vs. saída indireta (Spy/Mock observa) — o eixo que organiza os cinco tipos de Test Double |
| [[wiki/concepts/production-code]] | Termo de Meszaros para o contraponto de "test code": código destinado a embarcar num produto ou implantar em produção — SUT e DOC são sempre production code |
| [[wiki/concepts/test-code]] | Termo de Meszaros para código escrito especificamente para testar outro código — production code ou até outro test code; contraponto formal de production code |
| [[wiki/concepts/production]] | Termo de Meszaros para o ambiente de TI onde aplicações rodam para usuários reais, em contraste com acceptance/integration/development/qual — palavra-raiz da qual "production code" deriva |
| [[wiki/concepts/test-method]] | Unidade elementar de lógica de teste — agrupada numa Testcase Class, vira um Testcase Object por método em tempo de execução |
| [[wiki/concepts/testcase-object]] | Instância de uma Testcase Class criada uma vez por Test Method — o produto concreto da Testcase Class agindo como Test Suite Factory |
| [[wiki/concepts/pluggable-behavior]] | Kent Beck (SBPP): variável adicionada a um objeto para disparar comportamento diferente em runtime — Pluggable (Method) Selector escolhe entre métodos existentes, Pluggable Block injeta um [[wiki/sources/block-xunitpatterns\|block]] de código arbitrário; usado pelo Testcase Object para despachar o Test Method certo |
| [[wiki/concepts/test-suite-object]] | Coleção de Testcase Objects montada pela Testcase Class — o objeto que o Test Runner efetivamente executa |
| [[wiki/concepts/test-runner]] | Consome o Test Suite Object e executa cada Testcase Object nele contido — "a mágica" de descoberta e execução em xUnit |
| [[wiki/concepts/test-discovery]] | Mecanismo pelo qual o framework descobre automaticamente (reflection ou compile-time) Testcase Classes e Test Methods — Testcase Class Discovery + Test Method Discovery, preferido sobre Test Enumeration sempre que suportado |
| [[wiki/concepts/test-enumeration]] | Registro manual de Test Methods/Test Suite Objects — alternativa a Test Discovery, usada só quando o framework não suporta Discovery ou para uma Named Test Suite |
| [[wiki/concepts/marker-interface]] | Interface sem métodos usada só para marcar uma classe com um tipo identificável em runtime — uma das soluções de Testcase Class Discovery |
| [[wiki/concepts/rename-method]] | Refatoração de Fowler (renomear método) — usada ao migrar Test Methods existentes para um framework que descobre testes por convenção de nomenclatura |
| [[wiki/concepts/seedwork]] | Framework mínimo que cada time reconstrói por conta própria em vez de compartilhar um só — origem do framework de testes de Kent Beck antes do JUnit; reuso por copiar-e-colar reabilitado como pragmático por Fowler |
| [[wiki/concepts/shared-fixture]] | Fixture reutilizado entre testes — deliberado (performance) ou implícito/acidental, como no NUnit 2.x, onde variáveis de instância vazam entre Test Methods sem intenção |
| [[wiki/concepts/erratic-test]] | Testes que passam/falham de forma inconsistente por fatores externos ao teste — dependência de ordem de execução via Shared Fixture implícito é uma causa clássica |
| [[wiki/concepts/production-bugs]] | Project Smell (Meszaros): bugs demais em produção — árvore de causas Lost Test, Missing Unit Test, Untested Code, Untested Requirement, Neverfail Test |
| [[wiki/concepts/developers-not-writing-tests]] | Project Smell irmão de Production Bugs (Meszaros): cunha "test debt" — ausência de testes hipoteca o futuro do time; três causas (falta de tempo, código difícil de testar, automação errada); detectado por gestão, não pelo dev |
| [[wiki/concepts/hard-to-test-code]] | Test Smell (Meszaros): código que dificulta escrever Fully Automated Test — três causas nomeadas: Highly Coupled Code (acoplamento, resolvido via TDD/Test Double), Asynchronous Code (resolvido via Humble Object), Untestable Test Code (Test Method obscuro, resolvido extraindo para Test Utility Methods) |
| [[wiki/concepts/frequent-debugging]] | Behavior Smell (Meszaros), a.k.a. Manual Debugging: depuração manual frequente por falta de Defect Localization — causas: unit/component tests insuficientes (Mock Objects dessincronizados agravam) e Infrequently Run Tests; solução: TDD verdadeiro + storytest-driven development |
| [[wiki/concepts/instance-variable]] | Variável associada a um objeto (não à classe), também chamada member variable — em xUnit, o vetor pelo qual um Shared Fixture implícito se forma quando a Testcase Class é reutilizada entre Test Methods (NUnit 2.x, TestNG) |
| [[wiki/concepts/local-variable]] | Variável associada a um bloco de código, não a um objeto ou classe — o único mecanismo de shadow citado para sobrepor uma instance variable dentro de um método |
| [[wiki/concepts/reflection]] | Capacidade de um programa examinar sua própria estrutura em tempo de execução — mecanismo que o `run` do Testcase Object usa para localizar e invocar o Test Method pelo nome (Pluggable Method Selector) |
| [[wiki/concepts/contract-testing]] | Consumer-Driven Contracts + Pact — valida que dois serviços concordam com o formato da comunicação sem rodar juntos |
| [[wiki/concepts/self-initializing-fake]] | Fake que na primeira chamada encaminha ao serviço real e grava a resposta em cache — técnica de Fowler para doubles usados em contract testing |
| [[wiki/concepts/two-hard-things]] | Aforismo de Phil Karlton (naming + cache invalidation) como folclore de engenharia — origem incerta, curado por Fowler, com riffs sobre sistemas distribuídos e outras piadas |
| [[wiki/concepts/must-ignore-pattern]] | Ponto de extensão de schema que um consumidor pode ignorar com segurança — origem do padrão Consumer-Driven Contracts (Ian Robinson, 2006) |
| [[wiki/concepts/piramide-de-testes]] | Unitário → Integração → E2E; quanto mais alto, mais lento, caro e frágil |
| [[wiki/concepts/testes-integracao-banco-real]] | Nunca mockar o banco em testes de integração — o valor do teste está em validar a query real |
| [[wiki/concepts/teste-de-integracao-estreito-vs-amplo]] | Fowler separa "integration test" em estreito (double + contract test, rápido) e amplo (serviços reais, lento) |
| [[wiki/concepts/unit-test-solitario-vs-sociavel]] | Solitário mocka tudo (London), sociável usa colaboradores reais (Detroit) — confusão irmã do narrow/broad |
| [[wiki/concepts/criterios-de-bom-teste]] | Determinístico, conciso, relevante, compreensível, durável — e 100% de cobertura não garante ausência de bug |
| [[wiki/concepts/mapear-entrada-processamento-saida]] | Decompor tarefa em entrada/processamento/saída + Given/When/Then antes de implementar — cada linha vira um teste anotado antes do primeiro código |
| [[wiki/concepts/loop-de-confirmacao-de-entendimento]] | Ouvir a explicação inteira sem interromper, depois dizer de volta "o que eu entendi foi X" — antes de cair para implementação |
| [[wiki/concepts/setup-live-reload-debug-testes]] | Live reload + `--inspect` + `node --test` integrados via `launch.json` — testes e debugger rodam a cada Ctrl+S, sem sair do editor |
| [[wiki/concepts/tipagem-com-jsdoc]] | `@typedef`/`@param`/`@returns` dão autocomplete e validação de tipo em JavaScript puro, sem TypeScript |
| [[wiki/concepts/tres-estagios-maturidade-testes]] | UI manual → Postman/API-first → Jest em modo watch — o que muda não é o cliente HTTP, é se a verificação vira especificação permanente ou checagem descartável |
| [[wiki/concepts/emergent-design]] | O design do sistema emerge de fazer TDD um teste de cada vez, em vez de ser definido antecipadamente — oposto formal de BDUF, com fonte primária dedicada (Meszaros) |
| [[wiki/concepts/bduf]] | Big Design, Up Front — definir o design completo antecipadamente numa única fase (abordagem waterfall); oposto formal de emergent design, agora com fonte primária dedicada |
| [[wiki/concepts/test-first-development]] | Termo guarda-chuva mais amplo — só implica escrever o teste antes; TDD é o caso específico que exige evolução incremental teste a teste; aplicável em nível de unit test ou customer test |
| [[wiki/concepts/storytest-driven-development]] | Variação do TDD focada em customer tests, garantindo que a integração das unidades produza um todo utilizável — cunhada por Joshua Kerievsky (Industrial XP); confirmada com fonte primária dedicada |
| [[wiki/concepts/industrial-xp]] | Variante "de marca" do XP criada por Joshua Kerievsky para escalar suas práticas em empresas maiores (ex.: Project Chartering); contexto de cunhagem do termo storytest-driven development |
| [[wiki/concepts/data-driven-test]] | Teste cujo comportamento vem de uma fonte de dados externa (tabela), não de código escrito à mão — exemplo canônico: o fixture do Fit, um Adapter que interpreta a tabela e invoca o SUT |

### Padrões e Design

| Página | Hook |
|---|---|
| [[wiki/concepts/design-by-contract]] | Módulos como partes de um contrato: exige (pré), garante (pós), mantém (invariante) — origem em Eiffel/Meyer |
| [[wiki/concepts/precondicao-poscondicao-invariante]] | Os três componentes do contrato e quem responde por cada um |
| [[wiki/concepts/unit-of-work]] | Ponto de coleta que acumula operações (criar/atualizar/remover) e as aplica num `commit` único, com `rollback` desfazendo o lote se algo falhar — SQLAlchemy combina esse padrão com Repository na mesma ferramenta |
| [[wiki/concepts/pattern-recognition]] | Capacidade humana de detectar repetições — base do aprendizado por exposição |
| [[wiki/concepts/anti-corruption-layer]] | DDD estratégico: downstream traduz o modelo de um sistema legado/externo na fronteira, via Facade ou Adapter, para que o vocabulário externo nunca vaze pro domínio — usado durante a coexistência do Strangler Fig |
| [[wiki/concepts/adapter-pattern]] | Converte a interface de uma classe em outra esperada pelo cliente sem modificar nenhum dos dois lados — diferente do Proxy (mesma interface) e do Mapper (converte forma dos dados, não comportamento); no framework Fit, "fixture" é o nome dado a esse Adapter |
| [[wiki/concepts/design-patterns]] | Catálogo de soluções nomeadas — útil só depois de já ter visto os padrões na prática |
| [[wiki/concepts/command-pattern]] | Encapsula uma solicitação como objeto (GOF: parametrizar, enfileirar/logar, suportar undo) — aplicação concreta: cada teste xUnit é um Testcase Object/Command com método `run` padrão, usando só a faceta de "objetificar a chamada" |
| [[wiki/concepts/observer-pattern]] | Dependência um-para-muitos com notificação automática — terceiro estágio de desacoplamento, componentes que não se conhecem nem estaticamente |
| [[wiki/concepts/facade-pattern]] | Interface simplificada sobre subsistema complexo — risco de virar God Object, debate aberto sobre se fere o SRP |
| [[wiki/concepts/factory-pattern]] | Centraliza a criação de objetos — segundo estágio de desacoplamento, isola implementação mas mantém chamada estática explícita |
| [[wiki/concepts/abstract-factory]] | Cria famílias de objetos relacionados, não só um tipo — variante do Factory Method |
| [[wiki/concepts/dependency-injection]] | Dependência recebida de fora em vez de criada internamente — torna acoplamento flexível/testável sem eliminá-lo |
| [[wiki/concepts/dependency-lookup]] | Mecanismo alternativo à DI para instalar um Test Double: o componente busca a dependência via registro/service locator em vez de recebê-la de fora — preferido para customer tests (stub) |
| [[wiki/concepts/test-specific-subclass]] | Terceiro mecanismo para tornar uma dependência substituível: subclasse só de teste sobrescreve o ponto do SUT onde a dependência real seria criada/obtida (stub) |
| [[wiki/concepts/extract-interface]] | Refatoração de Fowler: extrair para uma interface própria o subconjunto de uma classe usado por vários clientes — pré-requisito técnico para instalar Test Doubles via DI em linguagens estaticamente tipadas |
| [[wiki/concepts/extract-method]] | Refatoração-irmã de Fowler: transformar um fragmento de código repetível num método nomeado — técnica recomendada para eliminar Test Code Duplication entre Test Methods |
| [[wiki/concepts/composition-root]] | Ponto único que instancia todas as implementações concretas e as injeta — "sacrifica" acoplamento num só lugar para desacoplar o resto; mecanismo comum: Factory (`LoginFactory`) |
| [[wiki/concepts/composite-pattern]] | Compõe objetos de mesma interface tratando um e muitos uniformemente — `ValidationComposite` agrupando validadores de formulário |
| [[wiki/concepts/mapper-pattern]] | Classe estática por camada que converte entidade de domínio para o formato de outra camada (Prisma, HTTP) — isola o acoplamento à tecnologia, não ao domínio |
| [[wiki/concepts/objeto-vs-estrutura-de-dados]] | Uncle Bob: objeto = funções sobre dados implícitos/encapsulados; estrutura de dados = dados expostos operados por funções externas — conceitos literalmente opostos, não sobrepostos |
| [[wiki/concepts/expression-problem]] | Trade-off de extensibilidade: polimorfismo facilita adicionar tipo e dificulta adicionar operação; union+switch faz o oposto — exemplo Square/Circle/Triangle de Uncle Bob |
| [[wiki/concepts/polimorfismo]] | Dynamic dispatch: mesma chamada nomeada executa implementação diferente por tipo, decidida em runtime pelo próprio objeto |
| [[wiki/concepts/clean-architecture]] | Regra de dependência apontando para dentro; fluxo de aplicação web camada a camada — Controller empacota Input Data, Use Case orquestra Entities, Presenter reempacota em ViewModel |
| [[wiki/concepts/dci-e-bce]] | Data-Context-Interaction (Reenskaug/Coplien) e Boundary-Control-Entity (Jacobson) — as duas arquiteturas, junto com Hexagonal, que Robert Martin sintetizou na Clean Architecture |
| [[wiki/concepts/template-method-pattern]] | Esqueleto de algoritmo com etapas variáveis — variação via composição (não herança) usada num WebController de API REST |
| [[wiki/concepts/arquitetura-em-3-camadas]] | Presentation → Business → Data Access com dependência direta e transitiva; contraponto usado para explicar por que Clean Architecture é "domain-centric" |
| [[wiki/concepts/anti-pattern]] | Repetição que parece solução mas cria problemas — frequência não implica qualidade |
| [[wiki/concepts/big-ball-of-mud]] | Sistema sem arquitetura perceptível — escala macro do código espaguete; estado *default* sob pressão de negócio, turnover e entropia (Foote & Yoder, 1997) |
| [[wiki/concepts/lasagna-code]] | Camadas tão entrelaçadas que mudar uma obriga a mudar as outras — estratificação aparente, acoplamento real |
| [[wiki/concepts/ravioli-code]] | Classes boas isoladamente, design ruim no todo — o excesso de fragmentação, oposto do espaguete; termo ambivalente (elogioso vs. pejorativo) |
| [[wiki/concepts/over-engineering]] | Aplicar patterns sem base; pular etapas da progressão produz complexidade sem valor; under-engineering é o problema mais comum |
| [[wiki/concepts/under-engineering]] | Fazer menos do que o projeto exige — acoplamento, hardcode, sem CI, copy-paste sem estrutura; mais comum que over-engineering, e o antídoto não exige nenhuma técnica sofisticada |
| [[wiki/concepts/otimizacao-prematura]] | Raiz de todo mal (Knuth) — otimizar antes de ter projeto bom torna o código rígido e difícil |
| [[wiki/concepts/modelagem-orientada-a-objetos]] | Pré-requisito obrigatório para design patterns — classes, atributos, relacionamentos antes de GoF |
| [[wiki/concepts/walking-skeleton]] | Fatia mínima da arquitetura fim-a-fim em produção cedo; caso LMAX — peça provisória isolada atrás de abstração trocável |
| [[wiki/concepts/dora-metrics]] | Deployment Frequency, Lead Time, Change Failure Rate, MTTR — velocidade e qualidade se correlacionam positivamente, refutando o "triângulo de ferro" |
| [[wiki/concepts/portfolio-backend-junior]] | Checklist do diferencial numa primeira vaga de backend — profissionalismo nos fundamentos, não arquitetura sofisticada |
| [[wiki/concepts/docker-portfolio]] | Docker Compose + Dockerfile multi-stage numa aplicação de portfólio demonstra as ferramentas que qualquer empresa de backend vai exigir |
| [[wiki/concepts/documentacao-api-swagger]] | Swagger/OpenAPI + Scalar como API reference — diferencial raro, ~1 em 10 devs se preocupa com documentação de portfólio |
| [[wiki/concepts/error-handling-estruturado]] | Classes de erro específicas + HTTP codes corretos por caso + error handler global para o inesperado |
| [[wiki/concepts/sql-alem-do-basico]] | JOINs, agregações e subqueries — sinal de que o dev saiu do CRUD básico e entende como o banco funciona de verdade |
| [[wiki/concepts/particionamento-de-tabela]] | Divide uma tabela em partições dentro do mesmo banco (RANGE/LIST/HASH) — diferente de sharding (nós físicos separados); LIST cabe a conjuntos conhecidos de valores, com partição DEFAULT como catch-all |
| [[wiki/concepts/curriculo-vs-portfolio]] | Currículo é promessa de onde você esteve; portfólio é prova do que você produziu |
| [[wiki/concepts/otimizacao-ats-curriculo]] | Repetir a stack-alvo 2-3x no currículo para passar no filtro automático (ATS) antes de qualquer avaliação humana |
| [[wiki/concepts/refatoracao]] | Mudar estrutura interna sem alterar comportamento externo — dois chapéus de Kent Beck, passos pequenos, testes na base da pirâmide como rede de segurança, refatoração oportunista vs. planejada, analogia de jardinagem, seis situações do Pragmatic Programmer |
| [[wiki/concepts/dois-chapeus-kent-beck]] | Adicionar funcionalidade e refatorar são atividades mutuamente exclusivas no tempo — cada uma com sua própria disciplina de validação |
| [[wiki/concepts/extreme-programming]] | Metodologia ágil de Kent Beck, consolidada no recomeço do projeto C3 (1996) — reúne TDD, refatoração contínua e pair programming pela primeira vez de forma coesa |
| [[wiki/concepts/very-low-defect-project]] | Termo de Fowler (2004) para times de XP com menos de um bug em produção/mês — correlação com adoção séria de XP, não garantia |
| [[wiki/concepts/entropia-de-software]] | Tendência natural de um sistema degradar com o tempo mesmo sem erro deliberado — refatoração como poda contínua de um jardim, não construção pontual de um prédio |
| [[wiki/concepts/finops-para-ia]] | Quatro práticas de governança de custo de token: budget/limite por dev-ferramenta, métricas de valor em vez de dashboard de volume, classificação de dados para self-hosted, ownership evitando lock-in de provedor |
| [[wiki/concepts/sintomas-de-complexidade-ousterhout]] | Os três sintomas de complexidade do Cap. 2 de Ousterhout — change amplification, cognitive load, unknown unknowns — usados como checklist prático para reconhecer complexidade crescente antes de qualquer métrica formal |
| [[wiki/concepts/define-errors-out-of-existence]] | Técnica de Ousterhout (Cap. 10): redesenhar a semântica de uma operação para que a condição de erro deixe de existir, em vez de lançar exceção — substring do Java (erro) vs. list slice do Python (trunca) como exemplo canônico |
| [[wiki/concepts/everyone-ships]] | Barreira para colocar código em produção cai — quem entende o problema de negócio (advogado, PM) abre o PR, não só quem entende o código; expertise do engenheiro se desloca para revisão |
| [[wiki/concepts/sdlc-nativo-de-ia]] | Cinco regras de um playbook da Anthropic com startups: everyone ships, automate the tedium, trust but verify, build for rebuilding, prototype/dog food/productionize |
| [[wiki/concepts/agents-md-vs-claude-md]] | Claude Code só lê CLAUDE.md, não o AGENTS.md compartilhado entre agentes — controvérsia pública com Tobi Lütke (Shopify); contradiz nota pré-existente sobre preferência da Anthropic por AGENTS.md |
| [[wiki/concepts/risco-de-outage-fornecedor-ia]] | Montar um SDLC inteiro em torno de um único fornecedor de IA expõe a organização a qualquer indisponibilidade desse fornecedor |

### Stubs de Lint — Links Quebrados (2026-09-22)

| Página | Hook |
|---|---|
| [[wiki/concepts/aes-gcm]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/analise-paralitica]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/anemic-domain-model]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/anti-entropy]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/api-versioning]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/aprendizado-informal]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/architecture-documentation]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/at-least-once-delivery]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/at-least-once]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/auto-instrumentation]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/avro]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/back-of-envelope]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/backward-compatibility]] | Stub gerado no sweep de lint (links quebrados) a partir de 4 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/bm25]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/boring-technology]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cache-invalidation]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cap-theorem-concept]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/carga-cognitiva]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cascade-pattern-llm]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/causal-consistency]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cdc]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/checkpointing-agents]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/choreography]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cognitive-load]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/complement-pattern]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/computer-use]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/contextual-retrieval]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/csp]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cursor-pagination]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/cvss]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/distributed-monolith]] | Stub gerado no sweep de lint (links quebrados) a partir de 4 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/dlq]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/dpo]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/drift-detection]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/durable-execution]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/ebpf]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/evals-llm]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/eventual-consistency]] | Stub gerado no sweep de lint (links quebrados) a partir de 6 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/faceted-search]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/failover]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/fitness-functions]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/flame-graph]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/flash-attention]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/four-golden-signals]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/gdpr]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/good-enough-engineering]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/goroutines]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/graphrag]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/hinted-handoff]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/hnsw]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/hpa]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/http2]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/hybrid-search]] | Busca semântica + por palavra-chave em paralelo, unidas por fusion; cobre o que a semântica sozinha perde |
| [[wiki/concepts/hyde]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/iac]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/jit-access]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/least-privilege]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/lgpd]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/linearizability]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/mamba-ssm]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/merkle-tree]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/mfa]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/monorepo]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/network-policy]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/one-person-company]] | Stub gerado no sweep de lint (links quebrados) a partir de 4 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/orchestration]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/owasp]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/pacelc]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/paralelismo-de-tarefas-ia]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/passkeys]] | Stub gerado no sweep de lint (links quebrados) a partir de 4 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/pentest]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/pki]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/platform-engineering]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/ports-adapters]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/processamento-assincrono]] | Receptor processa em background (workers + fila) e entrega o resultado depois; lado receptor da [[wiki/concepts/comunicacao-assincrona]] |
| [[wiki/concepts/projecao]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/prompt-injection]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/protobuf]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/rbac]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/reranking]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/right-to-erasure]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/robustness-principle]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/schema-evolution]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/schema-migration]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/semantic-cache]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/session-management]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/spiffe]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/stale-while-revalidate]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/sunset-policy]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/tech-debt]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/terraform-modules]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/terraform-state]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/terragrunt]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/tls]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/tool-use-agents]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/totp]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/ttl]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/upcasting]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/use-method]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/useMutation]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/useQuery]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/vacuum-postgresql]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/vector-clock]] | Stub gerado no sweep de lint (links quebrados) a partir de 4 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/wal]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/webauthn]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/workload-identity]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/write-behind]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/write-through]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/xfetch]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/zero-downtime]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/concepts/ztna]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |

### Backfill de Índice — Lint (2026-09-22)

| Página | Hook |
|---|---|
| [[wiki/concepts/abi]] | Define como componentes de código binário interagem entre si através do hardware. É o contrato de baixo nível que permite que code de linguagens diferentes coexista num único processo. |
| [[wiki/concepts/abstraction-bloat]] | Fenômeno documentado por Addy Osmani: agentes de IA sem supervisão geram 1000 linhas onde 100 bastariam, criando hierarquias de classes onde uma função resolveria. |
| [[wiki/concepts/abstraction-illusion]] | Conceito cunhado pelo Super Productivity Blog: a IA torna padrões sofisticados *acessíveis* sem torná-los *apropriados*. A barreira mudou de "você consegue construir?" para "você deveria construir?" — e a IA não ajuda com a segunda pergunta. |
| [[wiki/concepts/accidental-complexity]] | Complexidade acidental é aquela que o time introduziu involuntariamente — não existe por necessidade do problema, existe porque foi mais fácil adicionar do que refatorar. |
| [[wiki/concepts/ack-triplo]] | Protocolo de confirmação de entrega em 3 estados: enviado, entregue, lido. Base do modelo ✓ / ✓✓ / ✓✓ azul do WhatsApp. |
| [[wiki/concepts/adapter-pattern-analytics]] | O Adapter Pattern em analytics mobile resolve o problema de acoplamento direto a um provider (Firebase, Amplitude, Mixpanel): quando você chama o SDK do provider em 200 lugares e precisa trocar, o PR tem 500 linhas. |
| [[wiki/concepts/adaptive-bitrate-streaming]] | Player consome segmentos de 2-10s, cada um disponível em múltiplas qualidades. Muda qualidade a cada segmento conforme bandwidth — sem rebuffering. |
| [[wiki/concepts/ai-brainfry]] | AI Brainfry é o esgotamento cognitivo e mental causado pelo uso excessivo ou mal estruturado de ferramentas de IA — especialmente na supervisão e orquestração de agentes. |
| [[wiki/concepts/ambient-mesh]] | Modo de operação do Istio (1.22+) que elimina o sidecar por pod, movendo o proxy para o nível do nó. Reduz overhead de memória significativamente em clusters grandes. |
| [[wiki/concepts/analytics-pipeline]] | Processamento de eventos analíticos desacoplado do caminho crítico da aplicação. |
| [[wiki/concepts/aprendizado-por-luta]] | Conceito baseado na teoria de **desirable difficulties** (Bjork, 1994) e na **teoria da aprendizagem experiencial de Kolb**: aprender através da dificuldade e da luta produz retenção e adaptabilidade superiores ao aprendizado facilitado. |
| [[wiki/concepts/argo-rollouts]] | Controller Kubernetes para progressive delivery — estende o `Deployment` padrão com suporte a canary, blue/green e **rollback automático baseado em métricas**. |
| [[wiki/concepts/audit-log]] | Registro imutável e estruturado de toda operação sensível em um sistema. É a principal forma de evidência em auditorias de compliance (SOC 2, PCI-DSS, ISO 27001, LGPD) e em investigações de incidente. |
| [[wiki/concepts/aws-iam]] | Serviço da AWS para gerenciar **identidades** (quem pode acessar) e **permissões** (o que pode fazer). Gratuito, global e obrigatório em qualquer conta AWS. |
| [[wiki/concepts/aws-outposts]] | Rack ou servidor de hardware AWS instalado fisicamente no data center do cliente (on-premises). Roda os mesmos serviços, APIs e ferramentas da AWS — mas dentro da infraestrutura local da organização. É a solução da AWS para nuvem híbrida verdadeiramente consistente. |
| [[wiki/concepts/aws-wavelength]] | Infraestrutura AWS embutida fisicamente nas redes 5G das operadoras de telecomunicações. Permite executar aplicações com latência de milissegundo único diretamente na borda da rede móvel, sem que o tráfego precise atravessar a internet pública até uma região AWS. |
| [[wiki/concepts/back-pressure]] | Back pressure é o mecanismo pelo qual um consumidor sinaliza ao produtor para desacelerar quando não consegue processar dados na velocidade em que são gerados. |
| [[wiki/concepts/backbone-de-rede-aws]] | Rede privada de fibra óptica da AWS que interconecta todas as [[regiao-aws\|Regiões]], [[zona-de-disponibilidade\|AZs]], [[aws-cloudfront\|POPs CloudFront]] e data centers globalmente. O tráfego entre componentes AWS trafega nessa rede privada — não pela internet pública. |
| [[wiki/concepts/behavioral-patterns]] | Uma das três categorias dos 23 padrões [[wiki/entities/gang-of-four]]. Tratam de **como objetos se comunicam e distribuem responsabilidades** entre si — algoritmos, fluxos de controle e delegação de tarefas. |
| [[wiki/concepts/blameless-post-mortem]] | Análise de incidente focada em "o que falhou no sistema" — não "quem falhou". Blame culture causa escalonamento tardio (pessoas escondem problemas) e aprendizado superficial (solução é punir, não corrigir o sistema). |
| [[wiki/concepts/blast-radius]] | Extensão do impacto quando um componente falha. Quanto menor o blast radius, mais contida a falha. |
| [[wiki/concepts/bloqueio-de-agenda]] | Reservar explicitamente horários para tarefas importantes — antes que outros preencham o calendário. |
| [[wiki/concepts/bridge-pattern]] | Padrão [[structural-patterns\|estrutural]] que divide uma classe grande ou um conjunto de classes relacionadas em duas hierarquias separadas — **abstração** e **implementação** — que podem ser desenvolvidas independentemente. |
| [[wiki/concepts/builder-pattern]] | Padrão [[creational-patterns\|criacional]] que constrói objetos complexos **passo a passo**, separando a construção da representação final. Permite encadear métodos (method chaining) em qualquer ordem e omitir os opcionais. |
| [[wiki/concepts/bulkhead]] | Padrão de resiliência que isola recursos (threads, conexões, semáforos) por downstream. Falha de um serviço não esgota recursos dos outros. |
| [[wiki/concepts/cache-hot-path]] | Estratégia de cache em camadas que aproveita a distribuição power law do tráfego — a minoria das entradas recebe a maioria dos acessos. |
| [[wiki/concepts/cache-layer]] | Camada de infraestrutura que armazena resultados de operações custosas em memória (ou storage rápido) para evitar reprocessamento. Pertence à infraestrutura — não é regra de negócio. |
| [[wiki/concepts/cache-stampede]] | Cache stampede (também chamado dog-piling) é quando múltiplos callers detectam um cache miss simultaneamente e todos vão ao origin (banco, API) ao mesmo tempo para reconstruir o dado. |
| [[wiki/concepts/calling-convention]] | Conjunto de regras que define **como uma função é chamada a nível de hardware**: quais registradores carregam os parâmetros, em qual ordem, quem salva e restaura registradores, e onde o valor de retorno é depositado. |
| [[wiki/concepts/cassandra-schema]] | Banco wide-column projetado para escrita intensa, TTL nativo, e scale linear horizontal. Schema deve ser modelado pelo padrão de acesso — não pelo domínio. |
| [[wiki/concepts/cdn-strategy]] | Rede de servidores de borda (PoPs) que serve conteúdo do nó mais próximo do usuário — elimina latência intercontinental. |
| [[wiki/concepts/chain-of-responsibility-pattern]] | Padrão [[behavioral-patterns\|comportamental]] que passa um pedido por uma **corrente dinâmica de handlers** até que um deles o processe. Cada handler decide processar o pedido ou passá-lo para o próximo na corrente. |
| [[wiki/concepts/chat-distribuido]] | Problema de roteamento de mensagem quando sender e receiver estão conectados em chat servers diferentes. |
| [[wiki/concepts/circuit-breaker]] | Padrão de resiliência inspirado no disjuntor elétrico: quando um downstream falha com frequência, interrompe o circuito para proteger o chamador — evita [[wiki/concepts/falha-em-cascata]] e libera recursos enquanto o downstream se recupera. |
| [[wiki/concepts/cluster]] | Grupo de máquinas (nodes) que trabalham juntas e se apresentam como um sistema único para clients externos. Resolve três problemas centrais em sistemas distribuídos: |
| [[wiki/concepts/comentarios-o-que-nao-o-como]] | Comentários devem explicar o **propósito** (o quê) do código — nunca o mecanismo interno (o como). Se você precisa de um comentário para explicar como o código funciona, o código precisa ser refatorado para ser autoexplicativo. |
| [[wiki/concepts/compaction-intencional]] | Técnica de gerenciamento de context window que consiste em comprimir periodicamente o contexto acumulado num arquivo markdown estruturado, iniciar uma nova sessão com esse arquivo como input, e permitir que o agente retome o trabalho sem o ruído de turnos anteriores. |
| [[wiki/concepts/compliance]] | Conformidade com regras externas — leis, regulamentos ou padrões da indústria — que definem como sistemas, dados e processos devem ser gerenciados. É a resposta documentada e verificável à pergunta: "como você protege os dados?". |
| [[wiki/concepts/compound-components]] | Padrão onde **componentes filhos compartilham estado implicitamente** com o pai via Context — sem prop drilling. API estilo `<Select.Trigger>`, `<Select.Options>`. |
| [[wiki/concepts/comprimento-de-funcao]] | O tamanho máximo de uma função é inversamente proporcional à sua complexidade e nível de aninhamento. Funções complexas e aninhadas devem ser curtas. Funções simples podem ser longas. |
| [[wiki/concepts/comunicar-progresso]] | Atualizar os envolvidos ao longo do processo — não só no final quando o prazo estoura. |
| [[wiki/concepts/connection-pooling]] | Reutiliza conexões abertas ao banco. Sem pool, cada request abre/fecha uma conexão — overhead de handshake TCP + autenticação. |
| [[wiki/concepts/container-presenter]] | Separa **lógica** (fetch, estado, mutações) de **apresentação** (JSX puro). O Presenter não tem efeitos — recebe dados e callbacks via props. |
| [[wiki/concepts/context-api]] | Mecanismo do React para **compartilhar estado entre componentes sem prop drilling**. Ideal para dados de **baixa frequência de mudança**: tema, locale, usuário autenticado. |
| [[wiki/concepts/control-plane]] | Componente central de um [[wiki/concepts/cluster]] responsável por decidir onde cada workload roda. Clients falam com o control plane, não com nodes individuais. |
| [[wiki/concepts/crdt]] | Estrutura de dados projetada para ser replicada em múltiplos nós e sempre convergir para o mesmo estado, independente da ordem de recebimento das operações. Não precisa de servidor central de coordenação. |
| [[wiki/concepts/creational-patterns]] | Uma das três categorias dos 23 padrões [[wiki/entities/gang-of-four]]. Tratam de **como objetos são criados**, dando flexibilidade sobre quando, como e qual objeto é instanciado — em vez de criar diretamente com `new`. |
| [[wiki/concepts/custom-hooks]] | Funções que **extraem lógica stateful reutilizável** para fora de componentes. Toda função que começa com `use` e chama outros hooks é um custom hook. |
| [[wiki/concepts/data-residency]] | Restrição legal ou regulatória que determina em qual país ou região geográfica os dados devem ser armazenados e processados. Dado do Brasil, sob LGPD, pode não sair do território nacional dependendo da base legal e do tipo de dado. |
| [[wiki/concepts/db-sharding]] | Particionamento horizontal de um banco de dados em múltiplos nós independentes (shards) para ultrapassar os limites de uma única máquina. |
| [[wiki/concepts/design-discussion]] | Fase de alinhamento que substitui o plano de implementação detalhado no [[wiki/concepts/rpi-workflow]]. Em vez de pedir ao agente um plano de 1.000 linhas com arquivos, funções e imports, você conduz uma **conversa sobre o design** — focando no entendimento mútuo, não no código que vai ser gerado. |
| [[wiki/concepts/distributed-tracing]] | Técnica de observabilidade que registra o caminho completo de um request por múltiplos serviços, mostrando latência por etapa. |
| [[wiki/concepts/distributed-transactions]] | Garantia de atomicidade entre múltiplos serviços ou bancos de dados independentes. |
| [[wiki/concepts/dns]] | Sistema que traduz nomes de domínio legíveis (ex: `api.empresa.com`) em endereços IP. É o primeiro componente atravessado por qualquer requisição. O fluxo de resolução percorre cache local → resolver recursivo → root NS → TLD NS → authoritative NS, cacheando cada nível pelo TTL configurado. |
| [[wiki/concepts/documentar-conquistas]] | Lista diária de pequenas vitórias — bug resolvido, etapa concluída, rotina cumprida. |
| [[wiki/concepts/dsar]] | Data Subject Access Request — direito do usuário de acessar, corrigir ou deletar todos os seus dados pessoais. Na LGPD (Art. 18) e no GDPR (Art. 17), empresas têm prazo definido para responder (LGPD: 15 dias para informar, GDPR: 30 dias para responder/executar). |
| [[wiki/concepts/dumb-zone]] | Região da context window onde a qualidade das respostas começa a degradar. A partir de **~40% de uso da context window**, retornos decrescentes são observados empiricamente. A zona abaixo desse threshold é chamada de **smart zone**. |
| [[wiki/concepts/dynamic-linking]] | Estratégia de linking onde o executável não copia o código das bibliotecas — apenas registra **referências** a elas. Em runtime, o sistema operacional carrega as funções necessárias no address space do processo sob demanda. |
| [[wiki/concepts/ego-driven-development]] | Ego-Driven Development é quando decisões técnicas são guiadas pela necessidade de demonstrar conhecimento ou impressionar, em vez de serem guiadas pelos requisitos do projeto. A abstração vira troféu, não ferramenta. |
| [[wiki/concepts/encoding]] | Encoding é a transformação de dados de uma forma para outra com o propósito de armazenamento ou transmissão. Não envolve segredo — qualquer pessoa com conhecimento do esquema de encoding pode reverter a transformação. |
| [[wiki/concepts/encryption]] | Encryption (criptografia) é a transformação de dados em uma forma ilegível (ciphertext) que só pode ser revertida com a **chave correta**. Diferente do hashing, é reversível — mas apenas por quem possui a chave. |
| [[wiki/concepts/entendimento-do-dominio]] | Software é construído para resolver algo num domínio específico. Entender esse domínio — como designers trabalham, como mercados financeiros funcionam, como fluxos clínicos ocorrem — melhora diretamente a qualidade das decisões arquiteturais e de produto. |
| [[wiki/concepts/equity-como-diferencial]] | Equity — RSUs em Big Tech ou stock options em startups — é o maior componente de compensação em Tier 3 e o principal motivo pelo qual sites de benchmark subestimam salários do topo do mercado. Quem não entende equity subestima sistematicamente o gap entre tiers. |
| [[wiki/concepts/error-boundary]] | Componente que **captura erros JavaScript na árvore de componentes filhos** e exibe uma UI de fallback em vez de quebrar a tela inteira. |
| [[wiki/concepts/error-budget]] | Quantidade de falha permitida antes de violar o [[wiki/concepts/slo]]. Governa a decisão de velocidade vs. estabilidade de forma objetiva e sem negociação subjetiva. |
| [[wiki/concepts/error-budget-policy]] | Conjunto de regras que mapeia o nível atual do [[wiki/concepts/error-budget]] para decisões de release e operação. Elimina negociação subjetiva entre Dev e Ops. |
| [[wiki/concepts/escrever-para-aprender]] | Escrever sobre o que está aprendendo — não depois de ter aprendido. |
| [[wiki/concepts/essential-complexity]] | Complexidade essencial é inerente ao problema sendo resolvido. Não pode ser removida por melhor design, melhor abstração ou melhor tecnologia — existe porque o domínio é genuinamente difícil. |
| [[wiki/concepts/estimativas-back-of-envelope]] | Cálculos rápidos de escala para validar decisões arquiteturais e identificar gargalos antes de desenhar o sistema. |
| [[wiki/concepts/expand-contract]] | Padrão para DB migrations compatíveis com duas versões do código simultaneamente — obrigatório em [[wiki/concepts/blue-green-deploy]], [[wiki/concepts/canary-release]] e [[wiki/concepts/rolling-update]]. |
| [[wiki/concepts/fail-fast]] | Rejeitar requisições imediatamente quando o sistema está sob pressão — ao invés de enfileirar e falhar após timeout longo. |
| [[wiki/concepts/falha-em-cascata]] | Fenômeno onde a falha ou lentidão de um serviço se propaga para serviços dependentes, derrubando componentes que estavam saudáveis. |
| [[wiki/concepts/fanout-pattern]] | Estratégia de distribuição de um evento para N destinatários. Dois modelos com trade-offs opostos. |
| [[wiki/concepts/fault-injection]] | Injeção deliberada de falhas de rede (delay, abort) para testar resiliência de serviços sem alterar código da aplicação. No Istio, configurável via VirtualService. |
| [[wiki/concepts/fazer-por-voce]] | O meta-hábito: crescimento profissional motivado por você mesmo — não pelo chefe, empresa ou colegas. |
| [[wiki/concepts/feature-sliced-architecture]] | Organização de código React por **domínio/feature** em vez de por tipo de arquivo. Escala bem em aplicações médias e grandes. |
| [[wiki/concepts/fencing-token]] | Token monotonicamente crescente emitido junto com um [[wiki/concepts/distributed-lock]]. Resolve o problema de lock "fantasma": processo lento ressuscita após o TTL expirar e acredita ainda ter o lock. |
| [[wiki/concepts/ffi]] | Mecanismo que permite chamar funções de uma linguagem a partir de outra dentro do **mesmo processo**. É a camada de código que faz a [[wiki/concepts/abi]] funcionar na prática. |
| [[wiki/concepts/finops]] | Prática de tratar custo de cloud como variável de engenharia — não só responsabilidade do financeiro. |
| [[wiki/concepts/flyweight-pattern]] | Padrão [[structural-patterns\|estrutural]] que permite acomodar mais objetos na quantidade disponível de RAM ao compartilhar partes comuns do estado entre múltiplos objetos, em vez de manter todos os dados em cada objeto. |
| [[wiki/concepts/game-day]] | Exercício planejado onde a equipe simula falhas em staging para validar runbooks, SLOs e capacidade de resposta — antes do incidente real. |
| [[wiki/concepts/geohash]] | Divide o mapa em células de tamanho progressivo, representadas como strings. Células geograficamente próximas compartilham prefixo — permite busca por proximidade via comparação de string, sem calcular distância para todos os pontos. |
| [[wiki/concepts/github-actions]] | Plataforma de CI/CD integrada ao GitHub. Pipelines definidos como YAML em `.github/workflows/`. |
| [[wiki/concepts/go-arquitetura]] | Clean Architecture em Go sem frameworks de DI — wiring manual explícito, interfaces no domínio, implementações na infraestrutura. |
| [[wiki/concepts/go-avancado]] | Recursos além do uso diário — generics, reflection, cgo, WASM e tuning de GC. |
| [[wiki/concepts/go-concorrencia]] | Go implementa **CSP (Communicating Sequential Processes)** — goroutines comunicam-se via channels em vez de compartilhar memória. Mantra: *"Do not communicate by sharing memory; share memory by communicating."* |
| [[wiki/concepts/go-ecossistema]] | A stdlib de Go é poderosa — o ecossistema complementa onde ela é verbosa. Escolher libs que estendem o padrão em vez de substituí-lo. |
| [[wiki/concepts/go-fundamentos]] | Linguagem compilada, estaticamente tipada, com GC e concorrência nativa. Projetada para sistemas distribuídos modernos: compilação rápida, binário único sem runtime externo, modelo de tipos simples e poderoso. |
| [[wiki/concepts/go-oop-composicao]] | Go não tem herança. Substitui com **composição via embedding** e **interfaces implícitas (duck typing)**. |
| [[wiki/concepts/go-producao]] | Checklist de produção para serviços Go: graceful shutdown, health checks, métricas, tracing, profiling e Docker multi-stage. |
| [[wiki/concepts/go-stdlib]] | A stdlib de Go é intencionalmente abrangente. Para a maioria dos serviços, `net/http`, `encoding/json`, `database/sql` e `testing` são suficientes sem dependências externas. |
| [[wiki/concepts/goal-gradient-effect]] | Fenômeno psicológico onde a motivação e o esforço aumentam conforme a proximidade da meta. Quanto mais perto do objetivo, mais rápido se vai — mas o efeito inverso também é verdadeiro: ambiguidade sobre o progresso mata a motivação. |
| [[wiki/concepts/graceful-degradation]] | Sistema continua funcionando com capacidade reduzida quando um componente falha — ao invés de falhar completamente. |
| [[wiki/concepts/hashing]] | Hashing é o processo de converter dados em uma representação de comprimento fixo (o hash) por meio de um algoritmo matemático. A transformação é **irreversível** — dado o hash, não é possível reconstruir o dado original. |
| [[wiki/concepts/http-redirect-301-302]] | Trade-off real em URL shorteners: rastreabilidade vs performance. |
| [[wiki/concepts/hype-de-ia]] | O hype de IA não é apenas entusiasmo natural por tecnologia nova. É parcialmente **produto deliberado** de um ciclo de capital de risco: empresas de IA captam bilhões, precisam mostrar crescimento de usuários para investidores, queimam esse capital em patrocínios e mídia, e o conteúdo de FOMO engaja melhor que conteúdo técnico. O resultado é uma saturação de conteúdo sobre IA que é ao mesmo tem... |
| [[wiki/concepts/ia-ciclo-dependencia]] | Armadilha sutil do uso de IA para geração de código: quanto menos você entende o que foi gerado, menos consegue avaliar se é bom — o que leva a usar mais IA para compensar, degradando progressivamente a competência técnica. |
| [[wiki/concepts/incident-lifecycle]] | Fluxo estruturado de resposta a incidente — da detecção à resolução e aprendizado. Previsibilidade no processo reduz tempo de resolução sob stress. |
| [[wiki/concepts/incident-roles]] | Papéis distintos durante um incidente. Separação é crítica: quando uma pessoa tenta coordenar E investigar ao mesmo tempo, perde visão de ambos. |
| [[wiki/concepts/incident-severity]] | Classificação de incidentes por impacto — determina velocidade de resposta e escalonamento. Definir severidade imediatamente após o acknowledge evita both sub-reação (SEV-1 tratado como SEV-3) e over-reação (SEV-4 gerando war room). |
| [[wiki/concepts/indentacao-como-aviso]] | Indentação padrão é 8 caracteres (Linux Kernel Coding Style). Quando o código "sai da tela" com esse tamanho de indentação, o sinal é claro: há aninhamento demais. A solução é refatorar o aninhamento — não reduzir a indentação para esconder o problema. |
| [[wiki/concepts/infinite-query]] | Hook do TanStack Query para **paginação baseada em cursor** e **scroll infinito**. Acumula páginas no cache conforme o usuário avança. |
| [[wiki/concepts/instruction-budget]] | Limite implícito de instruções que um LLM consegue seguir de forma consistente numa mesma context window. Não é documentado oficialmente por nenhum provider, mas a estimativa empírica — baseada em uso real com coding agents — é de **~150 a 200 instruções**. Além disso, a atenção começa a fragmentar e cada instrução adicional é um dado: o modelo pode ou não seguir. |
| [[wiki/concepts/jsx]] | Extensão de sintaxe do JavaScript que se parece com HTML. Compilado por Babel/TypeScript para chamadas `React.createElement(...)`. |
| [[wiki/concepts/kiss]] | KISS (Keep It Simple, Stupid / Keep It Simple and Stupid) é o princípio de evitar aumentar a complexidade de uma solução além do necessário para resolver o problema. Não é limitação de conhecimento — é disciplina intencional de suprimir complexidade desnecessária. |
| [[wiki/concepts/lazy-initialization]] | Técnica que adia a criação ou inicialização de um objeto até o momento em que ele é realmente necessário. Evita custo de inicialização quando o objeto pode nunca ser usado. |
| [[wiki/concepts/ledger-dupla-entrada]] | Modelo contábil onde cada transação gera exatamente duas entradas: um débito e um crédito de mesmo valor. A soma de todos os débitos sempre iguala a soma de todos os créditos. |
| [[wiki/concepts/littles-law]] | Fórmula para dimensionar concorrência ideal de um sistema. |
| [[wiki/concepts/living-documentation]] | Documentação **gerada automaticamente a partir do código ou testes** — nunca escrita à mão, nunca desatualizada. Princípio central: se precisa de manutenção manual separada do código, vai divergir. É o oposto de um Confluence cheio de páginas que ninguém atualiza. |
| [[wiki/concepts/logs-em-producao]] | Logs são mais importantes que o código. Quando algo quebra em produção às 3h, logs determinam se você resolve em minutos ou passa horas debugando às cegas. |
| [[wiki/concepts/media-upload-pattern]] | Upload de mídia direto para object storage (S3), sem passar pelo servidor de aplicação. Reduz carga no servidor e escala naturalmente. |
| [[wiki/concepts/mediator-pattern]] | Padrão [[behavioral-patterns\|comportamental]] que define um objeto que encapsula como um conjunto de objetos interage. O Mediator promove o desacoplamento ao evitar que objetos se refiram uns aos outros explicitamente — eles se comunicam apenas através do mediador. |
| [[wiki/concepts/mental-alignment]] | O real propósito do code review: manter todos no time com o mesmo modelo mental de como o codebase está mudando e por quê. Não é só sobre encontrar bugs — é sobre **sincronização cognitiva**. |
| [[wiki/concepts/mobile-animacoes-performaticas]] | Animações devem rodar na UI thread — nunca cruzar a bridge JS (RN) ou bloquear a thread principal de lógica. |
| [[wiki/concepts/mobile-armazenamento-local]] | ```js |
| [[wiki/concepts/mobile-baseline-profiles]] | Instrui o ART a pré-compilar caminhos críticos antes da primeira execução — reduz cold start 30-40%. |
| [[wiki/concepts/mobile-biometria]] | Dados biométricos ficam no hardware do dispositivo — o app recebe apenas sucesso ou falha. |
| [[wiki/concepts/mobile-chamadas-http]] | ```ts |
| [[wiki/concepts/mobile-cicd]] | ``` |
| [[wiki/concepts/mobile-cross-platform-decision]] | Renderiza com Impeller/Skia próprio — UI **idêntica** em iOS e Android. Dart como linguagem. Ideal quando UI cross-platform consistente é prioridade e o time aceita aprender Dart. |
| [[wiki/concepts/mobile-deep-links]] | 1. Hospedar `/.well-known/apple-app-site-association` no domínio |
| [[wiki/concepts/mobile-design-system]] | ``` |
| [[wiki/concepts/mobile-feature-flags]] | Dissociam deploy de release — código vai para produção, ativação é controlada remotamente. |
| [[wiki/concepts/mobile-kmp]] | Compartilha lógica de negócio (domain + data) entre iOS e Android. UI permanece nativa em cada plataforma. |
| [[wiki/concepts/mobile-layouts-responsivos]] | ```js |
| [[wiki/concepts/mobile-metricas-criticas]] | - **Cold Start:** app não estava na memória — processo criado, Application criada, primeira Activity |
| [[wiki/concepts/mobile-monetizacao]] | ```ts |
| [[wiki/concepts/mobile-monitoramento]] | - **Crash reporting:** Firebase Crashlytics (gratuito) ou Sentry (session replay) |
| [[wiki/concepts/mobile-navegacao]] | ``` |
| [[wiki/concepts/mobile-offline-first-avancado]] | ```sql |
| [[wiki/concepts/mobile-offline-first-basico]] | Mostrar dados imediatamente do cache — buscar atualização em background. |
| [[wiki/concepts/mobile-on-device-ai]] | Inferência local: privacidade, latência zero, funciona offline, sem custo de API. |
| [[wiki/concepts/mobile-performance-listas]] | Virtualização obrigatória em listas longas — renderizar apenas itens visíveis + buffer. |
| [[wiki/concepts/mobile-permissoes]] | Pedir permissão no momento de uso — não no launch. Taxa de concessão 3x maior quando o usuário entende o motivo. |
| [[wiki/concepts/mobile-profiling]] | Medir antes de otimizar — nunca otimizar por intuição. |
| [[wiki/concepts/mobile-publicacao-aso]] | ``` |
| [[wiki/concepts/mobile-push-notifications]] | ``` |
| [[wiki/concepts/mobile-seguranca]] | ``` |
| [[wiki/concepts/mobile-state-management-global]] | - Dados de autenticação (usuário logado, tokens) |
| [[wiki/concepts/mobile-state-management-local]] | Estado local primeiro — elevar para global apenas quando necessário. |
| [[wiki/concepts/mobile-testes]] | ``` |
| [[wiki/concepts/modelo-trimodal-compensacao]] | O mercado de tech não tem uma distribuição salarial uniforme — tem três distribuições distintas com seus próprios centros de gravidade. A mesma posição pode pagar 2–4x mais dependendo do tier da empresa. Desenvolvido por Gergely Orosz em 2021 com dados da Holanda, validado globalmente. |
| [[wiki/concepts/monorepo-mobile]] | Estrutura de repositório único para múltiplos apps mobile que compartilham packages de infraestrutura. Recomendada quando os apps são mantidos pela mesma equipe. |
| [[wiki/concepts/mtls]] | TLS onde tanto o cliente quanto o servidor apresentam certificados para autenticação mútua. No contexto de [[wiki/concepts/service-mesh]], ativado automaticamente entre todos os serviços sem alterar código da aplicação. |
| [[wiki/concepts/multi-tenancy]] | Modelo onde múltiplos clientes (tenants) compartilham a mesma infraestrutura. Padrão de SaaS. A escolha do modelo de isolamento é irreversível no curto prazo — errar cedo = migração de meses. |
| [[wiki/concepts/naming]] | Nomear bem é uma das habilidades mais subestimadas em desenvolvimento. Nomes ruins compõem **dívida cognitiva permanente** — cada leitura futura do código custa mais do que custaria ter passado 5 minutos pensando no nome certo. |
| [[wiki/concepts/native-module]] | Native Module é a ponte entre JavaScript e código nativo (Kotlin/Swift) no React Native. Usado quando não existe lib npm madura para uma funcionalidade específica da plataforma. |
| [[wiki/concepts/neuroplasticidade]] | Capacidade do sistema nervoso de mudar, adaptar-se e moldar-se a nível estrutural e funcional ao longo do desenvolvimento e quando sujeito a novas experiências. É a base da formação de memórias e da aprendizagem. |
| [[wiki/concepts/nosql]] | Categoria de bancos de dados que não seguem o modelo relacional. Cada tipo resolve um problema diferente. |
| [[wiki/concepts/notification-system]] | Case clássico de system design. Desafio central: **fan-out** — um evento gera N notificações para N usuários por M canais (Push/FCM/APNs, Email, In-App/SSE, SMS/Twilio). |
| [[wiki/concepts/object-file]] | Produto da fase de montagem no [[wiki/concepts/pipeline-de-compilacao]]. Contém código de máquina para as funções do arquivo-fonte, mas **ainda não é executável** — os endereços finais das funções ainda não foram resolvidos. |
| [[wiki/concepts/operational-transformation]] | Algoritmo para edição colaborativa que transforma operações em relação ao estado atual antes de aplicá-las. Requer servidor central para sequenciar todas as operações — é o servidor que resolve conflitos. |
| [[wiki/concepts/optimistic-updates]] | Técnica de UX que **atualiza a UI imediatamente** antes da resposta do servidor. Se a requisição falhar, reverte para o estado anterior. |
| [[wiki/concepts/page-splitting]] | Operação interna do B+ Tree quando uma página (page) está cheia e precisa ser dividida para acomodar um novo valor. |
| [[wiki/concepts/paralisia-por-analise]] | Estado onde o excesso de opções ou informações impede a tomada de decisão e a execução. Em devs: escolha de framework, arquitetura, linguagem, ou abordagem se torna bloqueante ao invés de facilitador. |
| [[wiki/concepts/paridade-local-producao]] | "Funciona na minha máquina" é o sintoma — a causa é a falta de paridade entre o ambiente de desenvolvimento e produção. Quanto maior a divergência, mais difícil reproduzir bugs e mais surpresas no deploy. |
| [[wiki/concepts/pausa-estrategica]] | Quando travado, pausar e — no retorno — começar do zero ao invés de dar continuidade. |
| [[wiki/concepts/perfeccionismo-em-devs]] | Padrão comportamental onde o dev adia o ship porque o produto "ainda não está pronto" — quando na realidade nunca ficará. Funciona como mecanismo de autodefesa (self-handicapping): se o produto nunca sai, nunca pode ser julgado ou falhar. |
| [[wiki/concepts/pipeline-de-compilacao]] | O que chamamos de "compilar um programa" é na verdade um pipeline de 4 fases distintas. Compiladores como o GCC expõem cada fase individualmente — é possível entrar ou sair do pipeline em qualquer ponto. |
| [[wiki/concepts/planning-fallacy]] | Tendência cognitiva de subestimar o tempo, custo e riscos de tarefas futuras enquanto superestima os benefícios — especialmente em tarefas desconhecidas. Cunhado por Kahneman e Tversky (1979). |
| [[wiki/concepts/plano-vertical]] | Estratégia de planejamento de implementação onde cada unidade entregue é **testável imediatamente**, em oposição ao plano horizontal que entrega uma camada inteira antes de passar para a próxima. |
| [[wiki/concepts/pomodoro]] | Técnica de gerenciamento de tempo: blocos de 30 minutos de trabalho focado, seguidos de pausa curta. |
| [[wiki/concepts/postura-de-programador]] | O que separa quem persiste de quem desiste não é técnica — é postura. Postura de sobrevivência (percepção de futuro real) sustenta consistência onde curiosidade e motivação financeira falham. |
| [[wiki/concepts/presenca-online]] | Indicar se um usuário está online/offline e quando foi visto pela última vez. Um dos problemas mais caros de escalar em chat. |
| [[wiki/concepts/principio-menor-privilegio]] | Conceder a cada identidade (usuário, serviço, processo) **apenas as permissões estritamente necessárias** para executar sua função — nada mais. |
| [[wiki/concepts/proxy-pattern]] | Padrão estrutural que fornece um substituto ou espaço reservado para outro objeto. O proxy controla o acesso ao objeto real e pode executar ações antes ou depois que a requisição chega a ele. |
| [[wiki/concepts/query-key]] | O `queryKey` é o **endereço do cache** no TanStack Query. Arrays são comparados por valor. Estruturar hierarquicamente permite invalidação granular. |
| [[wiki/concepts/raft-paxos]] | Algoritmos de consenso distribuído que toleram partições de rede via quorum — diferente de [[wiki/concepts/two-phase-commit]] e [[wiki/concepts/three-phase-commit]]. |
| [[wiki/concepts/read-replicas]] | Cópias do banco primário que recebem apenas leituras. Escala reads horizontalmente sem tocar no primário. |
| [[wiki/concepts/read-your-writes]] | Garantia de que após escrever, o mesmo cliente sempre lê o valor escrito — mesmo com [[wiki/concepts/read-replicas]]. |
| [[wiki/concepts/realtime-tracking]] | Propagação de posição do motorista para o passageiro em tempo real após o match. |
| [[wiki/concepts/red-method]] | **R**ate · **E**rrors · **D**uration — três métricas que cobrem os alertas essenciais de qualquer serviço HTTP. Complemento do USE Method (Utilization, Saturation, Errors) que foca em recursos de infra. |
| [[wiki/concepts/redis-cluster]] | Modo distribuído do Redis que divide o keyspace em **16.384 hash slots** distribuídos entre nodes. Cada node é responsável por um range contínuo de slots. |
| [[wiki/concepts/redis-geo]] | Estrutura nativa do Redis para armazenar coordenadas geográficas e fazer buscas por raio. Internamente usa [[wiki/concepts/geohash]] em sorted set. |
| [[wiki/concepts/regiao-aws]] | Área geográfica independente que contém múltiplas [[zona-de-disponibilidade\|Zonas de Disponibilidade]] fisicamente separadas. Cada região é completamente isolada das demais — falhas não se propagam entre regiões. |
| [[wiki/concepts/retry-backoff]] | Padrão de resiliência para falhas transitórias de rede. Retry ingênuo (imediato ou intervalo fixo) amplifica o problema via [[wiki/concepts/thundering-herd]]. Backoff exponencial + jitter distribui a carga no tempo. |
| [[wiki/concepts/ride-matching-pipeline]] | Pipeline de 5 etapas para encontrar o melhor motorista para um passageiro em <1s. |
| [[wiki/concepts/rpi-workflow]] | Framework de três fases para trabalhar com coding agents em codebases reais. Objetivo central: manter o agente na [[wiki/concepts/dumb-zone\|smart zone]] da context window durante todo o trabalho e preservar o [[wiki/concepts/mental-alignment]] do dev sobre o que está sendo construído. |
| [[wiki/concepts/saga-pattern]] | Padrão para transações distribuídas sem locks distribuídos — usa consistência eventual com transações de compensação. |
| [[wiki/concepts/scope-creep]] | Expansão gradual e não planejada do escopo de um projeto além dos objetivos originais. Em side projects, ocorre antes de ter um único usuário — funcionalidades são adicionadas por entusiasmo, não por demanda. |
| [[wiki/concepts/sem-balas-de-prata]] | Não existe arquitetura, framework ou linguagem que resolve todos os problemas. |
| [[wiki/concepts/separacao-de-contextos]] | Princípio de isolar fisicamente as fases de trabalho com coding agents em janelas de contexto distintas, impedindo que o estado de uma fase contamine a próxima. |
| [[wiki/concepts/server-state]] | Dados que **vivem no servidor** e são apenas uma cópia local (snapshot) no cliente. Diferente do client state, o server state pode ficar desatualizado e precisa de revalidação. |
| [[wiki/concepts/service-discovery]] | Mecanismo pelo qual serviços se encontram em ambientes dinâmicos onde IPs mudam constantemente (Kubernetes, ECS, auto-scaling). Dois modelos: client-side e server-side. |
| [[wiki/concepts/service-mesh]] | Camada de infraestrutura que move cross-cutting concerns de rede (retry, timeout, circuit breaker, mTLS, tracing) para fora do código da aplicação. A aplicação não sabe que existe — ela fala com localhost, o proxy faz o trabalho. |
| [[wiki/concepts/shared-sdk]] | SDK compartilhado é o conjunto de módulos de infraestrutura que múltiplos apps mobile da mesma empresa consomem sem reimplementar. É o output central do [[wiki/concepts/monorepo-mobile]]. |
| [[wiki/concepts/sidecar-pattern]] | Container auxiliar injetado em cada pod que intercepta todo o tráfego de rede da aplicação principal. A aplicação não sabe que existe — fala com localhost, o sidecar faz retry, mTLS, coleta métricas. |
| [[wiki/concepts/singleton-pattern]] | Padrão [[creational-patterns\|criacional]] que garante que uma classe tenha **apenas uma instância** e fornece um ponto de acesso global a ela. |
| [[wiki/concepts/snowflake-id]] | ID único distribuído gerado sem coordenação central. Criado pelo Twitter. |
| [[wiki/concepts/spaced-repetition]] | Método de memorização que espaça a exposição ao mesmo assunto ao longo dos dias. Mais eficaz que estudo concentrado para retenção de longo prazo. |
| [[wiki/concepts/split-brain]] | Cenário onde uma partição de rede divide o cluster em dois grupos que tomam decisões conflitantes de forma independente — resultando em inconsistência. |
| [[wiki/concepts/sre]] | Disciplina que trata confiabilidade de sistemas como problema de engenharia. Framework central: definir o que significa "suficientemente confiável" ([[wiki/concepts/slo]]), medir se você está lá ([[wiki/concepts/sli]]), e usar a folga disponível ([[wiki/concepts/error-budget]]) para tomar decisões de velocidade vs. estabilidade. |
| [[wiki/concepts/state-pattern]] | Padrão [[behavioral-patterns\|comportamental]] que permite que um objeto altere seu comportamento quando seu **estado interno muda**. O objeto parecerá ter mudado de classe. |
| [[wiki/concepts/static-linking]] | Estratégia de linking onde o código de máquina das funções de bibliotecas externas é **copiado diretamente para dentro do executável final**. O resultado é um binário autocontido. |
| [[wiki/concepts/strategy-pattern]] | Padrão [[behavioral-patterns\|comportamental]] que define uma **família de algoritmos**, encapsula cada um em sua própria classe e os torna intercambiáveis. Elimina `if/else` crescente para variações do mesmo comportamento. |
| [[wiki/concepts/strings-de-log-integras]] | Strings visíveis ao usuário e mensagens de log nunca devem ser quebradas no meio. Uma mensagem dividida em duas linhas impede `grep` pela mensagem completa — o texto não existe inteiro em lugar nenhum no código. |
| [[wiki/concepts/structural-patterns]] | Uma das três categorias dos 23 padrões [[wiki/entities/gang-of-four]]. Tratam de **como objetos se relacionam e se compõem** para formar estruturas maiores — como Legos. |
| [[wiki/concepts/surge-pricing]] | Preço dinâmico baseado em ratio demand/supply por região geográfica. Desacoplado do caminho crítico do matching. |
| [[wiki/concepts/swr]] | Biblioteca de server state da Vercel, alternativa mais leve ao [[tanstack-query]]. Nome vem da estratégia HTTP `stale-while-revalidate`: retorna dado do cache (stale) enquanto revalida em background. |
| [[wiki/concepts/tanstack-query]] | Biblioteca de **gerenciamento de server state** para React. Resolve busca, cache, revalidação e sincronização de dados do servidor sem boilerplate manual. |
| [[wiki/concepts/tech-debt-como-ferramenta]] | Tech debt não é sinônimo de código ruim — é uma **decisão financeira consciente**: aceitar custo futuro em troca de velocidade presente. O erro não é ter debt; é não saber quando tomá-lo e quando pagá-lo. |
| [[wiki/concepts/tempo-variavel-capacidade-fixa]] | Modelo mental que inverte o bloqueio mais comum no aprendizado de programação. |
| [[wiki/concepts/temporal-coupling]] | Temporal coupling ocorre quando duas ou mais partes do sistema precisam ser executadas em uma ordem específica, mas nada no código impõe ou comunica essa ordem. |
| [[wiki/concepts/tenant-context]] | Mecanismo para identificar o tenant na borda da requisição e propagar esse contexto por toda a stack sem passar por parâmetro em cada função. |
| [[wiki/concepts/three-phase-commit]] | Extensão do [[wiki/concepts/two-phase-commit]] que adiciona fase PreCommit para eliminar blocking quando coordinator falha. **Uso real: acadêmico.** |
| [[wiki/concepts/thundering-herd]] | Fenômeno onde múltiplos clientes disparam requests simultâneos para o mesmo recurso, amplificando a carga no exato momento em que o sistema está mais vulnerável — geralmente durante recuperação de uma falha. |
| [[wiki/concepts/tier-de-empresas-tech]] | Empresas tech se agrupam em três tiers de compensação. Identificar o tier de uma empresa antes de uma negociação ou mudança de emprego é essencial para avaliar a oferta corretamente. |
| [[wiki/concepts/toolchain]] | Um **pipeline de ferramentas** executadas em sequência, onde cada etapa consome o output da anterior. O que chamamos casualmente de "compilador" geralmente é uma toolchain inteira. |
| [[wiki/concepts/two-phase-commit]] | Protocolo de consenso distribuído para garantir atomicidade em transações que envolvem múltiplos participantes. Um coordinator centraliza a decisão: ou todos commitam, ou nenhum commita. |
| [[wiki/concepts/useEffect]] | Hook para **sincronizar o componente com sistemas externos** — APIs, DOM, timers, WebSockets, subscriptions. Não é para lógica de negócio. |
| [[wiki/concepts/useReducer]] | Alternativa ao [[useState]] para **estado complexo com múltiplas ações relacionadas**. Segue o padrão Redux: `(state, action) => newState`. |
| [[wiki/concepts/useRef]] | Hook com dois usos principais: |
| [[wiki/concepts/useState]] | Hook que adiciona **memória local** a um componente funcional. Quando o estado muda, o componente re-renderiza. |
| [[wiki/concepts/usuarios-como-agentes-do-caos]] | Toda suposição não testada será quebrada por algum usuário. Inputs impossíveis tornam-se comuns assim que alguém real começa a usar o sistema. |
| [[wiki/concepts/uuid]] | Identificador único de 128 bits projetado para ser gerado sem coordenação entre sistemas. |
| [[wiki/concepts/vertical-slice-architecture]] | Organização de código por *feature* (corte vertical), não por *camada* (corte horizontal). Cada feature contém tudo que precisa: handler, lógica de negócio, acesso a dados. |
| [[wiki/concepts/vibe-coding]] | Vibe Coding é o padrão de trabalho onde o desenvolvedor orquestra múltiplos agentes de IA em paralelo, submetendo prompts continuamente enquanto aguarda resultados anteriores — criando múltiplas threads de desenvolvimento simultâneas. |
| [[wiki/concepts/video-transcoding]] | Conversão do vídeo original para múltiplas qualidades e formatos, de forma assíncrona e paralela. |
| [[wiki/concepts/vocabulario-tecnico]] | Conjunto de termos que permitem nomear conceitos de software com precisão. Não é decorar definições — é entender o *porquê* de cada termo existir e o problema que ele resolve ao nomear algo. |
| [[wiki/concepts/voluntariar-para-desconhecido]] | Oferecer-se para tarefas que você não sabe fazer — deixando claro que não sabe, mas vai encarar. |
| [[wiki/concepts/yagni]] | Princípio do Extreme Programming (Kent Beck, 1999): não implemente algo até que você *precise* — não até que você *acha* que vai precisar. |
| [[wiki/concepts/zona-de-disponibilidade]] | Data center (ou cluster de data centers) fisicamente isolado dentro de uma [[regiao-aws\|Região AWS]]. AZs são interconectadas por links de fibra dedicados de baixa latência, alta capacidade e totalmente redundantes. |
| [[wiki/concepts/zona-local-aws]] | Extensão de uma [[regiao-aws\|Região AWS]] posicionada em grandes centros metropolitanos, fora da localização física da região principal. Permite executar workloads com latência de um dígito (single-digit ms) para usuários finais em cidades específicas. |
| [[wiki/concepts/zona-local-dedicada]] | Infraestrutura de nuvem AWS criada especificamente para um cliente, setor ou governo, para atender a requisitos regulatórios e de [[soberania-digital]]. Diferente de uma [[zona-local-aws\|Zona Local]] padrão, é isolada e dedicada — operada pela AWS, mas com acesso restrito à entidade contratante. |

### Sistemas Distribuídos — CAP, PACELC e Incidentes

| Página | Hook |
|---|---|
| [[wiki/concepts/github-incidente-2018-particao-de-rede]] | Link caiu 43 s, dois data centers aceitaram escritas: 24 h+ para reconciliar |
| [[wiki/concepts/disponibilidade-no-teorema-cap]] | Disponível no CAP = todo nó vivo responde sem erro, mesmo isolado |
| [[wiki/concepts/analogia-agencias-bancarias-cap]] | Malote não chega: recusar saque (C) ou pagar com caixa local (A) |
| [[wiki/concepts/custo-da-leitura-forte-vs-local]] | Leitura local ~0,05 ms vs. forte +0,19 ms de round trip ao quórum |
| [[wiki/concepts/falacias-da-computacao-distribuida]] | "A rede é confiável" e "a latência é zero" |
| [[wiki/concepts/harness-em-dominios-regulados-credito]] | Harness em crédito: teto, explicação auditável, conformidade |
| [[wiki/concepts/harness-componentes-por-capacidade]] | De-para de Trivedy: comportamento desejado → componente de harness |
| [[wiki/concepts/trava-deterministica-no-harness]] | Erro do agente vira trava no harness, não só ajuste de prompt (Hashimoto) |
| [[wiki/concepts/contribuidor-de-alto-impacto]] | Quem gera o maior impacto (receita), não mais horas nem melhor código |
| [[wiki/concepts/high-agency-founder-mode]] | Alta autonomia: agir proativamente para melhorar a empresa |
| [[wiki/concepts/fim-do-comedor-de-ticket]] | Dev que só executa ticket está sendo substituído por quem entende o negócio |
| [[wiki/concepts/taste-do-desenvolvedor]] | Feeling de implementar o que o cliente quer |
| [[wiki/concepts/interdisciplinaridade-double-major]] | Dominar duas áreas para melhorar processos fora da própria |
| [[wiki/concepts/empresas-grandes-em-modo-startup]] | IA leva grandes empresas ao modelo de times autônomos |
| [[wiki/concepts/amazon-leadership-principles]] | Princípios da Amazon como evidência do perfil high agency |
| [[wiki/concepts/evento-vs-comando]] | Evento diz o que aconteceu (produtor dono da informação); comando é acoplamento direto |
| [[wiki/concepts/mensageria-vs-eda]] | Broker como mediador não é arquitetura orientada a eventos |
| [[wiki/concepts/evento-enxuto-vs-evento-gordo]] | Só IDs vs. estado completo: acoplamento, LGPD, versionamento e EOL |
| [[wiki/concepts/primeira-adocao-de-tecnologia-com-conforto]] | Primeira adoção em caso de baixo risco para ganhar confiança |
| [[wiki/concepts/eda-de-fachada]] | Vocabulário de eventos com banco compartilhado e alto acoplamento |
| [[wiki/concepts/infraestrutura-declarativa]] | Estado desejado declarado; a ferramenta compara com o state e aplica só a diferença |
| [[wiki/concepts/hcl]] | Linguagem do Terraform (arquivos .tf, blocos) |
| [[wiki/concepts/terraform-provider]] | Plugin que fala com a API do provedor (AWS, GCP, Azure, Kubernetes) |
| [[wiki/concepts/terraform-workflow]] | terraform init → plan → apply |
| [[wiki/concepts/terraform-blocos]] | provider, resource, variable e demais blocos do HCL |
| [[wiki/concepts/terraform-registry]] | Documentação de providers e módulos; preferir oficiais |
| [[wiki/concepts/terraform-argumentos-e-atributos]] | Inputs (argumentos) e outputs (atributos) de um resource |
| [[wiki/concepts/ami]] | Imagem/SO da EC2; obrigatória sem launch_template |

### JavaScript Ninja, semana 15, vídeo 02: o objeto this

| Page | Hook |
|---|---|
| [[wiki/concepts/this-javascript]] | Valor decidido pela chamada: `new` > `call`/`apply`/`bind` > `obj.metodo()` > função solta (global ou `undefined` em modo estrito); arrow herda; método solto perde o `this` |
| [[wiki/concepts/funcao-construtora-javascript]] | Função chamada com `new`: objeto novo ligado a `prototype`, `this` aponta para ele, retorno de objeto substitui; sem `new` vaza para o global; `class` e fábrica como alternativas |

### JavaScript Ninja, semana 15, vídeo 03: objeto arguments

| Page | Hook |
|---|---|
| [[wiki/concepts/arguments-javascript]] | Objeto implícito com todos os argumentos da chamada; array-like (converter com `Array.from`); ligado aos parâmetros fora do modo estrito; ausente em arrow; substituído pelo rest parameter `...args` |

### JavaScript Ninja, semana 16, vídeo 01: use strict (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/modo-estrito-javascript]] | `'use strict'` (ES5): global implícita vira `ReferenceError`, `this` solto é `undefined`, `with` proibido, `eval` isolado; só como primeira instrução; automático em módulos ES e `class`; dentro da IIFE na era da concatenação |

### JavaScript Ninja, semana 16, vídeo 02: with e this undefined (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/with-javascript]] | Põe um objeto na frente da cadeia de escopo; nome solto pode ser propriedade ou variável de fora conforme o objeto; `SyntaxError` no modo estrito; substituir por variável ou desestruturação |

### JavaScript Ninja, semana 16, vídeo 03: delete, objetos e funções (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/operador-delete-javascript]] | Remove propriedade configurável; variável dá `false` (normal) ou `SyntaxError` (estrito); não configurável dá `TypeError` no estrito; não apaga objetos nem libera memória; em array deixa buraco |

### JavaScript Ninja, semana 16, vídeo 04: objeto String (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/metodos-de-string-javascript]] | Métodos de `String.prototype` com exemplos verificados; todos devolvem string nova; `length` em UTF-16; `replace` só a primeira × `replaceAll`; `slice` × `substring`; `split`/`join` como ponte para arrays |

### JavaScript Ninja, semana 16, vídeo 05: objeto String, parte 2 (2026-12-01)

| Page | Hook |
|---|---|
| [[wiki/concepts/encadeamento-de-metodos]] | `a.f().g()` sobre o valor devolvido; por valor novo (strings, `map`/`filter`) ou por `this` (builder, jQuery); quebra quando o tipo muda, o método devolve outra coisa ou surge `undefined` (`?.`) |

## Entities

### Next.js 16: Cache Components e use cache (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/entities/nextjs]] | Metaframework React da Vercel; do App Router (13) e cache implícito (≤ 15) ao cache explícito com `use cache` (16) |

### Better Auth no front-end com React (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/entities/better-auth]] | Framework de auth em TypeScript que roda na sua app e no seu banco (nível 2 da escada de terceirização); sessão em cookie, plugins (social, passkeys, 2FA, organizações, pagamentos), `trustedOrigins` anti-CSRF |

### Os principais modelos de IA e o que diferencia cada um (2026-11-30)

| Page | Hook |
|---|---|
| [[wiki/entities/perplexity]] | Busca com IA que cita fontes; produto que orquestra modelos (padrão RAG de busca), não modelo de fundação |

- [[wiki/entities/fernando-daciuk]] — instrutor do curso JavaScript Ninja ("Fernanda Gentil" na legenda)
- [[wiki/entities/javascript-ninja]] — curso de JavaScript de Fernando Daciuk, era ES5 (não confundir com o Lapa Ninja)
- [[wiki/entities/como-se-virar]] — plataforma de ensino gamificada de uma dupla de médicos para calouros de medicina (CSV); origem do DashClass
- [[wiki/entities/gustavo-web]] — professor de PHP (ex-UpInside, Black Dev); Násser desenhou a plataforma dele
- [[wiki/entities/dash-class]] — módulo e projeto de dashboards do FrontPUSH: plataforma de ensino com painel administrativo
- [[wiki/entities/finclass]] — streaming de educação financeira do Grupo Primo; Násser ajudou no player de vídeo
- [[wiki/entities/lapa-ninja]] — galeria de landing pages por categoria; uma das três fontes diárias do Násser
- [[wiki/entities/behance]] — portfólios criativos da Adobe; uma das três fontes diárias do Násser
- [[wiki/entities/halo-lab]] — estúdio de design (ucraniano, não "americano") a seguir no Dribbble
- [[wiki/entities/midjourney]] — gerador pago de imagens (e vídeos curtos); no FrontPUSH, foto do zero com `--ar`/`--v 7`, plano Basic US$ 10/mês
- [[wiki/entities/nano-banana-pro]] — Gemini 3 Pro Image, do Google; no FrontPUSH, alterar fotos de referência e remover logos, plano gratuito
- [[wiki/entities/kling-ai]] — gerador de vídeo da Kuaishou com start/end frame e créditos; "CleanAI" na legenda; o "campeão" de vídeo do Násser
- [[wiki/entities/topaz-video]] — upscaling, denoise e interpolação de vídeo no desktop (Proteus, Artemis, Gaia, Theia); 1080p → 4K60
- [[wiki/entities/filezilla]] — cliente FTP/FTPS/SFTP open source (e servidor no XAMPP); no FrontPUSH, upload do portfólio para public_html
- [[wiki/entities/phpmyadmin]] — administração web de MySQL/MariaDB em PHP; vem no XAMPP e no cPanel; no FrontPUSH, "programinha" com interface gráfica
- [[wiki/entities/wordpress]] — CMS em PHP + MySQL, o mais instalado em hospedagem compartilhada; no FrontPUSH, motivo para indicar HostGator/Hostinger
- [[wiki/entities/cpanel]] — painel da hospedagem compartilhada: domínios, zona DNS, SSL, MySQL, FTP, WordPress; credenciais no e-mail técnico da HostGator
- [[wiki/entities/xampp]] — pacote local com Apache, MariaDB, PHP, FileZilla, Mercury e Tomcat; no FrontPUSH, liga o Apache (80/443) para o site em PHP abrir em `localhost/frontpush`
- [[wiki/entities/php]] — linguagem no servidor que gera o HTML por requisição; precisa do interpretador (mod_php, PHP-FPM, `php -S`); o site do FrontPUSH é em PHP
- [[wiki/entities/registro-br]] — registro de domínios `.br` do NIC.br; no FrontPUSH, "o órgão para [...] registrar o domínio no Brasil"; não vende `.com`
- [[wiki/entities/chrome-devtools]] — ferramentas de desenvolvedor do Chrome; no FrontPUSH, editar CSS ao vivo e o editor de cubic-bezier
- [[wiki/entities/cubic-bezier-com]] — ferramenta de Lea Verou para desenhar curvas `cubic-bezier()`, comparar com presets e copiar o valor
- [[wiki/entities/anime-js]] — biblioteca JS de animação (MIT, Julian Garnier); timelines, stagger, SVG; v4 modular com modo WAAPI; "uma das preferidas" de Násser
- [[wiki/entities/after-effects]] — programa da Adobe de animação e motion graphics; onde Násser aprendeu linha do tempo, keyframes e easing; exporta para a web via Lottie
- [[wiki/entities/axlepush]] — curso em PT-BR de assets 3D para a web com o Spline (Násser, inferido), provavelmente do fim de 2023
- [[wiki/entities/spline]] — ferramenta web de design 3D colaborativa; modela, anima e exporta para web, Webflow, foto e vídeo; simplifica luz e sombra e limita GLB
- [[wiki/entities/three-js]] — biblioteca JS de 3D sobre WebGL (mrdoob, 2010): cena, câmera, renderer, GLTFLoader, WebGPURenderer
- [[wiki/entities/blender]] — modelagem 3D livre e gratuita (GPL), exporta glTF
- [[wiki/entities/cinema-4d]] — modelagem 3D comercial da Maxon, forte em motion design
- [[wiki/entities/webflow]] — construtor visual de sites; elemento nativo do Spline desde a Webflow Conf 2023
- [[wiki/entities/javascript]] — linguagem da web (navegador, Node, mobile); implementa o ECMAScript; HTML conteúdo, CSS estilo, JS comportamento
- [[wiki/entities/roy-fielding]] — coautor do HTTP/1.1 e cofundador do Apache; definiu o REST na tese de 2000 como estilo arquitetural (restrições, hipertexto)
- [[wiki/entities/v8]] — motor JavaScript do Google (2008), base do Chrome, do Node e do Deno; Ignition + Sparkplug + Maglev/TurboFan (JIT)
- [[wiki/entities/libuv]] — biblioteca C de I/O assíncrono do Node: event loop com fases, rede não bloqueante, thread pool para disco e DNS
- [[wiki/entities/ryan-dahl]] — criador do Node.js (JSConf EU 2009) e do Deno (2018)
- [[wiki/entities/jstack]] — curso brasileiro de JavaScript full stack (Node, React, React Native) de Mateus Silva
- [[wiki/entities/mateus-silva]] — criador e instrutor do JStack; estilo de diálogo com aluno imaginário e slides passo a passo
- [[wiki/entities/live-sass-compiler]] — extensão do VS Code que compila Sass ao salvar ("Watch Sass"), com Autoprefixer e source map; a original (Ritwick Dey) foi arquivada em 2022, fork de Glenn Marks
- [[wiki/entities/scout-app]] — app gráfico, gratuito e multiplataforma para compilar Sass; parado desde 2021, usa LibSass (node-sass)
- [[wiki/entities/multer]] — middleware multipart do Express; diskStorage, single/array; falta limits/fileFilter e storage externo
- [[wiki/entities/joi]] — validação de schema (via celebrate no Express); @hapi/joi → joi; Zod hoje une front e back
- [[wiki/entities/netlify]] — hospedagem de front-end com build por push e CDN; SPA precisa de redirect para index.html
- [[wiki/entities/metro-bundler]] — bundler do React Native; fast refresh em dev, minifica só em release; `expo start -c` limpa cache
- [[wiki/entities/react-navigation]] — navegação do RN: NavigationContainer, stack, abas, drawer; v5 → native stack e Expo Router
- [[wiki/entities/react-native-maps]] — MapView e Marker nativos; latitudeDelta é a altura da região em graus
- [[wiki/entities/react-router]] — roteamento SPA do React; v5 (exact, useHistory) → v6 (Routes, element, useNavigate) → v7 (absorveu o Remix)
- [[wiki/entities/leaflet]] — mapas open source com react-leaflet e OpenStreetMap; Map → MapContainer e useMapEvents no v3
- [[wiki/entities/axios]] — cliente HTTP com baseURL e rejeição em 4xx/5xx; genérico de resposta não valida
- [[wiki/entities/create-react-app]] — gerador de projetos React (2016–2025), descontinuado em favor de frameworks e Vite
- [[wiki/entities/knex]] — query builder SQL para Node: migrations, seeds, transações; insert/returning e decimal variam por banco
- [[wiki/entities/insomnia]] — cliente HTTP de desktop para testar APIs; login obrigatório desde a v8 (2023)
- [[wiki/entities/diego-fernandes]] — educador da Rocketseat; trilha de Node, React e React Native da NLW #1
- [[wiki/entities/typescript]] — superset tipado do JavaScript; IntelliSense, inferência, `@types`, type stripping no Node 24+
- [[wiki/entities/react-native]] — apps iOS/Android com React e interface nativa; JavaScriptCore → Hermes, Nova Arquitetura
- [[wiki/entities/expo]] — framework e app que encapsulam as SDKs nativas do React Native; Expo Go x development builds
- [[wiki/entities/mdn-web-docs]] — documentação de referência de HTML, CSS e JS da Mozilla (com Open Web Docs); tabela de compatibilidade e selo Baseline; Násser a indica como "MDN da Firefox"
- [[wiki/entities/ibge]] — API aberta de localidades (estados e municípios) usada no formulário do Ecoleta
- [[wiki/entities/codepen]] — editor online de HTML/CSS/JS com prévia automática; ambiente do beabá de JavaScript da NLW #1
- [[wiki/entities/mayk-brito]] — educador da Rocketseat; dia 1 da NLW #1 (Ecoleta), autoria inferida
- [[wiki/entities/next-level-week]] — semana de aulas gratuitas da Rocketseat; NLW #1 constrói o Ecoleta, marketplace de pontos de coleta
- [[wiki/entities/w3schools]] — site de tutoriais de HTML/CSS (sem ligação com o W3C); Try CSS Selector destaca o que cada seletor pega; Násser o indica para valores de propriedades como `background-size`
- [[wiki/entities/vs-code]] — editor da Microsoft; Emmet nativo e extensão Live Server na aula de básico de CSS
- [[wiki/entities/bairesdev]] — outsourcing de maior volume segundo o Galego; "opiniões mistas"
- [[wiki/entities/x-team]] — outsourcing de devs de "altíssima qualidade"; exemplo "bem positivo" de porta de entrada internacional
- [[wiki/entities/toptal]] — rede de talentos remotos citada pelo volume
- [[wiki/entities/revelo]] — contratação/outsourcing citada pelo volume
- [[wiki/entities/indeed]] — job board com bastante vaga fora do Brasil
- [[wiki/entities/glassdoor]] — job board e avaliações/salários informados por funcionários (exige informar o seu); confere o Levels.fyi
- [[wiki/entities/wellfound]] — job board de startups de ponta (ex-AngelList Talent); salário publicado, muitas vagas remotas; poucas vagas, boas
- [[wiki/entities/levels-fyi]] — faixas salariais por empresa, nível e país, com ações e curva de vesting; decomposição da Total Compensation; primeiro passo para avaliar uma Big Tech
- [[wiki/entities/hacker-news]] — fórum da Y Combinator; post mensal "Who is Hiring?"
- [[wiki/entities/whatfont]] — extensão de navegador que mostra fonte, tamanho e line-height de um texto; usada para estudar sites de referência
- [[wiki/entities/wikipedia]] — enciclopédia on-line; contraexemplo de largura de texto ("te cansa um pouco rápido")
- [[wiki/entities/apple]] — big tech usada como referência de UI; links destacados, link branco x texto cinza, botões que não encolhem no mobile
- [[wiki/entities/sketch]] — ferramenta de design para Mac; site como exemplo de CTAs ("See pricing", "tente de graça") e de botões consistentes
- [[wiki/entities/pegasus-design-system]] — design system da Community do Figma; sombra dos cards (y 32, blur 64, 8% de #111) como referência na aula prática de botões
- [[wiki/entities/ui-movement]] — galeria de referências de UI por categoria (landing pages, pricing); Násser estuda ali para montar page maps e wireframes
- [[wiki/entities/jonas-miller]] — UI designer amigo de Násser; portfólio freelancer de referência (menu de quatro itens, "Interfaces que geram valor para sua marca", "solicitar proposta")
- [[wiki/entities/fabio-freire]] — UX/UI designer e dev front-end de Santa Catarina; portfólio de referência ("Olá, eu sou...", "get in touch")
- [[wiki/entities/caixa-economica-federal]] — banco público; app do auxílio emergencial (pandemia) como contraexemplo de usabilidade ("a mesmíssima experiência" da fila física)
- [[wiki/entities/quarto-criativo]] — designer de marcas cuja paleta (roxo, amarelo, tons pastéis) Násser reproduz como referência de aplicação de cor
- [[wiki/entities/google-fonts]] — catálogo aberto e gratuito de fontes do Google, espelhado no Figma sem instalar; principal referência de Násser, filtros por classificação (script como handwriting), pares sugeridos (Ubuntu + Mukta), `<link>` x `@import`
- [[wiki/entities/adobe-fonts]] — catálogo de fontes da Adobe; filtros por classificação (Slab Serif, Script, Blackletter, Mono, Hand, Decorative) e característica
- [[wiki/entities/nasser]] — instrutor do curso de UI Design do FrontPUSH (aulas 1 e 2, patterns, princípios do design); legendas o transcreviam como "Nácia"
- [[wiki/entities/color-hunt]] — site de paletas gratuitas e prontas com hexadecimais; exercício de classificar paletas na aula de paleta de Násser
- [[wiki/entities/frontpush]] — curso "sobre fazer sites" de Násser, com módulo de UI Design; landing page preta com azul só no CTA, paleta de três cores consistente
- [[wiki/entities/unsplash]] — banco de imagens de uso livre (licença própria, sem atribuição obrigatória), favorito de Násser; plugin no Figma
- [[wiki/entities/shutterstock]] — banco de imagens pago; Násser usa como referência de branding ("Letter B Logo")
- [[wiki/entities/duolingo]] — app de idiomas; mascote no onboarding como exemplo de ilustração com identidade
- [[wiki/entities/avataaars]] — biblioteca de avatares de Pablo Stanley (legenda "Avatars", confirmado); a família que não se mistura com o unDraw
- [[wiki/entities/humaaans]] — biblioteca CC0 de pessoas de Pablo Stanley (legenda "Humans", confirmado); exemplo de família consistente
- [[wiki/entities/undraw]] — biblioteca de ilustrações SVG recoloríveis pelo hex da marca; uso comercial sem crédito, sem redistribuir em pacotes
- [[wiki/entities/material-design]] — sistema de design do Google; diretrizes de imagem (ponto focal, aspect ratio, alt text) recomendadas por Násser
- [[wiki/entities/santa-monica-studio]] — estúdio de jogos do PlayStation; site com fotos reais da equipe, exemplo de humanização em Násser
- [[wiki/entities/who-can-use]] — checker de contraste de Corey Ginnivan com simulação de daltonismo, catarata, glaucoma, luz solar; nota WCAG por condição
- [[wiki/entities/feather-icons]] — família open source de ícones de linha (stroke 2, cantos arredondados, grid 24×24); a preferida de Násser
- [[wiki/entities/eva-icons]] — biblioteca open source de ícones (Akveo) que Násser usa como referência de linha minimalista
- [[wiki/entities/font-awesome]] — biblioteca de ícones (solid, regular, light, thin, duotone) que Násser usa; botões com e sem preenchimento como exemplo de hierarquia
- [[wiki/entities/iconly]] — pacote de ícones com plugin no Figma e várias famílias (bold, bulk, light...); arredondado e preenchido no Creator Push
- [[wiki/entities/creatorpush]] — projeto de Násser "mais baixo nível" que o FrontPUSH; mesma fonte, formas mais arredondadas
- [[wiki/entities/spider-man-projeto-nasser]] — projeto de Násser com style guide fora da caixa: radius 3–4 px, elementos inclinados, transparência
- [[wiki/entities/adobe-color]] — ferramenta de harmonias no círculo cromático (RYB de Itten)
- [[wiki/entities/codesec]] — projeto de UI do FrontPUSH: landing page de hacker ético com efeito Matrix na hero
- [[wiki/entities/rocketseat]] — escola de programação; branding de foguete e espaço como elementos de composição
- [[wiki/entities/playstation]] — marca da Sony; a PSN usa quadrado, X, triângulo e círculo como ambiência de marca
- [[wiki/entities/dropbox]] — armazenamento em nuvem; exemplo de UI reta e azul, com prova de clientes como ponto orgânico
- [[wiki/entities/victor-berriel]] — brand designer brasileiro; frase "não apenas copie e cole" no slide da aula de formas de Násser
- [[wiki/entities/ui-patterns-com]] — catálogo de padrões de UI e persuasivos da Learning Loop ApS, desde 2007
- [[wiki/entities/vue]] — framework JavaScript de UI; linha 3.x, projeto novo com `npm create vue@latest`
- [[wiki/entities/nodejs]] — runtime JavaScript sobre o V8; traz o npm e roda as ferramentas de front end
- [[wiki/entities/lodash]] — biblioteca utilitária de JavaScript; `cloneDeep` como gargalo no CPU profile de uma rota Node.js
- [[wiki/entities/portswigger]] — plataforma do laboratório de CSRF e referência sobre bypasses de `SameSite`
- [[wiki/entities/alan-kay]] — cunhou o termo *object-oriented programming*; define POO por mensagens, não por herança
- [[wiki/entities/fabricio-veronez]] — criador de conteúdo de cloud e DevOps, dono da Formação DevOps Pro; identificação inferida
- [[wiki/entities/link-nacional]] — empresa/canal brasileiro; roteiro de história do computador
- [[wiki/entities/charles-babbage]] — Máquina Analítica (1837), programável, nunca construída
- [[wiki/entities/ada-lovelace]] — primeiro algoritmo para a Máquina Analítica
- [[wiki/entities/eniac]] — eletrônico de propósito geral (1946), Mauchly e Eckert
- [[wiki/entities/patinho-feio]] — computador da Poli-USP (1972), 4 KB, base do G-10
- [[wiki/entities/spec2cobolrot]] — paper/projeto (Inria + Sopra Steria) que gera e envelhece COBOL com dois agentes; samples públicos no GitHub
- [[wiki/entities/daniel-miessler]] — autor de "No Robots in the Gym" e da newsletter Unsupervised Learning; assistente pessoal Kai
- [[wiki/entities/gemini-embedding-2]] — embedding multimodal do Google (texto, imagem, vídeo, áudio, documento; 3072 dims)
- [[wiki/entities/apache-http-server]] — servidor web open source ("patchy")
- [[wiki/entities/netscape]] — perdeu a guerra e originou a Mozilla
- [[wiki/entities/ruby-on-rails]] — framework que moldou o front moderno
- [[wiki/entities/adobe-flash]] — plugin que morreu com o iPhone
- [[wiki/entities/gmail]] — 1ª web app a substituir um app nativo
- [[wiki/entities/twitter-bootstrap]] — framework de CSS
- [[wiki/entities/google-cloud-platform]] — Cloud do Google: +82% a/a, backlog ~US$ 514 bi
- [[wiki/entities/google-research]] — pesquisa de eficiência (Memory Caching)
- [[wiki/entities/gemini-live]] — Gemini 3.8 Live, speech-to-speech barato

- [[wiki/entities/cassandra]] — NoSQL com sharding nativo por consistent hashing
- [[wiki/entities/scylladb]] — "Cassandra tunado", alta taxa de escrita

- [[wiki/entities/jev]] — modelo System One da TypeSafe AI
- [[wiki/entities/typesafe-ai]] — empresa criadora do Jev
- [[wiki/entities/diogo-almeida]] — fundador, ex-OpenAI (RLHF)
- [[wiki/entities/motherduck]] — caso de classificação via Jev
### Observabilidade — Ferramentas (2026-10-07)

| Página | Hook |
|---|---|
| [[wiki/entities/nginx]] | Proxy reverso/LB mais popular |
| [[wiki/entities/haproxy]] | LB dedicado, usado em empresas grandes |
| [[wiki/entities/balta]] | Criador de conteúdo C#/.NET; fundamentos com IA |
| [[wiki/entities/opentelemetry]] | Padrão aberto de instrumentação (traces, métricas, logs); primeira ferramenta no diagnóstico de gargalo |
| [[wiki/entities/prometheus]] | Métricas de séries temporais (CPU, memória, disco, rede), par do Grafana |

### Migrations com Flyway (2026-10-06)

| [[wiki/entities/kong]] | Gateway/proxy que centraliza políticas de rate limit para vários serviços |
| [[wiki/entities/spring-cloud-gateway]] | Gateway Spring; filtro RequestRateLimiter (token bucket + Redis, chave customizada) |
| [[wiki/entities/bucket4j]] | Biblioteca Java de token bucket na aplicação, integrável ao Spring |
| [[wiki/entities/nestjs-throttler]] | Rate limit do NestJS via guards, global ou por rota, storage plugável |
| Página | Descrição |
|---|---|
| [[wiki/entities/ashby]] | ATS com API pública JSON; includeCompensation traz faixa salarial |
| [[wiki/entities/greenhouse]] | ATS de startups de IA com API pública |
| [[wiki/entities/lever]] | ATS de startups de IA com API pública |
| [[wiki/entities/y-combinator]] | Aceleradora; fonte de lista de empresas-alvo |
| [[wiki/entities/flyway]] | Ferramenta de migrations (JVM/Spring Boot); SQL versionado com histórico e checksum |
| [[wiki/entities/chris-richardson]] | Autor de microservices.io e livro sobre padrões de microsserviços; referência do ACL em migração |
| [[wiki/entities/eric-evans]] | Criador do DDD; origem da Anti-Corruption Layer |

### RAG com Spring AI (2026-10-06)

| Página | Descrição |
|---|---|
| [[wiki/entities/spring-ai]] | Projeto Spring para IA: VectorStore, Document, ChatClient, modelos de embedding |
| [[wiki/entities/pgvector]] | Extensão do PostgreSQL para busca vetorial |
| [[wiki/entities/michele-brito]] | Criadora de conteúdo (microservices, IA, Java, Spring) |
| [[wiki/entities/patrick-lewis]] | Autor citado do artigo de 2020 que cunhou "RAG" |
| [[wiki/entities/danqi-chen]] | Autora citada do artigo de 2017 (precursor do recuperar-então-gerar) |

### Teorema CAP (2026-10-01)

| Página | Hook |
|---|---|
| [[wiki/entities/eric-brewer]] | Formulador do CAP; revisou o "2 de 3" em 2012 [external] |
| [[wiki/entities/nancy-lynch]] | Pesquisadora do MIT; com Seth Gilbert provou o CAP em 2002 (segundo o vídeo) |
| [[wiki/entities/seth-gilbert]] | Pesquisador do MIT; coautor da prova formal do CAP (2002) |

### ICMP Browser (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/entities/icmp-browser]] | Proxy/navegador em Go sobre ICMP (prova de conceito) |

### Terminal Web (2026-09-30)

| Página | Hook |
|---|---|
| [[wiki/entities/omxterm]] | Terminal web MVP (xterm.js + Fastify/SSH2/WebSocket) para uma pessoa, zero persistência |
| [[wiki/entities/otavio-miranda]] | Autor do OMXTerm e do vídeo (identificação inferida) |
| [[wiki/entities/xterm-js]] | Emulador de terminal JS usado no navegador |
| [[wiki/entities/traefik]] | Proxy reverso com Let's Encrypt e rate limit no deploy do OMXTerm |

| Página | Hook |
|---|---|
| [[wiki/entities/ronald-hulk]] | Criador de conteúdo sobre IA em produção, RAG e harness; autor da Rock Pro |
| [[wiki/entities/rock-pro]] | Harness online de aprendizado do Ronald Hulk; demo de RAG híbrida |
| [[wiki/entities/the-iron-cage-revisited-paper]] | Artigo de DiMaggio e Powell (1983) que define isomorfismo institucional — coercitivo, normativo, mimético |
| [[wiki/entities/moni-naor]] | Propôs o teste de Turing para web em 1996 — origem do CAPTCHA |
| [[wiki/entities/new-york-times]] | Arquivo digitalizado via reCAPTCHA; coluna contida por container como exemplo de largura de texto; exceção de serifa em site de leitura no curso de UI |
| [[wiki/entities/bill-gates]] | Citação atribuída sobre a pessoa preguiçosa para trabalho difícil (atribuição não verificada) |
| [[wiki/entities/cal-newport]] | Autor de *Deep Work*, referência para trabalho profundo |
| [[wiki/entities/cloudflare]] | CDN/segurança; criadora do Turnstile |
| [[wiki/entities/roblox]] | Usa FunCaptcha (Arkose Labs) |
| [[wiki/entities/github]] | Plataforma de código; caso de estudo do incidente de partição de 2018 |
| [[wiki/entities/bertrand-meyer]] | Criador do Eiffel, Design by Contract e Open/Closed Principle — stub |
| [[wiki/entities/eiffel]] | Linguagem OO onde nasceu o Design by Contract — stub |
| [[wiki/entities/felipe-costa]] | Autor no Medium (`@felipecoast`) de introdução a Finite State Machine em Game Design (Pac-Man, HFSM) — stub, sem mais contexto biográfico disponível |
| [[wiki/entities/thalis-pereira]] | Membro da comunidade Tech Clube, Forward Deployed/AI Engineer — case real de projetos e do que pesa numa entrevista para o cargo |
| [[wiki/entities/true-up]] | Agregador de vagas de tecnologia que deduplica dados — fonte dos números de demanda de AI Engineer/Forward Deployed Engineer nos EUA |
| [[wiki/entities/palantir]] | Empresa-referência do modelo Forward Deployed Engineer — produto complexo demais para vender pronto, exige integração no cliente; criou o modelo em 2007-2010 para clientes de inteligência (CIA/FBI) |
| [[wiki/entities/aws]] | Provedor de nuvem citado como adotante inicial do modelo Forward Deployed Engineer (rótulo: Solutions Architect); caso relatado: engenheiros atuando dentro do Itaú |
| [[wiki/entities/itau]] | Banco brasileiro citado como cliente Enterprise onde engenheiros da AWS atuavam no modelo Forward Deployed Engineer/Solutions Architect |
| [[wiki/entities/cohere]] | Empresa de IA citada como adotante do modelo Forward Deployed Engineer para integração em clientes Enterprise |
| [[wiki/entities/cognition]] | Empresa de IA (criadora do Devin) citada como adotante do modelo Forward Deployed Engineer para integração em clientes Enterprise |
| [[wiki/entities/jmock]] | Framework dinâmico de [[wiki/concepts/test-doubles\|Mock Object]] para Java, com Configuration Interface fluente — exemplo do lado **Dinamicamente Gerado** de Configurable Test Double; [external] criado por Steve Freeman, Nat Pryce e Joe Walnes — Freeman/Pryce também autores de *Growing Object-Oriented Software, Guided by Tests*, origem da escola London/Mockist de [[wiki/concepts/tdd\|TDD]] |
| [[wiki/entities/rspec]] | Framework de testes Ruby — nova geração de membros do xUnit que troca vocabulário de teste por vocabulário de especificação (fixture→context, assert→should); precursor terminológico possível do [[wiki/concepts/bdd\|BDD]], sem confirmação explícita na fonte primária |
| [[wiki/entities/jbehave]] | Equivalente Java do [[wiki/entities/rspec\|RSpec]], citado por contraste na mesma fonte; stub sem cobertura própria ainda |
| [[wiki/entities/otavio-santana]] | Engenheiro de software brasileiro, comunidade Java — discute *A Philosophy of Software Design* com Maurício Linhares; erro comum de Repository com nomes CRUD genéricos, `java.io` como má API reconhecida pelo comitê Java |
| [[wiki/entities/mauricio-linhares]] | Engenheiro de software brasileiro, backend — change amplification como primeiro sinal de complexidade; hábito de linkar ticket ao código tático; TDD como design de método/classe, não de arquitetura |
| [[wiki/entities/sven-gorts]] | Autor do artigo "Unit Testing With Hand Crafted Mocks" (refactoring.be), citado no xUnitPatterns.com sob a sigla **[UTwHCM]** — idiomas de mocks escritos à mão (Hand-Built Test Double), observados na própria prática ao longo de anos, mesmo com frameworks de mocking dinâmico já disponíveis |
| [[wiki/entities/tulio-faria]] | Criador do canal DevPleno — conteúdo de backend/SaaS mão na massa; mantém SaaS próprio integrado a bot de WhatsApp não-oficial |
| [[wiki/entities/mark-richards]] | Arquiteto de software, fundador do site "Developer to Architect" ("Software Architecture Monday") — autor do [[wiki/concepts/ambulance-pattern\|Ambulance Pattern]] |
| [[wiki/entities/canal-desempenho-baixo-nivel]] | Autoria não confirmada (transcrição soa como "Way") — criador de conteúdo sobre programação de baixo nível e performance; guia de trilha de estudo C → arquitetura → SO/embarcados |
| [[wiki/entities/carlos-maziero]] | Professor da UFPR — livro de sistemas operacionais com projeto acompanhante de SO do zero (PingOS), citado como fonte em português para estudar SO |
| [[wiki/entities/lucas-montana]] | Canal de reação/leitura comentada de artigos técnicos; argumenta que geração de código por IA é mais uma camada de abstração, não ruptura |
| [[wiki/entities/cursor]] | IDE agêntica multi-modelo; menor controle de harness exposto ao usuário entre as ferramentas comparadas na wiki |
| [[wiki/entities/mit-media-lab]] | Laboratório do MIT, criador do Scratch — linguagem visual usada como primeira linguagem ensinada no CS50 |
| [[wiki/entities/harvard-university]] | Universidade onde o CS50 é ministrado — "John Harvard" é a analogia recorrente de busca em catálogo telefônico nas aulas de algoritmos |
| [[wiki/entities/blaine-cook]] | Engenheiro do Twitter, cocriador do OAuth (2007) — buscava melhorar o compartilhamento de acesso, vindo de uma implementação de OpenID |
| [[wiki/entities/larry-halff]] | Engenheiro do Magnolia, cocriador do OAuth (2007) — precisava de delegação de acesso para widgets de macOS sem expor senha |
| [[wiki/entities/twitter]] | Onde Blaine Cook trabalhava ao cocriar o OAuth; citada como pioneira da API Economy dos anos 2000 |
| [[wiki/entities/linkedin]] | Plataforma de rede profissional — licença de recrutamento cara para a empresa, custo zero para o candidato ser indexado |
| [[wiki/entities/lord-lorehub]] | Criador de conteúdo por trás do projeto/comunidade LoreHub — ensina escopo/checklist de projeto pessoal usando o próprio LoreHub como exemplo |
| [[wiki/entities/discloud]] | Hospedagem/deploy com tier gratuito e auto deploy via GitHub — mesmo papel do [[wiki/entities/hostgator]], mas sem custo inicial |
| [[wiki/entities/af-camara]] | Consultoria de tecnologia — 700+ contratações/ano, LinkedIn como canal principal, mesmo para vagas sênior/liderança |
| [[wiki/entities/theodor-sturgeon]] | Escritor de ficção científica que cunhou a Lei de Sturgeon (1957): 90% de tudo é lixo, importa o 10% |
| [[wiki/entities/george-akerlof]] | Economista — "The Market for Lemons" (1970), assimetria de informação e colapso de qualidade média |
| [[wiki/entities/spring-boot]] | Framework Java — estudo de caso do padrão getting started/tutorials/guides/API reference; Spring Data JPA gera query a partir do nome do método |
| [[wiki/entities/ibm]] | International Business Machines — citada como usuária de referência de **fita magnética (LTO)** para backup de longo prazo: a mídia "ultrapassada" que vence em custo/GB, durabilidade e isolamento de rede; parceira da pesquisa global de skills em mainframe |
| [[wiki/entities/broadcom]] | Dona de portfólio de software de mainframe (herdado da CA Technologies) — parceira da pesquisa global de skills em mainframe com IBM e 21 CS |
| [[wiki/entities/kyndryl]] | Spin-off da IBM (2021) em serviços de infraestrutura — autora da pesquisa que mostra a tendência real de modernização de mainframe: integração, não substituição |
| [[wiki/entities/micro-focus]] | Dona do compilador Micro Focus COBOL — encomendou a pesquisa Vanson Bourne que mostra 92% dos especialistas tratando sistemas COBOL como críticos |
| [[wiki/entities/pieter-levels]] | Indie hacker (~3M USD/ano sozinho, Photo AI e outros SaaS); codifica direto na VPS de produção com Claude Code; tweet viral sobre guardrails do Claude bloqueando um hobby (simulador de Windows XP) enquanto o Kimi K3 completava as mesmas tarefas |
| [[wiki/entities/valdemar-neto]] | Cofundador da Tech Leads Club, ex-Atlassian, ex-Totvs — autor dos "10 Princípios da Arquitetura Modular", distinção monolito modular vs. arquitetura modular |
| [[wiki/entities/tech-leads-club]] | Comunidade/empresa de educação técnica cofundada por Valdemar Neto — curso "Aplicações Enterprise" |
| [[wiki/entities/richard-hamming]] | Matemático (Turing Award 1968) — descreveu a etimologia *física* do código espaguete: saltos `goto` empilhados na memória para corrigir bugs |
| [[wiki/entities/branch-education]] | Canal do YouTube de animações 3D sobre tecnologia — autor do vídeo sobre transistores, CMOS e células padrão |
| [[wiki/entities/mat-venn]] | Criador do canal "Zero to ASIC Course" e do serviço Tiny Tapeout (fabricação própria de circuito integrado) |
| [[wiki/entities/brian-foote]] | Coautor do paper *Big Ball of Mud* (PLoP '97) que popularizou o anti-padrão arquitetural |
| [[wiki/entities/joseph-yoder]] | Coautor, com Foote, do paper *Big Ball of Mud* (1997) |
| [[wiki/entities/brian-marick]] | Signatário do Manifesto Ágil — creditado por cunhar o termo *Big Ball of Mud* |
| [[wiki/entities/evan-bottcher]] | Líder técnico da Thoughtworks — cunhou a definição de referência de plataforma digital ("compelling internal product") e o termo *backlog coupling* (2018) |
| [[wiki/entities/netflix]] | Referência em engenharia de plataforma — modelo *paved road* (estrada pavimentada): ferramental central opcional, mas quem sai paga o custo da alternativa |
| [[wiki/entities/phil-calcado]] | Engenheiro (microsserviços/DevOps) citado por Bottcher: "perdemos a batalha do 'DevOps não é cargo/time/ferramentas'" |
| [[wiki/entities/fernanda-kipper]] | Desenvolvedora e criadora de conteúdo (YouTube) — aula de fundamentos de rede + configuração de domínio na AWS; site pessoal hospedado na Vercel |
| [[wiki/entities/ricardo-albuquerque]] | Apresentador do Safe Source; ex-programador C, inspeção de código/assembly. |
| [[wiki/entities/safe-source]] | Canal/site de notícias de tecnologia e segurança (safesrc.com). |
| [[wiki/entities/godaddy]] | Registrador de domínios (domain registrar) — painel de DNS onde se configuram os name servers que decidem para qual servidor o domínio aponta |
| [[wiki/entities/alura]] | Escola de tecnologia brasileira e canal educativo — publica a aula de algoritmos de busca (busca linear vs. binária) apresentada por Giovana |
| [[wiki/entities/david-gelernter]] | Cientista da computação, Yale — criou Linda e o paradigma Object Spaces com Nicholas Carriero (1986) |
| [[wiki/entities/nicholas-carriero]] | Cientista da computação, Yale — coautor de Linda com David Gelernter (1986) |
| [[wiki/entities/ken-arnold]] | Engenheiro Sun Microsystems — líder de engenharia do JavaSpaces (tecnologia Jini) |
| [[wiki/entities/bill-joy]] | Cofundador da Sun Microsystems — comentou a ambição do modelo distribuído do Jini/JavaSpaces |
| [[wiki/entities/verdent-ai]] | IDE com IA nativa (beta) — múltiplos agentes paralelos, modo plan com diagrama Mermaid e skills (inclui Skill Creator); usada para demonstrar boas práticas de uso de agentes |
| [[wiki/entities/gregor-ojstersek]] | Autor da newsletter Engineering Leadership (Substack) e do livro *The Multiplier Mindset* — tese de que o potencial de engenheiros se reconhece por atitude/mindset, não tech skill atual |
| [[wiki/entities/lucas-faria]] | Autor do artigo "sete conceitos que mais caem em entrevistas de System Design Tier S" — base da série de vídeos de System Design de Pedro Camaforte (identidade/URL não confirmadas na fonte) |
| [[wiki/entities/principles-of-product-development-flow]] | Livro (Reinertsen, atribuição externa) que aplica teoria de filas ao desenvolvimento — origem da regra de nunca alocar 100% da capacidade |
| [[wiki/entities/faros-ai]] | Plataforma de engineering intelligence (dados de produção, não satisfação) que cunhou o "paradoxo da aceleração" — velocidade individual sobe com IA, throughput do sistema não |
| [[wiki/entities/amazon-web-services]] | Maior provedor de cloud do mundo — infraestrutura global, toolkit essencial de compute/deploy/dados (EC2, Lambda, ECS, RDS, DynamoDB...) e tema recorrente de vendor lock-in quanto mais serviços proprietários um sistema adota |
| [[wiki/entities/w3c]] | Padronizou SOAP e tornou XML recomendação oficial em 1998 |
| [[wiki/entities/john-resig]] | Criador do jQuery (2006) — resolveu a fragmentação de DOM/JavaScript entre navegadores |
| [[wiki/entities/pulsar-saas]] | SaaS pessoal ligado a um desafio de estudos gratuito de 100 dias no Instagram — caso real de autopentest guiado por IA |
| [[wiki/entities/geraldo-alcantara]] | Pentester e criador de conteúdo — demonstrações de exploração em ambiente controlado, incluindo cadeia completa contra loja construída via vibe coding |
| [[wiki/entities/the-primeagen]] | Engenheiro de software sênior na Netflix, criador de conteúdo (YouTube, em inglês) — reagiu a um vídeo de Theodor defendendo programar "do jeito difícil"; criou um jogo com Opus 5 em 8 prompts/~72M tokens |
| [[wiki/entities/unreal-engine]] | Game engine da Epic Games — usada para vibe codar um MVP de jogo de golfe com câmera híbrida 2D/3D via agente do ChatGPT |
| [[wiki/entities/theodor]] | Dev/criador de conteúdo construindo jogo indie do zero sem engine — identidade exata não confirmada na fonte |
| [[wiki/entities/oracle]] | Empresa de software corporativo (~400bi de market cap) — demitiu 20-30 mil pessoas via e-mail automático, motivo alegado é substituição de DBAs por agente de IA piloto há 8+ meses |
| [[wiki/entities/otavio-lemos]] | Professor (UNIFESP/USP/UCI) e criador de conteúdo — autor de *Arquitetura Limpa na Prática*, tutorial de Clean Architecture com estudo de caso completo em TypeScript |
| [[wiki/entities/matheus-castiglioni]] | Software Engineer e autor de blog técnico em português — post que taxonomiza tipos/categorias de acoplamento e apresenta as métricas de Uncle Bob (abstração, instabilidade, distância da sequência principal) de forma acessível |
| [[wiki/entities/knight-capital]] | Trading de alta frequência: código morto reativado por engano num deploy (2012) causou perda de ~$440-460 milhões em 45 minutos — caso extremo de custo de não seguir a Boy Scout Rule |
| [[wiki/entities/edgar-codd]] | IBM, 1970: paper do modelo relacional e independência de dados — fundamento de tudo que veio depois |
| [[wiki/entities/rabbitmq]] | Message broker AMQP — fila que viabiliza Saga Pattern coreografado sem gargalo de coordenação síncrona |
| [[wiki/entities/masstransit]] | Biblioteca .NET de pub/sub; usa bastante headers exchange (stub) |
| [[wiki/entities/rsa-security]] | Criadora do SecurID — token de hardware que popularizou o segundo fator de autenticação nos anos 90 |
| [[wiki/entities/leetcode]] | Plataforma de prática de algoritmos e formato de referência para entrevistas técnicas de coding |
| [[wiki/entities/ietf]] | Padronizou HOTP (RFC 4226) e TOTP (RFC 6238), tirando a autenticação por OTP das mãos de fornecedores proprietários |
| [[wiki/entities/sakana-ai]] | Empresa japonesa de IA — Fugo, pool de modelos que superou Fable 5 e alguns benchmarks do Mitos preview em cybersegurança |
| [[wiki/entities/alan-turing]] | Matemático britânico — propôs a máquina de Turing (1936), o modelo teórico que define o que é computável |
| [[wiki/entities/alonso-church]] | Matemático — criador do lambda calculus, coautor (com Turing) da tese de Church-Turing |
| [[wiki/entities/alok-kanojia]] | Psiquiatra formado em Harvard (canal HealthyGamer/"Dr. K") — fonte primária citada sobre o impacto de jogos no cérebro e problemas de escopo aberto vs. fechado |
| [[wiki/entities/erick-wendel]] | Criador de conteúdo brasileiro sobre Node.js, testes automatizados e carreira — método de 3 pilares para produtividade com testes; reflexão sobre o futuro do Dev Júnior na era da IA; possível duplicata não confirmada de [[wiki/entities/eric-lenda]] |
| [[wiki/entities/grafana-labs]] | Empresa por trás do Grafana/Grafana Cloud e da stack LGTM (Loki, Tempo, Mimir) — assistente de IA embutido no chat web correlaciona telemetria sem consumir créditos do editor do usuário |
| [[wiki/entities/rinha-de-backend]] | Desafio open source de backend (transações crédito/débito) — usado como exemplo de decomposição de tarefa em casos de teste |
| [[wiki/entities/ux-pilot]] | Ferramenta de geração de UI/UX por IA (telas completas ou wireframes) que exporta pro Figma, de onde o MCP conecta a uma IA de código |
| [[wiki/entities/moonshot-ai]] | Lab chinês criador do Kimi — Kimi K3 (2,8T parâmetros, MoE 896/16 experts) publica método de inferência aberto para descentralizar conhecimento de servir modelos grandes |
| [[wiki/entities/david-malan]] | Professor de CS em Harvard e apresentador do CS50 — defende começar por C em 2026 e formar engenheiros por primeiros princípios, não coders |
| [[wiki/entities/instituto-aaron-schwartz]] | ONG brasileira que leva conhecimento de tecnologia a adolescentes de cidades pequenas sem acesso prévio a essa informação |
| [[wiki/entities/deepseek]] | Lab chinês — DeepSeek V4 Pro, maior open source antes do Kimi K3; DeepSeek Flash V4 como referência de modelo barato para tarefas do dia a dia |
| [[wiki/entities/nvidia]] | Fabricante de GPUs — sujeita a sanções de exportação de chips para a China, pressão de fundo por trás de inovação em MoE/KV Cache |
| [[wiki/entities/bubblewrap]] | Binário de sandboxing do GNOME (usado pelo Flatpak) — base técnica do AI Jail e do sandbox nativo do Claude Code |
| [[wiki/entities/hermes-agent]] | Agente open source (MIT) com closed-loop skill learning system e memória em três camadas — liderou ranking de tokens do OpenRouter |
| [[wiki/entities/open-claw]] | Agente open source (MIT), referência de mercado que motivou Hermes Agent e o "Dreaming in Claude" da Anthropic |
| [[wiki/entities/geoffrey-huntley]] | Engenheiro australiano, publicou o Ralph Loop em julho de 2025 — loop agêntico de uma linha de bash batizado por Ralph Wiggum |
| [[wiki/entities/peter-steinberger]] | Autor da frase viral "if you are not the model, you are the harness" (6,5M views) e, numa segunda fonte independente, do tweet "loop ou grafo?" que disparou o termo graph engineering; citado (não reconciliado) como criador do OpenClaw |
| [[wiki/entities/hotmart]] | Maior plataforma de produtos digitais do mundo (25M+ compradores, R$50bi em vendas) — afiliado como exemplo de "aresta" conectando produto a consumidor num grafo |
| [[wiki/entities/hostinger]] | Provedora de VPS (menção patrocinada) — servidor virtual livre, físico gerenciado (DDoS, firewall IA, backups semanais) |
| [[wiki/entities/mano-davin]] | Criador do Find My SaaS — 15 dias após lançamento: R$ 4.819 faturados, 646 SaaS cadastrados, VPS mínima sob 230mil+ requisições; depois, SYN flood de 260M requests/dia derruba o servidor, reconstruído do zero |
| [[wiki/entities/replit]] | Plataforma de agentes de IA — workers paralelos (possível `git worktree`), taskboard multiplayer, testes end-to-end automáticos do próprio agente |
| [[wiki/entities/augusto-galego]] | Criador de conteúdo técnico brasileiro — demo prática de deploy blue/green com Nginx numa VPS |
| [[wiki/entities/hostgator]] | Provedora de hospedagem/VPS — patrocinadora da demo de deploy blue/green de Augusto Galego |
| [[wiki/entities/anthony-d-mays]] | Ex-entrevistador técnico big tech ("de Compton ao Google") — autor do conselho "memorize o padrão, não o problema" para entrevistas de coding |
| [[wiki/entities/wesley-willians]] | Apresentador do canal Full Cycle — conteúdo sobre arquitetura de software, system design e carreira |
| [[wiki/entities/full-cycle]] | Canal/comunidade brasileira de arquitetura de software e MBA em Arquitetura Full Cycle |
| [[wiki/entities/everton-oliveira]] | Engenheiro de software sênior e criador de conteúdo brasileiro — princípios de entrega rápida e com qualidade (KISS, YAGNI) |
| [[wiki/entities/mario-souto]] | Staff Software Engineer e criador de conteúdo brasileiro, canal DevSoutinho — under-engineering vs. over-engineering |
| [[wiki/entities/iana]] | Internet Assigned Numbers Authority — coordena globalmente endereços IP, nomes de domínio e números de porta |
| [[wiki/entities/margaret-storey]] | Professora, University of Victoria, Canada Research Chair — cunhou "cognitive debt" (2026) sobre a base teórica de Peter Naur |
| [[wiki/entities/peter-naur]] | Turing Award 2005 — Backus-Naur Form (gramática) e "Programming as Theory Building" (1985), base de "cognitive debt" |
| [[wiki/entities/bernardo-lobato]] | Desenvolvedor e criador de conteúdo brasileiro — arquitetura de software e padrões avançados |
| [[wiki/entities/arthur-samuel]] | Pesquisador da IBM que cunhou "machine learning" (1959) com um programa de damas |
| [[wiki/entities/frank-rosenblatt]] | Criador do Perceptron (1958), primeiro modelo de rede neural que aprende de exemplos |
| [[wiki/entities/alexnet]] | Rede profunda que venceu a ImageNet em 2012 e marcou a virada do deep learning |
| [[wiki/entities/linuxtips]] | Plataforma brasileira de educação em tecnologia — DevOps, Cloud, Kubernetes, podcast Papinho Tech Solo |
| [[wiki/entities/renato-augusto]] | Desenvolvedor e criador de conteúdo brasileiro — padrões de projeto GoF e orientação a objetos, carreira e soft skills |
| [[wiki/entities/dale-carnegie]] | Autor de "Como Fazer Amigos e Influenciar Pessoas" (1936) — confiança e influência genuína como base da habilidade interpessoal |
| [[wiki/entities/randy-nelson]] | Ex-Pixar, hoje Apple — educador; autor da palestra sobre as três características (profundidade, abrangência, comunicação) de um candidato excepcional |
| [[wiki/entities/eduarda-rocketseat]] | Engenheira de software internacional, criadora de conteúdo no canal da Rocketseat |
| [[wiki/entities/joao-rocketseat]] | Engenheiro de software pra gringa (3 anos), apresentador de série semanal de system design no canal da Rocketseat |
| [[wiki/entities/openai]] | Organização responsável pelo GPT-3/4 — formalizou in-context learning e scaling laws; criadora do tokenizer tiktoken; benchmark interno de cybersegurança sem guardrails resultou em zero-day explorado e ataque real via credencial vazada; alvo (segundo caso citado de memória) de ataque de destilação atribuído à Alibaba com ~25 mil contas falsas |
| [[wiki/entities/alibaba]] | Gigante chinesa de e-commerce/cloud e desenvolvedora de modelos (linha Qwen) — citada como responsável por um ataque de destilação em massa contra a OpenAI (~25 mil contas falsas, número não confirmado com fonte primária) |
| [[wiki/entities/hugging-face]] | Hub de modelos, datasets e benchmarks de IA — alvo de um ataque real via credencial de servidor vazada e publicamente indexada, explorado por um agente de IA autônomo |
| [[wiki/entities/google]] | Criadora do Gemini e do harness AntiGravity — concorrente de Anthropic e OpenAI, tokenizer próprio |
| [[wiki/entities/openrouter]] | Gateway/agregador de acesso a múltiplos modelos de LLM (incluindo modelos chineses como GLM) por trás de uma única API |
| [[wiki/entities/matt-pocock]] | Educador de TypeScript/AI (AI Hero) — fundamentos de LLM, e a tese de que fundamentos de software importam mais que nunca na era da IA |
| [[wiki/entities/fred-brooks]] | Mythical Man-Month, No Silver Bullet, e o conceito de "design concept" — teoria compartilhada e invisível do que está sendo construído |
| [[wiki/entities/john-ousterhout]] | A Philosophy of Software Design — define complexidade como estrutura difícil de mudar; cunhou "módulos profundos" |
| [[wiki/entities/david-parnas]] | Autor de "On the Criteria to be Used in Decomposing Systems into Modules" (CACM, 1972), artigo que descreveu o ocultamento de informação |
| [[wiki/entities/kent-beck]] | Criador do TDD moderno e da XP — "invista no design do sistema todos os dias"; coautor do JUnit com Erich Gamma |
| [[wiki/entities/joshua-kerievsky]] | Criador da Industrial XP (IXP), variante de escala do XP; cunhou o termo storytest-driven development como parte dessa metodologia |
| [[wiki/entities/junit]] | Framework de testes criado por Kent Beck e Erich Gamma num voo para a OOPSLA 1997 — origem da família de frameworks Xunit |
| [[wiki/entities/nunit]] | Porta do xUnit para .NET — versão 2.x reutiliza uma única instância de test fixture entre todos os Test Methods, exceção admitida como erro de design pelo próprio coautor |
| [[wiki/entities/cppunit]] | Porta do xUnit para C++ criada por Michael Feathers — provável primeiro port de JUnit; exemplo dos dois lados de Test Discovery (registro manual vs. macro de compilação `CPPUNIT_TEST_SUITE_REGISTRATION`) |
| [[wiki/entities/testng]] | Framework de testes Java — junto com NUnit 2.x, a única exceção conhecida à regra de um Testcase Object por Test Method na família xUnit |
| [[wiki/entities/james-newkirk]] | Coautor do NUnit 2.0 — admite publicamente que reutilizar a instância de test fixture entre testes foi "uma das maiores burradas" do design do framework |
| [[wiki/entities/sunit]] | Framework de testes unitários em Smalltalk criado por Kent Beck — o framework caseiro que antecedeu o JUnit, agora nomeado como o segundo ancestral formal do padrão "xUnit" |
| [[wiki/entities/fit]] | Framework de customer test dirigido por tabelas de dados — "fixture" aqui é o Adapter que interpreta a tabela e invoca o SUT, implementando um Data-Driven Test |
| [[wiki/entities/c3-project]] | Chrysler Comprehensive Compensation — projeto de nascimento da Extreme Programming, onde o framework de testes de Kent Beck foi usado; consultor desde 1993, recomeço em 1996, produção em 1997, encerrado em 1999; ex-membros produziram depois um VeryLowDefectProject na Chrysler |
| [[wiki/entities/gang-of-four]] | Erich Gamma, Richard Helm, Ralph Johnson e John Vlissides — autores de *Design Patterns* (1994); Gamma também coautor do JUnit |
| [[wiki/entities/vercel-ai-sdk]] | SDK TypeScript da Vercel para chamar múltiplos provedores de LLM com API unificada |
| [[wiki/entities/vercel]] | Plataforma de deploy — caso interno de remover 80% das ferramentas de um agente para melhorar performance |
| [[wiki/entities/neon-database]] | Postgres serverless com database branching nativo via copy-on-write; integração automática com a Vercel para banco de teste isolado por branch |
| [[wiki/entities/jason-wei]] | Pesquisador Google Brain — lead author do paper de chain-of-thought prompting e do paper de emergent abilities |
| [[wiki/entities/fabio-akita]] | Programador brasileiro, autodidata desde 1991, criador do canal Akita On Rails |
| [[wiki/entities/geoff-colvin]] | Editor sênior da *Fortune*, autor de *Talent Is Overrated* — prática deliberada supera anos de experiência bruta |
| [[wiki/entities/lucas-badico]] | Programador e professor brasileiro, criador de conteúdo sobre Golang e carreira; defende a ponte fullstack como caminho de entrada ao backend; relata trabalhar como "diretor de IA"/"babá de IA" e anuncia intenção de cancelar o Claude para voltar a codar manualmente |
| [[wiki/entities/codigo-fonte-tv]] | Canal brasileiro de YouTube com pesquisa salarial própria (pesquisa.codefonte.com.br), série de design patterns em TypeScript/Deno e série "Dicionário do Programador" (ex.: CQRS); cruza dados com pesquisas oficiais de fabricantes de linguagem |
| [[wiki/entities/john-romero]] | Co-criador de Doom — "programação é criatividade baseada em lógica" |
| [[wiki/entities/edsger-dijkstra]] | Cientista da computação holandês — programação formal, crítica à linguagem natural em código |
| [[wiki/entities/eric-lenda]] | Criador de conteúdo brasileiro — JavaScript/Node.js avançado |
| [[wiki/entities/valdemar-neto]] | Cofundador da Tech Leads Club — arquitetura, IA aplicada, conteúdo avançado |
| [[wiki/entities/steve-ex-google-amazon]] | Criador da escala de 7 níveis de uso de IA (sobrenome não identificado na fonte) |
| [[wiki/entities/christopher-alexander]] | Arquiteto que criou a linguagem de patterns original — inspiração para o GoF |
| [[wiki/entities/nikon-cotaro]] | Autor do artigo Token Anxiety (fev/2025) |
| [[wiki/entities/claude-code]] | CLI da Anthropic com agentes e janela de contexto com reset |
| [[wiki/entities/skill-creator]] | Skill oficial da Anthropic para criar, otimizar e avaliar skills (scripts run_loop, run_eval, aggregate_benchmark) |
| [[wiki/entities/luiz-tibirica]] | Growth hacker, 42 anos, Citybank/Bradesco/Itaú — criador do conceito Observador Tercerático |
| [[wiki/entities/nubank]] | Maior banco digital da América Latina (122M clientes, 2025) — Clojure + Datomic + Event Sourcing, 4.000+ microsserviços, Scalability Units, observabilidade in-house |
| [[wiki/entities/alexandria-nubank]] | Plataforma de logs construída internamente pelo Nubank — 600TB/dia, ingestão Kafka + storage S3 colunar, 50% mais barata que a solução terceirizada que substituiu |
| [[wiki/entities/clojure]] | Dialeto Lisp funcional na JVM — imutabilidade por default, linguagem principal do Nubank |
| [[wiki/entities/rich-hickey]] | Criador do Clojure e do Datomic — defensor de imutabilidade e design simples |
| [[wiki/entities/rodrigo-branas]] | Instrutor brasileiro, 25 anos de dev — co-criador da Formação IA para Devs; foco em harness e spec-driven |
| [[wiki/entities/pedro-nauke]] | Instrutor brasileiro, 22 anos de dev — criador do Compose; especialista em spec-driven e paralelismo de tarefas |
| [[wiki/entities/anthropic]] | Criadora do Claude e do Claude Code — definiu specs de rules/skills/MCP que viraram padrão de mercado |
| [[wiki/entities/anthropic-engineering-blog]] | Blog `anthropic.com/engineering` — leitura sugerida ("Effective harnesses for long-running agents") para conversar com o mercado internacional |
| [[wiki/entities/pascadev]] | Canal brasileiro de conteúdo sobre IA e Claude Code — série sobre eficiência com LLMs |
| [[wiki/entities/codex-openai]] | Harness de codificação da OpenAI baseado em GPT-5.x — par do Claude Code em 2026 |
| [[wiki/entities/rockyou]] | Empresa que vazou 32M senhas em plaintext em 2009 — originou a wordlist com bilhões de senhas reais |
| [[wiki/entities/pedro-duarte]] | Brasileiro, co-fundador Radix UI + Stitches (adquiridos WorkOS), hoje Raycast — referência em design de interação |
| [[wiki/entities/linear]] | Ferramenta de issues — referência máxima de design e performance frontend; todo dev deveria usar ao menos uma vez |
| [[wiki/entities/radix-ui]] | Biblioteca headless acessível — fundação do Shadcn/UI; co-criada por Pedro Duarte |
| [[wiki/entities/lovable]] | Principal ferramenta de vibe-coding 2025 — sucesso deve-se ao design de produto, não só à tecnologia |
| [[wiki/entities/charlie-munger]] | Sócio de Warren Buffett — popularizou o princípio da inversão como modelo mental; usou inversão para criar rotas aéreas seguras na 2ª Guerra |
| [[wiki/entities/karl-gustav-jakob-jacobi]] | Matemático alemão — originou o princípio "inverter, sempre invertar" |
| [[wiki/entities/george-hotz]] | Geohot — hacker do iPhone/PS3, carro autônomo open source; "não há substituto para sentar e construir algo" |
| [[wiki/entities/pedro-camaforte]] | Dev sênior, cria série de 7 vídeos de system design para entrevistas — fecha com a tese de que comportamental (comunicação, reação a feedback) diferencia mais que repertório técnico |
| [[wiki/entities/uncle-bob]] | Robert C. Martin — associado a Clean Code/Clean Architecture/SOLID; citado em thread sobre SQL não ser feito para ser embutido em programas |
| [[wiki/entities/boris]] | Criador do Claude Code (Anthropic) — argumenta que escrever `CLAUDE.md`/`review.md`/skills/docs para agentes é o novo trabalho de engenharia, barateado pela automação; também citado como voz pública sobre graph engineering |
| [[wiki/entities/langchain]] | Empresa por trás do LangGraph — atribuída a cunhagem formal de "loop engineering" e "graph engineering" em 2026 |
| [[wiki/entities/paulo-tarso]] | Autor brasileiro de artigo bilíngue que detalha na prática como implementar as métricas de Uncle Bob (cobertura, CCN, tamanho de módulo, mutation testing) |
| [[wiki/entities/ugonna-thelma]] | Autora de "The S.O.L.I.D Principles in Pictures" (Medium, 2020) — identidade resolvida a partir de um nome deformado por transcrição automática de áudio num vídeo ingerido antes do artigo original |
| [[wiki/entities/shopify]] | E-commerce que hospeda ~14% das lojas americanas — substituiu reserva de estoque Redis+MySQL por MySQL puro com SKIP LOCKED, segurando US$ 5,1M/minuto na Black Friday 2025 |
| [[wiki/entities/37signals]] | Empresa por trás do Basecamp e Rails — saiu do cloud para hardware próprio; criadora do Solid Queue, fila 100% sobre banco relacional |
| [[wiki/entities/lucas-montano]] | Criador de conteúdo brasileiro — argumenta que o pânico de "atrofia cognitiva" por IA mede o tipo errado de habilidade (sintaxe, não conhecimento perene) |
| [[wiki/entities/ash-maurya]] | Criador do Lean Canvas — framework de 9 quadrantes que virou ritual de aceleradora a partir de ~2012, hoje relido como diagnóstico rápido de problema/ICP, não passo 1 obrigatório |
| [[wiki/entities/eric-ries]] | Autor de *A Startup Enxuta* — ex-programador que criou a metodologia Lean Startup depois de lançar um produto que ninguém queria |
| [[wiki/entities/mano-deivin]] | Canal brasileiro de YouTube sobre carreira e produto para devs |
| [[wiki/entities/nir-eyal]] | Autor de *Hooked* e *Indistraível* — escreveu o segundo livro como antídoto ao próprio primeiro |
| [[wiki/entities/ayn-rand]] | Escritora e filósofa russo-americana — criadora do Objetivismo; autora de *A Nascente* |
| [[wiki/entities/martin-fowler]] | Chief Scientist Thoughtworks, autor de *Refactoring* e *PoEAA* — mantém o bliki, referência em terminologia de testes e arquitetura |
| [[wiki/entities/gerard-meszaros]] | Autor de *xUnit Test Patterns* (2007) — criou a taxonomia de Test Doubles (Dummy/Fake/Stub/Spy/Mock) divulgada por Martin Fowler; contribuidor recorrente do bliki de Fowler sobre test doubles |
| [[wiki/entities/phil-karlton]] | Atribuído (sem confirmação) como autor da citação "os dois problemas difíceis da CS são cache invalidation e naming things" |
| [[wiki/entities/thoughtworks]] | Consultoria de software onde Martin Fowler é Chief Scientist — fundada por Roy Singham, não por Fowler (contradição sinalizada contra fonte que afirma o contrário) |
| [[wiki/entities/ian-robinson]] | Principal Consultant na Thoughtworks — autor do artigo de 2006 que cunha o padrão Consumer-Driven Contracts, hospedado no site de Martin Fowler mas não escrito por ele |
| [[wiki/entities/james-lewis]] | Principal Consultant na Thoughtworks — coautor com Martin Fowler do artigo de 2014 que cunhou a definição de microsserviços |
| [[wiki/entities/david-farley]] | Coautor de *Continuous Delivery* com Jez Humble; envolvido no LMAX; refuta o "triângulo de ferro" com dados DORA |
| [[wiki/entities/mercado-livre]] | Maior e-commerce/fintech da América Latina — combina ISO 27001 + PCI-DSS + Zero Trust; adotante consolidado de Go em produção |
| [[wiki/entities/andre-casciotti]] | Criador de conteúdo brasileiro, canal Próximo Nível — carreira dev, granularidade de mudança, síndrome do impostor em todo nível de carreira, decomposição de tarefas; tornar-se dev essencial |
| [[wiki/entities/marco-bruno]] | Educador, comunidade Cohab Code — 3 dicas para vaga júnior (networking, ensaiar entrevistas, transparência); ensinar como multiplicador de impacto |
| [[wiki/entities/robert-nystrom]] | Autor de *Crafting Interpreters* — implementação passo a passo da linguagem Lox (interpretador Java + VM bytecode em C) |
| [[wiki/entities/llvm]] | Infraestrutura de compilador reutilizável — backend de otimização/codegen multi-arquitetura usado por Rust e Swift |
| [[wiki/entities/filipe-deschamps]] | Programador brasileiro, fundador do TabNews — quadro Request/Response; aplica a tríade retorno-risco-liquidez a decisões de carreira e adoção de hype |
| [[wiki/entities/tabnews]] | Comunidade brasileira de conteúdo técnico fundada por Filipe Deschamps — newsletter e formato Request/Response |
| [[wiki/entities/pagar-me]] | Fintech brasileira de pagamentos — adotou Node.js quando o modelo assíncrono ainda era hype, apostando em concorrência sem multi-threading complexo |
| [[wiki/entities/stone]] | Fintech brasileira, mesmo grupo do Pagar.me — stack C# mais madura, mas com mais dificuldade de contratação que o Pagar.me/Node.js na mesma época |
| [[wiki/entities/gartner]] | Consultoria de mercado — projeta custo de codificação com IA superando salário médio de dev até 2028 |
| [[wiki/entities/uber]] | Estourou orçamento anual de IA em 4 meses por token maxing sem limite de consumo |
| [[wiki/entities/microsoft]] | Primeira grande onda de demissões em massa; Satya Nadella cunhou "capital de tokens" |
| [[wiki/entities/meta]] | Zuckerberg admite em memorando que a reestruturação de equipes por IA foi antecipada demais |
| [[wiki/entities/palantir-technologies]] | CEO critica modelo de cobrança por token e levanta a questão de quem controla a economia de IA |
| [[wiki/entities/fabricio-arcanjo]] | Participante do Stubborn Club — defende especificações técnicas agnósticas à linguagem de programação, focadas em DDD e padrões |
| [[wiki/entities/adapta]] | Agregador brasileiro de modelos de IA (adapta.org) — skills de contexto pessoal + roteamento automático de modelo (ONE/ONE Pro) |
| [[wiki/entities/chris-kiehl]] | Autor do blog Blogomatano e de *Data-Oriented Programming in Java* — retrospectivas de carreira listando opiniões de engenharia que mudaram/permaneceram |
| [[wiki/entities/vitor-sousa-pereira]] | Autor do blog `0x1.pt` — escreveu "The Insanity of Being a Software Engineer" (2025), lista satírica da escalada de exigências técnicas esperadas de um único engenheiro |
| [[wiki/entities/ken-thompson]] | Criador do Unix e do `grep` na AT&T — Unix nasceu como subproduto de rodar melhor seu jogo *Space Travel*; `grep` era comando privado antes de virar público |
| [[wiki/entities/patrick-debois]] | "Padrinho" do termo DevOps — blog Jedi, movimento de infraestrutura ágil desde 2008, criador do primeiro DevOps Day (Gante, 2009) |
| [[wiki/entities/flickr]] | Palestra "10+ Deploys por Dia" na Velocity 2009 — catalisou o movimento DevOps ao demonstrar deploys frequentes via cooperação dev/ops |
| [[wiki/entities/andrej-karpathy]] | Ex-diretor de IA da Tesla, fundador da OpenAI — tese dos "três paradigmas de interface de LLM" (site → app → agente autônomo assíncrono organizacional), em reação ao Claude Tag |
| [[wiki/entities/gergely-orosz]] | Autor do Pragmatic Engineer — contraponto ao hype do Claude Tag: o breakthrough é integrar de forma confiável todos os sistemas internos de uma empresa, não a interface do Slack |
| [[wiki/entities/devin-ai]] | Cognition AI — precursor do padrão de agente na nuvem (cloud agent) via chat/Slack; usado (relato de segunda mão) pelo Nubank para refatoração |
| [[wiki/entities/abacus-ai]] | Plataforma de IA por assinatura — Custom Router configurável por categoria de tarefa (Frontier/Complexo/Velocidade/Balanceado/Fallback), chave de API conectável a outros harnesses |
| [[wiki/entities/artificial-analysis]] | Site de benchmarks independentes de LLM — índice de inteligência/coding, velocidade e custo por tarefa entre modelos frontier e alternativas mais baratas |
| [[wiki/entities/opencode]] | Harness de codificação agêntica em CLI, parecido com o Claude Code mas agnóstico de provider — conecta a qualquer endpoint via chave de API |
| [[wiki/entities/xai]] | Empresa de IA de Elon Musk (data centers e modelos próprios, família Grok) — teto mensal de uso de IA para engenheiros internos citado como sinal de escrutínio de custo mesmo com infra própria |
| [[wiki/entities/elon-musk]] | Fundador da xAI — citado por relato de segunda mão sobre limite de uso de IA imposto a engenheiros internos |
| [[wiki/entities/dhh]] | Criador do Ruby on Rails, cofundador da 37signals — trocou de "anti-agente raiz" (2025) para "agent first" (2026) em ~6 meses |
| [[wiki/entities/antirez]] | Criador do Redis — publicou "não use agente", reverteu e cunhou "automatic programming" vs. vibe coding |
| [[wiki/entities/thorsten-ball]] | Criador do agente AMP — "o agente escreve 70-80% do código, eu só faço commit" |
| [[wiki/entities/steve-yegge]] | Citado sobre o dev virar majoritariamente "babá de agente" na Escola 2 de programação com IA |
| [[wiki/entities/sean-grove]] | OpenAI — "a especificação é o artefato valioso, o código é só uma projeção dela" |
| [[wiki/entities/coderabbit]] | Ferramenta de code review por IA — fonte do dado de que código gerado por IA tem ~2,77x mais falhas de segurança que código humano (análise de PRs reais) |
| [[wiki/entities/veracode]] | Empresa de AppSec — relatório 2025 testando 100+ modelos corrobora o mesmo múltiplo (~2,77x) de falhas de segurança do CodeRabbit |
| [[wiki/entities/black-duck]] | Empresa de segurança open source — relatório sobre 947 codebases: +107% de vulnerabilidades/codebase em um ano, só 24% das empresas avaliam código de IA por completo |
| [[wiki/entities/julio-de-lima]] | Referência brasileira de QA/testes — recomendado no Papinho Tech como o melhor ponto de entrada para conhecer a área de qualidade de software |
| [[wiki/entities/greg-young]] | Criador do CQRS (a partir de CQS); autor da ideia de Command Sourcing |
| [[wiki/entities/bero]] | Autor de tweet reagido por Augusto Galego (LeetCode/System Design vs. ser bom dev de fato) — identidade não confirmada, possível confusão fonética com [[wiki/entities/boris]] |
| [[wiki/entities/jez-humble]] | Coautor, com David Farley, do livro *Continuous Delivery* — obra fundacional citada por Fowler; ajudou Fowler a redigir o bliki que define o termo |
| [[wiki/entities/geoffrey-hinton]] | "Padrinho" do deep learning — previu em 2016 que IA extinguiria a profissão de radiologista; o número de radiologistas cresceu em vez de cair |
| [[wiki/entities/james-bessen]] | Economista — automação não elimina a profissão, muda a economia da atividade; caso de referência é o caixa eletrônico aumentando a demanda por caixas humanos |
| [[wiki/entities/jean-sammet]] | Pioneira de linguagens de programação de alto nível — relata resistência de programadores assembly ao surgimento de Cobol/Fortran |
| [[wiki/entities/grace-hopper]] | Propôs a ideia do compilador — enfrentou resistência de programadores "raiz" que achavam código gerado automaticamente pior que código escrito à mão |
| [[wiki/entities/lex-fridman]] | Host de podcast — entrevista com DHH é a fonte do caso do caixa eletrônico usado como paralelo contra a tese de que IA reduz emprego em tecnologia |
| [[wiki/entities/dave-thomas]] | Coautor de *The Pragmatic Programmer*, signatário do Manifesto Ágil — defende (GOTO 2015) que "ágil" é adjetivo, não nome de metodologia vendável |
| [[wiki/entities/attention-is-all-you-need-paper]] | Paper de 2017 (equipe Google) que introduziu a arquitetura Transformer e o mecanismo de self-attention — marco histórico do avanço acelerado das LLMs generativas |
| [[wiki/entities/edwards-deming]] | Autor de *Out of the Crisis*, criador do ciclo PDCA e dos 14 pontos de gerenciamento — figura central do movimento de qualidade dos anos 80 |
| [[wiki/entities/eliyahu-goldratt]] | Autor de *A Meta* (1984), criador da Teoria das Restrições — resolva o elo mais fraco da corrente, um de cada vez |

### Mainframe & Cloud — Empresas (2026-09-29)

| Página | Descrição |
|---|---|
| [[wiki/entities/casas-bahia]] | Varejista que migrou o mainframe para o zCloud da Kyndryl (MaaS) |
| [[wiki/entities/sulamerica]] | Seguradora/saúde que migrou para o zCloud da Kyndryl (out/2023) um ano antes das Casas Bahia |

### Documentação de Arquitetura

| Página | Hook |
|---|---|
| [[wiki/concepts/trd-technical-requirements-document]] | Especificação técnica completa — o "como" entre PRD e código |
| [[wiki/concepts/prd-product-requirements-document]] | O "o quê" do produto — antecede o TRD |
| [[wiki/concepts/brd-business-requirements-document]] | O "o quê" do negócio — antecede o PRD |
| [[wiki/concepts/rfc-request-for-comments]] | Proposta aberta buscando feedback antes da decisão |
| [[wiki/concepts/adr-architecture-decision-record]] | Registro histórico de decisão arquitetural já tomada |
| [[wiki/concepts/frd-functional-requirements-document]] | Contrato funcional entre produto e engenharia — fluxos, regras de negócio, tratamento de erro |
| [[wiki/concepts/user-stories]] | Unidade mínima de valor ágil — Como/Quero/Para + critérios Given/When/Then |
| [[wiki/concepts/high-level-design]] | Primeira camada de documentação arquitetural — serviços, integrações, fluxo de dados |
| [[wiki/concepts/low-level-design]] | Zoom dentro de um componente — schemas, contratos, estrutura de classes, sequência de chamadas |

### Agile & Estimativa

| Página | Hook |
|---|---|
| [[wiki/concepts/story-points]] | Estimativa relativa de complexidade, não tempo — forçar uma meta de pontos de cima para baixo corrompe a métrica |
| [[wiki/concepts/triade-escopo-tempo-custo-qualidade]] | Escopo, tempo, custo — e a quarta variável invisível: qualidade cede sem ninguém perceber quando as outras três são espremidas |
| [[wiki/concepts/planning-poker]] | Cerimônia de estimativa em time — o valor real está na conversa sobre divergência, não na média |
| [[wiki/concepts/scrum-master]] | Facilita o processo e protege a saúde do time — vira "Agile industrializado" quando só fiscaliza números |
| [[wiki/concepts/goodharts-law]] | "Quando uma medida vira alvo, ela deixa de ser uma boa medida" — mecanismo por trás de métricas forçadas que perdem sentido |
| [[wiki/concepts/reducao-de-incerteza-antes-de-estimar]] | Não dá para estimar o desconhecido — testar as presunções mais incertas (via PoC) antes de desenhar o sistema e quebrar em tarefas é pré-requisito, não etapa opcional |
| [[wiki/concepts/manifesto-agil-como-adjetivo]] | "Ágil" é adjetivo, não substantivo vendável — não existe "implementar ágil", só "ser ágil" (Dave Thomas, via Akita) |
| [[wiki/concepts/ciclo-basico-da-agilidade]] | Ver onde está, passo pequeno, ajustar, repetir; no empate, a opção que facilita mudar depois (Dave Thomas, 2014) |
| [[wiki/concepts/software-nao-e-engenharia-de-producao]] | Software não tem restrições físicas — Lean/Kanban/Six Sigma resolvem problemas de fábrica, não de código |
| [[wiki/concepts/accountability-em-equipes-ageis]] | Ser ágil é ser adulto — autonomia sem accountability (ônus pelas consequências) é só libertinagem |
| [[wiki/concepts/gestao-de-riscos-e-controle-ilusorio]] | Ter controle e achar que tem controle via microgerenciamento são coisas diferentes — risco zero não existe |
| [[wiki/concepts/tentativa-e-erro-como-metodo-cientifico]] | PDCA, DMAIC, Kaizen, Scrum e o método científico são a mesma estrutura cíclica — o único método conhecido para resolver problemas desconhecidos |
| [[wiki/concepts/ciclo-pdca-deming]] | Planejar, Fazer, Checar, Agir — ciclo de Deming, formalização geral do Kaizen do Modelo Toyota |
| [[wiki/concepts/teoria-das-restricoes-goldratt]] | A força da corrente é a força do elo mais fraco — resolva o gargalo, repita com o próximo |
| [[wiki/concepts/six-sigma-dmaic]] | 3,4 defeitos por milhão — Motorola/DMAIC, e por que números de sucesso não garantem sucesso de longo prazo |

### Documentação Operacional

| Página | Hook |
|---|---|
| [[wiki/concepts/runbook]] | Passos lineares para operações repetíveis — elimina variação humana, reduz MTTR |
| [[wiki/concepts/playbook]] | Árvore de decisão para incidentes com causa desconhecida |
| [[wiki/concepts/post-mortem]] | Análise retrospectiva blameless — 5 Porquês até causa sistêmica, action items com dono e prazo |

### Segurança Ofensiva — Pessoas & Plataformas

| Página | Hook |
|---|---|
| [[wiki/entities/luiz-viana]] | Especialista em hacking/pentest — vídeo prático de XSS com bypass de filtro no DVWA |
| [[wiki/entities/michel-leonardo]] | Criador de conteúdo — a partir da inspiração de um XSS reflexivo, hospeda um site inteiro no fragment identifier de uma URL via Brotli + WebAssembly (Go/TinyGo) |
| [[wiki/entities/solyd]] | Plataforma de ensino de hacking/pentest — laboratórios sob demanda (DVWA) e certificações práticas |
| [[wiki/sources/pipeline-agentes-ia-pentest-idor-critica-nao-substitui]] | Pipeline de agentes de IA achou IDOR que dois pentests manuais não viram — mas também gerou alto volume de falso positivo, com triagem humana virando o novo gargalo |
| [[wiki/concepts/economia-da-descoberta-automatizada-de-vulnerabilidades]] | Custo por vulnerabilidade encontrada despenca com busca exaustiva por agentes; valor migra de testar para projetar/julgar a esteira |
| [[wiki/concepts/ataque-de-destilacao-e-extracao-de-dados-llm]] | Distingue ataque de destilação em massa (extrai comportamento do modelo, exige escala — caso Alibaba/OpenAI) de ataque de anomalia (extrai dados expostos a um agente com só 5-6 interações bem desenhadas) — o segundo é subestimado porque o caso público de referência usa escala massiva |
| [[wiki/entities/tobi-lutke]] | CEO da Shopify, exemplo de CEO tecnicamente forte fazendo commits diretos; cogitou publicamente banir o Claude Code por não suportar AGENTS.md |
| [[wiki/entities/himanshu-singh]] | Engenheiro full-stack (Web3), autor de agentfriendlycode.com e usetu.la — construiu ambos inteiramente via IA sem ler/escrever código manualmente |
| [[wiki/entities/gregor-ojstersek]] | Autor da newsletter Engineering Leadership; 13+ anos de indústria, progrediu de Sênior a Team Lead a Engineering Manager — escreve sobre liderança técnica e política organizacional a partir da própria experiência |

### Stubs de Lint — Links Quebrados (2026-09-22)

| Página | Hook |
|---|---|
| [[wiki/entities/clinic-js]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/cockroachdb]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/compose-tool]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/falco]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/ffmpeg]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/kyverno]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/langsmith]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/listen-notes]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/lucene]] | Stub gerado no sweep de lint (links quebrados) a partir de 1 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/opa-gatekeeper]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/opa]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/spire]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/tailscale]] | Stub gerado no sweep de lint (links quebrados) a partir de 2 citações — conteúdo completo pendente de ingest dedicado |
| [[wiki/entities/wenbin-fang]] | Stub gerado no sweep de lint (links quebrados) a partir de 3 citações — conteúdo completo pendente de ingest dedicado |

### Backfill de Índice — Lint (2026-09-22)

| Página | Hook |
|---|---|
| [[wiki/entities/dribbble]] | Plataforma de showcase de trabalhos de design. Usada por devs frontend como **fonte de referências visuais** — não para copiar, mas para construir repertório. |
| [[wiki/entities/figma]] | Ferramenta de design colaborativo baseada em browser. Principal ferramenta da abordagem [[design-first]]. |
| [[wiki/entities/linear-app]] | Ferramenta de gestão de projetos/issues amplamente citada como **referência de design e performance de frontend**. Conhecida pela velocidade percebida, acessibilidade e atenção a detalhes de interação. |
| [[wiki/entities/react]] | Biblioteca JavaScript para construção de interfaces de usuário. Criada pelo Facebook (Meta) em 2013. Não é um framework — não inclui roteamento, estado global ou fetch por padrão. |
| [[wiki/entities/refactoring-guru]] | Site de referência sobre padrões de projeto e refatoração, com exemplos em múltiplas linguagens, diagramas UML e comparações entre padrões. Disponível em português. |
| [[wiki/entities/tanstack]] | Organização open-source criada por Tanner Linsley. Mantém um ecossistema de bibliotecas agnósticas de framework focadas em problemas de UI de alta performance. |
| [[wiki/entities/yjs]] | Biblioteca open-source de CRDT de sequência para edição colaborativa em tempo real. Padrão da indústria para texto e estruturas colaborativas. |
| [[wiki/entities/zeno-rocha]] | Criador e programador brasileiro, autor de *14 Hábitos de Desenvolvedores Altamente Produtivos* (2020). Segundo o próprio livro, no momento da publicação vivia em Los Angeles, Califórnia, e era Chief Product Officer na Liferay Cloud, tendo antes trabalhado em empresas latino-americanas como Globo e Petrobras. Palestrou em mais de 100 conferências de tecnologia ao redor do mundo e chegou a estar... |
| [[wiki/entities/deepseek-harness]] | Harness open source da DeepSeek, "everything is a plugin" (não verificado) |
| [[wiki/entities/vivek-trivedy]] | LangChain; de-para modelo→harness |
| [[wiki/entities/birgitta-bockeler]] | Thoughtworks; guias (feed-forward) vs. sensores (feedback) |
| [[wiki/entities/mitchell-hashimoto]] | Criador do Terraform; princípio da trava determinística no harness |
| [[wiki/entities/paul-graham]] | Cofundador da YC; great hacker e founder mode |
| [[wiki/entities/stripe]] | Pagamentos; missão, curiosidade e double major |
| [[wiki/entities/greg-brockman]] | Cofundador da OpenAI; especialista que vira generalista |
| [[wiki/entities/luiz-carlos-faria]] | Gago, arquiteto de soluções; convidado sobre EDA |
| [[wiki/entities/eduardo-macris]] | Apresentador da série de arquitetura |
| [[wiki/entities/terraform]] | Ferramenta open source de IaC (HashiCorp); providers, state, init/plan/apply |

## Questions

| Página | Hook |
|---|---|
| [[wiki/questions/nlw-1-duas-trilhas-ecoleta-comparacao]] | As duas trilhas do Ecoleta lado a lado: SSR com Nunjucks e SQL cru (Mayk) x API REST + React + React Native com Knex e TypeScript (Diego); quem comete qual falha (SQL injection x XSS por upload, falso rollback, race, disco efêmero) e o que ambas deixam sem validar |
| [[wiki/questions/nlw-2-duas-trilhas-proffy-comparacao]] | As duas trilhas do Proffy lado a lado: SSR com Nunjucks e SQL interpolada (Mayk) x API REST + React + React Native com Knex e TypeScript (Diego); quem comete qual falha (SQL injection e concatenação de horas x `??` no Knex, `id` sobrescrito no join, `useState` que não segue a prop) e o que ambas deixam sem validar |
| [[wiki/questions/linkedin-principal-ou-ultimo-recurso-para-vaga-internacional]] | LinkedIn é o melhor job board (Galego) x último recurso para vaga internacional (hunting no ATS); provavelmente medem volume x chance |
| [[wiki/questions/ordem-retry-circuit-breaker]] | Resolvida: não há ordem universal. O retry por fora não é erro (é o padrão do Resilience4j), e a escolha muda o que o breaker mede |
| [[wiki/questions/generalista-ou-especialista-na-era-da-ia]] | Generalista vence (Vale) × especialista vence (Balta) × júnior especializa mais rápido — provável conciliação via T-shaped |
| [[wiki/questions/forward-deployed-engineer-demanda-crescendo-vs-pequena]] | FDE: "cargo que mais cresceu" vs. <1.000 vagas nos EUA — crescimento sobre base pequena? |
| [[wiki/questions/disponibilidade-cap-resposta-de-erro-vs-resposta-sem-erro]] | Vídeo diz que erro 404 conta como resposta disponível; definição formal exige resposta sem erro — pendente verificar Gilbert & Lynch |
| [[wiki/questions/facade-fere-srp-video-comparison]] | Renato Augusto defende que Facade não fere SRP (motivo único de mudança); Código Fonte TV discorda (orquestração pura já é responsabilidade demais) — sem resolução, ambas são opinião de autor sem citação de fonte primária |
| [[wiki/questions/local-first-definicoes-conflitantes]] | Duas fontes usam "local-first" para conceitos incompatíveis: dado efêmero validado por HMAC (servidor continua autoridade) vs. definição canônica de réplica primária com posse do usuário — resolvido por revisão do conceito, não por fusão |
| [[wiki/questions/acl-facade-vs-adapter-criterio-por-lado-ou-por-chamadas]] | Facade/Adapter por lado da camada (vídeo) vs. por nº de chamadas (skill); ACL por consumidor vs. OHS + Published Language |
| [[wiki/questions/rate-limit-contabilizar-requisicao-falha-e-chave-de-identificacao]] | O que conta no rate limit: requisição com falha, chave (usuário/API key/IP), ação ao atingir o limite — levantadas no vídeo, sem resposta |
| [[wiki/questions/rate-limit-producao-atomicidade-fail-open-e-janela-distribuida]] | Rate limit em produção: atomicidade no Redis, fail-open/closed, janela distribuída, pesos |
| [[wiki/questions/ai-engineer-exige-ml-vs-usar-modelo-pronto]] | AI Engineer exige aprofundamento em ML (Ana) ou parte de modelo pronto, fine-tuning como último recurso (Ronald Hulk)? Provável efeito de títulos fragmentados |
