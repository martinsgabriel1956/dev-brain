---
type: concept
title: "Sistema de Tipos"
aliases: ["type system", "tipagem estática", "tipagem dinâmica", "inferência de tipos", "static vs dynamic typing"]
date_created: 2026-07-09
date_updated: 2026-12-02
source_count: 11
tags: [cs-fundamentals, linguagens-de-programacao, tipagem, compiladores]
skill: cs-fundamentals
status: draft
---

# Sistema de Tipos

Conjunto de regras que decide o que uma linguagem considera um valor válido de determinado tipo, e o que acontece quando tipos diferentes interagem (ex.: somar um número com uma string). A decisão central é **quando** essas regras são verificadas.

## Estática vs. Dinâmica

| | Tipagem Estática | Tipagem Dinâmica |
|---|---|---|
| **Quando verifica** | Em tempo de compilação, antes do código rodar | Em tempo de execução |
| **Vantagem** | Erros de tipo pegos cedo; editor consegue oferecer autocomplete melhor | Mais rápida de escrever; menos verbosidade |
| **Custo** | Mais informação explícita no código (tipos de parâmetro, genéricos, tratamento de nulos) | Erros só aparecem quando aquele caminho de código executa — às vezes em produção |
| **Exemplos** | Rust, Java, TypeScript, C | Python, JavaScript, Ruby |

Exemplo do trade-off prático: somar um número com uma string. Em JavaScript (dinâmica), o número é convertido e concatenado silenciosamente. Em Python (dinâmica), lança erro em runtime. Numa linguagem estaticamente tipada como Rust, essa operação inválida nem passa pela compilação.

### "Tipagem fraca" é um eixo diferente de estática/dinâmica

JavaScript costuma ser descrito como de "tipagem fraca" — não porque os tipos sejam checados em momento diferente (isso é o eixo estática/dinâmica acima), mas porque a linguagem **converte tipos implicitamente** em vez de lançar erro (`"1" + 2` → `"12"`, `null == undefined` → `true`). Ver [[wiki/concepts/tipos-primitivos-javascript]] para os 8 tipos primitivos de JS e o detalhamento de onde essa conversão implícita acontece (concatenação, `==`, parâmetros default vs. `||`).

## Inferência de tipos — o meio-termo

Linguagens como TypeScript e Rust deduzem o tipo sem exigir declaração explícita: `let x = 42` já é reconhecido como número pelo compilador. Mantém boa parte da segurança da tipagem estática com a concisão da dinâmica.

## Além de número vs. string

Um sistema de tipos completo também precisa decidir: se uma função pode retornar tipos diferentes, se variáveis podem mudar de tipo, como genéricos funcionam, e como representar a ausência de valor (null, `Option`/`Maybe`, `undefined`). Cada uma dessas decisões afeta diretamente a segurança e a ergonomia da linguagem.

## Ausência de valor e erro como tipo, não como valor mágico

Rust representa ausência de valor com `Option<T>` (`Some`/`None`) em vez de um `null` implícito, e erro recuperável com `Result<T, E>` (`Ok`/`Err`) em vez de exceptions não tipadas. O `match` sobre esses tipos é exaustivo — o compilador exige tratar todos os casos, então o erro (ou a ausência) aparece no tipo da função, não escondido atrás de um valor que só quebra quando alguém esquece de checar. O mesmo princípio se estende a `enum`: modelar estado com variantes exaustivas (em vez de campos soltos) torna combinações inválidas irrepresentáveis em compile-time. Ver [[wiki/concepts/rust-fundamentos]].

## Relação com outros conceitos

- [[wiki/concepts/compilador]] — o sistema de tipos é validado sobre a AST que o parser produz, antes (estática) ou depois (dinâmica) da geração de código
- [[wiki/concepts/gerenciamento-de-memoria]] — em Rust, o *type checker* e o *borrow checker* trabalham juntos: ownership é, em parte, verificação de tipos em tempo de compilação
- [[wiki/concepts/rust-fundamentos]] — `Option`/`Result`/`enum` exaustivo como exemplo concreto de sistema de tipos carregando comportamento possível

Em [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]], o argumento prático da tipagem estática no [[wiki/entities/typescript]]: a função esquecida há três meses não diz se o campo é `user.city` ou `user.address.city`, e o tipo declarado faz o editor responder.

## No JavaScript Ninja, aula 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]], a mesma `var x` recebe `0`, `1.2`, `'Hello World'`, `true`, `null` e `{}` sem erro. A aula explica pelo nome ("um valor que pode variar"), mas é tipagem dinâmica: o tipo pertence ao valor, não à variável.

## No JavaScript Ninja, aula 03 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]], o JavaScript é "uma linguagem com tipagem fraca, dinâmica", e a prova é `'1' == 1` dar true. Os dois eixos aparecem juntos: dinâmica (o tipo está no valor, ver aula 01) e fraca (conversão implícita na comparação).

## No JavaScript Ninja, semana 2, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-operadores-unarios]], a tipagem fraca aparece no `+`: string com número "o JavaScript sempre vai entender que eu quero fazer uma concatenação", e `+x`/`-x` convertem para número. A conversão implícita depende do operador: `'3' + 1` é `'31'`, `'3' - 1` é `2`.

## No JavaScript Ninja, semana 10, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-wrapper-objects]], a conversão automática (`String(52) + 2` concatenar) é atribuída à "tipagem dinâmica". Pela taxonomia desta página, conversão implícita é o eixo da tipagem *fraca*; dinâmica é checar o tipo em tempo de execução. A aula 03 do mesmo curso já dizia "tipagem fraca, dinâmica".

## Tipos Para a Saída de Modelos de IA

Em [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]], o argumento de type safety (String aceita "banana"; um tipo Email não compila com telefone) é levado à saída de modelos: em vez de texto, um valor de um tipo fechado. Ver [[wiki/concepts/tornar-estados-invalidos-irrepresentaveis]].

## No JavaScript Ninja, semana 25, vídeo 01 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]], o `void` de retorno é atribuído às linguagens "fortemente tipadas", e JavaScript é "fracamente tipado" por ter "tipagem dinâmica". Os eixos são dois: estático × dinâmico (quando o tipo é checado) e forte × fraco (quanta coerção implícita). O `void` de retorno é da tipagem estática; JavaScript é dinâmico e fraco, Python é dinâmico e forte. O `void` do JavaScript é outro, um operador ([[wiki/concepts/operador-void-javascript]]).

## Tipos distintos em vez de nomes distintos (Ousterhout, cap. 14)

Na 14.1 de [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]], nomes como `fileBlock` e `diskBlock` tornariam o bug do Sprite "improvável"; "melhor ainda" seriam tipos distintos para os dois blocos, para que não pudessem ser trocados. Nome é convenção que o leitor precisa notar; tipo é verificação que o compilador faz. `[external]` Em C, `typedef` não cria tipo novo; seria preciso embrulhar o número numa `struct`. Ver [[wiki/concepts/primitive-obsession]].

## Key sources

- [[wiki/sources/como-criar-uma-linguagem-de-programacao]]
- [[wiki/sources/8-tipos-de-javascript]]
- [[wiki/sources/rust-por-que-tanto-hype-ownership-borrowing-lifetimes]] — `Option`/`Result`/`match` exaustivo como caso concreto de tipo carregando o comportamento possível
- [[wiki/sources/nlw-1-diego-fernandes-dia-1-ecoleta-api-rest-typescript-react-native]]: TypeScript: tipagem estática e IntelliSense
- [[wiki/sources/javascript-ninja-variaveis-e-tipos-de-dados]]: JavaScript Ninja, aula 01: x recebe valores de vários tipos (tipagem dinâmica)
- [[wiki/sources/javascript-ninja-operadores-de-igualdade-e-relacionais]]: JavaScript Ninja, aula 03: "tipagem fraca, dinâmica" via '1' == 1
- [[wiki/sources/javascript-ninja-operadores-unarios]]: JavaScript Ninja, semana 2, vídeo 02: conversão implícita no + e no - unário
- [[wiki/sources/javascript-ninja-wrapper-objects]]: JavaScript Ninja, semana 10, vídeo 01: conversão atribuída à tipagem dinâmica (é a fraca)
- [[wiki/sources/jev-saida-tipada-e-confianca-calibrada-pascoa-dev]]: type safety aplicado à saída de modelos
- [[wiki/sources/javascript-ninja-scripts-e-eventos-inline]]: JavaScript Ninja, semana 25, vídeo 01: void de retorno e a confusão forte × estática
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — 14.1: tipos distintos para bloco de arquivo e bloco de disco
