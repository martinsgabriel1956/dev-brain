---
type: concept
title: "Espaço em Branco"
aliases: ["whitespace", "espaço negativo", "negative space", "respiro", "micro espaço", "macro espaço", "micro e macro espaço"]
date_created: 2026-11-13
date_updated: 2026-12-04
source_count: 15
tags: [ui, ui-design, layout, espaco-em-branco, simplicidade, hierarquia-visual, espacamento, grid-de-8-pontos]
skill: ux-ui-mentor
status: draft
---

# Espaço em Branco

Espaço vazio **entre** ou **ao redor** dos elementos, também chamado de whitespace ou espaço negativo ([[wiki/sources/espaco-em-branco-whitespace-micro-macro-grid-8-pontos]]). "É literalmente vazio, pode ser espaço preto": a cor não importa, importa não ter nada ([[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]]). Ferramenta principal de [[wiki/concepts/simplicidade-visual]] e primeiro dos [[wiki/concepts/elementos-da-interface]] estudados no módulo.

## Macro espaço: foco

Na aula de whitespace, macro é o espaço ao redor de um elemento. Ele dá foco e ênfase: numa tela toda preta com uma bolinha de destaque no centro, o olhar vai direto para a bolinha ([[wiki/sources/espaco-em-branco-whitespace-micro-macro-grid-8-pontos]]). A aula de imagens retoma a ideia para fotos: um único [[wiki/concepts/ponto-focal-em-fotografia|ponto focal]], "assim como a gente conversou lá em white space" ([[wiki/sources/imagens-e-ilustracoes-aspect-ratio-pessoas-ponto-focal-texto]]).

Na home do [[wiki/entities/google]] sobram logo, barra de busca e dois botões; o resto dos produtos está atrás de "mais do Google" e dos links no canto. A chance de errar como pesquisar é "muito pequena". O site do iPhone 12 Pro abre com só a foto, o nome e uma frase, embora a página tenha uma rolagem enorme ([[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]]).

Também cria [[wiki/concepts/hierarquia-visual]]: um elemento isolado por espaço se destaca, o mesmo efeito do [[wiki/concepts/contraste]] por cor escassa.

## Micro espaço: agrupar e separar

Micro é o espaço entre elementos. Pequeno, indica grupo; grande, indica coisas diferentes. É a [[wiki/concepts/lei-da-proximidade-gestalt]] ([[wiki/sources/espaco-em-branco-whitespace-micro-macro-grid-8-pontos]]):

- **Menu de [[wiki/concepts/wireframe]]:** links Home/Sobre/Contato próximos e equidistantes formam um grupo de mesma hierarquia; vãos grandes separam logo, links e CTA. Três elementos diferentes, "somente com o espaçamento".
- **Resultados de busca do Google:** sem bordas de card, o anúncio fica junto do título por estar mais perto; um bloco recuado à esquerda é lido como parte do bloco de cima, mesmo mais distante; o mesmo recuo do principal com distância maior marca outro grupo.
- **Título, descrição e CTA:** título e descrição conectados (4 a 8 px, porque o line-height do título já dá espaço); espaço maior (40 ou 48) até o call to action, que é outra função.

## Quanto espaço: o grid de 8

Para que os vãos não sejam arbitrários, a aula usa o [[wiki/concepts/grid-de-8-pontos]]: uma escala de múltiplos de 8 (16, 32, 40, 48...) aplicada com bom senso (18, 28, 36 também valem). Liga o espaço em branco à [[wiki/concepts/consistencia-visual]].

## Dois cortes de "macro" e "micro"

A aula define pela posição: macro = ao redor (foco), micro = entre (agrupar/separar). `[skill: ux-ui-mentor]` A skill define pela escala: **macro** entre seções e blocos grandes, **micro** entre elementos, padding interno e line-height. Espaçamento relacional: 8 a 16 px entre elementos relacionados, 24 a 32 px dentro do mesmo grupo, 48 a 64 px entre grupos diferentes. Os dois cortes concordam no efeito (pouco espaço agrupa, muito espaço separa). O vão entre logo, links e CTA do próprio exemplo da aula é "entre" e age como macro, o que favorece o corte da skill. Regra prática: na dúvida, mais espaço; design de iniciante costuma ser denso demais.

## Benefícios ainda não explicados

O slide da aula de whitespace lista também pausa no conteúdo (respiro), personalidade, hierarquia e legibilidade, deixados para a parte 2.

## Ilustração no espaço vazio

Numa tela de onboarding só com texto e botão, a ilustração complementa o espaço em branco e deixa a tela "mais dinâmica" ([[wiki/sources/imagens-e-ilustracoes-ilustracoes-mascotes-consistencia-svg]]). Não contradiz o whitespace: o vazio a preencher é o de uma "tela grandona" sem ênfase, não o respiro entre elementos. Ver [[wiki/concepts/ilustracoes-em-interfaces]].

## Margem no ícone

Em [[wiki/sources/icones-parte-2-hierarquia-tamanho-simetria-grid-constraints]]: o Material pede "um espaço, uma margenzinha, espaço em branco" dentro do frame do ícone, para ele ter um ponto focal; Násser deixa ainda mais folga que a diretriz ("eu gosto de ser clean"). Ver [[wiki/concepts/grid-de-icones]].

## Quando a linha entra

Espaço é o recurso padrão para separar. A linha aparece quando é preciso "um enfoque maior na divisão", para reforçar que são produtos ou informações diferentes ([[wiki/sources/elementos-da-interface-visao-geral-proposito-consistencia-simplicidade]]).

## Espaçamento interno (padding)

Na aula de espaçamento e linhas, o espaço dentro do elemento é o **padding** do CSS. Num card, afastar o conteúdo da borda deixa o design "mais clean"; o autor faz isso em todos os cards do site dele. A mesma aula diz que o tamanho do espaço depende do meio: conteúdo simples aceita espaços grandes, conteúdo denso pede espaços menores com linhas e cards ([[wiki/sources/espacamento-e-linhas-espaco-vs-meio-sistema-geometrico-padding]]). Ver [[wiki/concepts/densidade-de-informacao]] e [[wiki/concepts/escala-de-espacamento]].

## Espaço para a cor de destaque funcionar

Na interface preta com destaque laranja, Násser diz aplicar "um princípio de deixar o espaço em branco para poder o seu olho ter foco" ([[wiki/sources/variacao-de-cores-tons-claros-escuros-hsb-padrao-de-luminosidade]]). Ver [[wiki/concepts/regra-60-30-10]].

## Container e parágrafos no texto longo

O [[wiki/entities/new-york-times]] limita a coluna com um container, para o texto não ir "de ponta a ponta", e quebra a notícia em parágrafos, "também de pausa", em vez de "texto corridão" ([[wiki/sources/altura-de-linha-e-largura-do-texto]]). Ver [[wiki/concepts/largura-do-texto]].

## Espaço entre parágrafos

Em [[wiki/sources/alinhamento-e-espacamento-de-texto]], o vão entre parágrafos tem o tamanho do line-height, "o clássico enter"; maior que isso começa a separar o conteúdo, assim como uma linha divisória. Sem vão nenhum, o texto fica "pesado, cansativo". Ver [[wiki/concepts/espacamento-entre-paragrafos]].

## Espaço em branco em código (cap. 18)

A 18.1 de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] aplica o mesmo princípio ao código: o vazio mostra a estrutura. Três usos: a descrição de cada `@param` indentada sob o nome, para ver quantos parâmetros há e onde cada um termina; linhas em branco entre os blocos de um método, com um comentário no topo de cada bloco; espaços dentro de uma instrução (`for (int pass = 1; pass >= 0 && !empty; pass--)`). Paralelo da wiki: é a proximidade da UI agrupando e separando, agora em texto de programa ([[wiki/concepts/codigo-obvio]]).

## Espaço em branco em código (JavaScript Ninja, aula bônus)

Em [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]], [[wiki/entities/fernando-daciuk|Fernando Daciuk]] critica pular linha "pra cada comando": linha em branco diz que ali começa outra parte. Declarações de variável ficam juntas, "elas fazem parte de um todo"; uma linha separa uma função da outra. O mesmo princípio de agrupar e separar do design de interface, aplicado a código, como no cap. 18 acima.

## Key Sources

- [[wiki/sources/principios-do-design-eixo-simetria-consistencia-simplicidade]] — espaço em branco como ferramenta de simplicidade
- [[wiki/sources/espaco-em-branco-whitespace-micro-macro-grid-8-pontos]] — definição, micro e macro espaço, grid de 8 pontos
- [[wiki/sources/imagens-e-ilustracoes-aspect-ratio-pessoas-ponto-focal-texto]] — citado como referência para ter um só ponto focal na imagem
- [[wiki/sources/imagens-e-ilustracoes-ilustracoes-mascotes-consistencia-svg]] — ilustração preenche o vazio do onboarding
- [[wiki/sources/icones-parte-2-hierarquia-tamanho-simetria-grid-constraints]] — margem dentro do frame do ícone
- [[wiki/sources/elementos-da-interface-visao-geral-proposito-consistencia-simplicidade]] — linha como reforço quando o espaço não basta
- [[wiki/sources/espacamento-e-linhas-espaco-vs-meio-sistema-geometrico-padding]] — padding no card; tamanho do espaço depende do meio
- [[wiki/sources/espacamento-e-linhas-pratica-figma-grid-12-colunas-nudge-8pt]] — prática no Figma: vãos de 16, 32 e 128 medidos com Alt
- [[wiki/sources/variacao-de-cores-tons-claros-escuros-hsb-padrao-de-luminosidade]] — espaço em branco para o olho focar no destaque laranja
- [[wiki/sources/altura-de-linha-e-largura-do-texto]] — container do NYT e parágrafos como pausa
- [[wiki/sources/alinhamento-e-espacamento-de-texto]] — vão de parágrafo = line-height; espaço grande separa o texto
- [[wiki/sources/frontpush-justify-content-align-items-box-sizing]]: `space-around` deixa "um espacinho" nas pontas; `space-between` cola os itens nos cantos
- [[wiki/sources/frontpush-align-content-linhas-flex-wrap]]: `space-around`/`space-between` de novo, agora entre linhas (`align-content`)
- [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] — 18.1: espaço em branco em código (documentação de parâmetros, blocos de método, dentro da instrução)
- [[wiki/sources/javascript-ninja-objetos-garbage-collection-e-encerramento]]: JavaScript Ninja, aula bônus, vídeo 06: linha em branco separa partes do código; variáveis juntas
