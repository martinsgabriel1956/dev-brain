---
type: concept
title: "Imutabilidade"
aliases: ["immutability", "dados imutáveis", "readonly"]
date_created: 2026-04-25
date_updated: 2026-12-17
source_count: 29
tags: [imutabilidade, software-design, estado, clean-code, programacao-funcional, datomic, event-sourcing, strings, encoding]
skill: tech-mentor-backend
status: stable
---

# Imutabilidade

Imutabilidade significa que um valor **não pode ser alterado após ser criado**. Em vez de mutar, você cria um novo valor com a mudança aplicada.

## Por que importa

Dados mutáveis compartilhados são a principal fonte de bugs difíceis de rastrear (ver [[estado-compartilhado]]). Se os dados não podem ser mutados, múltiplas partes do sistema podem acessá-los com segurança.

## No TypeScript

```typescript
// readonly — sinaliza intenção no tipo
type Config = {
  readonly baseUrl: string;
  readonly timeout: number;
};

// Object.freeze — impede mutação em runtime
const CONFIG = Object.freeze({ baseUrl: "https://api.exemplo.com", timeout: 5000 });

// spread para criar novo objeto com mudança
const updatedConfig = { ...CONFIG, timeout: 10000 };
```

## Padrão funcional

Em vez de mutar, retornar novo estado:

```typescript
// mutável (problemático)
function addItem(cart: Cart, item: Item) {
  cart.items.push(item); // muta o original
}

// imutável (correto)
function addItem(cart: Cart, item: Item): Cart {
  return { ...cart, items: [...cart.items, item] };
}
```

## Relações

- [[estado-compartilhado]] — imutabilidade é a solução para os problemas de estado compartilhado
- [[efeito-colateral]] — funções imutáveis não têm efeitos colaterais
- [[acoplamento]] — dados imutáveis reduzem acoplamento implícito

## Em Sistemas Financeiros

[[ledger-imutavel]]: em bancos, saldo nunca é um campo que se atualiza — é a soma de todas as transações. Entradas no ledger são imutáveis; erros se corrigem com estornos.

[[datomic]] implementa imutabilidade no nível do banco de dados: acumula fatos (datoms) em um log append-only. Histórico completo sempre preservado com time-travel nativo.

[[wiki/concepts/event-sourcing]] aplica o mesmo princípio ao nível do domínio: eventos são fatos imutáveis, estado é derivado por replay.

## Por que Resolve Complexidade

Bugs de mutabilidade são difíceis de reproduzir, explodem em runtime, e surgem de código distante que modificou estado que você esperava inalterado. Eliminar mutabilidade elimina toda essa classe de bugs — esse é o argumento central do paper *"Out of the Tar Pit"* que influenciou as decisões técnicas do [[nubank]].

## Conexão com Programação Funcional

[[programacao-funcional]] torna imutabilidade o padrão estrutural do paradigma. Em [[clojure]], todas as estruturas de dados são imutáveis por default.

## Imutabilidade de Strings

Em quase todas as linguagens (Go, Java, Python, JavaScript, C#, Rust), [[string|strings]] são imutáveis. O motivo não é apenas evitar aliasing — é proteger o **encoding**. Uma string [[utf-8]] é um slice de bytes onde caracteres podem ocupar 1–4 bytes. Alterar 1 byte arbitrário pode fragmentar um caractere multi-byte, corrompendo silenciosamente o encoding.

Exemplo: o caractere chinês `世` ocupa 3 bytes em UTF-8. Sobrescrever apenas o primeiro byte resultaria em uma sequência inválida — o computador não saberia interpretar os bytes restantes. Por isso, ao invés de mutar, linguagens como Go forçam criar uma nova string.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]], Diego explica a imutabilidade do estado React ("criar um novo valor [...] com as modificações"), o spread em `formData` e `[...selectedItems, id]` em vez de `push`. A justificação é "performance", mas o motivo primário é que o React detecta mudança comparando referências.

Em [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]], o `handleSelectItem` com `filter` e spread é copiado da web sem mudança, e os estilos em array (`[styles.item, cond ? styles.selectedItem : {}]`) seguem a mesma lógica.

Em [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]], o `const` do JavaScript é "uma variável que não é para alterar o conteúdo". `const` impede reatribuir o nome; o objeto guardado continua mutável (`Object.freeze` para congelar). Ver [[wiki/concepts/var-let-const]].

Em [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]], `retangulo.a = 2` e `retangulo.border = 1` mudam e acrescentam propriedades depois de criado o objeto, a mutação comum em JavaScript. `Object.freeze` impediria as duas.

Em [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]], `map` e `forEach` não mudam o array original: o `map` devolve um array novo (a aula diz "modificado") e o `forEach` só executa o callback. Ver [[wiki/concepts/metodos-de-array-javascript]] para quais métodos mutam (`push`, `sort`) e quais copiam.

## No JavaScript Ninja, semana 12, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-criacao-de-objetos]], a mutabilidade vira definição: objetos "podem mudar" (valor, `delete`, recriar), uma string "Fernando" não. `[external]` A aula usa `var`; com `const` o objeto continua mutável, e só `Object.freeze` o trava (raso). Mudar `objCopy` muda `obj` porque é a mesma referência ([[wiki/concepts/valor-e-referencia-javascript]]).

## No JavaScript Ninja, semana 13, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]], `concat` "gera um novo array pra você [...] sem modificar o array principal", a alternativa ao `push` quando o original deve ficar intacto. `[external]` A cópia é rasa: os objetos dentro do array novo são os mesmos (verificado) ([[wiki/concepts/valor-e-referencia-javascript]]).

## No JavaScript Ninja, semana 13, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-slice-e-splice]], `slice` devolve um array novo e deixa o original, enquanto `splice` muda o array no lugar. `[external]` `toSpliced` (ES2023) dá o resultado do `splice` numa cópia; `slice()` e `[...arr]` são os jeitos comuns de copiar antes de mutar (verificado).

## No JavaScript Ninja, semana 13, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-map-e-filter]], `map` e `filter` devolvem arrays novos: o original "se mantém o mesmo, por mais que o filter retorne qualquer outra coisa". `[external]` A cópia é rasa: os objetos dentro são os mesmos (verificado).

## No JavaScript Ninja, semana 16, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string]], `concat`, `replace`, `slice` e `split` deixam a string original intacta; a aula diz que `concat` é "a única coisa que ele não modifica", mas repete a ressalva nos outros. `[external]` Strings são imutáveis: nenhum método as modifica, e `s[0] = 'X'` não faz nada (no modo estrito, `TypeError`, verificado) ([[wiki/concepts/metodos-de-string-javascript]]).

## No JavaScript Ninja, semana 16, vídeo 05 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-objeto-string-parte-2]], a primeira letra maiúscula só aparece em `fer` porque o resultado é atribuído de volta (`fer = fer[0].toUpperCase() + fer.slice(1)`); `toUpperCase` e `slice` não mexem na string original ([[wiki/concepts/metodos-de-string-javascript]]).

## Objeto imutável com resposta variável (Yegor Bugayenko)

[[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] separa duas coisas que se confundem: **estado encapsulado** fixo e **valor devolvido** fixo. Um objeto que guarda uma URL e consulta o status dela a cada chamada é imutável, porque aponta sempre para a mesma página, mesmo que a resposta mude. Não é função pura, já que há I/O.

Benefícios que o post lista: construir, testar e usar é mais simples; segurança entre threads; sem [[wiki/concepts/temporal-coupling|acoplamento temporal]]; sem cópia defensiva; falha atômica; cache fácil; menos `null`. `[external]` Em Java, a garantia entre threads depende de os campos serem `final` ([JLS 17.5](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html)), detalhe que o exemplo do post esquece. É a quarta virtude dos [[wiki/concepts/objetos-elegantes|objetos elegantes]].

## Key sources

- [[wiki/sources/acoplamento-abstracao-estado]]
- [[wiki/sources/nubank-clojure-datomic-event-sourcing]]
- [[wiki/sources/como-strings-realmente-funcionam]] — motivação técnica para imutabilidade de strings: proteger encoding UTF-8 de corrupção por indexação de bytes
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — virtude 4: estado fixo, resposta pode variar; sem setters

## Na NLW #2, dia 3 (Diego Fernandes)

"As variáveis [...] não são modificáveis" e "o React não fica observando variáveis comuns": na prática o JS permite mutar e o React re-renderiza quando o `set` é chamado com outra referência. Cópia com spread no `addNewScheduleItem` e `map` + `{ ...item, [field]: value }` no `setScheduleItemValue`. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]].

## Na NLW #2, dia 5 (Diego Fernandes)

O toggle de favorito usa `push` e `splice` no array lido do storage; como é uma cópia vinda do `JSON.parse`, funciona, mas `splice(-1, 1)` apaga o último se o id não existir. `filter` seria mais seguro. Ver [[wiki/sources/nlw-2-diego-fernandes-dia-5-listagem-filtros-api-favoritos-mobile-proffy]].

## No JavaScript Ninja, semana 3, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-metodos-de-objeto]], as duas operações que a imutabilidade separa aparecem juntas: reatribuir a variável (`pessoa = {...}`, objeto novo) e mutar o objeto (`pessoa.cor = ...`, `pessoa.idade++`). A aula usa a mutação como forma normal de acrescentar dados.

## No JavaScript Ninja, semana 5, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]], array e objeto passam por parâmetro. `[external]` A aula não diz, mas a função recebe a mesma referência: `arg.push(4)` ou `arg.curso = 'x'` alteram o valor de quem chamou, e só `arg = {}` fica local. Por isso funções puras copiam antes de mudar (`[...arg]`, `{ ...arg }`).

## No JavaScript Ninja, semana 7, vídeo 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]], o `push` é apresentado como a forma "inteligente" de adicionar, em vez de reescrever o array. `[external]` Ele muta o array no lugar; reescrever cria um array novo, e é essa a forma que o React exige (`[...lista, novo]`) ([[wiki/concepts/metodos-de-array-javascript]]).

## No JavaScript Ninja, semana 12, vídeo 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]], `reverse` e `sort` mudam o array no lugar, e `join` não. `[external]` Para ordenar sem mutar: `toSorted` e `toReversed` (ES2023, verificado no Node 22), ou `[...arr].sort()`.

## No JavaScript Ninja, semana 14, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: "ele também não modifica o array principal"; `reduce` e `reduceRight` só devolvem o valor reduzido (verificado).

## Key sources (adição 2026-10-06)

- [[wiki/sources/estado-global-stateless-side-effects-reprodutibilidade-galego]] — config carregada uma vez e exposta read-only: [[wiki/concepts/estado-global-inofensivo]].
- [[wiki/sources/nlw-1-diego-fernandes-dia-3-front-end-react-typescript-leaflet-ecoleta]]: estado React: spread em vez de push
- [[wiki/sources/nlw-1-diego-fernandes-dia-4-mobile-react-native-expo-ecoleta]]: mesma seleção imutável no mobile
- [[wiki/sources/nlw-2-diego-fernandes-dia-3-formulario-estado-axios-proffy]]: NLW #2, Diego, dia 3: spread e map nos horários
- [[wiki/sources/frontpush-variaveis-tipos-de-dados-operadores-javascript]]: FrontPUSH, JavaScript aula 02: const ≠ imutável
- [[wiki/sources/nlw-2-diego-fernandes-dia-5-listagem-filtros-api-favoritos-mobile-proffy]]: NLW #2, Diego, dia 5: push/splice no array de favoritos
- [[wiki/sources/frontpush-objetos-javascript-atributos-metodos-this]]: FrontPUSH, JavaScript aula 05: objeto mutável por padrão
- [[wiki/sources/frontpush-arrays-e-iteracoes-foreach-map-javascript]]: FrontPUSH, JavaScript aula 07: map devolve array novo
- [[wiki/sources/javascript-ninja-metodos-de-objeto]]: JavaScript Ninja, semana 3, vídeo 02: reatribuir × mutar objeto
- [[wiki/sources/javascript-ninja-parametros-de-funcoes-como-arrays-e-objetos]]: JavaScript Ninja, semana 5, vídeo 02: objeto passado à função é a mesma referência (precisão `[external]`)
- [[wiki/sources/javascript-ninja-arrays-metodo-push-e-loop-for]]: JavaScript Ninja, semana 7, vídeo 03: push muta; reescrever cria outro array
- [[wiki/sources/javascript-ninja-criacao-de-objetos]]: JavaScript Ninja, semana 12, vídeo 01: objetos mutáveis × string imutável; mutação pela referência copiada
- [[wiki/sources/javascript-ninja-arrays-join-reverse-sort]]: JavaScript Ninja, semana 12, vídeo 04: sort e reverse mutam; toSorted e toReversed não
- [[wiki/sources/javascript-ninja-arrays-tostring-concat-unshift-shift]]: JavaScript Ninja, semana 13, vídeo 01: concat devolve array novo; cópia rasa
- [[wiki/sources/javascript-ninja-arrays-slice-e-splice]]: JavaScript Ninja, semana 13, vídeo 02: slice copia; splice muta; toSpliced
- [[wiki/sources/javascript-ninja-arrays-map-e-filter]]: JavaScript Ninja, semana 13, vídeo 04: map e filter não mutam
- [[wiki/sources/javascript-ninja-arrays-reduce-e-reduceright]]: JavaScript Ninja, semana 14, vídeo 01: reduce não muta o array
- [[wiki/sources/javascript-ninja-objeto-string]]: JavaScript Ninja, semana 16, vídeo 04: métodos de string não modificam a original
- [[wiki/sources/javascript-ninja-objeto-string-parte-2]]: JavaScript Ninja, semana 16, vídeo 05: atribuir de volta o resultado de métodos de string
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-6-overview-dos-paradigmas-de-programacao]]: imutabilidade como a restrição que define a programação funcional (disciplina sobre atribuição)

## Imutabilidade e concorrência na arquitetura (aula 10 de Otávio Lemos)

"As variáveis não variam": para Martin, race conditions, deadlocks e atualizações concorrentes só existem porque há variáveis mutáveis. A recomendação é deixar a arquitetura "o máximo imutável possível" e isolar o que precisa mudar ([[wiki/concepts/segregacao-de-mutabilidade]]). Em linguagem não funcional, a imutabilidade não será perfeita, mas a maior parte do sistema pode ser ([[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]).

## No React: The Complete Guide, módulo 02 (Maximilian Schwarzmüller)

Em [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]], copiar "de forma imutável" é criar um objeto novo com spread em vez de reatribuir a referência; na aula 07 ([[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]), spread para "copiar com segurança". As duas omitem que a cópia é rasa, ressalva que só o PDF faz ([[wiki/concepts/spread-e-rest-javascript]]).

### Key sources (adição 2026-12-04)

- [[wiki/sources/react-the-complete-guide-modulo-02-09-tipos-primitivos-e-de-referencia]]
- [[wiki/sources/react-the-complete-guide-modulo-02-07-operadores-spread-e-rest]]

## No React: The Complete Guide, módulo 03 (Maximilian Schwarzmüller)

`this.state.persons[0].name = 'Maximilian'` não atualiza a tela; usa-se `setState` com um array novo ([[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]).

### Key sources (adição 2026-12-04, módulo 03)

- [[wiki/sources/react-the-complete-guide-modulo-03-15-manipulando-o-state]]

## No React: The Complete Guide, módulo 05 (Maximilian Schwarzmüller)

`const style` e `style.backgroundColor = 'red'`: "não atribuímos um novo valor, então ele ainda é uma constante". `const` não congela o objeto ([[wiki/sources/react-the-complete-guide-modulo-05-03-definindo-estilos-dinamicamente]]).
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-10-programacao-funcional]]: aula 10: imutabilidade como resposta de arquitetura à concorrência
