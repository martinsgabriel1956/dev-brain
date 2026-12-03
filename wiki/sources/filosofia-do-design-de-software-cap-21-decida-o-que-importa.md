---
type: source
title: "A Filosofia do Design de Software — Cap. 21: Decida o que Importa"
aliases: ["philosophy of software design cap 21", "ousterhout capítulo 21", "decide what matters", "decida o que importa", "minimize o que importa", "bom gosto ousterhout", "pontos de alavancagem"]
date_created: 2026-12-03
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-21-decida-o-que-importa.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-03
source_count: 0
tags: [design, ousterhout, traducao, decidir-o-que-importa, alavancagem, invariante, valores-padrao, ocultamento-de-informacao, carga-cognitiva, unknown-unknowns, modulo-raso, bom-gosto, escrita-tecnica, tech-mentor-leadership]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 21 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. Tese: um dos elementos mais importantes do bom design é **separar o que importa do que não importa**, estruturar o sistema em torno do que importa e esconder o resto ([[wiki/concepts/decidir-o-que-importa]]). Boa parte do livro já era isso: interface × implementação, nomes, o caminho crítico do cap. 20. **21.1:** às vezes o que importa vem de fora (desempenho), mas quase sempre é o desenvolvedor quem decide; procure [[wiki/concepts/alavancagem-no-design|pontos de alavancagem]] (a interface de texto genérica da 6.2, uma invariante); ter várias opções ajuda (nomes, [[wiki/concepts/projetar-duas-vezes|projetar duas vezes]]); sem clareza, assuma uma hipótese, construa e aprenda com o resultado. **21.2:** faça o mínimo de coisas importar (poucos parâmetros, [[wiki/concepts/sensible-defaults-paved-road|valores padrão]] do caso comum) e, para o que importa, o mínimo de lugares onde importa (ocultar no módulo, tratar a exceção embaixo, calcular a configuração sozinho). **21.3:** ênfase por destaque, repetição e centralidade (a interface de *drivers* do sistema operacional); a recíproca vale; o que não importa deve ser escondido. **21.4:** dois erros: tratar coisas demais como importantes (argumentos irrelevantes, a E/S do Java, classes rasas) e não reconhecer o que importa (informação escondida, funcionalidade recriada, *unknown unknowns*). **21.5:** o mesmo vale para escrita técnica e para a vida; "bom gosto" é discernir o que importa ([[wiki/concepts/taste-dev]]).

## Key Claims

**Claim:** Separar o que importa do que não importa é um dos elementos mais importantes do bom design. Estruture o sistema em torno do que importa; minimize o impacto do que importa pouco. O que importa deve ser enfatizado e ficar óbvio; o que não importa, escondido o máximo possível.
**Evidence:** Introdução do capítulo, primeiro parágrafo. Ver [[wiki/concepts/decidir-o-que-importa]].
**Confidence:** alta.

**Claim:** Muitas ideias dos capítulos anteriores são essa separação. A interface de um módulo reflete o que importa para quem o usa e a implementação esconde o resto; o nome de uma variável usa as poucas palavras que carregam mais informação; se o desempenho importa, o módulo se estrutura em torno dele, como no caminho crítico da 20.4, com o mínimo de chamadas e verificações de casos especiais, e ainda limpo.
**Evidence:** Introdução, segundo parágrafo. Ver [[wiki/concepts/modulo-profundo]], [[wiki/concepts/ocultamento-de-informacao]], [[wiki/concepts/naming]] e [[wiki/concepts/projetar-em-torno-do-caminho-critico]].
**Confidence:** alta; é a leitura retrospectiva que o próprio autor faz do livro.

**Claim:** Às vezes o que importa é imposto de fora (o desempenho da 20.4). Na maioria das vezes cabe ao desenvolvedor decidir, e mesmo com restrição externa é ele quem descobre o que é mais relevante para atendê-la.
**Evidence:** 21.1, primeiro parágrafo.
**Confidence:** alta.

**Claim:** Para decidir o que importa, busque pontos de alavancagem: situações em que resolver um problema resolve vários, ou em que entender uma informação explica muitas outras. Exemplo: na 6.2, a interface genérica de inserir e excluir intervalos de texto resolvia vários problemas, e o `backspace` resolvia um; para a classe de texto, não importava se a chamada vinha da tecla, só que um trecho tinha de sair. Uma invariante também é ponto de alavancagem: conhecida, permite prever o comportamento da variável ou estrutura em muitas situações.
**Evidence:** 21.1, segundo parágrafo. Ver [[wiki/concepts/alavancagem-no-design]] (nova), [[wiki/concepts/modulo-de-proposito-geral]] e [[wiki/concepts/precondicao-poscondicao-invariante]]. É a mesma alavancagem que o cap. 17 chama de cognitiva ([[wiki/concepts/consistencia-no-design-de-software]]) e que o cap. 19 atribui à herança de interface.
**Confidence:** alta.

**Claim:** É mais fácil achar o que importa tendo várias opções. Para nomear uma variável, liste mentalmente palavras relacionadas e escolha as poucas que transmitem mais informação. É um exemplo de "projetar duas vezes".
**Evidence:** 21.1, terceiro parágrafo. Ver [[wiki/concepts/naming]] e [[wiki/concepts/projetar-duas-vezes]].
**Confidence:** alta.

**Claim:** Quando não é evidente o que importa, sobretudo para iniciantes, formule uma hipótese ("acredito que o mais importante seja isso"), tome-a como premissa, construa o sistema e observe. Se acertou, reflita sobre por que e que pistas havia; se errou, analise por que e que indícios poderiam ter evitado a escolha. De um jeito ou de outro, aprende-se, e as decisões melhoram com o tempo.
**Evidence:** 21.1, último parágrafo. Ver [[wiki/concepts/hipotese-e-validacao]]. **Correção à wiki:** [[wiki/concepts/decidir-o-que-importa]] ligava esse conselho a "projetar duas vezes"; no texto, projetar duas vezes está no parágrafo das várias opções (nomes), e a hipótese é um método à parte, de aprender pela experiência.
**Confidence:** alta quanto ao conselho; sem dado sobre a eficácia.

**Claim:** Faça o mínimo de coisas importar: sistemas ficam mais simples. Minimize os parâmetros necessários para construir um objeto, ou dê valores padrão que reflitam os casos de uso mais comuns.
**Evidence:** 21.2, primeiras frases. Ver [[wiki/concepts/sensible-defaults-paved-road]]. Retoma o cap. 4 (o caso comum deve ser simples) e o cap. 8.
**Confidence:** alta.

**Claim:** Para o que de fato importa, minimize os lugares onde importa. Informação oculta num módulo não importa fora dele. Uma exceção tratada inteiramente num nível baixo não importa para o resto. Um parâmetro de configuração calculado automaticamente pelo comportamento do sistema, em vez de escolhido por um administrador, deixa de importar para os administradores.
**Evidence:** 21.2, resto do parágrafo. Cada exemplo é um capítulo anterior: [[wiki/concepts/ocultamento-de-informacao]] (cap. 5), [[wiki/concepts/definir-erros-para-fora-da-existencia]] (cap. 10, mascarar exceções), [[wiki/concepts/parametro-de-configuracao]] e [[wiki/concepts/puxar-complexidade-para-baixo]] (cap. 8).
**Confidence:** alta.

**Claim:** Depois de identificar o que importa, enfatize-o no design de três formas. **Destaque:** o importante fica onde é mais provável ser visto (documentação de interface, nomes, parâmetros de métodos muito usados). **Repetição:** ideias-chave aparecem várias vezes. **Centralidade:** o mais importante fica no núcleo e determina a estrutura em volta, como a interface de *drivers* de dispositivo de um sistema operacional, da qual centenas ou milhares de *drivers* dependem.
**Evidence:** 21.3, primeiro parágrafo. Ver [[wiki/concepts/kernel]]. A repetição está em Contradições.
**Confidence:** alta.

**Claim:** A recíproca também vale: se uma ideia tem mais chance de ser vista, aparece várias vezes ou afeta muito a estrutura do sistema, ela importa. E o que não importa deve ser minimizado: escondido, encontrado raramente, sem efeito na estrutura.
**Evidence:** 21.3, segundo e terceiro parágrafos. A recíproca está em Contradições.
**Confidence:** alta quanto à regra de esconder; média quanto à recíproca como teste.

**Claim:** O primeiro erro é tratar coisas demais como importantes: o irrelevante polui o design, acrescenta complexidade e aumenta a carga cognitiva. Exemplos: métodos com argumentos irrelevantes para a maioria de quem chama; a E/S do Java (p. 26 do livro, no cap. 4), que obrigava a saber a diferença entre E/S com e sem buffer, quando quase todo mundo quer buffer e não quer pedi-lo. Classes rasas costumam vir daí.
**Evidence:** 21.4, primeiro parágrafo; a N.T. define carga cognitiva e classes rasas. Ver [[wiki/concepts/carga-cognitiva]], [[wiki/concepts/modulo-profundo]] e [[wiki/concepts/sensible-defaults-paved-road]]. `[external]` O próprio Java corrigiu o padrão depois: `Files.newBufferedReader` (Java 7) e `Files.readString` (Java 11) já entregam leitura com buffer numa chamada; em Python, `open()` bufferiza por padrão (de memória, sem fetch).
**Confidence:** alta.

**Claim:** O segundo erro é não reconhecer que algo importa: informação importante fica escondida ou funcionalidade essencial falta, e os desenvolvedores precisam recriá-la sempre. Prejudica a produtividade e gera incógnitas desconhecidas (*unknown unknowns*).
**Evidence:** 21.4, segundo parágrafo; a N.T. define o termo. Ver [[wiki/concepts/sintomas-de-complexidade-ousterhout]] (cap. 2: o pior dos três sintomas). É o limite da 10.9 ([[wiki/concepts/definir-erros-para-fora-da-existencia]]): o módulo de rede que descartava todos os erros.
**Confidence:** alta.

**Claim:** Focar no que importa vale fora do software. Na redação técnica, o documento fica fácil de ler quando identifica alguns conceitos-chave logo no início e estrutura o resto em torno deles, relacionando os detalhes de volta a esses conceitos. Na vida, identifique as poucas coisas que têm mais valor para você e dedique a elas o máximo de energia.
**Evidence:** 21.5, primeiro e segundo parágrafos. Ver [[wiki/concepts/padrao-de-secoes-de-documentacao-tecnica]].
**Confidence:** alta como recomendação; opinião do autor.

**Claim:** "Bom gosto" é a capacidade de discernir o importante do que não é, e é parte essencial de se tornar um bom designer de software.
**Evidence:** 21.5, último parágrafo. Ver [[wiki/concepts/taste-dev]]: a wiki tinha *taste* como julgamento de produto e qualidade com autonomia (fontes de carreira); Ousterhout dá uma definição mais estreita e operacional, aplicada a design. `[external]` Paul Graham, *Taste for Makers* (2002), defende o mesmo ponto: gosto é ensinável e não é relativo (de memória, sem fetch).
**Confidence:** alta como definição do autor.

## Contradições e nuances com a wiki

- **Correções em [[wiki/concepts/decidir-o-que-importa]].** (1) A página não cobria a 21.2 (minimize o que importa), que é o lado prático do capítulo: poucos parâmetros, padrões, poucos lugares. (2) Ligava a hipótese a "projetar duas vezes"; no texto, projetar duas vezes é o parágrafo das várias opções. (3) Chamava o cap. 21 de "fechamento"; depois dele ainda vem a conclusão (cap. 22). (4) Grafias "emphasizar" e "prominência" (o raw usa "destaque"). Corrigido lá.
- **Repetição × DRY.** A 21.3 pede que ideias-chave apareçam várias vezes; [[wiki/concepts/dry]] e o cap. 13 (não repita o código no comentário) pedem não duplicar. Não conflitam: Ousterhout repete a *ideia* (o mesmo conceito reaparece em nomes, interfaces e documentação), não o *código* ou o conhecimento. Leitura da wiki; o livro não trata a tensão.
- **A recíproca como teste.** "Se aparece muito ou afeta a estrutura, importa" é heurística, não prova: um detalhe vazado por toda parte (o vazamento do cap. 5) também aparece em muitos lugares e afeta a estrutura, sem por isso importar. A recíproca serve para reconhecer o que o design *trata* como importante; se deveria tratar é outra pergunta. Leitura da wiki.
- **Os dois erros puxam em direções opostas.** Esconder demais leva ao erro 2; expor demais, ao erro 1. O capítulo não dá critério além do "bom gosto" e da hipótese testada. O cap. 10.9 dá um: esconda só o que quem está de fora não precisa saber para agir.
- **Configuração automática × Twelve-Factor.** `[skill: tech-mentor-backend]` `references/architecture-evolutionary.md` (fator 3) manda pôr em variáveis de ambiente tudo o que varia entre ambientes. São perguntas diferentes: o Twelve-Factor diz *onde* fica a configuração que existe; Ousterhout pergunta se ela *precisa* existir. Endereço do banco precisa; tamanho de *buffer* ou de *pool* que o sistema pode ajustar sozinho não.
- **Estratégia.** `[skill: tech-mentor-backend]` O Wardley Map da mesma referência é "decidir o que importa" no nível do negócio: investir sob medida onde há diferencial, comprar o que já é *commodity*. O livro fica no nível do código; o paralelo é da wiki.
- **Resumo do livro completo confere.** O claim do cap. 21 em [[wiki/sources/filosofia-do-design-de-software-livro-completo]] bate com o texto (E/S do Java, escrita técnica, bom gosto). Omite a 21.2, a hipótese, a recíproca da 21.3 e o segundo erro.
- **Sem dados.** O capítulo é inteiro de princípio; nenhum número ou caso medido.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-20-projetando-para-desempenho]]
- [[wiki/concepts/decidir-o-que-importa]]
- [[wiki/concepts/alavancagem-no-design]] (nova)
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/carga-cognitiva]]
- [[wiki/concepts/sintomas-de-complexidade-ousterhout]]
- [[wiki/concepts/ocultamento-de-informacao]]
- [[wiki/concepts/projetar-duas-vezes]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/precondicao-poscondicao-invariante]]
- [[wiki/concepts/modulo-de-proposito-geral]]
- [[wiki/concepts/parametro-de-configuracao]]
- [[wiki/concepts/sensible-defaults-paved-road]]
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]
- [[wiki/concepts/taste-dev]]
- [[wiki/concepts/hipotese-e-validacao]]
- [[wiki/concepts/projetar-em-torno-do-caminho-critico]]

## Open Questions

- Como saber cedo que a hipótese sobre o que importa estava errada, antes de o sistema inteiro ter sido construído em torno dela? O livro manda construir e observar, sem dizer quando revisar.
- Valor padrão esconde uma decisão. Quando o padrão está errado para o caso de quem chama, ele vira *unknown unknown* (erro 2). Como documentar o padrão sem trazê-lo de volta para a interface (erro 1)?
- "Bom gosto" é ensinável? A 21.1 sugere que sim (hipótese, reflexão, pistas para o futuro), mas o livro não diz como acelerar esse ciclo além da experiência.

## Raw Quotes

> "Coisas que importam devem ser enfatizadas e tornadas mais óbvias; coisas que não importam devem ser ocultadas o máximo possível."

> "Tente fazer com que o mínimo de coisas importe: isso resultará em sistemas mais simples."

> "A expressão 'bom gosto' descreve a capacidade de discernir o que é importante daquilo que não é."

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-22-conclusao]]: a conclusão. Não volta a "decidir o que importa" pelo nome, mas o terceiro parágrafo dá ao bom gosto da 21.5 um lado estético: "um design limpo, simples e óbvio é algo belo" ([[wiki/concepts/taste-dev]]).
