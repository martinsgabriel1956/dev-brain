---
type: concept
title: "Naming"
aliases: ["nomeação", "naming things", "nomear variáveis", "nomes ruins"]
date_created: 2026-04-26
date_updated: 2026-12-17
source_count: 22
tags: [naming, clean-code, craftsmanship, legibilidade, carreira]
skill: tech-mentor-leadership
status: draft
---

# Naming

Nomear bem é uma das habilidades mais subestimadas em desenvolvimento. Nomes ruins compõem **dívida cognitiva permanente** — cada leitura futura do código custa mais do que custaria ter passado 5 minutos pensando no nome certo.

## Por que é difícil

[[wiki/entities/phil-karlton|Phil Karlton]]: *"There are only two hard things in Computer Science: cache invalidation and naming things."* — citação sem fonte primária confirmada; ver o histórico da própria frase e suas variações em [[wiki/concepts/two-hard-things]] (fonte: [[wiki/sources/two-hard-things-martin-fowler]]).

Nomear bem exige entender completamente o que o código faz. Se você não consegue nomear claramente, é sinal de que não entende o suficiente ainda.

## Anti-padrões comuns

| Nome ruim | Problema | Alternativa |
|---|---|---|
| `doStuff()` | Nenhuma informação sobre o que faz | `processPaymentWebhook()` |
| `data`, `data2` | Genérico — qualquer coisa é dado | `validatedUserInput`, `rawApiResponse` |
| `manager` | Faz tudo, não diz nada | `SessionStore`, `PermissionChecker` |
| `handler` | Qual evento? Qual entidade? | `handleUserCreatedEvent` |
| `info` | De quem? Sobre o quê? | `userProfileMetadata` |

## Regra prática

> Gaste 5 minutos no nome → economize 5 horas depois.

Se 6 meses atrás você não entende o que `data2` significa, nomeie agora. Se você não consegue nomear algo de forma clara, é um sinal de que você deve refatorar antes de nomear.

## O bug de 6 meses causado por um nome ambíguo (Ousterhout)

[[wiki/sources/filosofia-do-design-de-software-livro-completo]] (Cap. 14) conta o bug mais difícil que [[wiki/entities/john-ousterhout]] já corrigiu: no sistema operacional distribuído Sprite, a variável `block` era usada tanto para bloco físico em disco quanto para bloco lógico dentro de um arquivo. Em um ponto do código os dois sentidos se confundiram e um bloco de disco não relacionado foi zerado silenciosamente. Vários desenvolvedores leram o código com o bug sem notar o problema — o nome ambíguo fazia todo mundo assumir, por reflexo, que `block` significava o que "fazia sentido" ali. Levou 6 meses para encontrar. Com nomes como `fileBlock` e `diskBlock`, o erro seria "improvável"; tipos distintos para os dois o tornariam impossível (o texto do cap. 14 separa as duas defesas; esta página dizia antes que os nomes já tornariam o erro "impossível de compilar").

**Duas propriedades de bom nome, segundo o livro:** precisão (evitar genéricos como `count`, `result`, `status` sem contexto) e consistência (mesmo nome, mesmo propósito, sempre — nunca reaproveitar um nome comum para algo com comportamento diferente).

**Discordância explícita com o guia de estilo do Go:** Andrew Gerrand (Go) defende nomes curtos, às vezes de uma letra, argumentando que "nomes longos obscurecem o que o código faz". Ousterhout rebate citando um exemplo do próprio Go (`i`, `n` vs. `index`, `count`) e argumenta que legibilidade deve ser julgada por quem lê, não por quem escreve — e que a cultura Go de reaproveitar nomes curtos ambíguos (`ch` para "character" ou "channel", `d` para "data", "difference" ou "distance") é o mesmo tipo de risco que causou o bug do `block`. Concorda, porém, com uma regra do próprio Gerrand: "quanto maior a distância entre a declaração de um nome e seus usos, mais longo o nome deveria ser" — o que explica por que `i`/`j` são aceitáveis em loops curtos, mas não em variáveis de escopo amplo.

## O cap. 14 em primeira mão

O texto traduzido ([[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]) detalha o que o resumo acima traz:

- **Nome cria uma imagem (14.2).** Teste: quem vê o nome isolado, sem declaração nem documentação, adivinha a que ele se refere? Nomes são uma forma de [[wiki/concepts/abstracao]] e ficam pouco práticos acima de duas ou três palavras.
- **Precisão (14.3).** `getCount` → `numActiveIndexlets`; `x`/`y` → `charIndex`/`lineIndex`; `blinkStatus` → `cursorVisible` (booleanos são predicados); `VOTED_FOR_SENTINEL_VALUE` → `NOT_YET_VOTED`; `result` só quando é mesmo o valor de retorno; `struct socket`/`struct sock` parecidos demais. Nome específico demais também erra: `delete(Range selection)` deveria ser `range`. `i`/`j` servem em laços que cabem na tela.
- **Dois sinais de alerta.** **Nome Vago** e **Dificuldade em Escolher o Nome**; o segundo indica uma variável sem propósito claro, talvez fazendo duas coisas ([[wiki/concepts/red-flags-de-design]]).
- **Consistência (14.4), três requisitos.** Sempre o nome comum para o propósito; nunca para outra coisa; propósito estreito o bastante para que todas as variáveis com o nome se comportem igual. Variantes ganham prefixo (`srcFileBlock`, `dstFileBlock`); `i` sempre no laço externo, `j` no aninhado.
- **Palavras extras (14.5).** Fora `fileObject`, `filePtr`, notação húngara e o nome da classe repetido no campo (`fileBlock` em `File` vira `block`). Isso esbarra na consistência da 14.4; ver a source.
- **Investimento (14.7).** Bom nome é aquele em que o primeiro palpite do leitor está certo; com prática, escolher custa quase nada ([[wiki/concepts/programacao-tatica-vs-estrategica]]).

## Números Mágicos: Naming Aplicado a Constantes

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] trata "número mágico" (e "coisas mágicas" em geral — URLs e chaves de API hard-coded) como um problema de naming, não um smell separado: `if user.age >= 16` sem contexto nenhum sofre do mesmo problema central desta página — falta de um nome que carregue significado. A diferença prática de uma constante nomeada (`LEGAL_BEER_BUYING_AGE_GERMANY = 16`) não é só legibilidade — é **manutenção mecânica**: buscar `16` no código inteiro retorna falsos positivos (`1600`, outros usos coincidentes do mesmo número), enquanto buscar o nome da constante é inequívoco. É o argumento de "precisão" já registrado acima (Ousterhout) aplicado especificamente a valores literais em vez de variáveis.

## Relacionado

[[wiki/sources/habitos-ruins-de-programador]] · [[wiki/concepts/testar-proprio-codigo]] · [[wiki/concepts/red-flags-de-design]] (Vague Name, Hard to Pick Name)

## Nomes de classe CSS (FrontPUSH)

Em [[wiki/sources/frontpush-flexbox-pratica-1-layout-youtube-estrutura-html]], [[wiki/entities/nasser|Násser]] chama de boa prática a "árvore de classes" (o filho leva o nome do pai: `nav` → `nav-item` → `nav-link`) e corrige a si mesmo por misturar português e inglês ("isso aqui não é legal"). `[external]` É a ideia do BEM (https://getbem.com/naming/).

## Identificadores em JavaScript (JavaScript Ninja)

Em [[wiki/sources/javascript-ninja-estrutura-lexica]], a regra mecânica antes do estilo: nomes começam com letra, `_` ou `$` e depois aceitam dígitos; `var π = 3.14` funciona, "mas você não deve utilizar", porque o próximo desenvolvedor pode não ter como "ditar" aquele código. Letras, dígitos, `_` e `$` deixam "o código mundialmente fácil [de] digitar" ([[wiki/concepts/identificadores-javascript]]).

## Nomes de função (JavaScript Ninja, semana 8)

Em [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]], o curso passa a exigir nome em toda função atribuída a variável, "de preferência o mesmo nome" da variável, "para ficar mais facilmente encontrada". O motivo é de ferramenta: o debugger mostra o nome da função, não o da variável. `[external]` O nome de uma *function expression* só existe dentro dela (serve para recursão); fora, vale a variável. Repetir o nome evita dois nomes para a mesma coisa.

## Nomes de função (JavaScript Ninja, semana 8, vídeo 03)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]], a função interna do `adder` é retornada anônima, dois vídeos depois de o curso adotar "sempre nomear". `[external]` A inferência do ES2015 não cobre o `return`: `add2.name` dá `''` (verificado). É exatamente o caso em que dar nome (`return function addY(y) {...}`) ajuda no stack trace.

## Nomes de função (JavaScript Ninja, semana 8, vídeo 04)

Em [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]], o callback passado direto pode ter nome "ou não, tanto faz", e a aula usa anônima "só para ficar menos coisa escrita". É a terceira exceção à regra de nomear em três vídeos. `[external]` O callback passado direto é o caso em que a falta de nome mais pesa no stack trace.

## Nomes não substituem comentários (cap. 12)

A 12.1 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) admite que bons nomes reduzem a necessidade de comentários, mas não a eliminam. A 12.6 critica a troca de comentário por nome de método longo, como `isLeastRelevantMultipleOfNextLargerPrimeFactor` em *Clean Code*: mesmo com tantas palavras, o nome é enigmático, informa menos que um comentário, e o leitor "redigita a documentação" a cada chamada. O cap. 14 trata dos nomes.

## Exemplo didático: `f(a, b)` × `calcular_total_com_frete`

[[wiki/entities/matheus-leandro-ferreira]] mostra em Python o contraste entre `def f(a, b): return a * b + 10`, chamada como `z = f(x)` (com `x = 5` e `y = 20`), e `calcular_total_com_frete(valor, quantidade)`, chamada com `valor_unitario` e `quantidade`. Ele mesmo aponta que o parâmetro deveria se chamar `valor_unitario`, porque `valor` deixa dúvida entre unitário e total. Nomes como `x`, `temp` e `a1` "não dizem nada". Também recomenda escolher CamelCase ou snake_case e manter em todo o projeto.

## Comentário com outras palavras, nome com mais informação (cap. 13)

[[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] (13.2) pede usar no comentário palavras diferentes das do nome: "Fazer o downcast de PARAMETER para TYPE" só acrescenta "para". Na 13.3, o comentário vago de `lineWidths` leva também a trocar o nome por `numLinesWithLength`, e "largura" por "comprimento" para sugerir caracteres em vez de pixels. Nome e comentário trabalham juntos: o nome melhora, o comentário diz o que o nome não comporta (o que significa ausência de entrada).

## Booleanos com is e has (JavaScript Ninja, semana 26)

Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]], `hasAttribute` retoma a regra da aula de boas práticas: funções que retornam booleano começam com `is` ou `has` ("o has é o verbo ter"), e o DOM segue o padrão (`hasAttribute`, `hasAttributes`, `hasChildNodes`). Em [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]], `nodeType` devolve números que "você não vai gravar de cabeça": guardar em variáveis com nome; `[external]` o navegador já dá `Node.ELEMENT_NODE` e afins.

## Consistência como princípio geral (cap. 17)

A 17.1 de [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] abre a lista de níveis de consistência pelos nomes e remete à 14.4. A 17.3 retoma o bug do `block` pelo outro lado: usar o mesmo nome para coisas de fato diferentes é consistência demais, não de menos. O resto do capítulo generaliza a regra dos nomes para estilo, interfaces, padrões e invariantes ([[wiki/concepts/consistencia-no-design-de-software]]). A dúvida de *camel case* × *snake case* (`firstServerName` × `first_server_name`) se resolve por "Em Roma, faça como os romanos": siga o que o arquivo já usa.

## Primeira técnica de código óbvio (cap. 18)

A 18.1 de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] põe bons nomes como a primeira das duas técnicas mais importantes para código óbvio: nome vago obriga o leitor a ler todo o código para deduzir o significado. A 18.2 dá o contraexemplo do `Pair`: `result.getKey()` e `result.getValue()` são nomes que o contêiner genérico impõe e que não dizem nada; a 18.3 resume que o leitor não sabe que `getKey()` é o termo atual ([[wiki/concepts/codigo-obvio]]).

## Nome como decisão do que importa (cap. 21)

[[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] relê a escolha de nomes como [[wiki/concepts/decidir-o-que-importa]] em miniatura: as poucas palavras que transmitem mais informação são os aspectos da variável que mais importam. Método da 21.1: listar mentalmente palavras relacionadas e escolher as que dizem mais ([[wiki/concepts/projetar-duas-vezes]]). A 21.3 põe nomes entre os lugares de destaque, onde o importante deve aparecer.

## Nomes genéricos na conclusão (cap. 22)

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] lista "nomes genéricos demais" entre os três sinais de alerta que resume do livro, ao lado do vazamento de informação e das condições de erro desnecessárias. É o quadro Nome Vago do cap. 14 ([[wiki/concepts/red-flags-de-design]]).

## O nome diz o que é, não o que faz (Yegor Bugayenko)

Em [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]], nome de objeto não é cargo: `DataFile` em vez de `FileReader`, livro em vez de "agregador de páginas". Dois testes rápidos: dá para desenhar a coisa? O nome termina em "-er"? Combina com o teste da imagem de Ousterhout (14.2) e com a crítica a `manager` e `handler` na tabela acima, mas vai mais longe: condena também parser, validador e controller. `[inferência]` Vale como alerta de classe que é só um procedimento; como proibição, briga com nomes consagrados que o leitor reconhece na hora. Contexto em [[wiki/concepts/objetos-elegantes|objetos elegantes]].

## Key Sources

- [[wiki/sources/two-hard-things-martin-fowler]] — origem (incerta) e curadoria da citação de Phil Karlton sobre naming como um dos dois problemas difíceis
- [[wiki/sources/5-principios-programador]]
- [[wiki/sources/5-principles-that-changed-me-as-a-programmer]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]] — bug do `block` no Sprite; discordância com o guia de estilo de nomes do Go
- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] — números mágicos e valores hard-coded (URLs, chaves de API) como falta de naming; busca textual ambígua vs. busca por nome de constante
- [[wiki/sources/o-que-diferencia-pleno-de-junior-decisoes-legibilidade-modelagem]] — `double d` vs `valorDescontoPedido`: em método longo, a variável alterada várias vezes longe da declaração pesa na leitura
- [[wiki/sources/frontpush-flexbox-pratica-1-layout-youtube-estrutura-html]]: "árvore de classes" (prefixo do pai) e não misturar português com inglês
- [[wiki/sources/javascript-ninja-estrutura-lexica]]: JavaScript Ninja, semana 2, vídeo 03: regras de identificador e nomes só em ASCII
- [[wiki/sources/javascript-ninja-a-importancia-de-nomear-funcoes]]: JavaScript Ninja, semana 8, vídeo 01: nomear funções, de preferência com o nome da variável
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-2]]: JavaScript Ninja, semana 8, vídeo 03: função retornada sem nome, contra a regra de dois vídeos antes
- [[wiki/sources/javascript-ninja-programacao-funcional-parte-3]]: JavaScript Ninja, semana 8, vídeo 04: callback anônimo, "tanto faz" o nome
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]] — 12.1 e 12.6: nomes reduzem, mas não substituem, comentários
- [[wiki/sources/aula-bonus-erros-de-devs-iniciantes-matheus-leandro-ferreira-galego]]: exemplo f(a,b) × calcular_total_com_frete; consistência de convenção
- [[wiki/sources/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio]] — 13.2 e 13.3: não repetir o nome no comentário; `lineWidths` → `numLinesWithLength`
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-1]]: JavaScript Ninja, semana 26, vídeo 02: nodeType: número mágico em variável
- [[wiki/sources/javascript-ninja-dom-propriedades-de-no-parte-2]]: JavaScript Ninja, semana 26, vídeo 03: prefixos is/has para booleanos
- [[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]] — texto do cap. 14: imagem, precisão, consistência, palavras extras, Go; corrige "impossível de compilar"
- [[wiki/sources/filosofia-do-design-de-software-cap-17-consistencia]] — 17.1 e 17.3: nomes como primeiro nível de consistência; mesmo nome para coisas diferentes; camel × snake case por "Em Roma"
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.1 e 18.2: nomes como técnica de código óbvio; `getKey()`/`getValue()` do `Pair`
- [[wiki/sources/filosofia-do-design-de-software-cap-21-decida-o-que-importa]] — 21.1 e 21.3: listar palavras candidatas e ficar com as que dizem mais; nomes como lugar de destaque
- [[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]] — cap. 22: nomes genéricos demais como um dos três sinais de alerta da recapitulação
- [[wiki/sources/sete-virtudes-de-um-bom-objeto-yegor-bugayenko]] — virtude 6: nome não é cargo; evitar "-er"
