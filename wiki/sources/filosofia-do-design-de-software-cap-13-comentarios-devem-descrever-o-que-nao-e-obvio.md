---
type: source
title: "A Filosofia do Design de Software — Cap. 13: Comentários Devem Descrever Coisas que Não São Óbvias no Código"
aliases: ["philosophy of software design cap 13", "ousterhout capítulo 13", "comments should describe things that aren't obvious from the code", "comentários não óbvios", "como escrever bons comentários"]
date_created: 2026-12-02
date_updated: 2026-12-03
source_file: /home/gabriel-martins/Documentos/dev-brain/raw/filosofia-do-design-de-software-cap-13-comentarios-devem-descrever-o-que-nao-e-obvio.md
source_url: ""
author: "John Ousterhout (tradução do usuário)"
date_published: "2018 (1ª ed.), 2021 (2ª ed.)"
date_ingested: 2026-12-02
source_count: 0
tags: [design, ousterhout, traducao, comentarios, documentacao, abstracao, interface, red-flag]
skill: tech-mentor-backend
status: stable
---

## TL;DR

Tradução do usuário do capítulo 13 de *A Philosophy of Software Design*, de [[wiki/entities/john-ousterhout]]. O cap. 12 ([[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]) defendeu que se comente; este diz como. A regra única: comentários descrevem o que não é óbvio no código. Daí saem as técnicas. Escolher convenções e as quatro categorias de comentário (13.1). Não repetir o código nem as palavras do nome (13.2, sinal de alerta **Comentário Repete o Código**). Escrever num nível de detalhe diferente do código: mais baixo para dar precisão a declarações (unidades, limites, nulo, invariantes; 13.3) ou mais alto para dar intuição (o propósito de um bloco; 13.4). Separar interface de implementação, com o exemplo do `IndexLookup` (13.5, sinal **Documentação de Implementação Contamina a Interface**). Comentários de implementação dizem o quê e por quê, não como (13.6). Decisões que cruzam módulos vão num lugar central, como o `enum Status` ou um arquivo `designNotes` (13.7, ver [[wiki/concepts/documentacao-intermodular]]). E "óbvio" é julgado por quem lê pela primeira vez (13.8).

## Key Claims

**Claim:** Comentários existem porque o código não captura tudo o que estava na cabeça do desenvolvedor. O princípio orientador: devem descrever coisas que não são óbvias no código. Exemplos: se os índices de um intervalo são inclusivos ou exclusivos, por que um trecho é necessário, regras como "sempre chame a antes de b".
**Evidence:** Introdução, primeiro parágrafo. A regra de ordem entre chamadas é a mesma parte informal de interface do cap. 4 ([[wiki/concepts/interface-formal-e-informal]]).
**Confidence:** alta.

**Claim:** As abstrações são um dos motivos mais importantes para comentar. O código é detalhado demais para mostrar a abstração; o comentário dá a visão simples ("após este método ser chamado, o tráfego de rede será limitado a `maxBandwidth` bytes por segundo"). Mesmo que desse para deduzir lendo o código, o usuário de um módulo deve entender a abstração só pelas declarações externas, e a única forma é complementá-las com comentários.
**Evidence:** Introdução, segundo parágrafo; repetido na 13.5 ("A única maneira de descrever uma abstração é por meio de comentários"). Ver [[wiki/concepts/abstracao]].
**Confidence:** alta.

**Claim:** O primeiro passo é escolher convenções: o que comentar e em que formato. Se há ferramenta de documentação para a linguagem (Javadoc, Doxygen, godoc), siga-a; se não há, copie as de uma linguagem ou projeto parecido. Convenções dão consistência e garantem que os comentários sejam escritos.
**Evidence:** 13.1, primeiro e segundo parágrafos. Ver [[wiki/concepts/javadoc-api-reference]].
**Confidence:** alta.

**Claim:** Há quatro categorias de comentário: interface (antes da declaração de classe, estrutura, função ou método), membro de estrutura de dados (ao lado de cada campo), implementação (dentro do método) e entre módulos (dependências que cruzam fronteiras). As duas primeiras são as mais importantes: toda classe, toda variável de classe e todo método devem ter comentário. A exceção (alguns *getters* e *setters*) é rara, e "é mais fácil comentar tudo do que gastar energia se preocupando se um comentário é necessário". Comentários de implementação costumam ser desnecessários; os entre módulos são os mais raros e os mais difíceis.
**Evidence:** 13.1, lista e último parágrafo. A regra de comentar tudo é opinião do autor, sem dado.
**Confidence:** alta.

**Claim:** O defeito mais comum é o comentário que repete o código: tudo nele se deduz da linha ao lado. Teste: alguém que nunca viu o código conseguiria escrever o comentário só olhando para o código ao lado? Se sim, ele não ajuda. Comentários assim são o motivo pelo qual algumas pessoas acham comentários inúteis.
**Evidence:** 13.2, exemplos em Python (um comentário por linha) e Java (barras de rolagem, posição do cursor). O teste já estava resumido em [[wiki/concepts/comentarios-como-ferramenta-de-design]]. Sinal de alerta **Comentário Repete o Código** ([[wiki/concepts/red-flags-de-design]]).
**Confidence:** alta.

**Claim:** Outro erro comum é usar no comentário as palavras do nome da entidade ("Fazer o downcast de PARAMETER para TYPE": a única palavra nova é "para"). A primeira regra prática é usar palavras diferentes das do nome. O comentário bom para `textHorizontalPadding` diz a unidade (pixels), que vale para os dois lados e explica o termo *padding*.
**Evidence:** 13.2, segunda metade. Ver [[wiki/concepts/naming]].
**Confidence:** alta.

**Claim:** Comentários melhoram o código ao ficar num nível de detalhe diferente. Abaixo do código, dão **precisão**, ao esclarecer o significado exato. Acima, dão **intuição**, com a lógica por trás ou uma forma simples de pensar. Comentário no mesmo nível do código tende a repeti-lo.
**Evidence:** 13.3, primeiro parágrafo; a 13.4 desenvolve o outro lado.
**Confidence:** alta.

**Claim:** Precisão importa mais em declarações de variáveis (de instância, argumentos, retorno), porque nome e tipo dizem pouco. As perguntas: qual a unidade? Os limites são inclusivos ou exclusivos? O que significa nulo, se permitido? Quem libera ou fecha o recurso? Que invariantes valem ("esta lista sempre contém pelo menos uma entrada")? "O código" aqui é a declaração ao lado, não a aplicação inteira.
**Evidence:** 13.3, lista e parágrafo seguinte. Ver [[wiki/concepts/precondicao-poscondicao-invariante]].
**Confidence:** alta.

**Claim:** O problema mais comum em comentários de variáveis é a vagueza. "Offset atual no resp Buffer" não diz o que é "atual"; o revisado diz "posição do primeiro objeto que ainda não foi retornado para o cliente". O `TreeMap lineWidths` vira `numLinesWithLength`, com o comentário dizendo o que são chave e valor, que a unidade é caractere (por isso "comprimento" em vez de "largura") e o que significa a ausência de uma entrada.
**Evidence:** 13.3, exemplos em C e Java.
**Confidence:** alta.

**Claim:** Ao documentar uma variável, pense em substantivos, não em verbos: o que ela representa, não como é manipulada. O comentário de `receivedValidHeartbeat` que lista quem a põe em TRUE e em FALSE fica mais curto e útil como "True significa que um heartbeat foi recebido desde a última vez que o temporizador de eleição foi resetado"; as atribuições se deduzem disso.
**Evidence:** 13.3, fim. A mesma regra reaparece na 13.6 para variáveis locais.
**Confidence:** alta.

**Claim:** Comentários de alto nível omitem detalhes e dão a intenção geral e a estrutura do código. O comentário original do laço de `readRpc` repete os testes e não diz o propósito; o melhor ("Tenta anexar o hash da chave atual a um RPC existente para o servidor desejado que ainda não foi enviado") permite deduzir quase todos os testes do laço e julgar se o código está certo.
**Evidence:** 13.4, primeiro exemplo em C++. Só o teste de `maxPos` fica sem explicação, como o próprio autor admite.
**Confidence:** alta.

**Claim:** Comentários de alto nível são mais difíceis de escrever, porque pedem pensar no código de outro jeito: o que ele tenta fazer, qual a coisa mais simples que explica tudo nele, qual a mais importante. É a mesma habilidade da abstração: largar os detalhes e achar uma estrutura conceitual simples.
**Evidence:** 13.4, terceiro e quarto parágrafos.
**Confidence:** alta quanto ao texto; "engenheiros tendem a ser orientados a detalhes" é impressão do autor.

**Claim:** Comentários do tipo "como chegamos até aqui" ajudam muito: dizem por que um trecho executa. Num método, vale descrever em que condições ele costuma ser chamado, sobretudo se for raro.
**Evidence:** 13.4, segundo exemplo (hashes não processados reatribuídos a novos RPCs).
**Confidence:** alta.

**Claim:** Comentários de interface e de implementação devem ficar separados. Os de interface definem a abstração; os de implementação dizem como ela é cumprida. "Se os comentários de interface também tiverem que descrever a implementação, então a classe ou método é superficial."
**Evidence:** 13.5, segundo parágrafo. Liga a escrita do comentário à profundidade ([[wiki/concepts/modulo-profundo]]) e antecipa o cap. 15.
**Confidence:** alta.

**Claim:** O comentário de interface de uma classe descreve a abstração em alto nível, o que cada instância representa e as limitações (no exemplo `Http`, ser de *thread* única). O de um método traz: uma ou duas frases sobre o comportamento visto por quem chama; cada argumento e o retorno, com restrições e dependências entre eles; efeitos colaterais; exceções; pré-condições (que é bom minimizar).
**Evidence:** 13.5, lista. Efeito colateral é definido como consequência que afeta o comportamento futuro do sistema sem fazer parte do resultado, como gravar numa estrutura interna ou no sistema de arquivos ([[wiki/concepts/efeito-colateral]]). Ver [[wiki/concepts/interface-formal-e-informal]].
**Confidence:** alta.

**Claim:** O comentário de `Buffer::copy` (sintaxe Doxygen) dá tudo o que é preciso para chamar o método, incluindo os casos especiais (retorna menos que `length` se o intervalo passar do fim; 0 se não houver sobreposição), e nada sobre como ele varre as estruturas internas. O método segue o cap. 10 e elimina os erros de especificação do intervalo.
**Evidence:** 13.5, exemplo em C++. Ver [[wiki/concepts/definir-erros-para-fora-da-existencia]].
**Confidence:** alta.

**Claim:** O comentário original da classe `IndexLookup` falhava de dois jeitos: falava de implementação (nomes dos RPCs, parâmetros de configuração privados) e dizia o óbvio (incluir `IndexLookup.h`, "fornecendo todas as informações necessárias"). O revisado diz o que a classe faz e o que cada instância representa, e mostra como os métodos trabalham juntos. Não menciona que `getNext` retorna `NULL` (isso fica no comentário do método) nem falhas de servidor, que o sistema esconde.
**Evidence:** 13.5, exemplo do `IndexLookup`. Sinal de alerta **Documentação de Implementação Contamina a Interface**. Confere com o resumo de [[wiki/sources/filosofia-do-design-de-software-livro-completo]].
**Confidence:** alta.

**Claim:** O comentário de `isReady` é o erro mais comum em comentários de interface: falava do módulo DCFT e da abordagem por regras (implementação), tinha uma primeira frase enigmática (`RESULT_READY`) e omitia o essencial. O revisado diz o que "pronto" significa (a próxima chamada de `getNext` não bloqueia) e que o método precisa ser chamado para a leitura progredir. A parte útil sobre implementação deve ir para dentro do método.
**Evidence:** 13.5, último exemplo.
**Confidence:** alta.

**Claim:** Das cinco perguntas sobre `IndexLookup`, só a função de comparação (inteiro, ponto flutuante ou *string*) é informação obrigatória para o usuário. O formato das mensagens e a estrutura dos índices nos servidores, não. O paralelismo das requisições, "possivelmente", se afetar desempenho. O tratamento de falhas, não, porque o RAMCloud se recupera sozinho; se as falhas aparecessem para a aplicação, a interface diria como se manifestam, mas não como a recuperação funciona.
**Evidence:** 13.9, respostas às perguntas da 13.5. Ver [[wiki/concepts/ocultamento-de-informacao]].
**Confidence:** alta.

**Claim:** Comentários de implementação servem para dizer **o que** o código faz, não **como**: sabendo o que, o como fica fácil. Métodos curtos não precisam deles. Métodos longos ganham um comentário antes de cada bloco principal ("Fase 1: varre as RPCs ativas...") e laços longos, um que descreva cada iteração.
**Evidence:** 13.6, primeiro e segundo parágrafos. O título da seção ("o que e por que, não como") coincide com [[wiki/concepts/comentarios-o-que-nao-o-como]]; ver Contradições.
**Confidence:** alta.

**Claim:** Comentários de implementação também explicam o **porquê** do que não é óbvio, como um código acrescentado para corrigir um bug. Se há um relatório bom no rastreador, o comentário pode só citá-lo ("Corrige RAM-436...") em vez de repetir os detalhes. Variáveis locais só pedem comentário quando usadas ao longo de um trecho grande.
**Evidence:** 13.6, terceiro e quarto parágrafos. A referência ao rastreador é um caso de evitar duplicação, tema do cap. 16.
**Confidence:** alta.

**Claim:** Decisões de design que afetam vários módulos são complexas, sutis e causam muitos bugs, então precisam de boa documentação. A dificuldade é o lugar. Quando há um ponto central óbvio, use-o: no RAMCloud, o fim do `enum Status` lista os sete outros lugares a mudar ao criar um status. Quando não há, o autor tem testado um arquivo `designNotes` com uma seção por tema, citado no código por comentários curtos ("Veja 'Zombies' no designNotes"). Desvantagem: a documentação fica longe do código e é mais difícil mantê-la atualizada.
**Evidence:** 13.7. Ver [[wiki/concepts/documentacao-intermodular]]. "Tenho experimentado" é experiência em curso, não resultado.
**Confidence:** alta quanto ao texto; a eficácia do `designNotes` é relato do autor.

**Claim:** "Óbvio" é julgado por quem lê o código pela primeira vez, não por quem escreveu. Se um revisor diz que algo não está óbvio, não discuta: entenda o que confundiu e melhore o comentário ou o código.
**Evidence:** 13.8, segundo parágrafo. Mesma regra do cap. 2.1 para complexidade ([[wiki/concepts/code-review]]).
**Confidence:** alta.

## Contradições e nuances com a wiki

- **Resolve uma nuance do cap. 12.** O resumo do livro completo atribuía ao cap. 12 "unidades, pré-condições, efeitos colaterais"; o ingest do cap. 12 apontou que esses exemplos deviam ser do cap. 13. Confirmado: unidades na 13.3, pré-condições e efeitos colaterais na 13.5.
- **"Hard to Describe" não está no cap. 13.** O resumo do livro completo diz que o cap. 13 nomeia o sinal *Hard to Describe*. O texto traduzido não tem esse quadro; os dois do capítulo são **Comentário Repete o Código** (13.2) e **Documentação de Implementação Contamina a Interface** (13.5). O catálogo em [[wiki/concepts/red-flags-de-design]] põe *Hard to Describe* no cap. 15, o que bate com o texto. Corrigido no resumo.
- **`designNotes` é do cap. 13.** [[wiki/concepts/refatoracao]] e [[wiki/concepts/comentarios-como-ferramenta-de-design]] apresentavam o `designNotes` e os *zombie servers* dentro das regras do cap. 16. O texto está na 13.7. Se o cap. 16 o retoma, não se sabe ainda; anotado nas duas páginas.
- **Comentários de implementação: Ousterhout e a regra "o quê, não o como".** O título da 13.6 é quase a mesma regra de [[wiki/concepts/comentarios-o-que-nao-o-como]]. A diferença está na consequência: a página manda refatorar quando o "como" precisa de comentário; a 13.6 diz que, sabendo o que o bloco faz, o "como" fica fácil de entender, e põe comentários de bloco em métodos longos sem pedir que sejam quebrados. O "como" não aparece como sinal de refatoração. A tensão registrada no cap. 12 continua, mas menor.
- **"Comente tudo" × comentário como sinal de código ruim.** A 13.1 pede comentário em toda classe, variável de classe e método. [[wiki/sources/9-code-smells-como-identificar-codigo-ruim]] trata um comentário sobre uma constante como sinal de nome ruim. Não se excluem: o caso do vídeo é um comentário que repete o que um nome melhor diria (13.2); a 13.1 trata de declarações cujo nome não basta.
- **Tradução.** Os dois quadros saem como "Sinal de Alerta" (13.2) e "Alerta Vermelho" (13.5), embora o original use *Red Flag* nos dois; a mesma variação apareceu nos caps. 5 e 9. A N.T. da 13.7 traduz *cross-module* como "intermodular", e a 13.1 chama a mesma categoria de "entre módulos". As N.T. mantêm *offset*, *heartbeat*, RPC, *issue* e *bindings*.
- **Sem dados.** "Comentar tudo é mais fácil", "engenheiros tendem a ser orientados a detalhes" e a experiência com `designNotes` são opinião ou relato do autor.

## Entities & Concepts Touched

- [[wiki/entities/john-ousterhout]]
- [[wiki/sources/filosofia-do-design-de-software-livro-completo]]
- [[wiki/sources/filosofia-do-design-de-software-cap-12-por-que-escrever-comentarios]]
- [[wiki/concepts/documentacao-intermodular]] (nova)
- [[wiki/concepts/comentarios-como-ferramenta-de-design]]
- [[wiki/concepts/comentarios-o-que-nao-o-como]]
- [[wiki/concepts/red-flags-de-design]]
- [[wiki/concepts/interface-formal-e-informal]]
- [[wiki/concepts/abstracao]]
- [[wiki/concepts/modulo-profundo]]
- [[wiki/concepts/naming]]
- [[wiki/concepts/code-review]]
- [[wiki/concepts/efeito-colateral]]
- [[wiki/concepts/precondicao-poscondicao-invariante]]
- [[wiki/concepts/javadoc-api-reference]]
- [[wiki/concepts/ocultamento-de-informacao]]
- [[wiki/concepts/definir-erros-para-fora-da-existencia]]
- [[wiki/concepts/refatoracao]]

## Open Questions

- A 13.1 pede comentário em toda variável de classe e todo método, com exceção "rara". Em linguagens com tipos ricos (um `Pixels` em vez de `int`), parte da precisão da 13.3 (unidade, nulo) passa para o tipo. Quanto da lista da 13.3 sobra quando o sistema de tipos carrega unidade e nulidade?
- O `designNotes` tem o defeito que o próprio autor aponta: fica longe do código. É o mesmo problema que [[wiki/concepts/adr-architecture-decision-record]] tenta resolver por outro caminho (registro datado da decisão). ADRs e `designNotes` são concorrentes ou complementares (um guarda por que se decidiu, o outro o que vale hoje)?
- A 13.6 aceita citar um bug pelo ID do rastreador. Se o rastreador muda (migração de Jira para GitHub Issues), o comentário perde o sentido. Isso não contradiz o "documentação no código, não fora" do cap. 16?

## Próximo capítulo

[[wiki/sources/filosofia-do-design-de-software-cap-14-escolhendo-nomes]]: o cap. 14 trata dos nomes, que a 13.2 e a 13.3 já usavam junto com os comentários (`textHorizontalPadding`, `numLinesWithLength`).

## Raw Quotes

> "os comentários devem descrever coisas que não são óbvias no código."

> "Se os comentários de interface também tiverem que descrever a implementação, então a classe ou método é superficial"

> "se um leitor acha que não está óbvio, então não está óbvio."

## Nota: o cap. 16 retoma o `designNotes` (2026-12-02)

[[wiki/sources/filosofia-do-design-de-software-cap-16-modificando-codigo-existente]] resolve a pendência da nuance "`designNotes` é do cap. 13": a 16.4 retoma o arquivo remetendo à 13.7, sem repetir os zumbis. Sobre a pergunta aberta do ID de rastreador: a 16.4 manda referenciar documentação externa em vez de copiá-la, então citar o rastreador é coerente com o cap. 16; o risco de o link morrer continua, e o argumento de que a referência obsoleta se denuncia vale para referências internas, não para URLs externas (leitura da wiki).

## Nota: o cap. 18 retoma o revisor como juiz (2026-12-03)

A introdução de [[wiki/sources/filosofia-do-design-de-software-cap-18-codigo-deve-ser-obvio]] repete a 13.8: quem decide o que é óbvio é o leitor, e o review é a melhor forma de medir. A 18.1 resume este capítulo numa frase (comentários compensam o código não óbvio inevitável, escritos do ponto de vista do leitor), e a 18.3 põe os comentários como a terceira maneira de dar informação ao leitor, depois de reduzir a informação necessária e de seguir convenções.
