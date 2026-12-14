---
type: concept
title: "DRY (Don't Repeat Yourself)"
aliases: ["dry principle", "não se repita", "duplicação de código"]
date_created: 2026-08-18
date_updated: 2026-12-14
source_count: 13
tags: [dry, code-smells, duplicacao, abstracao, under-engineering, yagni]
skill: tech-mentor-backend
status: stub
---

# DRY (Don't Repeat Yourself)

Princípio que recomenda evitar duplicação de conhecimento/lógica no código. Registrado aqui não como regra absoluta, mas com a mesma cautela já presente em [[wiki/concepts/yagni]]: repetição nem sempre é o problema — abstração prematura sobre uma repetição ainda instável costuma ser pior.

## Posição do vídeo de origem (deliberadamente contrária ao dogma)

[[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] declara explicitamente não ser fã de DRY como regra rígida: às vezes vale mais repetir um trecho de código do que abstraí-lo cedo demais. A decisão depende de **quanto** e **o quê** está sendo repetido, não da simples existência de duplicação.

Exemplo usado: chamadas a uma API espalhadas pelo código, cada uma validando status HTTP e extraindo o corpo da resposta de forma quase idêntica.

- **2 pontos de duplicação** → tolerável, não considerado problema real.
- **3 ou mais pontos** → problemático, porque o custo de manutenção passa a superar o custo de uma abstração.

O limiar numérico (2 vs. 3+) é uma heurística pessoal do autor, não uma métrica validada externamente — registrado aqui como opinião, não fato.

## Por que a duplicação incontrolada é um problema de manutenção (não de compreensão)

O código duplicado costuma continuar compreensível e testável isoladamente — o problema real é que uma mudança (ex.: endpoint alterado, novo código de status HTTP esperado) precisa ser replicada manualmente em todos os pontos duplicados, arriscando corrigir alguns e esquecer outros.

## Correção recomendada: abstrair só o que é de fato repetido

Extrair uma função auxiliar central (ex.: um helper de request HTTP que valida status e faz parsing) e reutilizá-la nos pontos que hoje duplicam a lógica — sem tentar abstrair preventivamente tudo que *poderia* se repetir no futuro. Mesmo depois de abstrair, evitar detalhes "mágicos" hard-coded (ex.: URL de API direto no código) — preferir variável de ambiente ou, no mínimo, uma constante nomeada (ver [[wiki/concepts/naming]]).

## Monolito Facilita DRY por Chamada de Função Direta

[[wiki/sources/arquitetura-monolitica-vantagens-desvantagens]] ilustra o caso mais simples de eliminar duplicação: numa aplicação [[wiki/concepts/monolito|monolítica]], uma classe única (ex.: "produtos") é compartilhada por chamada de função direta entre os módulos de estoque, vendas e relatórios — atualizar a classe num só lugar propaga a mudança automaticamente para todos. A fonte contrasta isso com microsserviços, onde reduzir duplicação equivalente exige mecanismos adicionais (contrato de API, client library versionada) em vez de reuso direto de código no mesmo processo.

## Relacionado

[[wiki/concepts/code-smells]] · [[wiki/concepts/yagni]] · [[wiki/concepts/naming]] · [[wiki/concepts/refatoracao]]

## DRY no CSS: classes

Em [[wiki/sources/classes-e-ids-no-css]], a classe é o DRY do CSS: um estilo escrito uma vez vale para todo elemento que a recebe, e a mudança se propaga ("ele aplicou justamente para todos"). O CSS externo leva a mesma ideia ao nível do arquivo ("menos retrabalho").

## Na NLW #1, dia 2 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] copia o bloco do fetch de estados para o de cidades e admite: "isso aqui é grotesco"; "conforme você for crescendo na programação, você vai aprender a não fazer essa cópia", com "uma funcionalidade que vai reaproveitar esse código". Também avisa que Ctrl+C/Ctrl+V "às vezes dá bastante bug".

## Na NLW #1, dia 4 (Mayk Brito)

Em [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]], [[wiki/entities/mayk-brito|Mayk Brito]] usa `include` e `extends`/`block` do [[wiki/entities/nunjucks]] para não repetir o cabeçalho, o `head` e o `body` em cada página: "E se fossem cem? E se fossem mil páginas?" Ver [[wiki/concepts/template-engine]].

## Mixins como DRY no CSS (FrontPUSH, Sass)

Em [[wiki/sources/frontpush-mixin-e-content-sass]]: "um trecho de código que eu posso personalizar ou então pré-definir para poder utilizar em vários outros projetos", com "aproveitamento de código" no slide. O próprio exemplo repete dois mixins quase iguais (`responsive-tablet`/`-mobile`), que um parâmetro resolveria ([[wiki/concepts/mixin-sass]]).

## No JavaScript Ninja, aula 04 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-funcoes]], a motivação de função é reuso: "você não vai precisar ficar digitando milhões de códigos aleatórios, você vai poder reutilizar o código que você tem através de uma função". É o DRY no nível mais básico, sem a discussão desta página sobre quando não abstrair.

## Ousterhout, cap. 9: quando extrair compensa

[[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] (9.3) dá o critério que esta página pedia. Extrair o trecho repetido vale quando ele é longo e o método novo tem assinatura simples; com uma ou duas linhas o ganho é pequeno, e se o trecho mexe em muitas variáveis locais a assinatura fica complexa e "reduziria o seu valor". A alternativa é fazer o trecho rodar num lugar só (no exemplo, um `goto` para uma limpeza única no fim do método). O quadro **Repetição** diz que código repetido é sinal de abstração errada ([[wiki/concepts/red-flags-de-design]]). O contrapeso está no mesmo capítulo: a classe de *logging* da 9.6 eliminou repetição com métodos rasos e piorou o código ([[wiki/concepts/juntar-ou-separar]]).

## No JavaScript Ninja, semana 25, vídeo 02 (Fernando Daciuk)

Em [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]], três `document.querySelector(...).addEventListener(..., false)` viram `on(element, event, callback)`: "tem um código muito grande que você tem que repetir a todo momento [...] extrair para uma função".

## DRY na documentação (Ousterhout, cap. 16)

A 16.4 de [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] aplica a ideia aos comentários: documente cada decisão de design exatamente uma vez, no lugar mais óbvio, e ponha referências curtas nos outros pontos. Não repita num módulo o que está documentado em outro (nada de comentário antes de uma chamada explicando o método chamado) nem o que está documentado fora do programa (a especificação HTTP, o manual do usuário): referencie. O motivo é de manutenção: cópia desatualizada não avisa ninguém.

## DRY no lugar errado: duplicação acidental (Martin, cap. 7)

Em [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]], os desenvolvedores extraem `regularHours` "com cuidado para não duplicar o código", e com isso acoplam o cálculo do CFO ao relatório do COO. Código igual que atende a atores diferentes não é conhecimento duplicado ([[wiki/concepts/duplicacao-acidental]]).

## DRY na escrita em linguagem natural (Pragmatic Programmer, Tópico 7)

A Dica 11 pede tratar o português ("ou qual seja a sua língua nativa") como mais uma linguagem de programação e aplicar DRY à escrita. A Dica 13 aplica DRY aos comentários: comentar o *como* repete o que o código já diz [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]]. O próprio DRY é tratado no capítulo seguinte do livro, ainda não ingerido em primeira mão.

## Key Sources

- [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]]
- [[wiki/sources/arquitetura-monolitica-vantagens-desvantagens]] — exemplo de reuso via classe compartilhada num monolito, contrastado com a dificuldade equivalente em microsserviços
- [[wiki/sources/classes-e-ids-no-css]] — classe CSS como estilo escrito uma vez
- [[wiki/sources/nlw-1-dia-2-media-queries-formulario-javascript-ecoleta]]: copiar o fetch é grotesco; extrair função
- [[wiki/sources/nlw-1-dia-4-back-end-node-express-nunjucks-ecoleta]]: partials e layout no Nunjucks
- [[wiki/sources/frontpush-mixin-e-content-sass]]: mixins do Sass como reaproveitamento
- [[wiki/sources/javascript-ninja-funcoes]]: JavaScript Ninja, aula 04: função como reuso de código
- [[wiki/sources/filosofia-do-design-de-software-cap-09-melhor-juntos-ou-melhor-separados]] — 9.3: extrair só quando o trecho é longo e a assinatura sai simples; quadro Repetição
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-1-os-4-sintomas-de-um-sistema-podre]] — imobilidade: não dá para reusar o que não dá para extrair; exemplo da validação de e-mail
- [[wiki/sources/javascript-ninja-eventos-captura-e-bubbling]]: JavaScript Ninja, semana 25, vídeo 02: a função on abstrai o addEventListener repetido
- [[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] — 16.4: cada decisão de design documentada uma vez; referências em vez de cópias
- [[wiki/sources/arquitetura-limpa-otavio-lemos-aula-12-single-responsibility-principle]]: aula 12: regularHours como DRY aplicado a duplicação acidental
- [[wiki/sources/programador-pragmatico-cap-01-uma-filosofia-pragmatica]] — DRY aplicado à escrita e aos comentários (Dicas 11 e 13)
